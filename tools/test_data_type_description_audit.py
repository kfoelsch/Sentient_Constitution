#!/usr/bin/env python3
"""Regression tests for known pre-migration descriptions and valid overlaps."""
import unittest
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from data_type_description_audit import canonical_subtypes, canonical_types, diagram_findings, findings, inventory_findings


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
            (root / 'subcore_04.010_data_types.md').write_text('#### 12.1 Type I: Personal Data\n')
            (root / 'z_corpus_systems').mkdir()
            (root / 'z_corpus_systems' / 'cs_04.305_information_types_and_handling.md').write_text('Personal content is typed H, I, or N.\n')
            result = subprocess.run([sys.executable, str(Path(__file__).with_name('data_type_description_audit.py')), '--root', str(root)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('core_01.000_constitutional_map.md:1:', result.stdout)
            self.assertIn('z_corpus_systems/cs_04.305_information_types_and_handling.md:1:', result.stdout)

    def test_canonical_headings_and_declared_inventory(self):
        canonical = canonical_types('#### 12.1 Type E: Emergency\n#### 12.2 Type K: Key\n')
        self.assertEqual(canonical, {'E', 'K'})
        text = 'one or more of two types:\n\n- Emergency (**Type E**).\n- Identity (**Type K**).\n'
        self.assertEqual(inventory_findings(text, canonical), [])

    def test_stale_count_missing_and_duplicate_types(self):
        text = 'one or more of two types:\n\n- Emergency (**Type E**).\n- Again (**Type E**).\n'
        result = inventory_findings(text, {'E', 'K', 'I'})
        self.assertEqual(len(result), 2)
        self.assertIn('canonical source has 3', result[0][1])
        self.assertIn("missing=['I', 'K']", result[1][1])
        self.assertIn("duplicates=['E']", result[1][1])

    def test_all_data_types_phrase_and_missing_labels(self):
        text = 'All two data types:\n\n- First category.\n- Second category.\n'
        result = inventory_findings(text, {'E', 'K'})
        self.assertEqual(len(result), 1)
        self.assertIn("missing=['E', 'K']", result[0][1])

    def test_partial_contextual_list_is_not_exhaustive(self):
        self.assertEqual(inventory_findings('Privacy includes Type I and Type K.', {'E', 'I', 'K'}), [])

    def test_complete_diagram_includes_type_and_subtypes(self):
        canonical = '#### 12.1 Type E: Emergency\n#### 12.2 Type K: Key\n- **Public K** — open\n- **Private K** — restricted\n'
        types, subtypes = canonical_types(canonical), canonical_subtypes(canonical)
        chart = '```mermaid\nflowchart TB\nsubgraph TypeGrid[" "]\nE["Type E"]\nKP["Public K"]\nKV["Private K"]\nend\n```\n'
        self.assertEqual(diagram_findings(chart, types, subtypes), [])
        missing_type = chart.replace('E["Type E"]\n', '')
        self.assertIn("missing=['E']", diagram_findings(missing_type, types, subtypes)[0][1])
        missing_subtype = chart.replace('KV["Private K"]\n', '')
        self.assertIn("('Private', 'K')", diagram_findings(missing_subtype, types, subtypes)[0][1])

    def test_partial_diagram_is_not_a_type_grid(self):
        chart = '```mermaid\nflowchart TB\nE["Type E"]\n```\n'
        self.assertEqual(diagram_findings(chart, {'E', 'K'}, {('Public', 'K')}), [])

    def test_type_outside_grid_cannot_fill_missing_type(self):
        chart = '```mermaid\nflowchart TB\nE["Type E"]\nsubgraph TypeGrid[" "]\nK["Type K"]\nend\n```\n'
        result = diagram_findings(chart, {'E', 'K'}, set())
        self.assertIn("missing=['E']", result[0][1])

    def test_guide_diagram_is_scanned_by_command(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'subcore_04.010_data_types.md').write_text('#### 12.1 Type E: Emergency\n#### 12.2 Type K: Key\n- **Public K** — open\n- **Private K** — restricted\n')
            (root / 'guides').mkdir()
            (root / 'guides' / 'overview.md').write_text('```mermaid\nsubgraph TypeGrid[" "]\nE["Type E"]\nKP["Public K"]\nend\n```\n')
            result = subprocess.run([sys.executable, str(Path(__file__).with_name('data_type_description_audit.py')), '--root', str(root)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('guides/overview.md:2:', result.stdout)
            self.assertIn("('Private', 'K')", result.stdout)

    def test_unclosed_grid_is_reported(self):
        chart = '```mermaid\nsubgraph TypeGrid[" "]\nE["Type E"]\n```\n'
        self.assertIn('unterminated', diagram_findings(chart, {'E'}, set())[0][1])

    def test_invalid_canonical_inventory_is_rejected(self):
        with self.assertRaises(ValueError):
            canonical_types('#### 12.1 Type I: One\n#### 12.2 Type I: Two\n')
        with self.assertRaises(ValueError):
            canonical_types('No canonical headings')

    def test_line_numbers_are_reported(self):
        self.assertEqual(findings('line one\nType I: Identity and Attribution Data'), [(2, 'retired Type I title')])


if __name__ == '__main__':
    unittest.main()
