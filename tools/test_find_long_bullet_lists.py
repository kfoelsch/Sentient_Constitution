#!/usr/bin/env python3
"""Tests for the long-bullet-list review tool."""
import unittest
from find_long_bullet_lists import find_lists


class LongBulletListsTests(unittest.TestCase):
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

    def test_mixed_markers_and_custom_minimum(self):
        self.assertEqual(find_lists('- A\n* B\n+ C\n', 3)[0].count, 3)


if __name__ == '__main__':
    unittest.main()
