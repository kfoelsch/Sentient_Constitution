#!/usr/bin/env python3
"""Unit tests for tools/corpus_paths.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import corpus_paths as cp  # noqa: E402


class CorpusPathsTest(unittest.TestCase):
    def test_is_numbered_subcore(self) -> None:
        self.assertTrue(cp.is_numbered_subcore("subcore_08.010_system_classification.md"))
        self.assertTrue(cp.is_numbered_subcore(f"{cp.OFFICES_DIR}/subcore_07.finance_tax.md"))
        self.assertFalse(cp.is_numbered_subcore("core_01.000_constitutional_map.md"))
        self.assertFalse(cp.is_numbered_subcore("project/subcore_draft.md"))

    def test_missing_corpus_families_and_discover_corpus_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            missing = cp.missing_corpus_families(root)
            self.assertEqual(len(missing), len(cp.ADOPTED_IMPLEMENTATION_SUBDIRS) + 2)

            for folder in (*cp.ADOPTED_IMPLEMENTATION_SUBDIRS, cp.DEFINITIONS_DIR):
                d = root / folder
                d.mkdir(parents=True, exist_ok=True)
                (d / "sample.md").write_text("# Sample\n", encoding="utf-8")
            offices = root / cp.OFFICES_DIR
            offices.mkdir(parents=True, exist_ok=True)
            (offices / "subcore_07.sample.md").write_text("# Office\n", encoding="utf-8")

            self.assertEqual(cp.missing_corpus_families(root), [])
            discovered = {p.relative_to(root).as_posix() for p in cp.discover_corpus_paths(root)}
            self.assertIn(f"{cp.OFFICES_DIR}/subcore_07.sample.md", discovered)
            self.assertIn(f"{cp.DEFINITIONS_DIR}/sample.md", discovered)

    def test_rebase_relative_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            src_dir = root / "z_subcore_definitions"
            out_dir = root / "doc_architecture" / "generated"
            src_dir.mkdir(parents=True)
            out_dir.mkdir(parents=True)
            text = (
                "See [Core](../core_01.000_constitutional_map.md#s1), "
                "[Local](#frag), and [Web](https://example.org)."
            )
            rebased = cp.rebase_relative_links(text, src_dir, out_dir)
            self.assertIn("[Core](../../core_01.000_constitutional_map.md#s1)", rebased)
            self.assertIn("[Local](#frag)", rebased)
            self.assertIn("[Web](https://example.org)", rebased)


if __name__ == "__main__":
    unittest.main()
