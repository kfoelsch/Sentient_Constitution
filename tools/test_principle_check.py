#!/usr/bin/env python3
"""Unit tests for tools/principle_check.py."""

from __future__ import annotations

import argparse
import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import principle_check as pc  # noqa: E402


class PrincipleCheckTest(unittest.TestCase):
    def test_distinct_concepts_and_parse_range(self) -> None:
        self.assertEqual(
            pc.distinct_concepts(["stewardship", "accessibility", "governance"]),
            {"steward", "access", "govern"},
        )
        self.assertEqual(pc.parse_range("2-9"), (2, 9))
        self.assertEqual(pc.parse_range("5"), (5, 5))
        with self.assertRaises(argparse.ArgumentTypeError):
            pc.parse_range("9-2")
        with self.assertRaises(argparse.ArgumentTypeError):
            pc.parse_range("abc")

    def test_markdown_paragraphs_and_sections_with_ch1_references(self) -> None:
        text = (
            "## Section One\n"
            "<details>\n"
            "Hidden cite to [P](core_02.000_values_principles.md#s1).\n"
            "</details>\n\n"
            "Visible paragraph one.\n\n"
            "```\n"
            "Code block ignored.\n"
            "```\n\n"
            "## Section Two\n"
            "See Chapter Two §4 for limits.\n"
        )
        paras = list(pc.markdown_paragraphs(text))
        self.assertEqual(len(paras), 2)
        self.assertEqual(paras[0][2], "Section One")
        self.assertIn("Visible paragraph one.", paras[0][1])
        self.assertEqual(paras[1][2], "Section Two")

        refs = pc.sections_with_ch1_references(text)
        self.assertEqual(refs, {"Section One", "Section Two"})


if __name__ == "__main__":
    unittest.main()
