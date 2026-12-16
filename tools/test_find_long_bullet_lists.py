#!/usr/bin/env python3
"""Tests for the long-bullet-list review tool."""
import unittest
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from find_long_bullet_lists import find_heavy, find_inline, find_lists, visible_length


class LongBulletListsTests(unittest.TestCase):
    def test_inline_lists_semicolons_and_link_runs(self):
        text = ('- **Out of scope:** one thing; another thing.\n'
                '- an item that ends a list; and\n'
                '- Upstream: [a](x); [b](y)\n'
                '- see [a](x), [b](y), [c](z), and [d](w).\n'
                '- a clause (with; inside) only.\n')
        self.assertEqual(find_inline(text), [(1, 'semicolon'), (4, 'links')])

    def test_heavy_bullets_count_visible_text_only(self):
        link = '[short](https://example.com/' + 'x' * 400 + ')'
        self.assertEqual(visible_length('**Label:** ' + link), len('Label: short'))
        text = '- ' + link + '\n- ' + 'word ' * 80 + '\n```\n- ' + 'y' * 400 + '\n```\n'
        self.assertEqual([n for n, _ in find_heavy(text, 350)], [2])

    def test_siblings_and_nested_lists_are_counted_separately(self):
        text = '# Topic\n- A\n  - one\n  - two\n  - three\n  - four\n  - five\n- B\n- C\n- D\n- E\n'
        runs = find_lists(text)
        self.assertEqual([(r.start, r.count, r.heading) for r in runs], [(2, 5, 'Topic'), (3, 5, 'Topic')])

    def test_blank_lines_and_continuations_do_not_split_list(self):
        text = '- A\n\n  Explanation.\n- B\n- C\n- D\n- E\n'
        self.assertEqual([(r.start, r.count) for r in find_lists(text)], [(1, 5)])

    def test_prose_and_headings_split_lists(self):
        text = '- A\n- B\n- C\n\nText.\n\n- D\n- E\n- F\n\n## Next\n- G\n'
        self.assertEqual(find_lists(text), [])

    def test_fences_and_comments_are_not_bullets(self):
        text = '```\n- a\n- b\n- c\n- d\n- e\n```\n<!--\n- a\n- b\n- c\n- d\n- e\n-->\n'
        self.assertEqual(find_lists(text), [])
        comment_heavy = '<!--\n- ' + 'word ' * 80 + '\n- one; two.\n-->\n'
        self.assertEqual(find_heavy(comment_heavy, 350), [])
        self.assertEqual(find_inline(comment_heavy), [])

    def test_mixed_markers_and_custom_minimum(self):
        self.assertEqual(find_lists('- A\n* B\n+ C\n', 3)[0].count, 3)


    def test_audit_focus_scans_all_and_only_fails_for_focus(self):
        script = Path(__file__).with_name('find_long_bullet_lists.py')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'subcore_01.010_clean.md').write_text('- one\n')
            (root / 'subcore_01.020_long.md').write_text(''.join(f'- item {n}\n' for n in range(5)))
            env = dict(os.environ)
            env.pop('LONG_LIST_FOCUS', None)
            command = [sys.executable, str(script), '--root', str(root), '--audit']
            result = subprocess.run(command + ['--focus', 'subcore_01.010_clean.md'], capture_output=True, text=True, env=env)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('scanned 2 corpus files (1 total findings)', result.stdout)
            result = subprocess.run(command + ['--focus', 'subcore_01.020_long.md'], capture_output=True, text=True, env=env)
            self.assertEqual(result.returncode, 1)
            self.assertIn('subcore_01.020_long.md:1: 5 bullets', result.stdout)
            env['LONG_LIST_FOCUS'] = 'subcore_01.020_long.md'
            self.assertEqual(subprocess.run(command, capture_output=True, text=True, env=env).returncode, 1)
            env.pop('LONG_LIST_FOCUS')
            self.assertEqual(subprocess.run(command + ['--focus', 'missing.md'], capture_output=True, text=True, env=env).returncode, 2)
            self.assertEqual(subprocess.run(command, capture_output=True, text=True, env=env).returncode, 0)


if __name__ == '__main__':
    unittest.main()
