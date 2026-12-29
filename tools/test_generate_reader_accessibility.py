#!/usr/bin/env python3
"""Unit tests for tools/generate_reader_accessibility.py."""

from __future__ import annotations

import pathlib
import sys
import types
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_reader_accessibility as gen  # noqa: E402


class GenerateReaderAccessibilityTest(unittest.TestCase):
    def test_prefix_for_and_article_rows_and_rights_sheet(self) -> None:
        self.assertEqual(gen.prefix_for("doc_architecture/generated/rights_floor_sheet.md"), "../../")
        self.assertEqual(gen.prefix_for("README.md"), "")

        reports = {
            rel: types.SimpleNamespace(sections=[]) for rel in gen.RIGHTS_FILES
        }
        reports["core_04.000_rights_part_a.md"] = types.SimpleNamespace(
            sections=[
                types.SimpleNamespace(title="Overview", anchor="overview", line=1, gloss="Skip."),
                types.SimpleNamespace(
                    title="Article I-A: Survival",
                    anchor="article-i-a",
                    line=10,
                    gloss="Protects basic survival | floor.",
                ),
            ]
        )
        rows = gen.article_rows(reports, "../../")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["title"], "Article I-A: Survival")

        md = gen.render_rights_sheet(rows, "SC-2026", "2026-12-29")
        self.assertIn("Coverage: **1** of **1** Article headings carry a gloss.", md)
        self.assertIn("Protects basic survival \\| floor.", md)

    def test_lookup_rows_and_door_classes(self) -> None:
        sec = types.SimpleNamespace(title="Wellbeing", gloss="Living well.")
        by_anchor = {("definitions/safety.md", "wellbeing"): sec}
        registry = {
            "definitions": [
                {"term": "Wellbeing", "source_file": "definitions/safety.md", "anchor": "#wellbeing"}
            ]
        }
        rows = gen.lookup_rows(registry, by_anchor, "../../")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["plain_terms"], "Living well.")

        doors = gen.door_classes(
            {
                "cases": [
                    {
                        "id": "c1",
                        "card_title": "Urgent",
                        "card_anchor": "#urgent",
                        "next_step_class": "emergency",
                        "high_pressure": 1,
                    }
                ]
            }
        )
        self.assertEqual(doors[0]["id"], "c1")
        self.assertTrue(doors[0]["high_pressure"])


if __name__ == "__main__":
    unittest.main()
