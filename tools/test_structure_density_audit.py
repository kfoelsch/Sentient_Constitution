#!/usr/bin/env python3
"""Tests for STRUCTURE-DENSITY-01 (ungrouped lists of provisions, overlong provisions)."""

from __future__ import annotations

import unittest

from structure_density_audit import MANY, PROSE_WORDS, SEMICOLONS, WORDS, scan_text


def run(n: int, sub: int = 0) -> str:
    return "".join(f"- **Rule {i}:** Text.\n" + "  - sub-item;\n" * sub for i in range(n))


class StructureDensityTests(unittest.TestCase):
    def count(self, text: str) -> int:
        return len(scan_text("core_x.md", text))

    def test_many_provisions_flag(self) -> None:
        self.assertEqual(self.count("#### A\n\n" + run(MANY)), 1)
        self.assertEqual(self.count("#### A\n\n" + run(MANY - 1)), 0)

    def test_fewer_provisions_with_many_items_flag(self) -> None:
        self.assertEqual(self.count(run(4, 4)), 1)
        self.assertEqual(self.count(run(4, 3)), 0)
        self.assertEqual(self.count(run(3, 4)), 0)

    def test_groups_and_headings_break_the_run(self) -> None:
        self.assertEqual(self.count(run(4) + "\n**Limits:**\n\n" + run(4)), 0)
        self.assertEqual(self.count(run(4) + "\n#### B\n\n" + run(4)), 0)

    def test_paragraph_inside_an_item_does_not_break_the_run(self) -> None:
        self.assertEqual(self.count(run(3) + "\n  More text.\n" + run(2)), 1)

    def test_skips_widgets_fences_marker_and_move_log(self) -> None:
        self.assertEqual(self.count("<details>\n" + run(9) + "</details>\n"), 0)
        self.assertEqual(self.count("```\n" + run(9) + "```\n"), 0)
        self.assertEqual(self.count("- **First:** x <!-- structure-density: keep -->\n" + run(9)), 0)
        self.assertEqual(scan_text("doc_architecture.md", run(9)), [])

    def test_overlong_provision_flags_with_or_without_sub_items(self) -> None:
        line = "- **Rule:** " + "word " * (WORDS + 1) + "\n"
        self.assertEqual(scan_text("core_x.md", line)[0].words, WORDS + 2)
        self.assertEqual(self.count(line + "  - sub-item.\n"), 1)
        self.assertEqual(self.count("- **Rule:** " + "word " * 50), 0)

    def test_overlong_sub_item_flags_at_any_depth(self) -> None:
        long = "word " * (WORDS + 1)
        for indent in ("  ", "    "):
            found = scan_text("core_x.md", f"- **Rule:** Text.\n{indent}- {long}\n")
            self.assertEqual([(f.words, f.provisions) for f in found], [(WORDS + 1, 0)])
        self.assertEqual(self.count("- **Rule:** Text.\n  1. " + long), 1)
        self.assertEqual(self.count("- **Rule:** Text.\n  - " + long + "<!-- structure-density: keep -->"), 0)
        self.assertEqual(self.count("- **Rule:** Text.\n  - " + "word " * WORDS), 0)
        self.assertEqual(self.count("<details>\n- x\n  - " + long + "\n</details>\n"), 0)

    def test_link_targets_are_not_counted(self) -> None:
        self.assertEqual(self.count("- **R:** Text.\n  - " + "[word](file-a-b.md#c-d) " * WORDS), 0)

    def test_inline_semicolon_lists_flag_in_bullets_and_prose(self) -> None:
        packed_bullet = "- **May not:** a; b; c; d.\n"
        found = scan_text("core_x.md", "#### A\n\n" + packed_bullet)
        self.assertEqual([(f.semicolons, f.provisions, f.items) for f in found], [(SEMICOLONS, 1, 1)])
        self.assertEqual(self.count("#### A\n\n- **May not:** a; b; c.\n"), 0)
        self.assertEqual(self.count("#### A\n\n- **May not:** a; b; c; d. <!-- structure-density: keep -->\n"), 0)
        self.assertEqual(self.count("#### A\n\n- **May:** a &nbsp; b &amp; c &lt; d.\n"), 0)

        packed_prose = "Held by, for example: a; b; c; d.\n"
        found_prose = scan_text("core_x.md", "#### A\n\n" + packed_prose)
        self.assertEqual([(f.semicolons, f.provisions, f.items) for f in found_prose], [(SEMICOLONS, 0, 0)])
        self.assertEqual(self.count("#### A\n\n| a; b; c; d | e |\n"), 0)
        self.assertEqual(self.count("<details>\n" + packed_prose + "</details>\n"), 0)

    def test_overlong_prose_paragraph_flags_with_exclusions(self) -> None:
        long_p = "word " * (PROSE_WORDS + 1) + "\n"
        found = scan_text("core_x.md", "#### A\n\n" + long_p)
        self.assertEqual([(f.words, f.provisions, f.items) for f in found], [(PROSE_WORDS + 1, 0, 0)])
        self.assertEqual(self.count("#### A\n\n" + "word " * PROSE_WORDS + "\n"), 0)
        self.assertEqual(self.count("#### A\n\n*In plain terms: " + long_p), 0)
        self.assertEqual(self.count("#### A\n\n> " + long_p), 0)
        self.assertEqual(self.count("#### A\n\n| " + long_p), 0)
        self.assertEqual(self.count("#### A\n\n" + long_p.strip() + " <!-- structure-density: keep -->\n"), 0)

    def test_unlabeled_top_level_lists_and_overlong_items_flag(self) -> None:
        plain = "".join(f"- plain item {i};\n" for i in range(MANY))
        self.assertEqual(self.count("#### Def.O1\n\n" + plain), 1)
        grouped = (
            "- **Group A:**\n"
            + "".join(f"  - item {i};\n" for i in range(4))
            + "- **Group B:**\n"
            + "".join(f"  - item {i};\n" for i in range(4))
        )
        self.assertEqual(self.count("#### Def.O1\n\n" + grouped), 0)
        long_plain = "- " + "word " * (WORDS + 1) + "\n"
        self.assertEqual(scan_text("core_x.md", long_plain)[0].words, WORDS + 1)

    def test_numbered_top_level_lists_and_html_comments(self) -> None:
        numbered = "".join(f"{i}. step {i}.\n" for i in range(1, MANY + 1))
        self.assertEqual(self.count("#### Steps\n\n" + numbered), 1)
        commented = "<!--\n" + numbered + "-->\n"
        self.assertEqual(self.count(commented), 0)

    def test_nested_long_sibling_list_flags(self) -> None:
        nested = (
            "- **What must hold**\n"
            "  - **Primary failure:** It is non-compliant to:\n"
            + "".join(f"    - bad item {i};\n" for i in range(MANY))
        )
        self.assertEqual(self.count(nested), 1)
        kept = (
            "- **What must hold**\n"
            "  - **Primary failure:** It is non-compliant to:\n"
            "    - bad item 0; <!-- structure-density: keep -->\n"
            + "".join(f"    - bad item {i};\n" for i in range(1, MANY))
        )
        self.assertEqual(self.count(kept), 0)

    def test_finding_snippet_is_populated_for_baseline_keys(self) -> None:
        found = scan_text("core_x.md", "#### Section\n\n" + run(MANY))
        self.assertEqual(len(found), 1)
        self.assertIn("Rule 0", found[0].snippet)


if __name__ == "__main__":
    unittest.main()
