#!/usr/bin/env python3
"""Audit Chapter Three constitutional band placement and compass completeness."""

from __future__ import annotations

from corpus_paths import DEFINITIONS_DIR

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
CLUSTER_HEADING_RE = re.compile(r"^### (Def\.[OPACI]\d+) .+$", re.MULTILINE)

EXPECTED_CLUSTER_IDS = [
    "Def.O1", "Def.O2",
    "Def.P1", "Def.P2", "Def.P3", "Def.P4",
    "Def.A1", "Def.A2", "Def.A3", "Def.A4",
    "Def.C1", "Def.C2", "Def.C3", "Def.C4",
    "Def.I1",
]

BAND_CLUSTER_RANGES = {
    f'{DEFINITIONS_DIR}/subcore_03.accountability_accountability_and_redress.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_adoption_and_transition.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_inter_adopter_relations.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.participation_agency_consent_expression.md': {'Def.P4'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_capture_and_resistance.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.participation_collective_choice_and_association.md': {'Def.P2'},
    f'{DEFINITIONS_DIR}/subcore_03.participation_community_and_fairness.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.integrative_corpus_and_authority.md': {'Def.I1'},
    f'{DEFINITIONS_DIR}/subcore_03.participation_development_family_care.md': {'Def.P3'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_ecology_and_sustainability.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_efficiency_capacity_dependency.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.accountability_force_and_coercion.md': {'Def.A4'},
    f'{DEFINITIONS_DIR}/subcore_03.accountability_forums_and_routing.md': {'Def.A2'},
    f'{DEFINITIONS_DIR}/subcore_03.accountability_governance_architecture.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.accountability_harm_and_proportionality.md': {'Def.A1'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_institutional_certification.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.integrative_interpretation_and_compliance.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_labor_and_economic_floor.md': {'Def.C1'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_living_conditions_and_belonging.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.integrative_markets_incentives_innovation.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.oversight_materiality_and_scrutiny.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_privacy_and_information.md': {'Def.C2'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_reopening_and_review.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_safety_resilience_emergency.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.participation_sentience_and_personhood.md': {'Def.P1'},
    f'{DEFINITIONS_DIR}/subcore_03.accountability_standing.md': {'Def.A3'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_stewardship_and_trust.md': {'Def.C3', 'Def.C4'},
    f'{DEFINITIONS_DIR}/subcore_03.continuity_system_certification.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_systems_institutions_charters.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.continuity_timing_and_urgency.md': set(),
    f'{DEFINITIONS_DIR}/subcore_03.oversight_transparency_and_audit.md': {'Def.O1'},
    f'{DEFINITIONS_DIR}/subcore_03.oversight_truth_and_publication.md': {'Def.O2'},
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
        if "**Topic files.**" not in index_text:
            failures.append(f"{CH5_INDEX}: missing topic files table")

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
            block_m = re.search(rf"^### {re.escape(cid)} .+$", text, re.MULTILINE)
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
