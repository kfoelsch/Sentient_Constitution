#!/usr/bin/env python3
"""Unit tests for tools/generate_family_map_indexes.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_family_map_indexes as gen  # noqa: E402


class GenerateFamilyMapIndexesTest(unittest.TestCase):
    def test_entry_href_and_render_layer_index(self) -> None:
        layer = {
            "wrapper": "corpus_systems.md",
            "index_heading": "Systems Family Index",
            "groups": [
                {
                    "title": "Core",
                    "entries": [
                        {"id": "CS-1", "label": "CS-1", "file": "z_corpus_systems/cs_01.md"},
                        {
                            "id": "CS-2",
                            "label": "CS-2",
                            "file": "z_corpus_systems/cs_00.md",
                            "anchor": "reserved",
                            "status": "reserved",
                            "note": "Reserved slot.",
                        },
                    ],
                }
            ],
        }
        self.assertEqual(
            gen.entry_href(layer["groups"][0]["entries"][1], "corpus_systems.md"),
            "z_corpus_systems/cs_00.md#reserved",
        )
        md = gen.render_layer_index(layer)
        self.assertIn("## Systems Family Index", md)
        self.assertIn("| CS-1 | [cs_01.md](z_corpus_systems/cs_01.md) |", md)
        self.assertIn("Reserved slot. See [cs_00.md](z_corpus_systems/cs_00.md#reserved).", md)

    def test_patch_region_replaces_markers_and_rejects_missing_markers(self) -> None:
        text = f"Top\n{gen.BEGIN}\nold\n{gen.END}\nBottom\n"
        self.assertEqual(gen.patch_region(text, "new\n"), f"Top\n{gen.BEGIN}\nnew\n{gen.END}\nBottom\n")
        with self.assertRaises(ValueError):
            gen.patch_region("No markers here", "new\n")

    def test_validate_map_reports_missing_files_and_markers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "wrapper.md").write_text("No markers.\n", encoding="utf-8")
            data = {
                "layers": {
                    "cs": {
                        "wrapper": "wrapper.md",
                        "index_heading": "Idx",
                        "groups": [
                            {"title": "G", "entries": [{"id": "CS-1", "label": "CS-1", "file": "missing.md"}]}
                        ],
                    }
                }
            }
            errors = gen.validate_map(root, data)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("missing" in e and gen.BEGIN in e for e in errors))
            self.assertTrue(any("missing file missing.md" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
