#!/usr/bin/env python3
"""Dirt-simple custodian sign-off progress report across core, definitions, subcore, corpus, and support documents."""

from __future__ import annotations



from corpus_paths import numbered_subcore_paths, DEFINITIONS_DIR, ADOPTED_IMPLEMENTATION_SUBDIRS
from signoff_versions import blob_id, changes, signed_text

import argparse
import json
import re
import sys
from pathlib import Path

LEDGER_REL = Path("tools/architecture/custodian_signoff.json")
INVENTORY_REL = Path("doc_architecture/generated/support_documents_inventory.md")

CORPUS_DIRS = ADOPTED_IMPLEMENTATION_SUBDIRS
CORPUS_HUBS = (
    "corpus_joint_structure.md",
    "corpus_systems.md",
    "corpus_institutions.md",
    "corpus_forum.md",
)

FRONT_DOOR_FILES = (
    "README.md",
    "START_HERE.md",
    "CONTRIBUTING.md",
    "docs/index.md",
    "docs/corpus_index.md",
)


def collect_support_groups(root: Path) -> list[tuple[str, list[Path]]]:
    """Collect reader-facing non-binding Support Documents grouped by category."""
    groups: list[tuple[str, list[Path]]] = []

    front_doors = [root / rel for rel in FRONT_DOOR_FILES if (root / rel).is_file()]
    groups.append(("Front Doors", front_doors))

    guides_dir = root / "guides"
    guides = sorted(guides_dir.glob("*.md")) if guides_dir.is_dir() else []
    groups.append(("Guides and Overviews", guides))

    manifestos = sorted((root / "project").glob("MANIFESTO*.md"))
    groups.append(("Manifestos", manifestos))

    adoption_dir = root / "implementation" / "adoption"
    adoption = sorted(adoption_dir.glob("*.md")) if adoption_dir.is_dir() else []
    groups.append(("Adoption Kits", adoption))

    easy_dir = adoption_dir / "easy_entry"
    easy = (
        sorted(p for p in easy_dir.glob("*.md") if not p.name.startswith("_"))
        if easy_dir.is_dir()
        else []
    )
    groups.append(("Easy-Entry Guides", easy))

    impl_dir = root / "implementation"
    impl_docs = sorted(impl_dir.glob("*.md")) if impl_dir.is_dir() else []
    groups.append(("Implementation Guides and References", impl_docs))

    ai_dir = root / "ai_corpus"
    ai_docs = sorted(ai_dir.glob("*.md")) if ai_dir.is_dir() else []
    groups.append(("AI Corpus Guides", ai_docs))

    return groups


def collect_layers(root: Path) -> dict[str, list[Path]]:
    core = sorted(root.glob("core_*.md"))
    defs_dir = root / DEFINITIONS_DIR
    definitions = sorted(defs_dir.glob("*.md")) if defs_dir.is_dir() else []
    subcore = numbered_subcore_paths(root)
    corpus: list[Path] = []
    for hub in CORPUS_HUBS:
        p = root / hub
        if p.is_file():
            corpus.append(p)
    for d in CORPUS_DIRS:
        dp = root / d
        if dp.is_dir():
            corpus.extend(sorted(dp.glob("*.md")))
    support: list[Path] = []
    for _group_name, paths in collect_support_groups(root):
        support.extend(paths)
    return {
        "Core": core,
        "Definitions": definitions,
        "Subcore": subcore,
        "Corpus": corpus,
        "Support": support,
    }


def count_lines(path: Path) -> int:
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        return sum(1 for _ in fh)


def extract_title(path: Path) -> str:
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            s = line.strip()
            if s.startswith("# "):
                return re.sub(r"[*_`]", "", s[2:]).strip()
    return path.stem


def pct(num: int, den: int) -> float:
    return (100.0 * num / den) if den else 0.0


def load_ledger(root: Path) -> dict:
    p = root / LEDGER_REL
    return json.loads(p.read_text(encoding="utf-8"))


def save_ledger(root: Path, data: dict) -> None:
    p = root / LEDGER_REL
    data["signed_off"] = sorted(set(data["signed_off"]))
    p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def changed_since_signoff(root: Path, ledger: dict) -> tuple[dict[str, list[tuple[str, str]] | None], list[str]]:
    """Signed files that changed since sign-off, and signed files with no recorded version.

    A value of None means the text differs but this clone does not hold the signed text to compare with.
    """
    versions = ledger.get("signed_versions", {})
    changed: dict[str, list[tuple[str, str]] | None] = {}
    missing: list[str] = []
    for rel in sorted(ledger.get("signed_off", [])):
        path = root / rel
        if not path.is_file():
            continue
        blob = versions.get(rel)
        if not blob:
            missing.append(rel)
            continue
        data = path.read_bytes()
        if blob_id(data) == blob:
            continue
        old = signed_text(root, blob)
        found = None if old is None else changes(old, data.decode("utf-8", errors="replace"))
        if found is None or found:
            changed[rel] = found
    return changed, missing


