#!/usr/bin/env python3
"""Unit tests for tools/scenario_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import scenario_audit as audit  # noqa: E402


class ScenarioAuditTest(unittest.TestCase):
    def test_extract_defined_ids_and_matrix_rows(self) -> None:
        text = (
            "### Scenario ID: RS-001\n\n"
            "## 4) Regression Recording Matrix\n"
            "| Scenario ID | Title | Result |\n"
            "|---|---|---|\n"
            "| RS-001 | Sample | Pass |\n"
            "## 5) Next Section\n"
            "| RS-999 | Ignored | Fail |\n"
        )
        self.assertEqual(audit.extract_defined_ids(text), {"RS-001"})
        rows = audit.extract_matrix_rows(text.splitlines())
        self.assertEqual(rows, [["RS-001", "Sample", "Pass"]])

    def test_parse_and_validate_valid_scoring_v1_snapshot(self) -> None:
        section = [
            "- Scoring model version: `SCORING-v1`",
            "- Scenario-Weighted Score (0-10): `8.0`",
            "- Rights Floor Integrity (0-10): `8.0`",
            "- Contestability / Appeal Practicality (0-10): `8.0`",
            "- Enforcement / Remedy Realism (0-10): `8.0`",
            "- Boundary Discipline (0-10): `8.0`",
            "- Epistemic Integrity (0-10): `8.0`",
            "- Continuity / Recovery (0-10): `8.0`",
            "- Delta vs prior comparable run: `+0.0`",
            "- Confidence: `high`",
        ]
        found, errors = audit.parse_run_snapshot(section)
        self.assertEqual(errors, [])
        audit.validate_snapshot_scores(found, errors)
        self.assertEqual(errors, [])

    def test_validate_snapshot_flags_bad_model_range_and_weighted_mismatch(self) -> None:
        found = {
            "model": "WRONG-v0",
            "overall_stated": "5.0",
            "rights": "12.0",
            "contestability": "8.0",
            "enforcement": "8.0",
            "boundary": "8.0",
            "epistemic": "8.0",
            "continuity": "8.0",
            "delta": "+0.0",
            "confidence": "medium",
        }
        errors: list[str] = []
        audit.validate_snapshot_scores(found, errors)
        joined = "\n".join(errors)
        self.assertIn("Scoring model must be SCORING-v1", joined)
        self.assertIn("out of range [0, 10]", joined)
        self.assertIn("Scenario-Weighted Score mismatch", joined)

    def test_extract_section_105_and_missing_fields(self) -> None:
        lines = ["### 10.5 Run Scoring Snapshot", "- Scoring model version: `SCORING-v1`", "## 11) End"]
        sec = audit.extract_section_105_lines(lines)
        self.assertEqual(sec, ["- Scoring model version: `SCORING-v1`"])
        _, errors = audit.parse_run_snapshot(sec or [])
        self.assertTrue(any("Missing or malformed snapshot field: rights" in e for e in errors))
        self.assertIsNone(audit.extract_section_105_lines(["## 1) Intro"]))


if __name__ == "__main__":
    unittest.main()
