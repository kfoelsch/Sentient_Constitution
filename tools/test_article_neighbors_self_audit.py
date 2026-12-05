#!/usr/bin/env python3
"""Tests for ARTICLE-NEIGHBORS-SELF-01 (an Article is not its own neighbor)."""

from __future__ import annotations

import unittest

from article_neighbors_self_audit import scan_text

HEAD = "### Article XII: Assembly\n\nIntro.\n\n"


class ArticleNeighborsSelfTests(unittest.TestCase):
    def _lines(self, text: str) -> list[int]:
        return [f.line for f in scan_text("core_04.015_rights_part_c.md", text)]

    def test_flags_structure_item(self) -> None:
        text = HEAD + (
            "*Article neighbors:*\n\n"
            "- **Structure:**\n"
            "  - **Article XII-A** (*Assembly*) states the freedom to gather.\n"
            "- **Belief and speech:** **Article XI** (*Conscience*) states the freedoms.\n"
        )
        self.assertEqual(self._lines(text), [7])

    def test_flags_nested_own_subarticle_and_self_listing(self) -> None:
        text = HEAD + (
            "*Article neighbors:*\n\n"
            "- **Rights detail:**\n"
            "  - **Article XII-A** (*Assembly*);\n"
            "  - **Article XII** (*Assembly*) — this Article;\n"
            "  - **Article X-B** (*Voting*).\n"
        )
        self.assertEqual(self._lines(text), [8, 9])

    def test_flags_item_about_only_own_subarticle(self) -> None:
        text = HEAD + (
            "*Article neighbors:*\n\n"
            "- **Science:** [Article XII-D](#article-xii-d) applies this Article to science. "
            "[CI-4.270](ci.md) puts it into practice.\n"
        )
        self.assertEqual(self._lines(text), [7])

    def test_passes_structure_block_and_coordination_items(self) -> None:
        text = HEAD + (
            "*Article structure:*\n\n"
            "- **Article XII-A** (*Assembly*) states the freedom to gather.\n\n"
            "*Article neighbors:*\n\n"
            "- **Consent:** **Article XII-B** (*Consent*) is read with **Article VII-E** (*Services*).\n"
            "- **Publication:** **Article XII-A** floors are read with **Article IX-C** (*Publication*).\n"
            "- **Upstream:** **Article XI** (*Conscience*) states the freedoms.\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_subarticle_neighbors_may_name_siblings(self) -> None:
        text = HEAD + (
            "#### Article XII-F: Influence\n\n"
            "*Article neighbors:*\n\n"
            "- **Non-capture floor:** [**Article XII-A**](#a) (*Assembly*) covers composition.\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_block_ends_at_paragraph(self) -> None:
        text = HEAD + (
            "*Article neighbors:*\n\n"
            "- **Upstream:** **Article XI** (*Conscience*).\n\n"
            "This Article sets out:\n\n"
            "- **Scope:** **Article XII-A** applies first.\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_does_not_confuse_numerals(self) -> None:
        text = "### Article X: Agency\n\n*Article neighbors:*\n\n- **Rights detail:**\n  - **Article XII-A** (*Assembly*).\n"
        self.assertEqual(self._lines(text), [])


if __name__ == "__main__":
    unittest.main()
