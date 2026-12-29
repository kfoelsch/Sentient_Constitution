#!/usr/bin/env python3
"""Unit tests for tools/plain_language_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import plain_language_audit as audit  # noqa: E402


class PlainLanguageAuditTest(unittest.TestCase):
    def test_should_exclude_filters_generated_and_log_paths(self) -> None:
        self.assertTrue(audit.should_exclude(pathlib.PurePath("archive/old.md")))
        self.assertTrue(audit.should_exclude(pathlib.PurePath("evidence/2026-12-29/r.md")))
        self.assertTrue(audit.should_exclude(pathlib.PurePath("project/MEMLOG.md")))
        self.assertFalse(audit.should_exclude(pathlib.PurePath("README.md")))
        self.assertFalse(audit.should_exclude(pathlib.PurePath("core_01.000_constitutional_map.md")))

    def test_scan_phrase_rules_flags_jargon_and_ignores_fences_and_code(self) -> None:
        clean = "Uses `extended narrative context` in code.\n```\nextended narrative context\n```\n"
        self.assertEqual(audit.scan_phrase_rules("doc.md", clean), [])

        bad = "This note gives extended narrative context for readers.\n"
        findings = audit.scan_phrase_rules("doc.md", bad)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].line, 1)

    def test_scan_dense_guidance_sentences(self) -> None:
        plain = "Read Chapter Two for the main values and principles.\n"
        self.assertEqual(
            audit.scan_dense_guidance_sentences(
                "doc.md", plain, dense_sentence_words=12, dense_abstract_terms=4
            ),
            [],
        )
        dense = (
            "Read this non-operative explanatory orientation guidance for interpretive "
            "architecture allocation and extended narrative framing across the corpus.\n"
        )
        findings = audit.scan_dense_guidance_sentences(
            "doc.md", dense, dense_sentence_words=12, dense_abstract_terms=4
        )
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].rule, "dense-guidance-sentence")


if __name__ == "__main__":
    unittest.main()
