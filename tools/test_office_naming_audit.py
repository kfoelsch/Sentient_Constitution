"""Tests for the planned Chapter Seven office naming check."""

import tempfile
import unittest
from pathlib import Path

from office_naming_audit import findings


class OfficeNamingAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.offices = self.root / "z_subcore_offices"
        self.offices.mkdir()

    def add_office(self, name, content="Office text.\n"):
        (self.offices / name).write_text(content, encoding="utf-8")

    def test_accepts_category_name_and_requirements_citation(self):
        self.add_office("subcore_07.finance_tax.md", "Subcore 7-A §3 applies.\n")
        self.assertEqual(findings(self.root), [])

    def test_rejects_unknown_category_and_old_filename(self):
        self.add_office("subcore_07.mystery_tax.md")
        self.add_office("subcore_07.080_public_tax_office.md")
        self.assertEqual(sum("invalid office category" in x for x in findings(self.root)), 2)

    def test_finds_retired_citations_and_anchors_across_corpus(self):
        self.add_office("subcore_07.finance_tax.md")
        (self.root / "core_99.000_test.md").write_text(
            "Subcore 7-H.\n7-AB.\n#subcore-7-h-public-tax-office\n"
            "Subcore 7-A Electoral Office.\n#subcore-7-a-electoral-office\n"
            "subcore_07.010_electoral_office.md\n",
            encoding="utf-8",
        )
        self.assertEqual(sum("retired Chapter Seven" in x for x in findings(self.root)), 6)

    def test_finds_retired_citations_in_catalogs(self):
        self.add_office("subcore_07.finance_tax.md")
        (self.root / "tools").mkdir()
        (self.root / "tools" / "time_reference_registry.json").write_text(
            '{"owner": "Subcore 7-C §4"}\n{"owner": "Subcore 17-A §4"}\n', encoding="utf-8")
        self.assertEqual(sum("retired Chapter Seven" in x for x in findings(self.root)), 1)

    def test_missing_office_directory_is_a_failure(self):
        self.assertTrue(any("no office files" in x for x in findings(self.root)))


if __name__ == "__main__":
    unittest.main()
