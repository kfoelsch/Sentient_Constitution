#!/usr/bin/env python3
"""Unit tests for tools/ch5_omac_format_audit.py."""

from __future__ import annotations

import unittest

import ch5_omac_format_audit as audit


class Ch5OmacFormatAuditTests(unittest.TestCase):
    def test_letter_omac_passes_complete_and_flags_missing_parts(self) -> None:
        good = (
            "- O:\n"
            "  - **In scope:** covered.\n"
            "  - **Out of scope:** excluded.\n"
            "- M: measure.\n"
            "- A: assess.\n"
            "- C: constraint.\n"
        )
        self.assertEqual(audit._check_letter_omac(good), [])

        bad = "- O:\n  - **In scope:** only.\n- C: constraint.\n"
        issues = audit._check_letter_omac(bad)
        self.assertIn("missing - M:", issues)
        self.assertIn("missing - A:", issues)
        self.assertIn("O missing Out of scope", issues)

    def test_guidepost_omac_passes_complete_and_flags_missing_sections(self) -> None:
        good = (
            "- **What it is**\n"
            "  - **In scope:** covered.\n"
            "  - **Out of scope:** excluded.\n"
            "- **How to measure and assess**\n"
            "  - **Primary measure:** m.\n"
            "    **Primary assessment:** a.\n"
            "- **What must hold**\n"
            "  - **Primary failure:** f.\n"
        )
        self.assertEqual(audit._check_guidepost_omac(good), [])

        bad = "- **What it is**\n  - **In scope:** covered.\n"
        issues = audit._check_guidepost_omac(bad)
        self.assertIn("O missing **Out of scope:**", issues)
        self.assertIn("missing **How to measure and assess**", issues)
        self.assertIn("missing **What must hold**", issues)

    def test_is_cluster_shell_recognizes_def_head_and_cluster_context(self) -> None:
        self.assertTrue(audit._is_cluster_shell("#### Def.O1 Transparency", "Body"))
        self.assertTrue(audit._is_cluster_shell("#### Sample Group", "**Cluster context:** summary"))
        self.assertFalse(
            audit._is_cluster_shell("#### Materiality", "- **What it is**\n  - **In scope:** x\n")
        )


if __name__ == "__main__":
    unittest.main()
