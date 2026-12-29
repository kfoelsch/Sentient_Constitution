#!/usr/bin/env python3
"""Unit tests for tools/generate_pages_corpus_index.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_pages_corpus_index as gen  # noqa: E402


class GeneratePagesCorpusIndexTest(unittest.TestCase):
    def test_first_heading_extracts_clean_title_or_falls_back(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "a.md").write_text('# <span id="x">Title One</span>\n', encoding="utf-8")
            (root / "b.md").write_text("No heading here.\n", encoding="utf-8")
            self.assertEqual(gen.first_heading(root, "a.md"), "Title One")
            self.assertEqual(gen.first_heading(root, "b.md"), "b.md")

    def test_render_emits_edition_and_blob_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "README.md").write_text(
                "| **Corpus edition** | `SC-2026` |\n| **Effective date** | 2026-12-29 |\n",
                encoding="utf-8",
            )
            (root / "core_00.000_preamble.md").write_text("# Preamble\n", encoding="utf-8")
            with mock.patch.object(gen, "CORE_FILES", ("core_00.000_preamble.md",)):
                out = gen.render(root)
            self.assertIn("Corpus edition: `SC-2026` · effective **2026-12-29**", out)
            self.assertIn(f"- [Preamble]({gen.BLOB}core_00.000_preamble.md) — `core_00.000_preamble.md`", out)


if __name__ == "__main__":
    unittest.main()
