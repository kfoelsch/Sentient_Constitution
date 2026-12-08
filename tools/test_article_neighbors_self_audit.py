#!/usr/bin/env python3
"""Tests for the Article neighbors widget audit.

ARTICLE-NEIGHBORS-SELF-01 (an Article is not its own neighbor), ARTICLE-NEIGHBORS-WIDGET-01
(the widget is collapsed by default with summary "Article neighbors (non-operative)", not open or a
plain label), and ARTICLE-NEIGHBORS-ORIENT-01 (no rule wording inside it).
"""

from __future__ import annotations

import unittest

from article_neighbors_self_audit import RULE, RULE_ORIENT, RULE_WIDGET, SUMMARY, scan_text

HEAD = "### Article XII: Assembly\n\nIntro.\n\n"
OPEN = f"<details>\n{SUMMARY}\n\n"
CLOSE = "\n</details>\n"


def widget(items: str) -> str:
    return OPEN + items + CLOSE


class ArticleNeighborsSelfTests(unittest.TestCase):
    def _lines(self, text: str, rule: str = RULE) -> list[int]:
        return [f.line for f in scan_text("core_04.015_rights_part_c.md", text) if f.rule == rule]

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

    # --- the collapsed widget form (ARTICLE-NEIGHBORS-WIDGET-01) ---

    def test_collapsed_widget_passes(self) -> None:
        text = HEAD + widget("- **Belief and speech:** Read with **Article XI** (*Conscience*).\n")
        self.assertEqual([f.rule for f in scan_text("core_04.015_rights_part_c.md", text)], [])

    def test_plain_label_is_flagged(self) -> None:
        text = HEAD + "*Article neighbors:*\n\n- **Belief:** **Article XI** (*Conscience*).\n"
        self.assertEqual(self._lines(text, RULE_WIDGET), [5])

    def test_open_widget_is_flagged(self) -> None:
        text = HEAD + widget("- **Belief:** **Article XI** (*Conscience*).\n").replace("<details>", "<details open>")
        self.assertEqual(self._lines(text, RULE_WIDGET), [5])

    def test_old_summary_without_non_operative_is_flagged(self) -> None:
        text = HEAD + widget("- **Belief:** **Article XI** (*Conscience*).\n").replace("Article neighbors (non-operative)", "Article neighbors")
        self.assertEqual(self._lines(text, RULE_WIDGET), [6])

    def test_self_listing_found_inside_widget(self) -> None:
        text = HEAD + widget("- **Structure:**\n  - **Article XII-A** (*Assembly*).\n")
        self.assertEqual(self._lines(text), [8])

    def test_own_subarticle_lead_sentence_inside_widget(self) -> None:
        text = HEAD + widget("**Article XII-A** (*Assembly*) covers gathering.\n")
        self.assertEqual(self._lines(text), [8])

    # --- orientation, not rules (ARTICLE-NEIGHBORS-ORIENT-01) ---

    def test_rule_wording_is_flagged(self) -> None:
        for phrase in ("must remain consistent", "may not be used", "shall apply", "applies to the freedoms",
                       "apply to these", "binds every subsection", "cannot narrow"):
            with self.subTest(phrase=phrase):
                text = HEAD + widget(f"- **X:** **Article XI** (*Conscience*) {phrase}.\n")
                self.assertEqual(self._lines(text, RULE_ORIENT), [8])

    def test_rule_wording_flagged_in_subarticle_widget(self) -> None:
        text = HEAD + "#### Article XII-F: Influence\n\n" + widget("- **X:** these cannot narrow it.\n")
        self.assertEqual(self._lines(text, RULE_ORIENT), [10])

    def test_orientation_wording_passes(self) -> None:
        text = HEAD + widget(
            "- **Consent:** Read with **Article XII-B** (*Consent*).\n"
            "- **Systems:** See **Article XVI-E** (*Systems*) for systems held to the same rules.\n"
            "- **Forum:** routing implements this Article without substituting for its floors.\n"
        )
        self.assertEqual(self._lines(text, RULE_ORIENT), [])

    def test_article_titles_are_not_read(self) -> None:
        text = HEAD + widget("- **X:** Read with **Article IX** (*What Binds Us and Cannot Be Sold*).\n")
        self.assertEqual(self._lines(text, RULE_ORIENT), [])


if __name__ == "__main__":
    unittest.main()
