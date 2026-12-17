#!/usr/bin/env python3
"""Tests for CHAPTER-CITE-NAME-01 (named Chapter <Name> citations)."""

from __future__ import annotations

import unittest

from chapter_cite_name_audit import scan_text


class ChapterCiteNameAuditTests(unittest.TestCase):
    def test_flags_bare_chapter_mention(self) -> None:
        findings = scan_text("definitions/x.md", "Deny access when Chapter Four or binding documents require it.")
        self.assertEqual(len(findings), 1)
        self.assertIn("CHAPTER-CITE-NAME-01", findings[0])
        self.assertIn("Chapter Four", findings[0])

    def test_flags_bare_chapter_link_without_title(self) -> None:
        findings = scan_text(
            "definitions/x.md",
            "See [Chapter Four](../core_04.000_rights_part_a.md#chapter-four-foundational-rights) for details.",
        )
        self.assertEqual(len(findings), 1)

    def test_accepts_chapter_with_gloss(self) -> None:
        self.assertEqual(
            scan_text(
                "definitions/x.md",
                "Deny access when [Chapter Four](../core_04.000_rights_part_a.md#chapter-four-foundational-rights) (*Foundational Rights*) requires it.",
            ),
            [],
        )
        self.assertEqual(
            scan_text("definitions/x.md", "Under Chapter Four (*Foundational Rights*), this holds."),
            [],
        )

    def test_accepts_chapter_with_section_article_or_part(self) -> None:
        self.assertEqual(scan_text("definitions/x.md", "See Chapter Four §3 and Chapter Two, Article VI."), [])
        self.assertEqual(scan_text("definitions/x.md", "See Chapter Four Part A for details."), [])

    def test_accepts_chapter_modifying_capitalized_term(self) -> None:
        self.assertEqual(
            scan_text("definitions/x.md", "This protects the Chapter Four Rights Floor and Chapter Ten Standing Records."),
            [],
        )

    def test_accepts_chapter_title_inside_link(self) -> None:
        self.assertEqual(
            scan_text("definitions/x.md", "See [Chapter Four — Foundational Rights](core_04.000_rights_part_a.md)."),
            [],
        )

    def test_skips_headings_footers_fences_code_and_doc_architecture(self) -> None:
        text = (
            "## Chapter Four\n"
            "**Next file:** [Chapter Four](core_04.000_rights_part_a.md)\n"
            "```\nChapter Four\n```\n"
            "Use `Chapter Four` in code.\n"
        )
        self.assertEqual(scan_text("definitions/x.md", text), [])
        self.assertEqual(scan_text("doc_architecture.md", "Chapter Four applies."), [])


    def test_plural_bare_chapters_cite_fails(self) -> None:
        self.assertEqual(
            len(scan_text("core_19.000_enforcement.md", "No text moved from Chapters Twelve, Thirteen, or Sixteen.")),
            1,
        )


if __name__ == "__main__":
    unittest.main()
