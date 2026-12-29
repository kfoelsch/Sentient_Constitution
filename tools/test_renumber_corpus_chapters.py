#!/usr/bin/env python3
"""Unit tests for tools/renumber_corpus_chapters.py."""

from __future__ import annotations

import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import renumber_corpus_chapters as rcc  # noqa: E402


class RenumberCorpusChaptersTests(unittest.TestCase):
    def test_renumber_chapter_references_consolidates_without_cascading(self) -> None:
        self.assertEqual(rcc.renumber_chapter_references("Chapter Six stays."), "Chapter Six stays.")
        self.assertEqual(rcc.renumber_chapter_references("Chapter Nine"), "Chapter Eight")
        self.assertEqual(rcc.renumber_chapter_references("Chapter 11"), "Chapter Nine")
        self.assertEqual(rcc.renumber_chapter_references("Chapter Twenty-Eight"), "Chapter Twenty-Two")
        self.assertEqual(rcc.renumber_chapter_references("Chapters Eight through Ten"), "Chapter Eight")
        self.assertEqual(
            rcc.renumber_chapter_references("Chapters Eight through Twelve"),
            "Chapters Eight through Nine",
        )
        self.assertEqual(
            rcc.renumber_chapter_references("Chapters Eleven or Fourteen"),
            "Chapters Nine or Ten",
        )
        self.assertEqual(
            rcc.renumber_chapter_references("Chapters Eight, Nine, and Eleven"),
            "Chapters Eight and Nine",
        )

    def test_id_map_separates_unique_and_shared_legacy_ids(self) -> None:
        reg = {
            "chapters": [
                {"layer": "CORE", "original_file": "core_01.md", "destination_file": "core_01.000.md", "display_id": "CORE-1"},
                {
                    "layer": "CJS",
                    "original_file": "old_a.md",
                    "destination_file": "new_a.md",
                    "display_id": "CJS-8.005",
                    "legacy_chapter_ids": ["CJS-1", "CJS-9"],
                    "legacy_section_ids": ["CJS-1.1"],
                },
                {
                    "layer": "CJS",
                    "original_file": "old_b.md",
                    "destination_file": "new_b.md",
                    "display_id": "CJS-8.010",
                    "legacy_chapter_ids": ["CJS-9"],
                },
            ]
        }
        unique, shared = rcc.id_map(reg)
        self.assertEqual(unique["CJS-1"], "CJS-8.005")
        self.assertEqual(unique["CJS-1.1"], "CJS-8.005 §1")
        self.assertEqual(shared["CJS-9"], ["CJS-8.005", "CJS-8.010"])

    def test_heading_slugs_rewrite_headings_and_anchor_maps(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            src = root / "old_a.md"
            src.write_text(
                '# CJS-1 Overview\n<a id="legacy-sec"></a>\n## CJS-1.2 Rules\n## CJS-1.2 Rules\n',
                encoding="utf-8",
            )
            slugs = rcc.heading_slugs(src.read_text(encoding="utf-8"))
            self.assertEqual(slugs[1], "cjs-1-overview")
            self.assertEqual(slugs[3], "cjs-12-rules")
            self.assertEqual(slugs[4], "cjs-12-rules-1")

            row = {
                "layer": "CJS",
                "original_file": "old_a.md",
                "destination_file": "new_a.md",
                "display_id": "CJS-8.005",
                "legacy_chapter_ids": ["CJS-1"],
                "core_home": "Chapter Eight",
                "title": "Overview",
            }
            manifest = {
                "old_a.md": {
                    "sections": [
                        {"line_start": 1, "header": "CJS-1 Overview"},
                        {"line_start": 3, "header": "CJS-1.2 Rules"},
                    ]
                }
            }
            rewritten = rcc.rewrite_headings(src.read_text(encoding="utf-8"), row, manifest)
            self.assertIn("# CJS-8.005 Overview", rewritten)
            self.assertIn("## CJS-8.005 §2 Rules", rewritten)

            amap = rcc.anchor_maps(root, {"chapters": [row]}, manifest)
            self.assertEqual(amap["old_a.md"]["cjs-1-overview"], "cjs-8005-overview")
            self.assertEqual(amap["old_a.md"]["legacy-sec"], "cjs-8005-2-rules")

    def test_rename_files_add_core_home_and_verify_tree(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            (root / "tools/architecture").mkdir(parents=True)
            (root / "ai_corpus/indexes").mkdir(parents=True)
            (root / "old_a.md").write_text("# Old A\nBody.\n", encoding="utf-8")
            reg = {
                "chapters": [
                    {
                        "layer": "CJS",
                        "original_file": "old_a.md",
                        "destination_file": "new_a.md",
                        "display_id": "CJS-8.005",
                        "legacy_chapter_ids": ["CJS-1"],
                        "core_home": "Chapter Eight",
                        "title": "New A",
                    }
                ]
            }
            (root / rcc.REG).write_text(json.dumps(reg), encoding="utf-8")
            (root / rcc.MANIFEST).write_text(json.dumps({"files": {}}), encoding="utf-8")

            rcc.rename_files(root, reg, "preflight")
            rcc.rename_files(root, reg, "forward")
            self.assertFalse((root / "old_a.md").exists())
            self.assertTrue((root / "new_a.md").is_file())

            rcc.add_core_home_lines(root, reg)
            rcc.add_core_home_lines(root, reg)  # idempotent
            text = (root / "new_a.md").read_text(encoding="utf-8")
            self.assertEqual(text.count("Core home: Chapter Eight"), 1)

            # Historical doc_architecture.md may mention legacy ids without failing verify_tree.
            (root / "doc_architecture.md").write_text("Historical CJS-1 and old_a.md\n", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(rcc.verify_tree(root, reg), 0)

            # Stale legacy id or unresolved placeholder in an operative file fails verify_tree.
            (root / "guide.md").write_text("See CJS-1 and ⟦CHID:0⟧.\n", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(rcc.verify_tree(root, reg), 1)
            self.assertIn("unresolved placeholder", buf.getvalue())
            self.assertIn("stale legacy id CJS-1", buf.getvalue())

            # --report runs read-only and exits 0.
            buf = io.StringIO()
            with mock.patch.object(
                sys, "argv", ["renumber_corpus_chapters.py", "--report", "--root", str(root)]
            ), contextlib.redirect_stdout(buf):
                self.assertEqual(rcc.main(), 0)
            self.assertIn("registry: 1 rows", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
