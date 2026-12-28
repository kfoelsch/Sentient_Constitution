#!/usr/bin/env python3
"""Regression tests for translation status reporting."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from translation_remap import sections
from translation_status_report import collect, render_markdown, render_text


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class TranslationStatusTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "core_01.000_example.md"
        self.source.write_text('<a id="one"></a>\n# One\nFirst text.\n'
                               '<a id="two"></a>\n## Two\nSecond text.\n')
        self.batch = self.root / "project/translation_drafts/batch"
        self.batch.mkdir(parents=True)
        self.coverage = self.batch / "coverage.json"
        self.data = {"source_file": self.source.name, "source_file_sha256": digest(self.source),
                     "sections": {}}
        for head in sections(self.source.name, self.source.read_text()):
            draft = self.batch / (head.anchor + ".md")
            draft.write_text("Translated " + head.title)
            self.data["sections"][head.anchor] = {
                "source_anchor": "#" + head.anchor, "source_section_sha256": head.digest,
                "locales": {"ar": {"status": "drafted_unreviewed", "draft": draft.name,
                                   "draft_sha256": digest(draft)}}}
        self.save()

    def save(self):
        self.coverage.write_text(json.dumps(self.data))

    def report(self):
        return collect(self.root, ["ar", "fr"])

    def test_complete_partial_and_missing_languages(self):
        data = self.report()
        row = data["rows"][0]
        self.assertEqual(row["status"], "partial")
        self.assertEqual(row["counts"], {"full": 2, "missing": 2})
        self.assertIn("Arabic (ar)", render_markdown(data))
        self.assertIn("2/4", render_text(data, data["rows"]))

    def test_changed_heading_is_stale_but_unchanged_heading_counts(self):
        self.source.write_text(self.source.read_text().replace("First text.", "Changed text."))
        row = self.report()["rows"][0]
        self.assertTrue(row["pin_changed"])
        self.assertEqual(row["counts"]["stale"], 1)
        self.assertEqual(row["counts"]["full"], 1)

    def test_missing_or_changed_draft_is_invalid(self):
        (self.batch / "one.md").write_text("Changed translation")
        (self.batch / "two.md").unlink()
        data = self.report()
        self.assertEqual(data["rows"][0]["counts"]["invalid"], 2)
        self.assertEqual(len(data["issues"]), 2)

    def test_repo_relative_draft_and_duplicate_coverage(self):
        for name in ("one", "two"):
            record = self.data["sections"][name]["locales"]["ar"]
            record["draft"] = (self.batch / (name + ".md")).relative_to(self.root).as_posix()
        self.save()
        other = self.batch.parent / "other"
        other.mkdir()
        (other / "coverage.json").write_text(json.dumps(self.data))
        data = self.report()
        self.assertEqual(data["rows"][0]["counts"]["duplicate"], 2)
        self.assertEqual(len(data["issues"]), 2)

    def test_partial_and_untracked(self):
        self.data["sections"]["one"]["locales"]["ar"]["status"] = "drafted_partial_unreviewed"
        self.save()
        self.assertEqual(self.report()["rows"][0]["counts"]["partial"], 1)
        self.coverage.unlink()
        self.assertEqual(self.report()["rows"][0]["status"], "untracked")

    def test_missing_hash_cannot_validate_missing_file(self):
        record = self.data["sections"]["one"]["locales"]["ar"]
        record.pop("draft_sha256")
        record["draft"] = "absent.md"
        self.save()
        self.assertEqual(self.report()["rows"][0]["counts"]["invalid"], 1)

    def test_office_in_subfolder_remains_visible(self):
        office = self.root / "offices/subcore_07.010_example.md"
        office.parent.mkdir()
        office.write_text('# Office\nText.\n')
        with mock.patch('corpus_paths.OFFICES_DIR', 'offices'):
            rows = self.report()['rows']
        self.assertIn('offices/subcore_07.010_example.md', [row['source'] for row in rows])


if __name__ == "__main__":
    unittest.main()
