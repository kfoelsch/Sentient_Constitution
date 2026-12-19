#!/usr/bin/env python3
"""Tests for CHAPTER-CITE-NAME-01 (named Chapter <Name> citations)."""

from __future__ import annotations

import unittest

from chapter_cite_name_audit import scan_link_numbers, scan_text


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


class ChapterLinkNumberTests(unittest.TestCase):
    CHAPTER_OF = {
        "core_11.000_contribution_consequences.md": 11,
        "core_21.000_non_regression.md": 21,
        "core_01.000_constitutional_map.md": 1,
    }

    def scan(self, line: str) -> list[str]:
        return scan_link_numbers("x.md", line, self.CHAPTER_OF)

    def test_flags_titled_link_to_wrong_chapter(self) -> None:
        findings = self.scan("See [Chapter Twenty-Eight Non-Regression](core_21.000_non_regression.md#x).")
        self.assertEqual(len(findings), 1)
        self.assertIn("CHAPTER-LINK-NUMBER-01", findings[0])

    def test_flags_chapters_list_with_stale_numbers(self) -> None:
        line = "to Chapters [Seventeen](core_11.000_contribution_consequences.md#x) and [Twenty-Nine](core_21.000_non_regression.md#y)"
        self.assertEqual(len(self.scan(line)), 2)

    def test_accepts_matching_numbers_and_ranges(self) -> None:
        self.assertEqual(self.scan("See [Chapter Eleven Contribution Consequences](core_11.000_contribution_consequences.md)."), [])
        self.assertEqual(self.scan("Chapters [Eleven](core_11.000_contribution_consequences.md) and [Twenty-One](core_21.000_non_regression.md)"), [])
        self.assertEqual(self.scan("[Chapters Ten through Seventeen](core_01.000_constitutional_map.md#82-x)"), [])
        self.assertEqual(self.scan("[Two Constitutional Aims](core_01.000_constitutional_map.md#x)"), [])


if __name__ == "__main__":
    unittest.main()
