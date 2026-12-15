import json
from pathlib import Path
import tempfile
import unittest

from translation_destination_links import inventory


class DestinationLinkTests(unittest.TestCase):
    def test_routes_and_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry = root / 'tools/architecture/chapter_numbers.json'
            registry.parent.mkdir(parents=True)
            registry.write_text(json.dumps({'chapters': [
                {'original_file': 'old.md', 'destination_file': 'new.md'}
            ]}))
            (root / 'new.md').write_text('<a id="proof"></a>\n### Proof\n')
            drafts = root / 'drafts'
            drafts.mkdir()
            (drafts / 'id__source.md').write_text(
                '[a](../../new.md#proof) [b](old.md#proof) '
                '[c](new.md#missing) [d](missing.md) [e](#local)'
            )
            rows = {r['original']: r for r in inventory(root, drafts)}
            self.assertEqual(rows['../../new.md#proof']['status'], 'verified-english')
            self.assertEqual(rows['old.md#proof']['destination_href'], '../../new.md#proof')
            self.assertEqual(rows['new.md#missing']['status'], 'fragment-review')
            self.assertEqual(rows['missing.md']['status'], 'unresolved')
            self.assertNotIn('#local', rows)

    def test_ambiguous_registry_is_not_guessed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry = root / 'tools/architecture/chapter_numbers.json'
            registry.parent.mkdir(parents=True)
            registry.write_text(json.dumps({'chapters': [
                {'original_file': 'old.md', 'destination_file': 'a.md'},
                {'original_file': 'old.md', 'destination_file': 'b.md'}
            ]}))
            for name in ('a.md', 'b.md'):
                (root / name).write_text('# Title')
            drafts = root / 'drafts'
            drafts.mkdir()
            (drafts / 'id__source.md').write_text('[a](old.md)')
            self.assertEqual(list(inventory(root, drafts))[0]['status'], 'unresolved')


if __name__ == '__main__':
    unittest.main()
