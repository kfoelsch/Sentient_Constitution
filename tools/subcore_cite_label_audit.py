#!/usr/bin/env python3
"""Require every cite into a subcore file to say "Subcore N-X" and carry its title.

Readers tell the fixed guarantees of the core from the standardized detail of
the subcore by the cite itself: core text is cited as "Chapter Ten §3.1 …",
subcore text as "Subcore 8-E §3.8 …" or "Subcore 19-C Voting Entitlement". The
two layers have the same force; the label shows the role, not the weight.

SUBCORE-CITE-01 (label):
  A Markdown link whose target is a subcore file outside Chapter Three passes
  when its link text starts with "Subcore N-X" (or "Subcores"), optionally in
  bold, or when the same line names "Subcore N-X" for that file elsewhere, so
  that term links such as ``[Subcore 4-D — **Type I**](subcore_04.040_data_types_restricted_and_non_accessible.md#…)``
  pass beside a "(Subcore 4-D)" label.

SUBCORE-CITE-02 (title, aligned with SECTION-CITE-NAME-01 for chapter citing):
  A bare file-level subcore link whose link text is only ``Subcore N-X``
  (optionally bold/italic, with no section or title words inside the link)
  must carry a human-readable title in one of three forms:
  - in the link text (``[Subcore 19-C Voting Entitlement](…)`` or
    ``[Subcore 19-C — Voting Entitlement](…)``);
  - in a following capitalized gloss (``[Subcore 19-C](…) (*Voting Entitlement*)``); or
  - named immediately before a parenthetical cite
    (``Voting Entitlement ([Subcore 19-C](…))``).
  A lowercase note such as ``(*voting rules*)`` describes a cite but does not
  name it and fails, matching SECTION-CITE-NAME-01.

  Pre-existing bare subcore links are tracked in the shrink-only baseline
  ``tools/architecture/baselines/subcore_cite_title.json`` (AUDIT-SCOPE-01).

Chapter Three's definition files (Subcores 3-A to 3-O) are out of scope: they
are cited by the defined term. Footer navigation lines (``**Previous file:**``,
``**Next file:**``), headings, and fenced code are out of scope, as is a link
from a file to itself or to another file sharing the same subcore ``display_id``
(parts of one multi-file subcore).

Rule IDs: SUBCORE-CITE-01, SUBCORE-CITE-02
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

import audit_baseline  # noqa: E402
from corpus_paths import binding_corpus_scope  # noqa: E402

BASELINE_NAME = "subcore_cite_title"
LINK_RE = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)")
TARGET_RE = re.compile(r"(?:^|/)(subcore_(\d\d)\.(?:\d+|[a-z]+)_[a-z0-9_]+\.md)(?:#|$)")
SKIP_LINE_RE = re.compile(r"^\s*(\*\*(Previous|Next) file:\*\*|#{1,6} )")
GLOSS_AFTER_RE = re.compile(r"^[\s*_]*\(\*[A-Z0-9][^*]*?\*\)")


def display_labels(root: Path) -> dict[str, str]:
    data = json.loads((root / "tools/architecture/chapter_numbers.json").read_text(encoding="utf-8"))
    rows = data if isinstance(data, list) else next(v for v in data.values() if isinstance(v, list))
    out: dict[str, str] = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("layer") != "SUBCORE":
            continue
        dest = row.get("destination_file", "")
        disp = row.get("display_id", "")
        if dest and row.get("office_title"):
            out[Path(dest).name] = row["office_title"]
        elif dest and disp.startswith("S"):
            out[Path(dest).name] = "Subcore " + disp[1:]
    return out


def _plain(text: str) -> str:
    return re.sub(r"[*_`]", "", text).strip()


def _is_named_subcore_cite(line: str, match: re.Match[str], label: str) -> bool:
    """Return True if a Subcore N-X link carries a title (aligned with SECTION-CITE-NAME-01)."""
    if not label.startswith("Subcore "):
        return True
    text_plain = _plain(match.group(1))
    # Only check bare file-level links whose text is exactly "Subcore N-X".
    if text_plain != label:
        return True
    # Accepted form 1: following capitalized (*Title*) gloss.
    if GLOSS_AFTER_RE.match(line[match.end() :]):
        return True
    # Accepted form 2: parenthetical cite immediately after a name/phrase, e.g.
    # "Public Risk Office ([Subcore 7-E](...))".
    before = line[: match.start()].rstrip()
    if before.endswith("("):
        return True
    return False


def scan_text(rel: str, text: str, labels: dict[str, str]) -> list[str]:
    label_findings, title_findings = scan_text_detailed(rel, text, labels)
    return label_findings + [msg for _key, _snippet, msg in title_findings]


def scan_text_detailed(
    rel: str, text: str, labels: dict[str, str]
) -> tuple[list[str], list[tuple[str, str, str]]]:
    label_findings: list[str] = []
    title_findings: list[tuple[str, str, str]] = []
    seen: Counter[str] = Counter()
    in_fence = False
    own = Path(rel).name
    own_label = labels.get(own)
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or SKIP_LINE_RE.match(line):
            continue
        plain_line = _plain(line)
        for m in LINK_RE.finditer(line):
            tm = TARGET_RE.search(m.group(2))
            if not tm:
                continue
            fname, chap = tm.group(1), tm.group(2)
            if chap == "03" or fname == own:
                continue
            label = labels.get(fname)
            if label is None:
                label_findings.append(
                    f"{rel}:{lineno}: SUBCORE-CITE-01: link to {fname}, which has no subcore display label in chapter_numbers.json"
                )
                continue
            if own_label is not None and label == own_label:
                continue
            text_plain = _plain(m.group(1))
            if text_plain.startswith(label) or text_plain.startswith("Subcores "):
                if not _is_named_subcore_cite(line, m, label):
                    snippet = f"{m.group(0)} | {line.strip()[:120]}"
                    key = audit_baseline.make_key(rel, snippet, seen)
                    msg = (
                        f"{rel}:{lineno}: SUBCORE-CITE-02: bare subcore link [{m.group(1)}] into {fname} "
                        f"is missing its title: put the title in the link text ('[{label} Title](...)'; "
                        f"CITE-TITLE-IN-LINK-01)"
                    )
                    title_findings.append((key, snippet, msg))
                continue
            if re.search(re.escape(label) + r"(?![0-9A-Za-z])", plain_line):
                continue
            label_findings.append(
                f"{rel}:{lineno}: SUBCORE-CITE-01: link [{m.group(1)[:60]}] into {fname} does not say '{label}': "
                f"start the link text with '{label}', or name '{label}' on the same line"
            )
    return label_findings, title_findings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".")
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help="Rewrite the shrink-only SUBCORE-CITE-02 baseline from a full scan.",
    )
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    labels = display_labels(root)
    label_findings: list[str] = []
    title_findings: list[tuple[str, str, str]] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.suffix != ".md" or not path.exists():
            continue
        lf, tf = scan_text_detailed(rel, path.read_text(encoding="utf-8"), labels)
        label_findings.extend(lf)
        title_findings.extend(tf)

    if args.write_baseline:
        entries = [(k, s) for k, s, _m in title_findings]
        audit_baseline.write(root, BASELINE_NAME, "SUBCORE-CITE-02", entries)
        print(f"Wrote {len(entries)} SUBCORE-CITE-02 baseline entry(ies) to {audit_baseline.BASELINE_DIR / (BASELINE_NAME + '.json')}.")
        return 0

    new_titles, stale = audit_baseline.split(root, BASELINE_NAME, title_findings)
    failed = False
    if label_findings:
        failed = True
        print(f"FAIL: SUBCORE-CITE-01 — {len(label_findings)} subcore cite(s) without a 'Subcore N-X' label.")
        for f in label_findings:
            print("  " + f)
    if new_titles:
        failed = True
        print(f"FAIL: SUBCORE-CITE-02 — {len(new_titles)} bare subcore cite(s) missing a title.")
        for f in new_titles:
            print("  " + f)
    if stale:
        failed = True
        print(
            f"FAIL: SUBCORE-CITE-02 — {len(stale)} stale baseline entry(ies) in "
            f"{audit_baseline.BASELINE_DIR / (BASELINE_NAME + '.json')} (fixed; run --write-baseline to shrink)."
        )
        for k in stale[:20]:
            print("  " + k)
    if failed:
        return 2
    print(
        "PASS: SUBCORE-CITE-01 & SUBCORE-CITE-02 — every cite into a subcore file outside Chapter Three "
        f"says 'Subcore N-X' and carries its title ({len(title_findings)} legacy baseline entry(ies) tracked)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
