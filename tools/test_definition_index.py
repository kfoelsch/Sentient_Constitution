#!/usr/bin/env python3
"""Unit tests for tools/definition_index.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import definition_index as idx  # noqa: E402


class DefinitionIndexTest(unittest.TestCase):
    def test_cjs3_operational_rule_completeness_and_missing_components(self) -> None:
        full = idx.Cjs3OperationalRule("R1", "CJS-3.110 §2", "f.md", 1, True, True, True)
        self.assertTrue(full.complete)
        self.assertEqual(full.missing_components, [])

        partial = idx.Cjs3OperationalRule("R2", "CJS-3.110 §2", "f.md", 2, True, False, False)
        self.assertFalse(partial.complete)
        self.assertEqual(partial.missing_components, ["How to measure and assess", "What must hold"])

    def test_extract_odef_cites_and_normalize_term_label(self) -> None:
        text = "Apply oDef.12 and see cjs_05a_oversight.md#s2 alongside oDef.3."
        self.assertEqual(
            idx.extract_odef_cites(text),
            ["cjs_05a_oversight.md#s2", "oDef.12", "oDef.3"],
        )
        self.assertEqual(idx.normalize_term_label("  Substantive   Fairness "), "substantive fairness")

    def test_apex_and_tetrad_lookups_include_aims_and_legs(self) -> None:
        tetrad = idx.tetrad_apex_term_lookup()
        self.assertEqual(set(tetrad.keys()), {"participation", "oversight", "accountability", "timeliness"})

        apex = idx.apex_term_lookup()
        self.assertIn("flourishing", apex)
        self.assertIn("continuity", apex)
        self.assertEqual(apex["flourishing"].category, "apex")

        leaf = idx.Ch5Entry("Wellbeing", "definitions/safety.md", "#wellbeing", 1, 5, "independent", has_o=True)
        combined = idx.ch5_term_lookup_with_tetrad_apex([leaf])
        self.assertIn("wellbeing", combined)
        self.assertIn("oversight", combined)


if __name__ == "__main__":
    unittest.main()
