#!/usr/bin/env python3
"""Unit tests for tools/generate_definition_registry.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_definition_registry as gen  # noqa: E402


class GenerateDefinitionRegistryTest(unittest.TestCase):
    def test_helpers_body_end_category_and_cluster_heading(self) -> None:
        lines = [
            "#### Term A",
            "##### In plain terms: gloss",
            "Body.",
            "##### Child",
            "Child body.",
            "#### Term B",
        ]
        self.assertEqual(gen.body_end(lines, 0, 4), 5)
        self.assertEqual(gen.category_for(gen.CH5_PART_A), "index")
        self.assertEqual(gen.category_for(gen.CH5_BANDS[0]), "constitutional_band")
        self.assertEqual(gen.category_for("other.md"), "unknown")
        self.assertTrue(gen.is_cluster_heading("Def.O1 Transparency"))
        self.assertFalse(gen.is_cluster_heading("Def.O-I1 Auditability"))

    def test_anchor_line_and_principle_layer_entries(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "core_00.000_preamble.md").write_text(
                '<a id="constitutional-tetrad"></a>\nTetrad\n\n\n\n<a id="material-stake"></a>\n',
                encoding="utf-8",
            )
            (root / "core_02.000_values_principles.md").write_text(
                '<a id="two-constitutional-aims"></a>\n'
                '<a id="flourishing"></a>\n'
                '<a id="continuity"></a>\n',
                encoding="utf-8",
            )
            entries = gen.principle_layer_entries(root)
            self.assertEqual(len(entries), 5)
            self.assertEqual(entries[0].term, "Constitutional Tetrad")
            self.assertEqual((entries[0].line_start, entries[0].line_end), (1, 5))
            self.assertTrue(all(e.category == "principle_layer" for e in entries))

            with self.assertRaises(SystemExit):
                gen.anchor_line(root / "core_00.000_preamble.md", "#missing")


if __name__ == "__main__":
    unittest.main()
