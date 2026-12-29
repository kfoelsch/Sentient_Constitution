#!/usr/bin/env python3
"""Unit tests for tools/ch1_ch5_alignment_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch1_ch5_alignment_audit as audit  # noqa: E402


class Ch1Ch5AlignmentAuditTest(unittest.TestCase):
    def test_expects_dac_widget_and_is_cluster_head(self) -> None:
        self.assertFalse(audit.AlignmentAuditor._expects_dac_widget("Preamble §1"))
        self.assertFalse(audit.AlignmentAuditor._expects_dac_widget("2.1"))
        self.assertFalse(audit.AlignmentAuditor._expects_dac_widget("3"))
        self.assertFalse(audit.AlignmentAuditor._expects_dac_widget("6"))
        self.assertTrue(audit.AlignmentAuditor._expects_dac_widget("3.1"))
        self.assertTrue(audit.AlignmentAuditor._expects_dac_widget("4"))

        self.assertTrue(audit.AlignmentAuditor._is_cluster_head("Def.O1 Transparency"))
        self.assertTrue(audit.AlignmentAuditor._is_cluster_head("Sample Cluster Head"))
        self.assertFalse(audit.AlignmentAuditor._is_cluster_head("Wellbeing"))

    def test_strip_non_operative_details_keeps_trace_and_drops_guidance(self) -> None:
        text = (
            "<details>\n<summary>Reader guidance (non-operative)</summary>\nDrop me.\n</details>\n"
            "<details>\n<summary>Trace</summary>\nKeep me.\n</details>\n"
        )
        stripped = audit.AlignmentAuditor._strip_non_operative_details(text)
        self.assertNotIn("Drop me.", stripped)
        self.assertIn("Keep me.", stripped)

    def test_completeness_accuracy_and_canonical_term_alias(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            auditor = audit.AlignmentAuditor(pathlib.Path(tmp))
            auditor.ch5_definitions = {
                "Materiality": {"has_o": True, "has_m": True, "has_c": True},
                "PartialTerm": {"has_o": True, "has_m": False, "has_c": False},
            }
            auditor.ch1_principles = {
                "3.1": {"title": "OK Principle", "anchors": ["materiality"]},
                "3.2": {"title": "Empty Principle", "anchors": []},
                "3.3": {"title": "Broken Principle", "anchors": ["PartialTerm", "MissingTerm"]},
            }
            self.assertEqual(auditor._canonical_term("materiality"), "Materiality")

            auditor.check_completeness()
            self.assertEqual(len(auditor.completeness_gaps), 1)
            self.assertEqual(auditor.completeness_gaps[0]["principle"], "3.2")

            auditor.check_accuracy()
            self.assertEqual(len(auditor.accuracy_gaps), 2)
            by_def = {g["definition"]: g["missing_components"] for g in auditor.accuracy_gaps}
            self.assertEqual(by_def["PartialTerm"], ["How to measure and assess", "What must hold"])
            self.assertEqual(by_def["MissingTerm"], ["Chapter Three home"])


if __name__ == "__main__":
    unittest.main()
