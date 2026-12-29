#!/usr/bin/env python3
"""Unit tests for tools/emit_regression_scenarios.py."""

from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import emit_regression_scenarios as emitter  # noqa: E402


class EmitRegressionScenariosTest(unittest.TestCase):
    def _write_catalog(self, tmp: str, data: dict) -> pathlib.Path:
        path = pathlib.Path(tmp) / "catalog.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def test_load_catalog_and_emit_valid_catalog(self) -> None:
        data = {
            "families": ["- **Family A** (`RS-A-*`)"],
            "rows": [["RS-A-001", "Family A", "pass"]],
            "blocks": [
                {
                    "id": "RS-A-001",
                    "class": "Core",
                    "summary": "Sample scenario.",
                    "read_with": "`core_01.000_constitutional_map.md`",
                }
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            catalog = emitter.load_catalog(self._write_catalog(tmp, data))
            md = emitter.emit(catalog)
            self.assertIn("| RS-A-001 | Family A | pass |", md)
            self.assertIn("**Matrix row count:** 1 (pass=1, draft=0, fail=0).", md)
            self.assertIn("### Scenario ID: RS-A-001", md)
            self.assertIn("Scoring model version: `SCORING-v1`", md)

    def test_load_catalog_rejects_duplicates_missing_blocks_and_bad_results(self) -> None:
        base_block = {"id": "RS-1", "class": "C", "summary": "S", "read_with": "R"}
        cases = [
            {"families": [], "rows": [["RS-1", "F", "pass"], ["RS-1", "F", "pass"]], "blocks": [base_block]},
            {"families": [], "rows": [["RS-1", "F", "pass"]], "blocks": [base_block, base_block]},
            {"families": [], "rows": [["RS-2", "F", "pass"]], "blocks": [base_block]},
            {"families": [], "rows": [["RS-1", "F", "invalid"]], "blocks": [base_block]},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for idx, data in enumerate(cases):
                with self.subTest(case=idx):
                    with self.assertRaises(ValueError):
                        emitter.load_catalog(self._write_catalog(tmp, data))


if __name__ == "__main__":
    unittest.main()
