#!/usr/bin/env python3
"""Unit tests for tools/ch5_measurement_tier_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_measurement_tier_audit as audit  # noqa: E402


class Ch5MeasurementTierAuditTest(unittest.TestCase):
    def test_extract_apex_omac_body_supports_letter_and_guidepost_forms(self) -> None:
        letter = (
            '<a id="aim-a"></a>\n'
            "- O: Scope.\n"
            "- M: Rollup.\n"
            "- C: Floor.\n"
            "Trailing text.\n"
        )
        body = audit.extract_apex_omac_body(letter, "aim-a")
        self.assertIsNotNone(body)
        assert body is not None
        self.assertIn("- M: Rollup.", body)
        self.assertNotIn("Trailing text.", body)

        guidepost = (
            '<a id="aim-b"></a>\n'
            "- **What it is**\n  Scope.\n"
            "- **What must hold**\n  - **Primary failure:** Breach.\n"
            "\n---\n"
            "After rule.\n"
        )
        body2 = audit.extract_apex_omac_body(guidepost, "aim-b")
        self.assertIsNotNone(body2)
        assert body2 is not None
        self.assertIn("Primary failure:", body2)
        self.assertNotIn("After rule.", body2)

        self.assertIsNone(audit.extract_apex_omac_body(guidepost, "missing"))

    def test_extract_definition_body_strips_def_prefix_and_stops_at_sibling(self) -> None:
        text = (
            "#### Def.O-1 Transparency\n"
            "Body line.\n"
            "##### Sub-note\n"
            "Nested line.\n"
            "#### Def.O-2 Next Term\n"
            "Other body.\n"
        )
        body = audit.extract_definition_body(text, "Transparency")
        self.assertIsNotNone(body)
        assert body is not None
        self.assertIn("Body line.", body)
        self.assertIn("Nested line.", body)
        self.assertNotIn("Other body.", body)

    def test_tier_checks_full_primary_secondary_and_primary_only(self) -> None:
        full_body = (
            "- **How to measure and assess**\n"
            "  - **Primary measure:** P.\n"
            "    **Primary assessment:** PA.\n"
            "  - **Secondary measure:** S.\n"
            "    **Secondary assessment:** SA.\n"
            "  - **Tertiary measure:** T.\n"
            "    **Tertiary assessment:** TA.\n"
            "- **What must hold**\n"
            "  - **Primary failure:** PF.\n"
            "  - **Secondary failure:** SF.\n"
            "  - **Tertiary failure:** TF.\n"
        )
        self.assertEqual(audit.tier_checks(full_body, "full"), [])
        self.assertEqual(audit.tier_checks(full_body, "primary_secondary"), [])
        self.assertEqual(audit.tier_checks("- M: Rollup.\n", "primary_only"), [])
        self.assertEqual(
            audit.tier_checks("  - **Primary measure:** Rollup.\n", "primary_only"), []
        )

        incomplete = "  - **Primary measure:** P.\n    **Primary assessment:** PA.\n"
        ps_errors = audit.tier_checks(incomplete, "primary_secondary")
        self.assertTrue(any("Secondary measurement" in e for e in ps_errors))
        self.assertTrue(any("Primary failure" in e for e in ps_errors))

        no_reg = audit.tier_checks("Plain prose without measurements.", "full")
        self.assertEqual(len(no_reg), 1)
        self.assertIn("missing measurement register", no_reg[0])

    def test_placement_checks_for_pilot_and_non_pilot_terms(self) -> None:
        self.assertEqual(audit.placement_checks("*Measurements:*\n- E: old", "Other Term"), [])

        valid_pilot = (
            "- **How to measure and assess**\n"
            "  - **Primary measure:** Metric.\n"
        )
        self.assertEqual(audit.placement_checks(valid_pilot, "Wellbeing"), [])

        legacy_pilot = "*Measurements:*\n- E: legacy\n"
        errs = audit.placement_checks(legacy_pilot, "Wellbeing")
        self.assertTrue(any("legacy *Measurements:*" in e for e in errs))
        self.assertTrue(any("bare '- E:'" in e for e in errs))
        self.assertTrue(any("missing 'How to measure and assess'" in e for e in errs))

        before_header = (
            "  - **Primary measure:** Early.\n"
            "- **How to measure and assess**\n"
        )
        errs2 = audit.placement_checks(before_header, "Transparency")
        self.assertTrue(any("must appear under 'How to measure and assess'" in e for e in errs2))


if __name__ == "__main__":
    unittest.main()
