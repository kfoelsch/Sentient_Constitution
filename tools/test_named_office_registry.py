"""Title-based Chapter Seven registry entries keep the existing checks strict."""

import unittest
from chapter_number_audit import named_office_problems


class NamedOfficeRegistryTests(unittest.TestCase):
    def setUp(self):
        self.row = {
            "core_home": "07", "machine_number": "07080", "office_category": "finance",
            "office_title": "Public Tax Office", "display_id": "Public Tax Office",
            "destination_file": "z_subcore_offices/subcore_07.finance_tax.md",
        }

    def test_valid_office(self):
        self.assertEqual(named_office_problems(self.row), [])

    def test_hyphenated_office(self):
        row = dict(self.row, office_category="technical",
                   office_title="Public Root-Cause Evaluation Office",
                   display_id="Public Root-Cause Evaluation Office",
                   destination_file="z_subcore_offices/subcore_07.technical_root_cause_evaluation.md")
        self.assertEqual(named_office_problems(row), [])

    def test_rejects_each_invalid_field(self):
        for key, value in (("core_home", "08"), ("machine_number", "08080"), ("office_category", "other"),
                           ("office_title", "Public Tax"), ("display_id", "S7-H"),
                           ("destination_file", "z_subcore_offices/subcore_07.finance_other.md")):
            with self.subTest(key=key):
                self.assertTrue(named_office_problems(dict(self.row, **{key: value})))


if __name__ == "__main__":
    unittest.main()