def print_changes(root: Path, changed: dict[str, list[tuple[str, str]] | None], only: list[str]) -> None:
    if not changed:
        print("No signed file has changed since it was signed.")
        return
    print("# Changes since sign-off\n")
    print("Removed words are struck through; added words are bold. Link, layout, and section-number changes are left out.")
    for rel, found in changed.items():
        if only and rel not in only:
            continue
        print(f"\n## {extract_title(root / rel)} (`{rel}`)")
        if found is None:
            print("\nThe text differs, but this clone does not hold the signed text. Run `git fetch --unshallow`.")
            continue
        section = None
        for where, what in found:
            if where != section:
                print(f"\n### {where}\n")
                section = where
            print(f"- {what}")


def render_support_inventory(root: Path, signed: set[str]) -> str:
    groups = collect_support_groups(root)
    total_files = sum(len(paths) for _, paths in groups)
    signed_files = sum(
        1 for _, paths in groups for p in paths if p.relative_to(root).as_posix() in signed
    )
    total_lines = sum(count_lines(p) for _, paths in groups for p in paths)
    signed_lines = sum(
        count_lines(p)
        for _, paths in groups
        for p in paths
        if p.relative_to(root).as_posix() in signed
    )

    out: list[str] = [
        "# Support Documents Inventory",
        "",
        "Generated by `python3 tools/custodian_signoff_audit.py --root . --write-inventory` (`make support-docs-inventory`).",
        "Non-binding reader-facing documents tracked under the **Support** layer of the custodian sign-off ledger (`tools/architecture/custodian_signoff.json`).",
        "",
        "## Summary",
        "",
        f"- **Signed off:** {signed_files}/{total_files} files ({pct(signed_files, total_files):.1f}%), {signed_lines:,}/{total_lines:,} lines ({pct(signed_lines, total_lines):.1f}%)",
        f"- **Pending review:** {total_files - signed_files}/{total_files} files ({pct(total_files - signed_files, total_files):.1f}%), {total_lines - signed_lines:,}/{total_lines:,} lines ({pct(total_lines - signed_lines, total_lines):.1f}%)",
        "",
        "| Category | Signed Files | Total Files | Total Lines |",
        "| :--- | ---: | ---: | ---: |",
    ]

    for gname, paths in groups:
        gsf = sum(1 for p in paths if p.relative_to(root).as_posix() in signed)
        gtl = sum(count_lines(p) for p in paths)
        out.append(f"| {gname} | {gsf} | {len(paths)} | {gtl:,} |")

    for gname, paths in groups:
        out.extend(
            [
                "",
                f"## {gname} ({len(paths)})",
                "",
                "| Status | Document | Title | Lines |",
                "| :---: | :--- | :--- | ---: |",
            ]
        )
        for p in paths:
            rel = p.relative_to(root).as_posix()
            mark = "Signed" if rel in signed else "Pending"
            title = extract_title(p).replace("|", "\\|")
            lines = count_lines(p)
            rel_link = f"../../{rel}"
            out.append(f"| {mark} | [{rel}]({rel_link}) | {title} | {lines:,} |")

    out.append("")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".", help="Repository root")
    ap.add_argument("--sign-off", action="append", default=[], help="Mark relative path(s) signed off")
    ap.add_argument("--un-sign", action="append", default=[], help="Remove relative path(s) from signed off")
    ap.add_argument("--list-pending", action="store_true", help="List unsigned files by layer")
    ap.add_argument("--inventory", action="store_true", help="Print the grouped Support Documents inventory")
    ap.add_argument(
        "--write-inventory",
        action="store_true",
        help=f"Write the Support Documents inventory to {INVENTORY_REL}",
    )
    ap.add_argument("--changes", nargs="*", metavar="PATH",
                    help="Show what changed in signed files since the custodian signed them")
    ap.add_argument("--require-current", action="store_true",
                    help="Fail when a binding file is unsigned or changed since sign-off (before the announcement)")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    ledger = load_ledger(root)
    signed = set(ledger.get("signed_off", []))

    if args.sign_off or args.un_sign:
        for rel in args.sign_off:
            signed.add(rel.replace("\\", "/"))
        for rel in args.un_sign:
            signed.discard(rel.replace("\\", "/"))
        ledger["signed_off"] = sorted(signed)
        versions = ledger.setdefault("signed_versions", {})
        for rel in (r.replace("\\", "/") for r in args.sign_off):
            if (root / rel).is_file():
                versions[rel] = blob_id((root / rel).read_bytes())
        ledger["signed_versions"] = {r: versions[r] for r in sorted(versions) if r in signed}
        save_ledger(root, ledger)

    layers = collect_layers(root)
    all_rels = {p.relative_to(root).as_posix() for files in layers.values() for p in files}
    stale = sorted(signed - all_rels)
    if stale:
        print(f"FAIL: CUSTODIAN-SIGNOFF-01 — {len(stale)} unknown path(s) in {LEDGER_REL}:")
        for rel in stale:
            print(f"  - {rel}")
        return 1

    changed, missing = changed_since_signoff(root, ledger)
    if missing and "signed_versions" in ledger:
        print(f"FAIL: SIGN-OFF-VERSION-01 — {len(missing)} signed file(s) with no signed version in {LEDGER_REL}:")
        for rel in missing:
            print(f"  - {rel}  (record it with --sign-off {rel})")
        return 1
    if args.changes is not None:
        print_changes(root, changed, args.changes)
        return 0

    if args.write_inventory:
        inv_path = root / INVENTORY_REL
        inv_path.parent.mkdir(parents=True, exist_ok=True)
        inv_path.write_text(render_support_inventory(root, signed), encoding="utf-8")
        print(f"Wrote Support Documents inventory to {INVENTORY_REL}")

    totals = {"sf": 0, "tf": 0, "sl": 0, "tl": 0}
    rows: list[tuple[str, int, int, int, int]] = []
    pending_by_layer: dict[str, list[str]] = {}

    for name, files in layers.items():
        sf = tf = sl = tl = 0
        pend: list[str] = []
        for path in files:
            rel = path.relative_to(root).as_posix()
            lines = count_lines(path)
            tf += 1
            tl += lines
            if rel in signed:
                sf += 1
                sl += lines
            else:
                pend.append(rel)
        rows.append((name, sf, tf, sl, tl))
        pending_by_layer[name] = pend
        totals["sf"] += sf
        totals["tf"] += tf
        totals["sl"] += sl
        totals["tl"] += tl

    print("Custodian Sign-Off Progress:")
    print(f"  {'Layer':<12} {'Signed Files':>18} {'Unsigned Files':>18} {'Signed Lines':>22} {'Unsigned Lines':>22}")
    for name, sf, tf, sl, tl in rows:
        uf, ul = tf - sf, tl - sl
        print(
            f"  {name:<12} "
            f"{sf:>3}/{tf:<3} ({pct(sf, tf):5.1f}%)   "
            f"{uf:>3}/{tf:<3} ({pct(uf, tf):5.1f}%)   "
            f"{sl:>6}/{tl:<6} ({pct(sl, tl):5.1f}%)   "
            f"{ul:>6}/{tl:<6} ({pct(ul, tl):5.1f}%)"
        )
    sf, tf, sl, tl = totals["sf"], totals["tf"], totals["sl"], totals["tl"]
    uf, ul = tf - sf, tl - sl
    print(
        f"  {'Total':<12} "
        f"{sf:>3}/{tf:<3} ({pct(sf, tf):5.1f}%)   "
        f"{uf:>3}/{tf:<3} ({pct(uf, tf):5.1f}%)   "
        f"{sl:>6}/{tl:<6} ({pct(sl, tl):5.1f}%)   "
        f"{ul:>6}/{tl:<6} ({pct(ul, tl):5.1f}%)"
    )

    if changed:
        print(f"\nSigned, with changes since ({len(changed)} files; `make signoff-changes` shows the words):")
        for rel, found in changed.items():
            print(f"  - {rel}: " + ("signed text not in this clone" if found is None else f"{len(found)} passage(s)"))

    if args.require_current:
        unsigned = [r for n in ("Core", "Definitions", "Subcore") for r in pending_by_layer[n]]
        if unsigned or changed:
            print(f"\nFAIL: SIGN-OFF-VERSION-01 — not ready to announce: {len(unsigned)} binding file(s) unsigned, "
                  f"{len(changed)} signed file(s) with unreviewed changes.")
            return 1

    if args.list_pending:
        for name, pend in pending_by_layer.items():
            if pend:
                print(f"\nPending {name} ({len(pend)}):")
                for rel in pend:
                    print(f"  - {rel}")

    if args.inventory:
        print("\n" + render_support_inventory(root, signed))

    by_name = {r[0]: r for r in rows}
    c = by_name["Core"]
    d = by_name["Definitions"]
    s = by_name["Subcore"]
    k = by_name["Corpus"]
    u = by_name["Support"]
    print(
        "ADVISORY: SIGN-OFF: "
        f"Total {sf}/{tf} ({pct(sf, tf):.1f}%f, {pct(sl, tl):.1f}%l) | "
        f"Core {c[1]}/{c[2]} ({pct(c[1], c[2]):.1f}%f) | "
        f"Subcore {s[1]}/{s[2]} ({pct(s[1], s[2]):.1f}%f, {pct(s[3], s[4]):.1f}%l) | "
        f"Corpus {k[1]}/{k[2]} ({pct(k[1], k[2]):.1f}%f) | "
        f"Support {u[1]}/{u[2]} ({pct(u[1], u[2]):.1f}%f)"
    )
    if changed:
        print(f"ADVISORY: SIGN-OFF (Changes): {len(changed)} signed file(s) changed since sign-off (make signoff-changes)")
    print(
        "ADVISORY: SIGN-OFF (Definitions): "
        f"{d[1]}/{d[2]} files ({pct(d[1], d[2]):.1f}%), {d[3]}/{d[4]} lines ({pct(d[3], d[4]):.1f}%)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
