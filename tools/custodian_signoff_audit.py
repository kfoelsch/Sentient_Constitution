#!/usr/bin/env python3
"""Dirt-simple custodian sign-off progress report across core, subcore, and corpus."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LEDGER_REL = Path("tools/architecture/custodian_signoff.json")
CORPUS_DIRS = (
    "corpus_joint_structure",
    "corpus_systems",
    "corpus_institutions",
    "corpus_forum",
)
CORPUS_HUBS = (
    "corpus_joint_structure.md",
    "corpus_systems.md",
    "corpus_institutions.md",
    "corpus_forum.md",
)


def collect_layers(root: Path) -> dict[str, list[Path]]:
    core = sorted(root.glob("core_*.md"))
    subcore = sorted(root.glob("subcore_*.md"))
    corpus: list[Path] = []
    for hub in CORPUS_HUBS:
        p = root / hub
        if p.is_file():
            corpus.append(p)
    for d in CORPUS_DIRS:
        dp = root / d
        if dp.is_dir():
            corpus.extend(sorted(dp.glob("*.md")))
    return {"Core": core, "Subcore": subcore, "Corpus": corpus}


def count_lines(path: Path) -> int:
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        return sum(1 for _ in fh)


def pct(num: int, den: int) -> float:
    return (100.0 * num / den) if den else 0.0


def load_ledger(root: Path) -> dict:
    p = root / LEDGER_REL
    return json.loads(p.read_text(encoding="utf-8"))


def save_ledger(root: Path, data: dict) -> None:
    p = root / LEDGER_REL
    data["signed_off"] = sorted(set(data["signed_off"]))
    p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".", help="Repository root")
    ap.add_argument("--sign-off", action="append", default=[], help="Mark relative path(s) signed off")
    ap.add_argument("--un-sign", action="append", default=[], help="Remove relative path(s) from signed off")
    ap.add_argument("--list-pending", action="store_true", help="List unsigned files by layer")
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
        save_ledger(root, ledger)

    layers = collect_layers(root)
    all_rels = {p.relative_to(root).as_posix() for files in layers.values() for p in files}
    stale = sorted(signed - all_rels)
    if stale:
        print(f"FAIL: CUSTODIAN-SIGNOFF-01 — {len(stale)} unknown path(s) in {LEDGER_REL}:")
        for rel in stale:
            print(f"  - {rel}")
        return 1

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
    print(f"  {'Layer':<8} {'Signed Files':>18} {'Unsigned Files':>18} {'Signed Lines':>22} {'Unsigned Lines':>22}")
    for name, sf, tf, sl, tl in rows:
        uf, ul = tf - sf, tl - sl
        print(
            f"  {name:<8} "
            f"{sf:>3}/{tf:<3} ({pct(sf, tf):5.1f}%)   "
            f"{uf:>3}/{tf:<3} ({pct(uf, tf):5.1f}%)   "
            f"{sl:>6}/{tl:<6} ({pct(sl, tl):5.1f}%)   "
            f"{ul:>6}/{tl:<6} ({pct(ul, tl):5.1f}%)"
        )
    sf, tf, sl, tl = totals["sf"], totals["tf"], totals["sl"], totals["tl"]
    uf, ul = tf - sf, tl - sl
    print(
        f"  {'Total':<8} "
        f"{sf:>3}/{tf:<3} ({pct(sf, tf):5.1f}%)   "
        f"{uf:>3}/{tf:<3} ({pct(uf, tf):5.1f}%)   "
        f"{sl:>6}/{tl:<6} ({pct(sl, tl):5.1f}%)   "
        f"{ul:>6}/{tl:<6} ({pct(ul, tl):5.1f}%)"
    )

    if args.list_pending:
        for name, pend in pending_by_layer.items():
            if pend:
                print(f"\nPending {name} ({len(pend)}):")
                for rel in pend:
                    print(f"  - {rel}")

    by_name = {r[0]: r for r in rows}
    c = by_name["Core"]
    s = by_name["Subcore"]
    k = by_name["Corpus"]
    print(
        "ADVISORY: SIGN-OFF: "
        f"Total {sf}/{tf} files ({pct(sf, tf):.1f}%), {sl}/{tl} lines ({pct(sl, tl):.1f}%) | "
        f"Core {c[1]}/{c[2]} ({pct(c[1], c[2]):.1f}% files, {pct(c[3], c[4]):.1f}% lines) | "
        f"Subcore {s[1]}/{s[2]} ({pct(s[1], s[2]):.1f}% files, {pct(s[3], s[4]):.1f}% lines) | "
        f"Corpus {k[1]}/{k[2]} ({pct(k[1], k[2]):.1f}% files, {pct(k[3], k[4]):.1f}% lines)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
