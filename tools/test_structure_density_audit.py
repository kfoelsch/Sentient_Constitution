#!/usr/bin/env python3
"""Tests for STRUCTURE-DENSITY-01 (ungrouped lists of provisions, overlong provisions)."""

from __future__ import annotations

import unittest

from structure_density_audit import MANY, WORDS, scan_text


def run(n: int, sub: int = 0) -> str:
    return "".join(f"- **Rule {i}:** Text.\n" + "  - sub-item;\n" * sub for i in range(n))


class StructureDensityTests(unittest.TestCase):
    def count(self, text: str) -> int:
        return len(scan_text("core_x.md", text))

    def test_many_provisions_flag(self) -> None:
        self.assertEqual(self.count("#### A\n\n" + run(MANY)), 1)
        self.assertEqual(self.count("#### A\n\n" + run(MANY - 1)), 0)

    def test_fewer_provisions_with_many_items_flag(self) -> None:
        self.assertEqual(self.count(run(5, 4)), 1)
        self.assertEqual(self.count(run(5, 3)), 0)
        self.assertEqual(self.count(run(4, 9)), 0)

    def test_groups_and_headings_break_the_run(self) -> None:
        self.assertEqual(self.count(run(5) + "\n**Limits:**\n\n" + run(5)), 0)
        self.assertEqual(self.count(run(5) + "\n#### B\n\n" + run(5)), 0)

    def test_paragraph_inside_an_item_does_not_break_the_run(self) -> None:
        self.assertEqual(self.count(run(4) + "\n  More text.\n" + run(4)), 1)

    def test_skips_widgets_fences_marker_and_move_log(self) -> None:
        self.assertEqual(self.count("<details>\n" + run(9) + "</details>\n"), 0)
        self.assertEqual(self.count("```\n" + run(9) + "```\n"), 0)
        self.assertEqual(self.count("- **First:** x <!-- structure-density: keep -->\n" + run(9)), 0)
        self.assertEqual(scan_text("doc_architecture.md", run(9)), [])

    def test_overlong_provision_flags_unless_it_has_sub_items(self) -> None:
        line = "- **Rule:** " + "word " * (WORDS + 1) + "\n"
        self.assertEqual(scan_text("core_x.md", line)[0].words, WORDS + 2)
        self.assertEqual(self.count(line + "  - sub-item.\n"), 0)
        self.assertEqual(self.count("- **Rule:** " + "word " * 50), 0)


if __name__ == "__main__":
    unittest.main()
