#!/usr/bin/env python3
"""Regression tests for known pre-migration descriptions and valid overlaps."""
import unittest
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from data_type_description_audit import findings


class DataTypeDescriptionTests(unittest.TestCase):
    def test_retired_titles_are_detected(self):
        for text in ('Type H: Historical, Relational, Transactional, and Participation Data',
                     'Type I: Identity and Attribution Data'):
            with self.subTest(text=text):
                self.assertEqual(len(findings(text)), 1)

    def test_legacy_unqualified_mappings_are_detected(self):
        for text in ('Personal or internal-state content keeps its **H**, **I**, or **N** handling.',
                     'Personal content is typed **H**, **I**, or **N**.',
                     '**Type H**, **Type I**, **Type N**, and **Type S** data — personal records, identity data, inner states, and investigation material'):
            with self.subTest(text=text):
                self.assertEqual(len(findings(text)), 1)

    def test_current_distinctions_and_overlap_are_not_flagged(self):
        for text in ('Personal data is Type I; non-personal history is Type H.',
                     'Personal data is Type I and may also be Type N.',
                     'Type H, Type I, Type N, and Type S data — non-personal history, personal data, inner states, and investigation material'):
            with self.subTest(text=text):
                self.assertEqual(findings(text), [])

    def test_scans_separate_binding_files(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'core_01.000_constitutional_map.md').write_text('Type I: Identity and Attribution Data\n')
            (root / 'subcore_04.070_data_types.md').write_text('Personal data is Type I.\n')
            (root / 'corpus_systems').mkdir()
            (root / 'corpus_systems' / 'cs_04.305_information_types_and_handling.md').write_text('Personal content is typed H, I, or N.\n')
            result = subprocess.run([sys.executable, str(Path(__file__).with_name('data_type_description_audit.py')), '--root', str(root)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('core_01.000_constitutional_map.md:1:', result.stdout)
            self.assertIn('corpus_systems/cs_04.305_information_types_and_handling.md:1:', result.stdout)

    def test_line_numbers_are_reported(self):
        self.assertEqual(findings('line one\nType I: Identity and Attribution Data'), [(2, 'retired Type I title')])


if __name__ == '__main__':
    unittest.main()
