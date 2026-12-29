#!/usr/bin/env python3
"""
Chapter 2 -> CJS operational cluster Principle Alignment Audit.

This audit checks CJS operational cluster operational clusters against Chapter 2 principles:
- CJS operational cluster cluster inventory and owner-routing references
- direct and inferred Chapter 2 principle basis
- guidepost oDef completeness (**What it is** / **How to measure and assess** / **What must hold**)
- weak-trace, missing-anchor, owner-drift, overreach, and guidepost-component findings

Usage:
  python tools/ch1_cjs3_alignment_audit.py --output-dir evidence/2026-08-13
"""

from __future__ import annotations

from corpus_paths import JOINT_STRUCTURE_DIR

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Set

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from definition_index import collect_ch1_principles, collect_cjs3_clusters  # noqa: E402


EXPECTED_CLUSTER_IDS = [
    "CJS-3.110 §2", "CJS-3.110 §3", "CJS-3.110 §4", "CJS-3.110 §5", "CJS-3.110 §6",
    "CJS-3.120 §7", "CJS-3.120 §8", "CJS-3.120 §9", "CJS-3.120 §10",
    "CJS-3.125 §11", "CJS-3.125 §12", "CJS-3.125 §13", "CJS-3.125 §14", "CJS-3.125 §15",
    "CJS-3.130 §16", "CJS-3.130 §17", "CJS-3.130 §18", "CJS-3.130 §19", "CJS-3.130 §20", "CJS-3.130 §21",
    "CJS-3.135 §22", "CJS-3.135 §23",
]


CLUSTER_MAP_FILE = f"{JOINT_STRUCTURE_DIR}/cjs_03.105_cross_implementation_operational_terms.md"
_CLUSTER_ROW = re.compile(r"^\|\s*\*\*(CJS-3\.(?:110|115|120|125|130|135)\s+§\d+)")


