#!/usr/bin/env python3
"""Tests for tools/corpus_paths.py subcore discovery (TIER-PLACE-01)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

import corpus_paths


class SubcoreScopeTest(unittest.TestCase):
    def test_subcore_files_join_binding_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "subcore_22.100_forum_intake.md").write_text("# x\n", encoding="utf-8")
            (root / "notes_subcore.md").write_text("# y\n", encoding="utf-8")
            self.assertEqual(corpus_paths.subcore_files(root), ["subcore_22.100_forum_intake.md"])
            scope = corpus_paths.binding_corpus_scope(root)
            self.assertIn("subcore_22.100_forum_intake.md", scope)
            self.assertNotIn("notes_subcore.md", scope)
            self.assertLess(scope.index(corpus_paths.CORE_FILES[-1]), scope.index("subcore_22.100_forum_intake.md"))

    def test_no_subcore_files_is_empty(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(corpus_paths.subcore_files(Path(tmp)), [])

    def test_missing_or_empty_families_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(len(corpus_paths.missing_corpus_families(root)), 6)
            for folder in (*corpus_paths.ADOPTED_IMPLEMENTATION_SUBDIRS, corpus_paths.DEFINITIONS_DIR):
                (root / folder).mkdir()
                (root / folder / "sample.md").write_text("# Sample\n", encoding="utf-8")
            (root / "subcore_07.010_sample.md").write_text("# Sample\n", encoding="utf-8")
            self.assertEqual(corpus_paths.missing_corpus_families(root), [])

    def test_numbered_subcore_files_include_a_separate_office_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            offices = root / "offices"
            offices.mkdir()
            (offices / "subcore_07.010_sample.md").write_text("# Sample\n", encoding="utf-8")
            (root / "subcore_08.010_sample.md").write_text("# Sample\n", encoding="utf-8")
            with mock.patch.object(corpus_paths, "OFFICES_DIR", "offices"):
                self.assertEqual(set(corpus_paths.subcore_files(root)), {
                    "offices/subcore_07.010_sample.md", "subcore_08.010_sample.md"})
                self.assertTrue(corpus_paths.is_numbered_subcore("offices/subcore_07.010_sample.md"))
                self.assertFalse(corpus_paths.is_numbered_subcore("other/subcore_07.010_sample.md"))


if __name__ == "__main__":
    unittest.main()
