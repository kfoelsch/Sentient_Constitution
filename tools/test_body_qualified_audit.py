#!/usr/bin/env python3
"""Tests for BODY-QUALIFIED-01 (a bare "body" with no kind named)."""

from __future__ import annotations

import unittest

from body_qualified_audit import bare_body_phrases, scan_text
from lexical_vocabulary_audit import _mask_inline_code_and_link_targets


def phrases(line: str) -> list[str]:
    return bare_body_phrases(_mask_inline_code_and_link_targets(line))


class BodyQualifiedTests(unittest.TestCase):
    def test_flags_determiners(self) -> None:
        self.assertEqual(phrases("The body holds one reserve."), ["the body"])
        self.assertEqual(phrases("It never passes to another body."), ["another body"])
        self.assertEqual(phrases("One body's duty is to check two bodies."), ["one body", "two bodies"])

    def test_flags_modifiers_that_do_not_name_a_kind(self) -> None:
        self.assertEqual(phrases("Each named body replies."), ["named body"])
        self.assertEqual(phrases("It shares clerks with other bodies."), ["other bodies"])

    def test_generic_selection_phrases(self) -> None:
        for line in (
            "Sortition may be used for a specified body.",
            "A civic lottery for specified bodies.",
            "Sortition may select bodies that set agendas.",
            "A polity may use a civic lottery to choose a governing body.",
            "They select governing bodies.",
        ):
            with self.subTest(line=line):
                self.assertTrue(phrases(line))
        self.assertEqual(phrases("The selecting body checks eligibility."), [])
        self.assertEqual(phrases("Members select an Independent Office chair."), [])
        self.assertEqual(phrases("They select a body of evidence."), [])

    def test_accepts_a_named_kind(self) -> None:
        self.assertEqual(phrases("Each enforcement body and every public body publishes it."), [])
        self.assertEqual(phrases("The enforcement body reports to the governing body."), [])

    def test_retired_name_in_headings_prose_and_links(self) -> None:
        lines = [
            "### 7. Seats on Independent Bodies",
            "Each independent body's work is reviewed.",
            "See [Independent Bodies](#section).",
            "Each Independent Office or Forum publishes its work.",
            "See [the register](independent_bodies.md).",
            "Use `Independent Body` to search the archive.",
            "```", "Independent Bodies", "```",
        ]
        self.assertEqual([f.line for f in scan_text("example.md", "\n".join(lines))], [1, 2, 3])

    def test_accepts_other_senses(self) -> None:
        self.assertEqual(phrases("A body of law is not a body weight."), [])
        self.assertEqual(phrases("Each sentient decides about their body."), [])
        self.assertEqual(phrases("Care for body and mind, and how the mind and the body react."), [])
        self.assertEqual(phrases("It never reaches into a body or a mind, or what they do to their own body."), [])
        self.assertEqual(phrases("The subject's own body may not issue the hold."), ["own body"])

    def test_ignores_code_link_targets_and_headings(self) -> None:
        self.assertEqual(phrases("See `the body` and [the rule](core_the_body.md)."), [])
        self.assertEqual(phrases("#### 3.1 Naming a Body"), [])

    def test_scan_skips_link_text_fences_and_exempt_file(self) -> None:
        name = "core_07.000_independent_bodies.md"
        self.assertEqual(scan_text(name, "See [What Makes an Office or Forum Independent](#3-what).\n"), [])
        text = "```\nThe body pays.\n```\nThe body pays.\n"
        self.assertEqual(scan_text(name, "It works with others (§7 *Working with Other Institutions*).\n"), [])
        self.assertEqual([f.line for f in scan_text(name, text)], [4])
        self.assertEqual(scan_text("doc_architecture.md", "The body pays.\n"), [])


if __name__ == "__main__":
    unittest.main()
