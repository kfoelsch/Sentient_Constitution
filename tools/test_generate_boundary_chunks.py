#!/usr/bin/env python3
"""Unit tests for tools/generate_boundary_chunks.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_boundary_chunks as gen  # noqa: E402


class GenerateBoundaryChunksTest(unittest.TestCase):
    def test_chunk_file_respects_details_fences_explicit_anchors_and_omac_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "core_03.md").write_text(
                '<a id="top-anchor"></a>\n'
                "# Chapter Three\n"
                "Intro.\n"
                "<details>\n"
                "## Inside Details\n"
                "</details>\n"
                "```\n"
                "## Inside Fence\n"
                "```\n"
                "## Term One\n"
                "- **What it is**\n"
                "### Heading Inside Open OMAC\n"
                "---\n"
                "## Term Two\n"
                "Final line.\n",
                encoding="utf-8",
            )
            chunks = gen.chunk_file(root, "core_03.md")
            self.assertEqual(
                [(c["heading"], c["anchor"], c["line_start"], c["line_end"]) for c in chunks],
                [
                    ("Chapter Three", "#top-anchor", 2, 9),
                    ("Term One", "#term-one", 10, 13),
                    ("Term Two", "#term-two", 14, 15),
                ],
            )


if __name__ == "__main__":
    unittest.main()
