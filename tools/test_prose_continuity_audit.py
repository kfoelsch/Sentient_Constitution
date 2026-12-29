#!/usr/bin/env python3
"""Unit tests for tools/prose_continuity_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import prose_continuity_audit as audit  # noqa: E402


class ProseContinuityAuditTest(unittest.TestCase):
    def test_clean_prose_list_continuations_and_fences_pass(self) -> None:
        text = (
            "# Sample\n\n"
            "- Bullet item.\n"
            "  Indented continuation under bullet.\n\n"
            "```text\n"
            "  Indented inside fence is ignored.\n"
            "```\n"
        )
        self.assertEqual(audit.scan_file("sample.md", text, orphan_lines=True), [])

    def test_flags_malformed_leading_indent(self) -> None:
        text = "# Heading\n\n  Stray indented prose paragraph.\n"
        findings = audit.scan_file("sample.md", text, orphan_lines=True)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "malformed-indent")
        self.assertEqual(findings[0].line, 3)

    def test_flags_stranded_continuation_and_respects_flag(self) -> None:
        text = (
            "The office must publish the record.\n\n"
            "Failure to do so triggers review.\n"
        )
        findings = audit.scan_file("sample.md", text, orphan_lines=True)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "stranded-continuation")
        self.assertEqual(findings[0].line, 3)
        self.assertEqual(audit.scan_file("sample.md", text, orphan_lines=False), [])

    def test_article_x_colon_intro_nested_list_check(self) -> None:
        bad = (
            "### Article X: Sample Rights\n"
            "- Sentients have the right to:\n"
            "- Flattened sibling item.\n"
        )
        findings = audit.scan_article_ix_colon_intro_lists(
            "core_04.010_rights_part_b.md", bad.splitlines()
        )
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "article-x-nested-list")
        self.assertEqual(findings[0].line, 3)

        good = (
            "### Article X: Sample Rights\n"
            "- Sentients have the right to:\n"
            "  - Properly nested item.\n"
        )
        self.assertEqual(
            audit.scan_article_ix_colon_intro_lists(
                "core_04.010_rights_part_b.md", good.splitlines()
            ),
            [],
        )
        self.assertEqual(
            audit.scan_article_ix_colon_intro_lists("other.md", bad.splitlines()),
            [],
        )


if __name__ == "__main__":
    unittest.main()
