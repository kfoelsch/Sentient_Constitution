#!/usr/bin/env python3
"""Audit Chapter Three constitutional band placement and compass completeness."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from ch5_paths import CH5_BANDS, CH5_INDEX

COMPASS_ANCHOR = "6-compass-and-definition-map"
TRACE_BLOCK_RE = re.compile(
    r"<details>\s*\n<summary><strong><span style=\"color: #2563eb;\">Trace</span></strong></summary>\s*\n(.*?)\n</details>",
    re.DOTALL,
)
CLUSTER_HEADING_RE = re.compile(r"^#### (Def\.[OPACI]\d+) .+$", re.MULTILINE)

EXPECTED_CLUSTER_IDS = [
    "Def.O1", "Def.O2",
    "Def.P1", "Def.P2", "Def.P3", "Def.P4",
    "Def.A1", "Def.A2", "Def.A3", "Def.A4",
    "Def.C1", "Def.C2", "Def.C3", "Def.C4",
    "Def.I1",
]

BAND_CLUSTER_RANGES = {
    "subcore_03.085_band_oversight.md": {"Def.O1", "Def.O2"},
    "subcore_03.090_band_participation.md": set(),
    "subcore_03.090_band_participation_2.md": {"Def.P1", "Def.P2", "Def.P3", "Def.P4"},
    "subcore_03.070_band_accountability.md": set(),
    "subcore_03.070_band_accountability_2.md": set(),
    "subcore_03.070_band_accountability_3.md": {"Def.A1", "Def.A2", "Def.A3", "Def.A4"},
    "subcore_03.075_band_continuity.md": set(),
    "subcore_03.075_band_continuity_2.md": set(),
    "subcore_03.075_band_continuity_3.md": set(),
    "subcore_03.075_band_continuity_4.md": {"Def.C1", "Def.C2", "Def.C3", "Def.C4"},
    "subcore_03.080_band_integrative.md": {"Def.I1"},
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    failures: list[str] = []

    index_path = root / CH5_INDEX
    if not index_path.is_file():
        failures.append(f"Missing Chapter Three index: {CH5_INDEX}")
    else:
        index_text = index_path.read_text(encoding="utf-8")
        if COMPASS_ANCHOR not in index_text:
            failures.append(f"{CH5_INDEX}: missing compass anchor #{COMPASS_ANCHOR}")
        if "**Apex files.**" not in index_text:
            failures.append(f"{CH5_INDEX}: missing apex files table")
        if "**Band files.**" not in index_text:
            failures.append(f"{CH5_INDEX}: missing band files table")

    found_clusters: set[str] = set()
    for band_file in CH5_BANDS:
        path = root / band_file
        if not path.is_file():
            failures.append(f"Missing band file: {band_file}")
            continue
        text = path.read_text(encoding="utf-8")
        ids = set(CLUSTER_HEADING_RE.findall(text))
        expected = BAND_CLUSTER_RANGES[band_file]
        if ids != expected:
            failures.append(
                f"{band_file}: cluster ID mismatch expected {sorted(expected)} got {sorted(ids)}"
            )
        found_clusters |= ids
        for cid in ids:
            block_m = re.search(rf"^#### {re.escape(cid)} .+$", text, re.MULTILINE)
            if not block_m:
                continue
            start = block_m.start()
            chunk = text[start : start + 4000]
            trace_m = TRACE_BLOCK_RE.search(chunk)
            if not trace_m:
                failures.append(f"{band_file}: {cid} missing Trace block")
                continue
            trace_body = trace_m.group(1)
            if "Constitutional frame:" not in trace_body:
                failures.append(f"{band_file}: {cid} Trace missing Constitutional frame")

    missing = set(EXPECTED_CLUSTER_IDS) - found_clusters
    extra = found_clusters - set(EXPECTED_CLUSTER_IDS)
    if missing:
        failures.append(f"Missing Def. clusters: {sorted(missing)}")
    if extra:
        failures.append(f"Unexpected Def. clusters: {sorted(extra)}")

    if failures:
        print("FAIL: Chapter Three constitutional cluster audit:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print("PASS: Chapter Three constitutional band files and compass checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
