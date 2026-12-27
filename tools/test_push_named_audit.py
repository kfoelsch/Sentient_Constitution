#!/usr/bin/env python3
"""Tests for PUSH-NAMED-01 (a numbered Adoption Transition push without its name)."""

from __future__ import annotations

import unittest

from push_named_audit import ROOT, SOURCE_FILE, fix_text, scan_text, source_names

NAMES = {1: "Map It", 2: "Bridge It", 3: "Build It", 4: "Move It", 5: "Align It"}
FILE = "core_04.000_rights.md"


def found(text: str) -> list[str]:
    return [f.phrase for f in scan_text(FILE, text, NAMES)]


class PushNamedTests(unittest.TestCase):
    def test_flags_a_bare_number(self) -> None:
        self.assertEqual(found("Push 1 starts."), ["Push 1"])
        self.assertEqual(found("It needs **Push 4** milestones."), ["Push 4**"])
        self.assertEqual(found("the work of push 2 ends"), ["push 2"])

    def test_flags_a_name_without_parentheses(self) -> None:
        self.assertEqual(len(found("Push 1 Map It starts.")), 1)
        self.assertEqual(len(found("Push 1, *Map It*, starts.")), 1)

    def test_flags_each_reference_on_a_line(self) -> None:
        self.assertEqual(len(found("Push 2 and Push 3 (*Build It*) and Push 4")), 2)

    def test_flags_a_wrong_or_partial_name(self) -> None:
        self.assertEqual(len(found("Push 1 (*Bridge It*) starts.")), 1)
        self.assertEqual(len(found("Push 1 (mapping) starts.")), 1)
        self.assertEqual(len(found("Push 1 (*Map It* and more) starts.")), 1)

    def test_flags_grouped_and_unknown_numbers(self) -> None:
        self.assertEqual(len(found("Pushes 1, 3, and 4 apply.")), 1)
        self.assertEqual(len(found("Pushes 1 and 3 (*Map It* and *Build It*) apply.")), 1)
        self.assertEqual(len(found("Push 6 (*Extra*) applies.")), 1)

    def test_accepts_the_name_in_parentheses(self) -> None:
        self.assertEqual(found("Push 1 (*Map It*) and **Push 2** (*Bridge It*) run."), [])
        self.assertEqual(found("*In plain terms: Push 3 (Build It) comes first.*"), [])

    def test_accepts_the_exact_label(self) -> None:
        self.assertEqual(found("### 4. Push 1: Map It"), [])
        self.assertEqual(found("- [§4 Push 1: Map It](#4-push-1-map-it): the map;"), [])
        self.assertEqual(found('```mermaid\n    P1["§4 Push 1: Map It<br/><br/>Text"]\n```'), [])

    def test_flags_a_short_or_wrong_label(self) -> None:
        self.assertEqual(len(found('```mermaid\n    P1["§4 Push 1: Map<br/>Text"]\n```')), 1)
        self.assertEqual(len(found("[§4 Push 1: Map It Now](#x)")), 1)
        self.assertEqual(len(found("- **Push 1:** the map")), 1)

    def test_a_colon_that_ends_the_line_is_prose_not_a_label(self) -> None:
        self.assertEqual(found("the landscape mapped in Push 1 (*Map It*):"), [])
        new, n = fix_text(FILE, "the landscape mapped in Push 1:\n", NAMES)
        self.assertEqual((new, n), ("the landscape mapped in Push 1 (*Map It*):\n", 1))

    def test_ignores_other_uses(self) -> None:
        self.assertEqual(found("All five pushes run; every later push waits."), [])
        self.assertEqual(found("the overflow would push 2 receivers over"), [])
        self.assertEqual(found("See `Push 1` and [the map](#4-push-1-map-it)."), [])
        self.assertEqual(scan_text("doc_architecture.md", "Push 1 moved.", NAMES), [])

    def test_fix_inserts_the_name_and_is_idempotent(self) -> None:
        text = "- **Push 1** and Push 2 run.\n* Push 3 runs.\n*In plain terms: Push 4 moves.*\n"
        new, n = fix_text(FILE, text, NAMES)
        self.assertEqual(n, 4)
        self.assertEqual(
            new,
            "- **Push 1** (*Map It*) and Push 2 (*Bridge It*) run.\n* Push 3 (*Build It*) runs.\n"
            "*In plain terms: Push 4 (Move It) moves.*\n",
        )
        self.assertEqual(found(new), [])
        self.assertEqual(fix_text(FILE, new, NAMES), (new, 0))

    def test_fix_leaves_groups_and_wrong_names(self) -> None:
        text = "Pushes 1 and 2 and Push 3 (building) apply.\n"
        self.assertEqual(fix_text(FILE, text, NAMES), (text, 0))

    def test_source_names_reports_gaps_and_duplicates(self) -> None:
        names, problems = source_names("### 4. Push 1: A\n### 5. Push 1: B\n### 6. Push 7: C\n")
        self.assertEqual(names, {1: "A"})
        self.assertEqual(len(problems), 6)

    def test_live_source_names_all_five(self) -> None:
        names, problems = source_names((ROOT / SOURCE_FILE).read_text(encoding="utf-8"))
        self.assertEqual((sorted(names), problems), ([1, 2, 3, 4, 5], []))


if __name__ == "__main__":
    unittest.main()
