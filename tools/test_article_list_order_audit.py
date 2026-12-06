#!/usr/bin/env python3
"""Tests for ARTICLE-LIST-ORDER-01 (lists of Articles run in Article order)."""

from __future__ import annotations

import unittest

from article_list_order_audit import fix_text, scan_text


class ArticleListOrderTests(unittest.TestCase):
    def _lines(self, text: str) -> list[int]:
        return [f.line for f in scan_text("core_04.015_rights_part_c.md", text)]

    def test_flags_out_of_order_list(self) -> None:
        text = (
            "Routes to:\n"
            "- **Article XII-B** (*Consent*);\n"
            "- **Article III-D** (*Safe Work*); and\n"
            "- **Article VI-C** (*Nondiscrimination*).\n"
        )
        self.assertEqual(self._lines(text), [2])

    def test_passes_ordered_list_with_whole_article_first(self) -> None:
        text = (
            "- [Article XVI](#a) (*Systems*);\n"
            "- [Article XVI-A](#b) (*Baseline*);\n"
            "- [**Article XVIII**](#c) (*Audit*).\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_numerals_compare_by_value(self) -> None:
        text = "- **Article IX** (*Likeness*);\n- **Article X** (*Agency*);\n- **Article XL** (*Later*).\n"
        self.assertEqual(self._lines(text), [])

    def test_non_article_item_ends_the_run(self) -> None:
        text = (
            "- **Article XII** (*Assembly*);\n"
            "- [Chapter Three](x.md);\n"
            "- **Article III** (*Survival*).\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_nested_lists_are_separate_runs(self) -> None:
        text = (
            "- **Article III** (*Survival*):\n"
            "  - **Article XII-B** (*Consent*);\n"
            "  - **Article VI-C** (*Nondiscrimination*).\n"
            "- **Article IV** (*Education*).\n"
        )
        self.assertEqual(self._lines(text), [2])

    def test_indented_paragraph_ends_the_run(self) -> None:
        text = (
            "- **Lead:** these apply:\n"
            "  - **Article XII-B** (*Consent*); and\n"
            "  - **Article XII-C** (*Harm*).\n\n"
            "  They apply as they do to:\n"
            "  - **Article XI** (*Conscience*); and\n"
            "  - **Article XII** (*Assembly*).\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_marker_allows_meaningful_order(self) -> None:
        text = (
            "Applied in this order:\n\n"
            "<!-- article-order: precedence -->\n"
            "- **Article XII-B** (*Consent*);\n"
            "- **Article III-D** (*Safe Work*).\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_marker_needs_a_reason(self) -> None:
        text = "<!-- article-order: -->\n- **Article XII-B** (*Consent*);\n- **Article III-D** (*Safe Work*).\n"
        self.assertEqual(self._lines(text), [2])

    def test_fix_reorders_and_rebuilds_separators(self) -> None:
        text = (
            "- **Article XII-B** (*Consent*);\n"
            "- **Article III-D** (*Safe Work*), for strictness; and\n"
            "- **Article VI-C** (*Nondiscrimination*), as an overlay.\n"
        )
        fixed, count = fix_text(text)
        self.assertEqual(count, 1)
        self.assertEqual(
            fixed,
            "- **Article III-D** (*Safe Work*), for strictness;\n"
            "- **Article VI-C** (*Nondiscrimination*), as an overlay; and\n"
            "- **Article XII-B** (*Consent*).\n",
        )

    def test_fix_moves_children_with_their_item(self) -> None:
        text = (
            "- **Article V** (*Funding*):\n"
            "  - applies when funded.\n"
            "- **Article III-F** (*Products*):\n"
            "  - applies when supplied.\n"
        )
        fixed, _ = fix_text(text)
        self.assertEqual(
            fixed,
            "- **Article III-F** (*Products*):\n"
            "  - applies when supplied.\n"
            "- **Article V** (*Funding*):\n"
            "  - applies when funded.\n",
        )

    def test_fix_leaves_run_on_items_for_hand_editing(self) -> None:
        text = (
            "- [Article XXI-E](#e) (*Creative Works*) and the shared reward rules in\n"
            "- [Article XXI-D](#d) (*Innovation Reward*).\n"
        )
        fixed, count = fix_text(text)
        self.assertEqual((fixed, count), (text, 0))
        self.assertEqual(self._lines(text), [1])


if __name__ == "__main__":
    unittest.main()
