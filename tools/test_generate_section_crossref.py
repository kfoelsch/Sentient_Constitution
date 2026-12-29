#!/usr/bin/env python3
"""Unit tests for tools/generate_section_crossref.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_section_crossref as gen  # noqa: E402


class GenerateSectionCrossrefTest(unittest.TestCase):
    def test_innermost_section_picks_deepest_enclosing(self) -> None:
        sections = [
            {"header": "Top", "level": 1, "line_start": 1, "line_end": 10, "anchor": "#top"},
            {"header": "Sub", "level": 2, "line_start": 4, "line_end": 8, "anchor": "#sub"},
        ]
        self.assertEqual(gen.innermost_section(sections, 5)["header"], "Sub")
        self.assertEqual(gen.innermost_section(sections, 9)["header"], "Top")
        self.assertIsNone(gen.innermost_section(sections, 15))

    def test_build_edge_dicts_aggregates_counts_per_section_and_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            a = root / "core_00.000_preamble.md"
            b = root / "core_01.000_constitutional_map.md"
            a.write_text(
                '<a id="s1"></a>\n'
                "## Section One\n"
                "Link [1](core_01.000_constitutional_map.md#x) and [2](core_01.000_constitutional_map.md#x).\n",
                encoding="utf-8",
            )
            b.write_text("# Map\n", encoding="utf-8")

            with mock.patch.object(gen, "source_markdown_files", return_value=[a, b]):
                edges = gen.build_edge_dicts(root)
            self.assertEqual(
                edges,
                [
                    {
                        "source_file": "core_00.000_preamble.md",
                        "source_header": "Section One",
                        "source_anchor": "#s1",
                        "target_file": "core_01.000_constitutional_map.md",
                        "target_anchor": "#x",
                        "count": 2,
                    }
                ],
            )


if __name__ == "__main__":
    unittest.main()
