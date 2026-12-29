#!/usr/bin/env python3
"""Unit tests for tools/alignment_audit.py."""

from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import types
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import alignment_audit as audit  # noqa: E402


class AlignmentAuditTest(unittest.TestCase):
    def test_write_index_emits_markdown_and_json_summary(self) -> None:
        ch5 = types.SimpleNamespace(
            ch1_principles={"3.1": {"title": "Safety", "anchors": ["Wellbeing"]}},
            ch5_definitions={
                "Wellbeing": {
                    "category": "independent",
                    "has_o": True,
                    "has_m": True,
                    "has_c": True,
                    "referenced_principles": ["3.1"],
                    "odef_clusters": ["CJS-3.110 §2"],
                }
            },
            completeness_gaps=[],
            accuracy_gaps=[],
            coverage_gaps=[],
            cluster_gaps=[],
        )
        cjs3 = types.SimpleNamespace(
            clusters=[
                types.SimpleNamespace(
                    cluster_id="CJS-3.110 §2",
                    title="Oversight Ops",
                    body="Cites Wellbeing.",
                    direct_ch1_refs=["3.1"],
                    inferred_principles=[],
                    owner_refs=["CI"],
                    rules=[],
                    classifications=["aligned"],
                )
            ],
            gaps={
                "inventory": [],
                "missing_anchor": [],
                "op_component_gap": [],
                "weak_trace": [],
                "owner_drift": [],
                "overreach": [],
            },
        )
        ch6 = types.SimpleNamespace(
            articles=[
                types.SimpleNamespace(
                    article_id="I-A",
                    title="Survival",
                    direct_ch1_refs=["3.1"],
                    inferred_ch1_basis=[],
                    ch5_refs=["Wellbeing"],
                    odef_refs=["CJS-3.110 §2"],
                    classifications=["aligned"],
                )
            ],
            findings=[],
            status=lambda: "PASS",
            _finding_counts=lambda: {"missing_ch1_basis": 0},
        )

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = pathlib.Path(tmp)
            index_path = audit._write_index(out_dir, "2026-12-29", ch5, cjs3, ch6)
            self.assertTrue(index_path.is_file())
            md = index_path.read_text(encoding="utf-8")
            self.assertIn("# Alignment Audit Index", md)
            self.assertIn("| 3.1 | Safety | Wellbeing | CJS-3.110 §2 | I-A |", md)

            log_path = out_dir / "alignment_audit_log_2026-12-29.json"
            data = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertEqual(data["counts"]["principles"], 1)
            self.assertEqual(data["counts"]["definitions"], 1)
            self.assertEqual(data["counts"]["odef_clusters"], 1)
            self.assertEqual(data["counts"]["articles"], 1)
            self.assertEqual(data["ch6_status"], "PASS")


if __name__ == "__main__":
    unittest.main()
