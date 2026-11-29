#!/usr/bin/env python3
"""Tests for PLAIN-TERMS-FIRST-01 (*In plain terms* gloss comes first in its unit)."""

from __future__ import annotations

import unittest

from plain_terms_first_audit import fix_text, scan_text

WIDGET = "<details>\n<summary>Trace</summary>\n\n- Upstream: x.\n</details>\n\n<br>\n\n"
GLOSS = "*In plain terms: the gist.*"


class PlainTermsFirstTests(unittest.TestCase):
    def test_accepts_gloss_after_widgets(self) -> None:
        text = f"### Article I: X\n\n{WIDGET}{GLOSS}\n\nOperative prose.\n"
        self.assertEqual(scan_text("x.md", text), [])

    def test_accepts_unit_without_gloss(self) -> None:
        self.assertEqual(scan_text("x.md", "### 2. X\n\nProse only.\n"), [])

    def test_flags_prose_before_gloss(self) -> None:
        text = f"### Article VI: X\n\n{WIDGET}The principles constrain.\n\n{GLOSS}\n"
        found = scan_text("x.md", text)
        self.assertEqual(len(found), 1)
        self.assertIn("is not first", found[0].message)

    def test_flags_bold_label_and_list_before_gloss(self) -> None:
        for lead in ("**Impact posture:** High.", "- a bullet", "*Evaluation requirements:* x."):
            with self.subTest(lead=lead):
                self.assertEqual(len(scan_text("x.md", f"## S\n\n{lead}\n\n{GLOSS}\n")), 1)

    def test_accepts_inline_stack_lines(self) -> None:
        for lead in (
            '<strong><span style="color: #2563eb;">Definition:</span></strong> [X](y.md#x)',
            "Implementation: [Title](ci.md#t)",
            "Core home: 16",
        ):
            with self.subTest(lead=lead):
                self.assertEqual(scan_text("x.md", f"#### A\n\n{lead}\n\n{GLOSS}\n"), [])

    def test_accepts_owner_line_and_its_list(self) -> None:
        text = (
            "### 1. Purpose, Role, and Scope\n\n"
            "Subcore 9-Z is the constitutional owner of the **rules**:\n\n- one;\n- two.\n\n"
            f"{GLOSS}\n"
        )
        self.assertEqual(scan_text("x.md", text), [])
        impl = "# CF-1: X\n\nThis file is the forum implementation home for **CF-1**.\n\n" + GLOSS + "\n"
        self.assertEqual(scan_text("x.md", impl), [])
        text = impl.replace("forum implementation home for **CF-1**", "designated implementation text for the [R](r.md#r) format")
        self.assertEqual(scan_text("x.md", text), [])

    def test_ignores_fenced_and_widget_text(self) -> None:
        text = f"## S\n\n<details>\n<summary>R</summary>\n\nProse in widget.\n</details>\n\n{GLOSS}\n"
        self.assertEqual(scan_text("x.md", text), [])

    def test_second_gloss_is_not_this_rule(self) -> None:
        self.assertEqual(scan_text("x.md", f"## S\n\n{GLOSS}\n\nProse.\n\n{GLOSS}\n"), [])

    def test_each_heading_starts_a_new_unit(self) -> None:
        text = f"## A\n\nProse.\n\n## B\n\n{GLOSS}\n"
        self.assertEqual(scan_text("x.md", text), [])

    def test_fix_moves_gloss_to_front(self) -> None:
        text = f"### Article VI: X\n\n{WIDGET}The principles constrain.\n\n{GLOSS}\n\nMore.\n"
        fixed = fix_text(text, scan_text("x.md", text))
        self.assertEqual(scan_text("x.md", fixed), [])
        self.assertIn(f"{GLOSS}\n\nThe principles constrain.\n\nMore.\n", fixed)


if __name__ == "__main__":
    unittest.main()
