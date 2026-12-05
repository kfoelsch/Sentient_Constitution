#!/usr/bin/env python3
"""Tests for NAV-IMPL-PROSE-01 (implementation detail left in body text)."""

from __future__ import annotations

import unittest

from implementation_prose_audit import scan_text

CS = "[CS-4.345](corpus_systems/cs_04.345_x.md#cs-4345-system-lifecycle) (*System lifecycle*)"
CI = "[CI-19.210](corpus_institutions/ci_19.210_x.md#ci-19210) (*Remedy systems*)"
WIDGET = (
    '<details>\n<summary><strong><span style="color: #2563eb;">Implementation (non-operative)</span></strong></summary>\n\n'
    f"- {CS}\n- {CI}\n\n</details>\n<br>\n\n"
)


def kinds(body: str) -> list[tuple[int, str]]:
    return [(f.line, f.kind) for f in scan_text("core_04.020_rights_part_d.md", body)]


class ImplementationProseTests(unittest.TestCase):
    def test_labeled_item_naming_a_file_fails_even_when_the_widget_lists_it(self):
        body = f"### Article XX: A\n\n{WIDGET}- **Implementation detail:** {CI} owns the detail.\n"
        self.assertEqual(kinds(body), [(12, "label")])

    def test_where_the_details_live_list_after_a_blank_line_fails(self):
        body = f"### Article XX: A\n\n**Where the details live:** These put this Article into practice:\n\n- {CS}; and\n- {CI}.\n"
        self.assertEqual(kinds(body), [(3, "where-label")])

    def test_rule_label_without_a_file_passes(self):
        body = "### Article XX: A\n\n**No narrowing:** Subcore 8-A and the implementation text listed for this Article cannot narrow it.\n"
        self.assertEqual(kinds(body), [])

    def test_pointer_sentences_fail(self):
        for sentence in (f"See {CS}.", f"The mechanics are in {CS}.", f"Operational detail lives in {CS}.",
                         f"How maps are built is spelled out in {CS}.", f"Further detail is in {CS}.",
                         f"- {CS} for how that duty is carried."):
            with self.subTest(sentence=sentence):
                self.assertEqual(kinds(f"## 5. S\n\nA rule. {sentence}\n"), [(3, "pointer")])

    def test_location_pointers_fail(self):
        for sentence in (f"Numeric tables live in {CS}.", f"The detailed rules live in {CS}. They cover:",
                         f"The indicators are listed in {CS}.", f"Scope and procedure are set out in {CI}.",
                         f"The following live in {CS}:", f"Publication sits in {CI}."):
            with self.subTest(sentence=sentence):
                self.assertEqual(kinds(f"## 5. S\n\nA rule. {sentence}\n"), [(3, "pointer")])

    def test_operative_custody_naming_a_file_passes(self):
        for sentence in (f"Operative threshold-setting rules live in {CS}.",
                         f"Canonical owner: the record contents live in {CI}.",
                         f"- **Canonical owner:** the process is in Subcore 8-B; the record contents live in {CI}."):
            with self.subTest(sentence=sentence):
                self.assertEqual(kinds(f"## 5. S\n\n{sentence}\n"), [])

    def test_where_labels_fail_whatever_they_name(self):
        for label in ("**Where the rules live:** [Subcore 11-A §4.5](subcore_11.010_x.md#45) sets out the rules.",
                      "- **Where the detail lives:**", "**Where the practical details live:** left to adopted text.",
                      "- **Where the working details belong:** in adopting documents.", "**Detailed rules:** see Subcore 8-A."):
            with self.subTest(label=label):
                self.assertEqual(kinds(f"## 5. S\n\n{label}\n"), [(3, "where-label")])

    def test_sets_out_pointer_fails_but_self_description_and_rules_pass(self):
        self.assertEqual(kinds("## 5. S\n\n- [Chapter Twenty-One §6.1](core_21.000_g.md#61) sets out how this works in practice.\n"),
                         [(3, "sets-out")])
        self.assertEqual(kinds("## 5. S\n\nThis subsection sets out how forums handle risk:\n"), [])
        self.assertEqual(kinds("## 5. S\n\n[Subcore 8-A](subcore_08.010_x.md#a) sets out how classes are set, and it may not narrow this Article.\n"), [])
        self.assertEqual(kinds("## 5. S\n\n- **No narrowing:** [Subcore 8-A](subcore_08.010_x.md#a) cannot narrow the floors set here.\n"), [])

    def test_rules_naming_a_file_pass(self):
        for sentence in (f"Measures are governed by {CS}.", f"A dispute goes first to {CI}.",
                         f"{CS} must not narrow this Article.", f"Those details may not be read under {CS} to narrow it."):
            with self.subTest(sentence=sentence):
                self.assertEqual(kinds(f"## 5. S\n\n{sentence}\n"), [])

    def test_worked_examples_line_passes(self):
        self.assertEqual(kinds(f"## 5. S\n\n*Worked examples (they add no rule):* see {CS}.\n"), [])

    def test_widgets_trace_lines_and_fences_are_not_read(self):
        body = (f"## 5. S\n\n<details>\n<summary>Trace</summary>\n\n- Read with: see {CS}.\n</details>\n\n"
                f"- Read with: see {CS}.\n\n```\nSee {CS}.\n```\n\nImplementation: {CS}.\n")
        self.assertEqual(kinds(body), [])

    def test_open_neighbors_widget_is_not_read(self):
        body = (f"### Article XX: A\n\nProse.\n\n<details open>\n<summary>Article neighbors</summary>\n\n"
                f"- **X:** see {CS}.\n\n</details>\n")
        self.assertEqual(kinds(body), [])


if __name__ == "__main__":
    unittest.main()
