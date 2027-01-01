#!/usr/bin/env python3
"""Unit tests for tools/generate_plain_terms_edition.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_plain_terms_edition as gen  # noqa: E402


class GeneratePlainTermsEditionTest(unittest.TestCase):
    def test_slug_clean_title_and_rewrite_links(self) -> None:
        self.assertEqual(gen.auto_slug("§1. *Alpha* & `Beta`"), "1-alpha--beta")
        self.assertEqual(gen.clean_title('<a id="x"></a> **Title**'), "**Title**")
        rewritten = gen.rewrite_links(
            "See [Here](#sec), [Other](core_01.md#a), and [Web](https://example.org).",
            "core_00.md",
            "../../",
        )
        self.assertIn("[Here](../../core_00.md#sec)", rewritten)
        self.assertIn("[Other](../../core_01.md#a)", rewritten)
        self.assertIn("[Web](https://example.org)", rewritten)

    def test_gloss_links_relative_to_a_definition_file(self) -> None:
        rewritten = gen.rewrite_links(
            "[Sibling](other.md#term) and [Chapter](../core_03.md)",
            "z_subcore_definitions/records.md",
            "../../",
        )
        self.assertEqual(
            rewritten,
            "[Sibling](../../z_subcore_definitions/other.md#term) and [Chapter](../../core_03.md)",
        )

    def test_parse_file_extracts_anchors_glosses_and_skips_details_and_fences(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "core_00.md").write_text(
                "# Chapter Zero\n\n"
                '<a id="custom-sec"></a>\n'
                "## Section One\n"
                "*In plain terms: First gloss.*\n"
                "*In plain terms: Second gloss ignored.*\n\n"
                "<details>\n"
                "## Ignored Inside Details\n"
                "</details>\n\n"
                "```\n"
                "## Ignored Inside Fence\n"
                "```\n\n"
                "## Duplicate\n"
                "## Duplicate\n",
                encoding="utf-8",
            )
            report = gen.parse_file(root, "core_00.md")
            self.assertEqual(report.title, "Chapter Zero")
            self.assertEqual(report.glossed, 1)
            titles = [s.title for s in report.sections]
            self.assertEqual(titles, ["Chapter Zero", "Section One", "Duplicate", "Duplicate"])
            self.assertEqual(report.sections[1].anchor, "custom-sec")
            self.assertEqual(report.sections[1].gloss, "First gloss.")
            self.assertEqual(report.sections[2].anchor, "duplicate")
            self.assertEqual(report.sections[3].anchor, "duplicate-1")


if __name__ == "__main__":
    unittest.main()
