#!/usr/bin/env python3
"""Tests for the sub-Article Aims/Tetrad framing audit (SUBARTICLE-FRAMING-01)."""

from __future__ import annotations

import unittest

from subarticle_framing_audit import scan_text

FILE = "core_04.015_rights_part_c.md"
ARTICLE = (
    "### Article XVI: Influence\n\n"
    "This Article sets out safeguards, under the [Two Constitutional Aims](x.md#a):\n\n"
    "- **Flourishing:** a.\n"
    "- **Continuity:** b.\n\n"
    "Legitimate pursuit runs through the [Constitutional Tetrad](x.md#t), scaled to stake:\n\n"
    "- **Participation:** c.\n\n"
)


class SubarticleFramingTests(unittest.TestCase):
    def _lines(self, text: str) -> list[int]:
        return [f.line for f in scan_text(FILE, text)]

    def test_article_level_framing_passes(self) -> None:
        self.assertEqual(self._lines(ARTICLE), [])

    def test_flags_framing_in_subarticle_body(self) -> None:
        text = ARTICLE + (
            "#### Article XVI-A: Contact\n\n"
            "It applies to covered bodies, under the [Two Constitutional Aims](x.md#a):\n\n"
            "- **Flourishing:** a.\n"
            "- **Continuity:** b.\n\n"
            "Legitimate pursuit runs through the [Constitutional Tetrad](x.md#t):\n\n"
            "- **Oversight:** through records.\n"
            "- **Scope:** covered bodies.\n"
        )
        self.assertEqual(self._lines(text), [14, 16, 17, 19, 21])

    def test_trace_widget_lines_pass(self) -> None:
        text = ARTICLE + (
            "#### Article XVI-A: Contact\n\n"
            "<details>\n<summary>Trace</summary>\n\n"
            "- **Oversight:** contact records in an independent seat.\n"
            "Legitimate pursuit runs through the Constitutional Tetrad.\n"
            "</details>\n\n"
            "This sub-Article sets out how interested parties may approach.\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_scope_ends_at_next_article(self) -> None:
        text = (
            "#### Article XV-D: Oath\n\nBody.\n\n"
            "### Article XVI: Influence\n\n"
            "- **Flourishing:** a.\n"
        )
        self.assertEqual(self._lines(text), [])

    def test_fenced_code_ignored(self) -> None:
        text = "#### Article XVI-A: Contact\n\n```\n- **Flourishing:** a.\n```\n"
        self.assertEqual(self._lines(text), [])


if __name__ == "__main__":
    unittest.main()
