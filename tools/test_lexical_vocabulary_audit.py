#!/usr/bin/env python3
"""Unit tests for tools/lexical_vocabulary_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import lexical_vocabulary_audit as audit  # noqa: E402


class LexicalVocabularyAuditTest(unittest.TestCase):
    def test_scope_helpers_exempt_dated_records_and_memlog(self) -> None:
        self.assertTrue(audit._in_instrument_scope("core_05.000_charters.md"))
        self.assertFalse(audit._in_instrument_scope("project/MEMLOG.md"))
        self.assertFalse(audit._in_instrument_scope("project/notes_2026-10-19.md"))
        self.assertTrue(audit._in_bullet_scope("subcore_08.010_sample.md"))
        self.assertFalse(audit._in_bullet_scope("README.md"))

    def test_scan_avoid_minima_and_seriously_ignore_fences(self) -> None:
        clean = "Clean prose.\n```\nminima seriously\n```\n"
        self.assertEqual(audit.scan_avoid_minima("core_01.000.md", clean), [])
        self.assertEqual(audit.scan_avoid_seriously("core_01.000.md", clean), [])

        bad = "The floor sets strict minima and seriously limits risk.\n"
        self.assertEqual(len(audit.scan_avoid_minima("core_01.000.md", bad)), 1)
        self.assertEqual(len(audit.scan_avoid_seriously("core_01.000.md", bad)), 1)

    def test_scan_avoid_competent_forum_court_and_tribunal_allowlist(self) -> None:
        self.assertEqual(
            audit.scan_avoid_competent_forum("core_15.000.md", "A forum with jurisdiction.\n"),
            [],
        )
        self.assertEqual(
            len(audit.scan_avoid_competent_forum("core_15.000.md", "A competent forum decides.\n")),
            1,
        )
        self.assertEqual(
            len(audit.scan_avoid_court_family("core_15.000.md", "Appeal to the court.\n")),
            1,
        )
        self.assertEqual(
            audit.scan_avoid_tribunal_family("core_15.000.md", "An international tribunal may sit.\n"),
            [],
        )
        self.assertEqual(
            len(audit.scan_avoid_tribunal_family("core_15.000.md", "The tribunal decides.\n")),
            1,
        )


if __name__ == "__main__":
    unittest.main()