def load_live_cluster_map(repo_root: Path) -> Dict[str, List[str]]:
    """Chapter Two § basis per cluster, read from the CJS-3.105 §1 cluster-map table.

    The table is the owner of this mapping, so the audit reads it instead of
    keeping its own copy (a copy went stale when Chapter Two was renumbered).
    Clusters with no row (CJS-3.105 §0, CJS-3.105 §1) have no expected set here; their
    own Trace line is the only record.
    """
    path = Path(repo_root) / CLUSTER_MAP_FILE
    if not path.is_file():
        return {}
    mapping: Dict[str, List[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = _CLUSTER_ROW.match(line)
        if not match:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        refs: List[str] = []
        for ref in re.findall(r"\u00a7([0-9]+(?:\.[0-9]+)*)", cells[5]):
            if ref not in refs:
                refs.append(ref)
        if refs:
            mapping[match.group(1)] = refs
    return mapping


PRINCIPLE_RULES = [
    (("authority", "governance", "role", "quorum", "delegated", "constitutional lane"),
     ["4", "5.2", "8.1", "10"]),
    (("intervention", "override", "emergency", "failure", "containment", "rollback", "reversibility"),
     ["3.1", "4.1", "6", "6.1", "6.3", "7", "9"]),
    (("transparency", "disclosure", "audit", "verification", "record", "claim", "evidence"),
     ["3.2", "3.3", "4", "5.2", "6.2", "7", "8.1"]),
    (("restriction", "burden", "constraint", "least-restrictive", "secrecy", "protected-investigation"),
     ["3", "6.1", "6.2", "6.3", "7", "8", "9"]),
    (("procedure", "adjudication", "forum", "review", "contest", "restoration", "remedy"),
     ["2.1", "3.4", "6.3", "7", "8", "10"]),
    (("participation", "comprehension", "accessibility", "stakeholder", "notice", "affected"),
     ["2.1", "3.4", "4", "5.2", "6.3", "7", "8"]),
    (("dependency", "exit", "portability", "interoperability", "retention", "lifecycle", "lock-in"),
     ["3.1", "3.2", "5", "5.1", "6.1", "7", "8", "9"]),
    (("robustness", "abuse", "adversarial", "misuse", "correction", "structural"),
     ["3.1", "3.2", "4.1", "7", "8.1", "9"]),
]


OWNER_PATTERNS = [
    r"\bCP\b",
    r"\bCS\b",
    r"\bCI\b",
    r"\bCF\b",
    r"`corpus_systems\.md`",
    r"`corpus_institutions\.md`",
    r"`corpus_forum\.md`",
    r"`core_[^`]+\.md`",
    r"Chapter Four",
    r"Foundational Rights",
    r"Chapter Three",
    r"Core definitions",
    r"\bArticle\s+[IVX]+(?:-[A-Z])?\b",
    r"Chapter Ten",
    r"Chapter Fourteen",
]


OVERREACH_PATTERNS = [
    r"notwithstanding\s+chapter\s+one",
    r"notwithstanding\s+chapter\s+five",
    r"notwithstanding\s+foundational\s+rights",
    r"override[s]?\s+chapter\s+one",
    r"override[s]?\s+foundational\s+rights",
    r"supersede[s]?\s+chapter\s+one",
    r"supersede[s]?\s+chapter\s+five",
    r"replace[s]?\s+chapter\s+one",
    r"replace[s]?\s+chapter\s+five",
    r"replace[s]?\s+foundational\s+rights",
]


@dataclass
class OperationalRule:
    label: str
    line: int
    has_o: bool = False
    has_e: bool = False
    has_c: bool = False

    @property
    def missing(self) -> List[str]:
        return [
            k
            for k, present in (
                ("What it is", self.has_o),
                ("How to measure and assess", self.has_e),
                ("What must hold", self.has_c),
            )
            if not present
        ]

    @property
    def has_what_it_is(self) -> bool:
        return self.has_o

    @property
    def has_how_to_measure(self) -> bool:
        return self.has_e

    @property
    def has_what_must_hold(self) -> bool:
        return self.has_c


@dataclass
class Cluster:
    cluster_id: str
    title: str
    file: str
    start_line: int
    end_line: int
    body: str
    read_with: List[str] = field(default_factory=list)
    direct_ch1_refs: List[str] = field(default_factory=list)
    inferred_principles: List[str] = field(default_factory=list)
    owner_refs: List[str] = field(default_factory=list)
    rules: List[OperationalRule] = field(default_factory=list)
    classifications: List[str] = field(default_factory=list)


class Ch1Cjs3AlignmentAuditor:
    def __init__(self, repo_root: Path, timestamp: str | None = None):
        self.repo_root = Path(repo_root)
        self.timestamp = timestamp or datetime.now().strftime("%Y-%m-%d")
        self.principles = self._extract_ch1_principles()
        self.cluster_principle_map = load_live_cluster_map(self.repo_root)
        self.clusters: List[Cluster] = []
        self.gaps: Dict[str, List[Dict[str, object]]] = {
            "missing_anchor": [],
            "weak_trace": [],
            "constitutional_frame_gap": [],
            "owner_drift": [],
            "op_component_gap": [],
            "overreach": [],
            "inventory": [],
        }

    def _extract_ch1_principles(self) -> Dict[str, Dict[str, object]]:
        principles: Dict[str, Dict[str, object]] = {}
        for record in collect_ch1_principles(self.repo_root):
            principles[record.section] = {
                "title": record.title,
                "line": record.line,
                "file": record.file,
            }
        return principles

    def _extract_direct_ch1_refs(self, text: str) -> List[str]:
        refs: Set[str] = set()
        for match in re.finditer(r"Chapter Two\s+§+\s*([0-9]+(?:\.[0-9]+)*)", text):
            refs.add(match.group(1))
        for line in text.splitlines():
            if re.search(r"Chapter Two(?:\s+\(\*Values and Principles\*\))?\s+basis:", line):
                refs.update(re.findall(r"§([0-9]+(?:\.[0-9]+)*)", line))
        if any(
            marker in text
            for marker in (
                "core_00.000_preamble.md",
                "core_02.000_values_principles.md",
                "core_02.010_values_principles_continuity_aim.md",
                "core_02.020_interaction_interpretation.md",
                "core_02.030_constitutional_interpretation.md",
                "core_02.040_stewardship_capacity_principles.md",
                "core_02.050_governance_incentive_application.md",
            )
        ):
            refs.add("linked")
        return sorted(refs)

    @staticmethod
    def _basis_line_refs(text: str) -> Set[str]:
        refs: Set[str] = set()
        for line in text.splitlines():
            if re.search(r"Chapter Two(?:\s+\(\*Values and Principles\*\))?\s+basis:", line):
                refs.update(re.findall(r"§([0-9]+(?:\.[0-9]+)*)", line))
        return refs

    def _infer_principles(self, cluster: Cluster) -> List[str]:
        if cluster.cluster_id in self.cluster_principle_map:
            return self.cluster_principle_map[cluster.cluster_id]

        haystack = f"{cluster.cluster_id} {cluster.title} {cluster.body}".lower()
        inferred: Set[str] = set()
        for terms, principles in PRINCIPLE_RULES:
            if any(term in haystack for term in terms):
                inferred.update(principles)
        return sorted(inferred, key=lambda value: [int(part) for part in value.split(".")])

    def _extract_owner_refs(self, text: str) -> List[str]:
        refs: Set[str] = set()
        for pattern in OWNER_PATTERNS:
            for match in re.finditer(pattern, text):
                refs.add(match.group(0).strip("`"))
        return sorted(refs)

    def _classify_cluster(self, cluster: Cluster) -> List[str]:
        classifications: Set[str] = set()
        incomplete_rules = [rule for rule in cluster.rules if rule.missing]
        text = f"{cluster.title}\n{cluster.body}".lower()

        if not cluster.inferred_principles and not cluster.direct_ch1_refs:
            classifications.add("missing_anchor")
            self.gaps["missing_anchor"].append({
                "cluster_id": cluster.cluster_id,
                "title": cluster.title,
                "file": cluster.file,
                "line": cluster.start_line,
                "issue": "No direct or inferred Chapter 2 principle basis found.",
            })
        elif cluster.cluster_id != "CJS-3.105 §1":
            expected = self.cluster_principle_map.get(cluster.cluster_id, [])
            basis_refs = self._basis_line_refs(cluster.body)
            missing = [sec for sec in expected if sec not in basis_refs]
            if expected and missing:
                classifications.add("weak_trace")
                self.gaps["weak_trace"].append({
                    "cluster_id": cluster.cluster_id,
                    "title": cluster.title,
                    "file": cluster.file,
                    "line": cluster.start_line,
                    "issue": "Chapter Two basis line is missing CJS-3.105 §1 cluster-map sections.",
                    "inferred_principles": missing,
                })
            elif not cluster.direct_ch1_refs:
                classifications.add("weak_trace")
                self.gaps["weak_trace"].append({
                    "cluster_id": cluster.cluster_id,
                    "title": cluster.title,
                    "file": cluster.file,
                    "line": cluster.start_line,
                    "issue": "Principle basis is inferred from subject matter, not directly cited to Chapter 2.",
                    "inferred_principles": cluster.inferred_principles,
                })

        if cluster.cluster_id in EXPECTED_CLUSTER_IDS:
            trace_match = re.search(
                r"<details>\s*\n<summary><strong><span style=\"color: #2563eb;\">Trace</span></strong></summary>\s*\n(.*?)\n</details>",
                cluster.body,
                flags=re.DOTALL,
            )
            trace_body = trace_match.group(1) if trace_match else ""
            missing_fields = []
            if "- Constitutional frame:" not in trace_body:
                missing_fields.append("Constitutional frame")
            if not re.search(r"- Chapter Two(?:\s+\(\*Values and Principles\*\))?\s+basis:", trace_body):
                missing_fields.append("Chapter Two basis")
            if missing_fields:
                classifications.add("constitutional_frame_gap")
                self.gaps["constitutional_frame_gap"].append({
                    "cluster_id": cluster.cluster_id,
                    "title": cluster.title,
                    "file": cluster.file,
                    "line": cluster.start_line,
                    "issue": f"Missing Trace metadata: {', '.join(missing_fields)}.",
                })

        if not cluster.owner_refs:
            classifications.add("owner_drift")
            self.gaps["owner_drift"].append({
                "cluster_id": cluster.cluster_id,
                "title": cluster.title,
                "file": cluster.file,
                "line": cluster.start_line,
                "issue": "No owner-layer routing reference detected.",
            })

        if incomplete_rules:
            classifications.add("op_component_gap")
            for rule in incomplete_rules:
                self.gaps["op_component_gap"].append({
                    "cluster_id": cluster.cluster_id,
                    "title": cluster.title,
                    "file": cluster.file,
                    "line": rule.line,
                    "rule": rule.label,
                    "missing": rule.missing,
                })

        drift_hits = [pattern for pattern in OVERREACH_PATTERNS if re.search(pattern, text)]
        if drift_hits:
            classifications.add("overreach")
            self.gaps["overreach"].append({
                "cluster_id": cluster.cluster_id,
                "title": cluster.title,
                "file": cluster.file,
                "line": cluster.start_line,
                "issue": "Potential overreach language detected.",
                "matches": drift_hits,
            })

        if not classifications:
            classifications.add("complete")
        return sorted(classifications)

    def run(self) -> None:
        for src in collect_cjs3_clusters(self.repo_root):
            self.clusters.append(
                Cluster(
                    cluster_id=src.cluster_id,
                    title=src.title,
                    file=src.file,
                    start_line=src.start_line,
                    end_line=src.end_line,
                    body=src.body,
                    read_with=list(src.read_with),
                    rules=[
                        OperationalRule(
                            label=rule.label,
                            line=rule.line,
                            has_o=rule.has_op_o,
                            has_e=rule.has_op_e,
                            has_c=rule.has_op_c,
                        )
                        for rule in src.rules
                    ],
                )
            )

        discovered = {cluster.cluster_id for cluster in self.clusters}
        for expected in EXPECTED_CLUSTER_IDS:
            if expected not in discovered:
                self.gaps["inventory"].append({
                    "cluster_id": expected,
                    "issue": "Expected CJS operational cluster cluster heading not discovered.",
                })
        for cluster in self.clusters:
            if cluster.cluster_id not in EXPECTED_CLUSTER_IDS:
                self.gaps["inventory"].append({
                    "cluster_id": cluster.cluster_id,
                    "title": cluster.title,
                    "file": cluster.file,
                    "line": cluster.start_line,
                    "issue": "Unexpected CJS operational cluster cluster heading discovered.",
                })

        for cluster in self.clusters:
            cluster.direct_ch1_refs = self._extract_direct_ch1_refs(cluster.body)
            cluster.inferred_principles = self._infer_principles(cluster)
            cluster.owner_refs = self._extract_owner_refs(cluster.body)
            cluster.classifications = self._classify_cluster(cluster)

    def write_report(self, output_dir: Path) -> Path:
        path = output_dir / f"ch1_cjs3_principle_alignment_report_{self.timestamp}.md"
        total = len(self.clusters)
        complete = sum(1 for c in self.clusters if c.classifications == ["complete"])
        op_gap_count = len(self.gaps["op_component_gap"])
        weak_trace_count = len(self.gaps["weak_trace"])
        missing_anchor_count = len(self.gaps["missing_anchor"])
        owner_drift_count = len(self.gaps["owner_drift"])
        overreach_count = len(self.gaps["overreach"])
        inventory_count = len(self.gaps["inventory"])

        lines = [
            "# Chapter 2 -> CJS operational cluster Principle Alignment Audit Report",
            "",
            f"**Date:** {self.timestamp}",
            "**Workflow:** CH1_CJS3_PRINCIPLE_ALIGNMENT_CHECK",
            "**Auditor:** Automated static extraction with manual-review flags",
            "",
            "## Executive Summary",
            "",
            "| Metric | Result | Status |",
            "|---|---:|---|",
            f"| CJS operational cluster clusters discovered | {total}/{len(EXPECTED_CLUSTER_IDS)} | {'PASS' if total == len(EXPECTED_CLUSTER_IDS) and inventory_count == 0 else 'REVIEW'} |",
            f"| Clusters with complete guidepost oDef entries | {total - len({g['cluster_id'] for g in self.gaps['op_component_gap']})}/{total} | {'PASS' if op_gap_count == 0 else 'REVIEW'} |",
            f"| Clusters with direct Chapter 2 citations | {total - weak_trace_count - missing_anchor_count}/{total} | {'PASS' if weak_trace_count == 0 and missing_anchor_count == 0 else 'REVIEW'} |",
            f"| Clusters with inferred Chapter 2 basis | {total - missing_anchor_count}/{total} | {'PASS' if missing_anchor_count == 0 else 'REVIEW'} |",
            f"| Owner-routing issues | {owner_drift_count} | {'PASS' if owner_drift_count == 0 else 'REVIEW'} |",
            f"| Potential overreach flags | {overreach_count} | {'PASS' if overreach_count == 0 else 'REVIEW'} |",
            "",
            "## Overall Assessment",
            "",
        ]

        if (
            op_gap_count == 0
            and missing_anchor_count == 0
            and owner_drift_count == 0
            and overreach_count == 0
            and weak_trace_count == 0
            and len(self.gaps["constitutional_frame_gap"]) == 0
        ):
            lines.append(
                "CJS operational cluster is operationally aligned with Chapter 2 at the structural level: all expected clusters were found, all operational rules carry complete guidepost oDef entries (**What it is** / **How to measure and assess** / **What must hold**), and each operational cluster's Trace Chapter Two basis matches the live CJS-3.105 §1 cluster map."
            )
        else:
            lines.append(
                "CJS operational cluster has review items requiring editorial judgment before it should be treated as fully aligned. See the findings below."
            )

        lines.extend([
            "",
            "## Cluster Traceability Summary",
            "",
            "| Cluster | Title | File | Inferred Chapter 2 Principles | Direct Chapter 2 Refs | Owner Refs | Status |",
            "|---|---|---|---|---|---|---|",
        ])
        for cluster in sorted(self.clusters, key=lambda c: EXPECTED_CLUSTER_IDS.index(c.cluster_id) if c.cluster_id in EXPECTED_CLUSTER_IDS else 999):
            principles = ", ".join(cluster.inferred_principles) or "NONE"
            direct = ", ".join(cluster.direct_ch1_refs) or "None"
            owners = ", ".join(cluster.owner_refs[:6])
            if len(cluster.owner_refs) > 6:
                owners += f" (+{len(cluster.owner_refs) - 6})"
            lines.append(
                f"| {cluster.cluster_id} | {cluster.title} | `{cluster.file}` | {principles} | {direct} | {owners or 'None'} | {', '.join(cluster.classifications)} |"
            )

        lines.extend([
            "",
            "## Findings",
            "",
        ])
        if not any(self.gaps.values()):
            lines.append("No findings.")
        else:
            for category in ["inventory", "op_component_gap", "missing_anchor", "weak_trace", "constitutional_frame_gap", "owner_drift", "overreach"]:
                findings = self.gaps[category]
                if not findings:
                    continue
                title = category.replace("_", " ").title()
                lines.extend([f"### {title}", ""])
                for finding in findings:
                    cluster = finding.get("cluster_id", "n/a")
                    line = finding.get("line")
                    locator = f"`{finding.get('file')}`:{line}" if finding.get("file") and line else finding.get("file", "")
                    issue = finding.get("issue", "")
                    if category == "op_component_gap":
                        issue = f"{finding['rule']} missing {', '.join(finding['missing'])}"
                    if category == "weak_trace":
                        inferred = ", ".join(finding.get("inferred_principles", []))
                        issue = f"{issue} Inferred principles: {inferred}."
                    lines.append(f"- **{cluster}** {locator}: {issue}")
                lines.append("")

        lines.extend([
            "## Remediation Roadmap",
            "",
            "1. Keep each cluster Trace `Chapter Two basis:` line aligned with the CJS-3.105 §1 cluster map; do not cite retired Chapter Two numbers.",
            "2. Keep remediation text limited to routing metadata; do not convert CJS operational cluster into a competing Chapter 2 or Chapter Three doctrine layer.",
            "",
            "## Manual Review Notes",
            "",
            "This pass checks structure and trace signals. Semantic adequacy of cluster-to-principle mapping is out of scope of ALIGNMENT_AUDIT.",
            "",
        ])
        path.write_text("\n".join(lines))
        return path

    def write_matrix(self, output_dir: Path) -> Path:
        path = output_dir / f"ch1_cjs3_traceability_matrix_{self.timestamp}.csv"
        with path.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "cluster_id",
                "cluster_title",
                "file",
                "start_line",
                "end_line",
                "inferred_ch1_principles",
                "direct_ch1_refs",
                "read_with_refs",
                "owner_refs",
                "op_rule_count",
                "op_complete",
                "status",
            ])
            for cluster in sorted(self.clusters, key=lambda c: EXPECTED_CLUSTER_IDS.index(c.cluster_id) if c.cluster_id in EXPECTED_CLUSTER_IDS else 999):
                writer.writerow([
                    cluster.cluster_id,
                    cluster.title,
                    cluster.file,
                    cluster.start_line,
                    cluster.end_line,
                    "; ".join(cluster.inferred_principles),
                    "; ".join(cluster.direct_ch1_refs),
                    " | ".join(cluster.read_with),
                    "; ".join(cluster.owner_refs),
                    len(cluster.rules),
                    "yes" if all(not rule.missing for rule in cluster.rules) else "no",
                    "; ".join(cluster.classifications),
                ])
        return path

    def write_log(self, output_dir: Path) -> Path:
        path = output_dir / f"ch1_cjs3_audit_log_{self.timestamp}.json"
        data = {
            "timestamp": self.timestamp,
            "workflow": "CH1_CJS3_PRINCIPLE_ALIGNMENT_CHECK",
            "principles": self.principles,
            "expected_cluster_ids": EXPECTED_CLUSTER_IDS,
            "clusters": [
                {
                    "cluster_id": cluster.cluster_id,
                    "title": cluster.title,
                    "file": cluster.file,
                    "start_line": cluster.start_line,
                    "end_line": cluster.end_line,
                    "read_with": cluster.read_with,
                    "direct_ch1_refs": cluster.direct_ch1_refs,
                    "inferred_principles": cluster.inferred_principles,
                    "owner_refs": cluster.owner_refs,
                    "op_rules": [
                        {
                            "label": rule.label,
                            "line": rule.line,
                            "has_what_it_is": rule.has_what_it_is,
                            "has_how_to_measure": rule.has_how_to_measure,
                            "has_what_must_hold": rule.has_what_must_hold,
                            "has_op_o": rule.has_o,
                            "has_op_e": rule.has_e,
                            "has_op_c": rule.has_c,
                            "missing": rule.missing,
                        }
                        for rule in cluster.rules
                    ],
                    "classifications": cluster.classifications,
                }
                for cluster in self.clusters
            ],
            "gaps": self.gaps,
        }
        path.write_text(json.dumps(data, indent=2))
        return path


def main() -> None:
    parser = argparse.ArgumentParser(description="Chapter 2 -> CJS operational cluster principle alignment audit")
    parser.add_argument("--repo-root", type=Path, default=Path("."), help="Repository root")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("evidence") / datetime.now().strftime("%Y-%m-%d"),
        help="Output directory for audit artifacts",
    )
    parser.add_argument(
        "--date",
        default=datetime.now().strftime("%Y-%m-%d"),
        help="Evidence date stamp, YYYY-MM-DD.",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    auditor = Ch1Cjs3AlignmentAuditor(args.repo_root, timestamp=args.date)
    auditor.run()
    report = auditor.write_report(args.output_dir)
    matrix = auditor.write_matrix(args.output_dir)
    log = auditor.write_log(args.output_dir)

    print("Chapter 2 -> CJS operational cluster alignment audit complete.")
    print(f"Report: {report}")
    print(f"Matrix: {matrix}")
    print(f"Audit log: {log}")


if __name__ == "__main__":
    main()
