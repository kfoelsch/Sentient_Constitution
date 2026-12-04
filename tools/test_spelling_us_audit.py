#!/usr/bin/env python3
"""Tests for SPELLING-US-01 (retired and older British spellings)."""

from __future__ import annotations

import unittest

from spelling_us_audit import scan_text


class SpellingUsTests(unittest.TestCase):
    def words(self, text: str, blocked: bool) -> list[str]:
        return [f.word for f in scan_text("core_x.md", text) if f.blocked is blocked]

    def test_blocked_word_in_text_heading_link_and_id(self) -> None:
        for line in ("A licence is.", "## Practice Licences", "[x](a.md#practice-licence-b)", '<a id="a-licence"></a>', "`licence`"):
            self.assertEqual(len(self.words(line, True)), 1, line)

    def test_every_swept_word_is_blocked(self) -> None:
        for w in ("cancelled", "centre", "defences", "labelling", "labour", "ageing", "favourable", "neighbours"):
            self.assertEqual(self.words(f"The {w} here.", True), [w])
        self.assertEqual(scan_text("core_x.md", "canceled cancellation center defense labeled labor aging favor neighbor."), [])

    def test_american_and_lookalike_words_pass(self) -> None:
        self.assertEqual(scan_text("core_x.md", "A license, licensed, licensing; licentious; program; labor; analyses; promise; exercise."), [])

    def test_watched_words_are_advisory_and_prose_only(self) -> None:
        self.assertEqual(self.words("Programme and behaviour.", False), ["Programme", "behaviour"])
        self.assertEqual(self.words("[x](a.md#programme) `behaviour`", False), [])
        self.assertEqual(self.words("Programme.", True), [])
        self.assertEqual(self.words("organised recognise authorisation", False), ["organised", "recognise", "authorisation"])

    def test_marker_fence_and_move_log_are_skipped(self) -> None:
        self.assertEqual(scan_text("core_x.md", "The *Open Government Licence* <!-- spelling-us: keep -->"), [])
        self.assertEqual(scan_text("core_x.md", "```\nlicence\n```"), [])
        self.assertEqual(scan_text("doc_architecture.md", "licence"), [])


if __name__ == "__main__":
    unittest.main()
