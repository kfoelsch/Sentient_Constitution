#!/usr/bin/env python3
"""Tests for PART-D-TOPIC-01."""

from __future__ import annotations

import unittest

from article_topic_cite_audit import scan_text


class ArticleTopicTests(unittest.TestCase):
    def test_stale_number_beside_another_articles_topic_fails(self):
        findings = scan_text("core_04.020_rights_part_d.md", "Article XX owns auditability and independent verification.")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].cited, "XX")
        self.assertEqual(findings[0].owner, "Article XVIII")

    def test_each_new_owner_passes(self):
        text = "\n".join((
            "Article XVIII owns auditability and independent verification.",
            "Article XIX governs lifecycle rollback and reversibility.",
            "Article XX protects info-sphere plurality and replication.",
            "Article XXI protects sandboxed innovation and creative works.",
            "Article XXII limits force and coercion.",
            "Article XXIII limits security, intelligence, and espionage.",
        ))
        self.assertEqual(scan_text("core_04.020_rights_part_d.md", text), [])

    def test_elided_article_number_in_a_list_is_checked(self):
        findings = scan_text("core_04.020_rights_part_d.md", "Articles XVIII and XX cover audit and verification.")
        self.assertEqual([(f.cited, f.owner) for f in findings], [("XX", "Article XVIII")])

    def test_two_articles_with_both_topics_are_legitimate(self):
        text = "Articles XVIII and XX cover audit and info-sphere plurality."
        self.assertEqual(scan_text("core_04.020_rights_part_d.md", text), [])

    def test_subarticle_letter_is_checked_with_its_parent(self):
        findings = scan_text("core_04.020_rights_part_d.md", "Article XX-C governs auditability.")
        self.assertEqual([(f.cited, f.owner) for f in findings], [("XX", "Article XVIII")])


if __name__ == "__main__":
    unittest.main()
