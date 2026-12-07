#!/usr/bin/env python3
"""Tests for CITE-TITLE-ECHO-01 (parenthetical cite title echoed by trailing prose)."""

from __future__ import annotations

import unittest

from cite_title_echo_audit import scan_text


def lines(text: str) -> list[int]:
    return [f.line for f in scan_text("core_04.020_rights_part_d.md", text)]


class CiteTitleEchoTests(unittest.TestCase):
    def test_exact_echo_fails(self):
        text = (
            "They are also subject to **Chapter Two §19.5** "
            "(*Contingent Claims, Games of Chance, and Event-Contract Markets*) "
            "on contingent claims, games of chance, and event-contract markets.\n"
        )
        self.assertEqual(lines(text), [1])

    def test_plural_stemmed_echo_fails(self):
        text = (
            "- [Article XIII-D](core_04.015_rights_part_c.md) "
            "(*Practice Licenses and Practice Clearances*) "
            "for practice license and practice clearance;\n"
        )
        self.assertEqual(lines(text), [1])

    def test_narrowing_multi_topic_document_passes(self):
        text = (
            "- **Read with** — **CI-16.205** "
            "(*Procedure integrity, contestability, and secondary review*) "
            "for secondary review.\n"
        )
        self.assertEqual(lines(text), [])

    def test_distinct_qualifier_passes(self):
        text = (
            "- [Article XVI-B](core_04.015_rights_part_c.md) "
            "(*Conflicts of Interest, Gifts, and Benefits*) "
            "for post-service and prospective-role conflicts.\n"
        )
        self.assertEqual(lines(text), [])


if __name__ == "__main__":
    unittest.main()
