#!/usr/bin/env python3
"""Run the audit targets quietly and report one line per category (AUDIT-REGISTRY-01).

`make regression` stays the gate. This script runs the same targets, hides their output, and prints a
short table: one row per category in tools/architecture/audit_registry.json, with each failing target
expanded to the lines that matter. Passing targets cost one table row.
When manifest validation is selected, stale AI indexes are refreshed before any audits run.
Use --no-refresh to check the existing indexes without updating them.

    python3 tools/audit_report.py --root .                    # the regression gate, grouped
    python3 tools/audit_report.py --root . --scope all        # also the audits outside the gate
    python3 tools/audit_report.py --root . --category links   # one category
    python3 tools/audit_report.py --root . --changed          # optional changed-file filter
    python3 tools/audit_report.py --root . --preflight        # fast read-only pass before a commit (make preflight)
    python3 tools/audit_report.py --root . --only-failing     # hide passing categories
    python3 tools/audit_report.py --root . --json             # machine-readable
    python3 tools/audit_report.py --root . --list             # categories and targets, nothing run
    python3 tools/audit_report.py --root . --check-registry   # every audit target has a category

Exit status is 1 when a gate target fails (or, with --strict, any target), or when the registry is out of date.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEFAULT_JOBS = min(os.cpu_count() or 4, 8)

# Targets that historically dominate wall-clock time; launching them first (LPT)
# keeps worker threads busy instead of leaving a long straggler tail.
SLOW_FIRST = (
    "lexical-vocabulary-audit",
    "sync-local-test",
    "audit-report-test",
    "steward-door-lockstep-audit-test",
    "local-markdown-fragment-audit",
    "section-label-anchor-audit",
    "chapter-topic-cite-audit",
    "fossil-anchor-audit",
    "ai-manifest-validate",
    "corpus-markdown-audit",
    "external-link-audit",
    "external-link-audit-test",
    "section-label-anchor-audit-test",
    "fossil-anchor-audit-test",
)
_SLOW_RANK = {name: i for i, name in enumerate(SLOW_FIRST)}

REGISTRY_REL = "tools/architecture/audit_registry.json"
AUDIT_LIKE = re.compile(r"audit|check|validate|-test$|freshness")
_KEY = re.compile(r"\bFAIL(?:ED)?\b|\bERROR\b|\bError\b|error:|Traceback|MISMATCH|TIMEOUT|\bstale\b|\bviolations?\b|\bREVIEW\b|\bUNTRACKED\b")


# ---------------------------------------------------------------- Makefile reading

def regression_targets(makefile_text: str) -> list[str]:
    """Targets of the `regression` gate, in Makefile order."""
    match = re.search(r"^REGRESSION_TARGETS\s*:?=\s*\\\n((?:\t[a-z0-9-]+(?: \\)?\n)+)", makefile_text, re.M)
    if match:
        return re.findall(r"^\t([a-z0-9-]+)", match.group(1), re.M)
    if "\nregression:\n" not in makefile_text:
        return []
    body = makefile_text.split("\nregression:\n", 1)[1].split("\nregression-full:", 1)[0]
    return re.findall(r"^\t\t([a-z0-9-]+)(?: \\|;)", body, re.M)


def phony_targets(makefile_text: str) -> set[str]:
    joined = re.sub(r"\\\n\s*", " ", makefile_text)
    names: set[str] = set()
    for m in re.finditer(r"^\.PHONY:(.*)$", joined, re.M):
        names |= set(m.group(1).split())
    return names


def defined_targets(makefile_text: str) -> set[str]:
    return set(re.findall(r"^([A-Za-z0-9_.-]+):(?!=)", makefile_text, re.M))


def audit_like_targets(makefile_text: str) -> set[str]:
    like = {t for t in phony_targets(makefile_text) if AUDIT_LIKE.search(t)}
    return like | set(regression_targets(makefile_text))


# ---------------------------------------------------------------- registry

def load_registry(root: Path) -> dict:
    return json.loads((root / REGISTRY_REL).read_text(encoding="utf-8"))


def check_registry(registry: dict, makefile_text: str) -> list[str]:
    """Problems that keep the registry from matching the Makefile (empty when it matches)."""
    problems: list[str] = []
    categories = {c["id"] for c in registry.get("categories", [])}
    targets = registry.get("targets", {})
    ignored = set(registry.get("ignored", {}))
    defined = defined_targets(makefile_text) | phony_targets(makefile_text)
    for name in sorted(audit_like_targets(makefile_text) - ignored - set(targets)):
        problems.append(f"{name}: audit target with no registry entry (add it to {REGISTRY_REL} with a category)")
    for name, entry in sorted(targets.items()):
        if name not in defined:
            problems.append(f"{name}: in the registry but not defined in the Makefile (remove it)")
        if entry.get("category") not in categories:
            problems.append(f"{name}: unknown category {entry.get('category')!r}")
        if entry.get("run") not in ("auto", "never"):
            problems.append(f"{name}: run must be 'auto' or 'never'")
        if not isinstance(entry.get("writes"), bool):
            problems.append(f"{name}: writes must be true or false")
    return problems


def select_targets(registry: dict, regression: list[str], scope: str, categories: set[str]) -> list[str]:
    order = {name: i for i, name in enumerate(regression)}
    names = []
    for name, entry in registry["targets"].items():
        if entry["run"] == "never":
            continue
        if scope == "regression" and name not in order:
            continue
        if categories and entry["category"] not in categories:
            continue
        names.append(name)
    return sorted(names, key=lambda n: (order.get(n, 10**6), n))


def select_preflight_targets(registry: dict, names: list[str]) -> list[str]:
    """Keep the gate audits that are safe and useful to run before every commit (PREFLIGHT-01).

    Drops the unit tests of the audit scripts (they matter only when ``tools/`` changes, and
    ``make audit-report`` still runs them) and every target that writes files while it runs.
    Every other gate audit stays, because AUDIT-SCOPE-01 says each one reads the whole corpus.
    """
    kept = []
    for name in names:
        entry = registry["targets"][name]
        if entry["writes"] or entry["category"] == "tests" or name.endswith("-test"):
            continue
        kept.append(name)
    return kept


def git_changed_paths(root: Path, base: str) -> set[str]:
    """Files changed since the merge base, including index, worktree, and untracked files."""
    merge = subprocess.run(
        ["git", "merge-base", base, "HEAD"], cwd=root, capture_output=True, text=True,
    )
    if merge.returncode:
        raise ValueError(f"cannot find merge base for {base!r}: {merge.stderr.strip()}")
    paths: set[str] = set()
    commands = [
        ["git", "diff", "--name-only", "-z", f"{base}...HEAD"],
        ["git", "diff", "--name-only", "-z", "HEAD"],
        ["git", "ls-files", "--others", "--exclude-standard", "-z"],
    ]
    for command in commands:
        proc = subprocess.run(command, cwd=root, capture_output=True)
        if proc.returncode:
            detail = proc.stderr.decode("utf-8", errors="replace").strip()
            raise ValueError(f"{' '.join(command[:3])} failed: {detail}")
        paths.update(part.decode("utf-8", errors="surrogateescape") for part in proc.stdout.split(b"\0") if part)
    return {Path(path).as_posix() for path in paths}


def select_changed_targets(root: Path, registry: dict, names: list[str], changed: set[str]) -> tuple[list[str], bool]:
    """Select checks whose registered corpus scope touches changed files.

    Return ``(names, conservative_fallback)``. ``conservative_fallback`` is true only when a
    changed file is not a corpus file: the scope registry maps corpus files alone, so the whole
    requested set is kept (tool changes, for example, need the unit tests of the audits too).

    When every changed file is a corpus file:
    * unit tests of the audits (category ``tests`` or a name ending in ``-test``) are skipped, because
      they exercise the audit code and no audit code changed;
    * any other target without a scope entry (a file-writing audit, for example) is kept on its own,
      rather than abandoning the selection for every audit.
    """
    from corpus_paths import binding_corpus_scope

    corpus = set(binding_corpus_scope(root))
    if not changed <= corpus:
        return names, True
    scope_registry = json.loads((root / "tools/architecture/audit_scope_registry.json").read_text(encoding="utf-8"))
    selected: list[str] = []
    for name in names:
        meta = scope_registry.get("targets", {}).get(name)
        if not meta:
            entry = registry["targets"].get(name, {})
            if entry.get("category") == "tests" or name.endswith("-test"):
                continue
            selected.append(name)   # no registered scope: keep it, as the cautious choice
            continue
        kind = meta["scope"]
        if kind == "corpus" and changed:
            selected.append(name)
        elif kind == "corpus-except" and any(
            path not in corpus or not any(fnmatch.fnmatch(path, pattern) for pattern in meta.get("except", []))
            for path in changed
        ):
            selected.append(name)
        elif kind == "format-owned" and any(
            fnmatch.fnmatch(path, pattern)
            for path in changed for pattern in meta.get("files", [])
        ):
            selected.append(name)
        elif kind == "generator" and changed:
            # The generator owns the exact source set, so check freshness for any corpus edit.
            selected.append(name)
    return selected, False


# ---------------------------------------------------------------- running

def run_target(root: Path, name: str, timeout: float, *, skip_live_repo_tests: bool = False) -> dict:
    start = time.monotonic()
    env = None
    if skip_live_repo_tests:
        env = os.environ.copy()
        env["AUDIT_REPORT_SKIP_LIVE_REPO_TESTS"] = "1"
    try:
        proc = subprocess.run(
            ["make", "--no-print-directory", "-s", name],
            cwd=root, capture_output=True, text=True, timeout=timeout, env=env,
        )
        rc, output = proc.returncode, (proc.stdout or "") + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        rc, output = 124, f"TIMEOUT after {timeout:.0f}s"
    return {"target": name, "rc": rc, "seconds": round(time.monotonic() - start, 1), "output": output}


def run_all(root: Path, names: list[str], registry: dict, jobs: int, timeout: float) -> dict[str, dict]:
    """Run read-only targets in parallel (slowest first), then file-writing targets one at a time."""
    results: dict[str, dict] = {}
    name_set = set(names)
    parallel = [n for n in names if not registry["targets"][n]["writes"]] if jobs > 1 else []
    serial = [n for n in names if n not in set(parallel)]

    def _skip_live(target: str) -> bool:
        return target.endswith("-test") and target[:-5] in name_set

    if parallel:
        ordered = sorted(parallel, key=lambda n: (_SLOW_RANK.get(n, len(SLOW_FIRST)), n))
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            for res in pool.map(lambda n: run_target(root, n, timeout, skip_live_repo_tests=_skip_live(n)), ordered):
                results[res["target"]] = res
    for name in serial:
        results[name] = run_target(root, name, timeout, skip_live_repo_tests=_skip_live(name))
    return results


def failure_excerpt(output: str, max_lines: int) -> list[str]:
    """The lines of a failing target's output that say what failed.

    A Python traceback is shown by its last lines (the exception). Otherwise the lines that carry a failure word
    are kept, with the detail lines under them: indented lines, and the next two lines after a FAIL line.
    The corpus Markdown audit reports its findings as a ``- Result: FAIL`` line
    followed by one bullet per finding; keep that complete list so a long set of
    formatting findings is visible in one audit-report run.
    """
    lines = [ln.rstrip() for ln in output.splitlines() if ln.strip() and not ln.startswith(("make[", "make:"))]
    if any(ln.startswith("Traceback (most recent call last)") for ln in lines):
        return [ln[:220] for ln in lines[-min(max_lines, 6):]]
    corpus_markdown_result = next(
        (i for i, line in enumerate(lines) if line.strip() == "- Result: FAIL" and
         any("Corpus Markdown structure audit:" in prior for prior in lines[:i])),
        None,
    )
    if corpus_markdown_result is not None:
        findings = []
        for line in lines[corpus_markdown_result + 1 :]:
            if not line.startswith("  - "):
                break
            findings.append(line)
        return [lines[corpus_markdown_result], *(line[:220] for line in findings)]
    picked: list[str] = []
    i = 0
    while i < len(lines) and len(picked) < max_lines:
        if not _KEY.search(lines[i]):
            i += 1
            continue
        picked.append(lines[i])
        is_fail = re.search(r"\bFAIL(?:ED)?\b", lines[i]) is not None
        j = i + 1
        while j < len(lines) and len(picked) < max_lines:
            gap = j - i
            indented = lines[j][:1] in (" ", "\t")
            if (indented and gap <= 3) or (is_fail and gap <= 2):
                picked.append(lines[j])
                j += 1
            else:
                break
        i = j
    if not picked:
        picked = lines[-max_lines:]
    return [ln[:220] for ln in picked]


# ---------------------------------------------------------------- reporting

def summarize(results: dict[str, dict], registry: dict, regression: list[str]) -> list[dict]:
    rows = []
    gate = set(regression)
    for cat in registry["categories"]:
        names = [n for n in results if registry["targets"][n]["category"] == cat["id"]]
        if not names:
            continue
        failed = [n for n in names if results[n]["rc"] != 0]
        rows.append({
            "id": cat["id"], "title": cat["title"], "total": len(names),
            "passed": len(names) - len(failed),
            "failed": failed, "failed_in_gate": [n for n in failed if n in gate],
            "seconds": round(sum(results[n]["seconds"] for n in names), 1),
        })
    return rows


def advisory_lines(results: dict[str, dict]) -> list[str]:
    """The verdict lines of audits that passed but reported advisory findings."""
    return [
        f"{ln.strip()[len('ADVISORY: '):][:200]} (make {n})"
        for n, res in results.items() if res["rc"] == 0 and n.endswith("-audit")
        for ln in res["output"].splitlines() if ln.startswith("ADVISORY: ")
    ]


def render_text(rows: list[dict], results: dict[str, dict], regression: list[str], registry: dict, *,
                scope: str, jobs: int, elapsed: float, only_failing: bool, verbose: bool,
                max_lines: int, slowest: int) -> str:
    gate = set(regression)
    total = sum(r["total"] for r in rows)
    passed = sum(r["passed"] for r in rows)
    out = [f"Audit report: scope {scope}, {total} targets, {jobs} job{'s' if jobs != 1 else ''}, {elapsed:.0f}s"]
    width = max((len(r["title"]) for r in rows), default=20) + 2
    for r in rows:
        if only_failing and not r["failed"]:
            continue
        label = (r["title"] + " ").ljust(width, ".")
        line = f"  {label} {r['passed']}/{r['total']}"
        if r["failed"]:
            line += "  FAIL: " + ", ".join(n + ("" if n in gate else "*") for n in r["failed"])
        out.append(line)
    failed_gate = [n for n in results if results[n]["rc"] != 0 and n in gate]
    failed_other = [n for n in results if results[n]["rc"] != 0 and n not in gate]
    if verbose:
        out.append("")
        for n, res in results.items():
            out.append(f"  {'PASS' if res['rc'] == 0 else 'FAIL'} {n} ({res['seconds']}s)")
    if slowest:
        out.append("")
        out.append(f"Slowest {slowest}:")
        for n, res in sorted(results.items(), key=lambda kv: -kv[1]["seconds"])[:slowest]:
            out.append(f"  {res['seconds']:>6}s  {n}")
    for n in failed_gate + failed_other:
        res = results[n]
        cat = next(c["title"] for c in registry["categories"] if c["id"] == registry["targets"][n]["category"])
        out.append("")
        out.append(f"-- {n} ({cat}), exit {res['rc']}, {res['seconds']}s{'' if n in gate else ', outside make regression'}")
        out.extend("   " + ln for ln in failure_excerpt(res["output"], max_lines))
        out.append(f"   re-run: make {n}")
    notes = advisory_lines(results)
    if notes:
        out.append("")
        out.append("Advisory (does not fail the report):")
        out.extend("  " + ln for ln in notes)
    out.append("")
    if failed_gate:
        out.append(f"Result: FAIL ({len(failed_gate)} gate target{'s' if len(failed_gate) != 1 else ''} failing; {passed}/{total} pass)")
    elif failed_other:
        out.append(f"Result: gate passes; {len(failed_other)} target{'s' if len(failed_other) != 1 else ''} outside the gate failing* ({passed}/{total} pass)")
    else:
        out.append(f"Result: PASS ({passed}/{total})")
    if failed_other:
        out.append("* not part of make regression")
    return "\n".join(out)


def render_json(rows, results, regression, *, scope, jobs, elapsed, max_lines, changed_files=None) -> str:
    gate = set(regression)
    return json.dumps({
        "scope": scope, "jobs": jobs, "seconds": round(elapsed, 1),
        **({"changed_file_count": len(changed_files)} if changed_files is not None else {}),
        "passed": all(r["rc"] == 0 for n, r in results.items() if n in gate),
        "categories": rows,
        "targets": {
            n: {"rc": r["rc"], "seconds": r["seconds"], "in_gate": n in gate,
                **({"excerpt": failure_excerpt(r["output"], max_lines)} if r["rc"] else {})}
            for n, r in results.items()
        },
    }, indent=2)


def render_list(registry: dict, regression: list[str]) -> str:
    gate = set(regression)
    out = []
    for cat in registry["categories"]:
        names = [n for n, e in registry["targets"].items() if e["category"] == cat["id"]]
        out.append(f"{cat['id']}: {cat['title']} ({len(names)})")
        for n in names:
            e = registry["targets"][n]
            flags = ["gate" if n in gate else "outside gate"]
            if e["run"] == "never":
                flags.append("not run (writes a report)")
            elif e["writes"]:
                flags.append("writes files")
            out.append(f"    {n}  [{', '.join(flags)}]")
    return "\n".join(out)


# ---------------------------------------------------------------- main

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--scope", choices=("regression", "all"), default="regression")
    ap.add_argument("--changed", action="store_true", help="select audit scopes that touch files changed since the merge base")
    ap.add_argument("--base", default="origin/main", help="base ref for --changed (default: origin/main)")
    ap.add_argument("--preflight", action="store_true", help="gate audits minus audit unit tests and file-writing targets; read-only, failures only")
    ap.add_argument("--category", action="append", default=[], help="category id (repeat or comma-separate)")
    ap.add_argument("--jobs", type=int, default=DEFAULT_JOBS, help=f"parallel read-only targets (default: {DEFAULT_JOBS}; 1 = one at a time)")
    ap.add_argument("--timeout", type=float, default=900.0, help="seconds allowed per target")
    ap.add_argument("--max-lines", type=int, default=12, help="lines shown per failing target")
    ap.add_argument("--only-failing", action="store_true")
    ap.add_argument("--verbose", action="store_true", help="list every target")
    ap.add_argument("--slowest", type=int, default=0, metavar="N", help="list the N slowest targets")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--strict", action="store_true", help="fail on any failing target, not only gate targets")
    ap.add_argument("--check-registry", action="store_true")
    ap.add_argument("--no-refresh", action="store_true", help="check AI indexes without refreshing them first")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    makefile_text = (root / "Makefile").read_text(encoding="utf-8")
    registry = load_registry(root)
    regression = regression_targets(makefile_text)

    problems = check_registry(registry, makefile_text)
    if args.check_registry:
        if problems:
            print(f"FAIL: audit registry out of date ({len(problems)} problem{'s' if len(problems) != 1 else ''})")
            for p in problems:
                print("  " + p)
            return 1
        print(f"PASS: audit registry covers every audit target ({len(registry['targets'])} targets, {len(registry['categories'])} categories)")
        return 0
    if problems:
        print("Registry problems (run with --check-registry):", file=sys.stderr)
        for p in problems[:5]:
            print("  " + p, file=sys.stderr)

    if args.list:
        print(render_list(registry, regression))
        return 0

    wanted = {c for item in args.category for c in item.split(",") if c}
    unknown = wanted - {c["id"] for c in registry["categories"]}
    if unknown:
        print(f"unknown category: {', '.join(sorted(unknown))}; known: {', '.join(c['id'] for c in registry['categories'])}", file=sys.stderr)
        return 2
    names = select_targets(registry, regression, args.scope, wanted)
    if args.preflight:
        names = select_preflight_targets(registry, names)
        args.no_refresh = True   # read-only: report stale AI indexes instead of rewriting them
        args.only_failing = True
    changed: set[str] | None = None
    if args.changed:
        try:
            changed = git_changed_paths(root, args.base)
        except ValueError as exc:
            print(f"changed-file selection failed: {exc}", file=sys.stderr)
            return 2
        if not changed:
            if args.json:
                print(json.dumps({"scope": "changed", "changed_file_count": 0, "passed": True, "categories": [], "targets": {}}, indent=2))
            else:
                print(f"No changed files since {args.base}; audit report skipped.")
            return 0
        names, conservative = select_changed_targets(root, registry, names, changed)
        if not args.json:
            if conservative:
                print("Changed-file selection kept the full requested scope because a non-corpus file changed (tools, Makefile, or a document outside the corpus).")
            else:
                print(f"Changed-file selection: {len(changed)} corpus file(s); {len(names)} audit target(s) selected.")
    if not names:
        if args.changed:
            if args.json:
                print(json.dumps({"scope": f"{args.scope}, changed", "changed_file_count": len(changed or set()),
                                  "passed": True, "categories": [], "targets": {}}, indent=2))
            else:
                print("No registered audit scope touches the changed corpus files; audit report skipped.")
            return 0
        print("no targets selected", file=sys.stderr)
        return 2

    start = time.monotonic()
    precomputed: dict[str, dict] = {}
    if "ai-manifest-validate" in names and not args.no_refresh:
        prep_start = time.monotonic()
        try:
            preparation = subprocess.run(
                [sys.executable, str(root / "tools/validate_ai_manifests.py"), "--root", str(root), "--refresh"],
                cwd=root, capture_output=True, text=True, timeout=args.timeout,
            )
            prep_rc = preparation.returncode
            prep_output = preparation.stdout + preparation.stderr
        except (subprocess.TimeoutExpired, OSError) as exc:
            prep_rc, prep_output = 1, str(exc)
        if prep_rc:
            if args.json:
                print(json.dumps({"passed": False, "preflight": {
                    "rc": prep_rc, "excerpt": failure_excerpt(prep_output, args.max_lines),
                }}, indent=2))
            else:
                print("FAIL: AI index refresh failed before audits ran", file=sys.stderr)
                print(prep_output, file=sys.stderr)
            return 1
        # `--refresh` already regenerated, validated shapes, and verified freshness.
        precomputed["ai-manifest-validate"] = {
            "target": "ai-manifest-validate",
            "rc": 0,
            "seconds": round(time.monotonic() - prep_start, 1),
            "output": prep_output,
        }
    to_run = [n for n in names if n not in precomputed]
    results = run_all(root, to_run, registry, max(1, args.jobs), args.timeout)
    results.update(precomputed)
    elapsed = time.monotonic() - start
    results = {n: results[n] for n in names}
    rows = summarize(results, registry, regression)
    if args.json:
        print(render_json(rows, results, regression, scope=f"{args.scope}{', preflight' if args.preflight else ''}{', changed' if args.changed else ''}", jobs=args.jobs,
                          elapsed=elapsed, max_lines=args.max_lines, changed_files=changed))
    else:
        print(render_text(rows, results, regression, registry, scope=f"{args.scope}{', preflight' if args.preflight else ''}{', changed' if args.changed else ''}", jobs=args.jobs, elapsed=elapsed,
                          only_failing=args.only_failing, verbose=args.verbose, max_lines=args.max_lines, slowest=args.slowest))
    gate = set(regression)
    failing = [n for n, r in results.items() if r["rc"] != 0 and (args.strict or n in gate)]
    return 1 if failing or problems else 0


if __name__ == "__main__":
    sys.exit(main())
