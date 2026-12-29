#!/usr/bin/env python3
"""Unit tests for tools/chapter_insertion_diff.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import chapter_insertion_diff as cid  # noqa: E402


class ChapterInsertionDiffTests(unittest.TestCase):
    def test_replaces_paths_longest_first_without_chaining(self) -> None:
        line = (
            "See core_07_a_system_alignment_certification_evaluation.md and "
            "core_07_system_alignment_certification.md and "
            "core_08_standing_assessment.md."
        )
        got = cid.forward_insert_chapter_seven(line)
        self.assertEqual(
            got,
            "See subcore_08.020_system_alignment_certification_evaluation.md and "
            "subcore_08.020_system_alignment_certification_evaluation.md and "
            "core_10.000_standing_assessment.md.",
        )

    def test_shifts_chapter_words_and_preserves_case(self) -> None:
        line = "Chapter Six stays; Chapter Seven, chapter nine, and CHAPTER SIXTEEN shift."
        got = cid.forward_insert_chapter_seven(line)
        self.assertEqual(
            got,
            "Chapter Six stays; Chapter Eight, chapter ten, and CHAPTER SEVENTEEN shift.",
        )

    def test_shifts_chapter_ranges_and_numeric_references(self) -> None:
        line = "Chapters Seven through Ten and Chapters Six–Nine; Chapter 6, Chapter 7, Chapter 16, Chapter 17."
        got = cid.forward_insert_chapter_seven(line)
        self.assertEqual(
            got,
            "Chapters Eight through Eleven and Chapters Six–Ten; Chapter 6, Chapter 8, Chapter 17, Chapter 17.",
        )

    def test_shifts_slugs_and_separation_of_duties_references(self) -> None:
        line = (
            "(#chapter-seven) and chapter_ten and "
            "core_02.010_stewardship_capacity_principles.md#102-separation-of-duties "
            "and Chapter Two §10.2 Separation of Duties and "
            "Chapter Two §10.2 *Separation of duties*."
        )
        got = cid.forward_insert_chapter_seven(line)
        self.assertEqual(
            got,
            "(#chapter-eight) and chapter_eleven and "
            "core_06.000_functional_independence_separation_of_duties.md#2-four-seat-constitutional-requirement "
            "and Chapter Five §3 Four-Seat Constitutional Requirement and "
            "Chapter Five §3 *Four-Seat Constitutional Requirement*.",
        )

    def test_is_insertion_only_change_distinguishes_prose_edits(self) -> None:
        old_lines = [
            "See Chapter Seven (core_08_standing_assessment.md).",
            "Unrelated line.",
        ]
        self.assertTrue(
            cid.is_insertion_only_change(
                old_lines,
                "See Chapter Eight (core_10.000_standing_assessment.md).",
            )
        )
        self.assertFalse(
            cid.is_insertion_only_change(
                old_lines,
                "See Chapter Eight (core_10.000_standing_assessment.md) with extra prose.",
            )
        )


if __name__ == "__main__":
    unittest.main()
