#!/usr/bin/env python3
"""Unit tests for tools/ch5_single_definition_audit.py."""

from __future__ import annotations

import unittest

import ch5_single_definition_audit as audit


class Ch5SingleDefinitionAuditTests(unittest.TestCase):
    def test_owns_oec_recognizes_letter_and_guidepost_forms(self) -> None:
        letter = "- O: scope.\n- C: rule.\n"
        guide = "- **What it is**\n  - **In scope:** x\n- **What must hold**\n  - **Primary failure:** y\n"
        incomplete = "- **What it is**\n  - **In scope:** x\n"
        self.assertTrue(audit.owns_oec(letter))
        self.assertTrue(audit.owns_oec(guide))
        self.assertFalse(audit.owns_oec(incomplete))

    def test_auto_anchor_normalizes_titles(self) -> None:
        self.assertEqual(
            audit.auto_anchor("Def.O1 Transparency, Auditability, and Verification"),
            "defo1-transparency-auditability-and-verification",
        )

    def test_previous_entry_anchor_and_body_slicing(self) -> None:
        lines = [
            "---",
            '<a id="defo11-auditability"></a>',
            "#### Auditability",
            "Body line.",
            "##### In plain terms: short gloss",
            "Still in body.",
            "#### Next Term",
            "Next body.",
        ]
        self.assertEqual(audit.previous_entry_anchor(lines, 2), "defo11-auditability")
        body = audit.body_until_next_heading(lines, 2, 4)
        self.assertIn("Still in body.", body)
        self.assertNotIn("Next body.", body)


if __name__ == "__main__":
    unittest.main()
