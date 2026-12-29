#!/usr/bin/env python3
"""Unit tests for tools/architecture/doc_architecture_section_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from architecture import doc_architecture_section_audit as audit  # noqa: E402


class DocArchitectureSectionAuditTest(unittest.TestCase):
    def test_numeric_unique_h2_sections_and_lettered_h3_pass(self) -> None:
        text = "## 1. Overview\n### 1A. Detail\n## 2. Rules\n"
        self.assertEqual(audit.audit(text), [])

    def test_flags_letter_suffixed_h2_and_duplicate_h2(self) -> None:
        text = (
            "## 1. Overview\n"
            "## 1A. Bad Section\n"
            "## 1. Overview\n"
        )
        findings = audit.audit(text)
        self.assertEqual(len(findings), 2)
        self.assertIn("doc_architecture.md:2:", findings[0])
        self.assertIn("letter suffix", findings[0])
        self.assertIn("doc_architecture.md:3:", findings[1])
        self.assertIn("duplicate section heading (first at 1)", findings[1])


if __name__ == "__main__":
    unittest.main()
