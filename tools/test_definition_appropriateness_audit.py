#!/usr/bin/env python3
"""Unit tests for tools/definition_appropriateness_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import definition_appropriateness_audit as audit  # noqa: E402


class DefinitionAppropriatenessAuditTest(unittest.TestCase):
    def test_finding_generates_stable_id(self) -> None:
        f1 = audit.Finding(
            check="CORE-GRAVITY",
            term="Wellbeing",
            current_layer="definitions/safety.md",
            line=15,
            message="Sample message",
        )
        f2 = audit.Finding(
            check="CORE-GRAVITY",
            term="Wellbeing",
            current_layer="definitions/safety.md",
            line=15,
            message="Different message",
        )
        self.assertTrue(f1.finding_id.startswith("CORE-GRAVITY:"))
        self.assertEqual(f1.finding_id, f2.finding_id)
        self.assertEqual(len(f1.finding_id.split(":", 1)[1]), 12)

    def test_parse_location_and_split_audit_hit(self) -> None:
        self.assertEqual(audit._parse_location("a/b.md:42"), ("a/b.md", 42))
        self.assertEqual(audit._parse_location("a/b.md"), ("a/b.md", 0))

        self.assertEqual(
            audit._split_audit_hit("core_03.md:12: gravity finding"),
            ("core_03.md", 12, "gravity finding"),
        )
        self.assertEqual(
            audit._split_audit_hit("plain finding", default_file="fallback.md"),
            ("fallback.md", 0, "plain finding"),
        )


if __name__ == "__main__":
    unittest.main()
