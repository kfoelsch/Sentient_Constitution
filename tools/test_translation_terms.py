#!/usr/bin/env python3
"""Regression tests for the key-term check, and a validity check of the real list."""
import json
from pathlib import Path
import tempfile
import unittest

from translation_remap import sections
from translation_status_report import LOCALES, ROOT
from translation_terms import check, fold, load_terms, pattern, render


class PatternTests(unittest.TestCase):
    def found(self, term, text):
        return bool(pattern(term).search(fold(text)))

    def test_endings_and_letter_variants(self):
        self.assertTrue(self.found("минимальн уров прав", "минимального уровня прав"))
        self.assertTrue(self.found("подотчетност", "подотчётности"))
        self.assertTrue(self.found("إدارة المسؤولة", "الإدارة المسؤولة"))
        self.assertTrue(self.found("تعليق مؤقت", "التعليق المؤقت"))
        self.assertTrue(self.found("ihlal eksen", "İhlal Ekseni"))
        self.assertTrue(self.found("re:第[^。]+?条", "第XXIV-B条"))

    def test_latin_words_start_at_a_word_boundary(self):
        self.assertFalse(self.found("foro", "aforo"))
        self.assertFalse(self.found("foro", "fóro"))


class CheckTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "core_01.000_example.md"
        self.source.write_text("# One\nThe forum decides.\n## Two\nA forum is not a court.\n## Three\nNothing.\n")
        self.batch = self.root / "project/translation_drafts/batch"
        self.batch.mkdir(parents=True)
        self.term = {"term": "forum", "english": "forum", "case_sensitive": False, "meaning": "m",
                     "avoid_ok_if_english_has": "court", "languages": {
                         k: {"use": "foro", "match": ["foro"], "avoid": ["tribunal"], "confirm_first": False,
                             "old_glossary": "", "origin": "new"} for k in LOCALES}}

    def run_check(self, texts):
        data = {"source_file": self.source.name, "sections": {}}
        for head, text in zip(sections(self.source.name, self.source.read_text()), texts):
            (self.batch / f"{head.anchor}.md").write_text(text)
            data["sections"][head.anchor] = {"source_anchor": head.anchor, "source_section_sha256": head.digest,
                                             "locales": {"es": {"status": "drafted_unreviewed", "draft": f"{head.anchor}.md"}}}
        (self.batch / "coverage.json").write_text(json.dumps(data))
        return check(self.root, [self.term])

    def test_counts_use_and_wrong_words(self):
        counts, findings = self.run_check(["El tribunal decide.", "El foro no es un tribunal.", "Nada."])
        self.assertEqual(dict(counts[("forum", "es")]), {"sections": 2, "used": 1, "avoided": 1})
        self.assertEqual([f["section"] for f in findings], ["One"])
        text = render({"status": "Working.", "updated": "2026-12-31", "terms": [self.term]}, counts)
        self.assertIn("| Spanish | 50% | 1 of 2 | 0 |", text)

    def test_draft_of_changed_english_is_not_counted(self):
        self.run_check(["El tribunal decide.", "El foro.", "Nada."])
        self.source.write_text(self.source.read_text().replace("decides", "rules"))
        counts, _ = check(self.root, [self.term])
        self.assertEqual(counts[("forum", "es")]["sections"], 1)


class RealListTests(unittest.TestCase):
    def test_list_is_complete_and_consistent(self):
        data, problems = load_terms(ROOT)
        self.assertEqual(problems, [])
        names = [t["term"] for t in data["terms"]]
        self.assertEqual(len(names), len(set(names)))


if __name__ == "__main__":
    unittest.main()
