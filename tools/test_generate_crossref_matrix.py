#!/usr/bin/env python3
"""Unit tests for tools/generate_crossref_matrix.py."""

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

import crossref_matrix_format as fmt  # noqa: E402
import generate_crossref_matrix as gen  # noqa: E402


class GenerateCrossrefMatrixTest(unittest.TestCase):
    def test_main_builds_valid_interned_crossref_matrix(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            a = root / "core_00.000_preamble.md"
            b = root / "core_01.000_constitutional_map.md"
            a.write_text(
                "See [Map](core_01.000_constitutional_map.md#s1), "
                "[Map2](core_01.000_constitutional_map.md#s2), and [Out](outside.md#x).\n",
                encoding="utf-8",
            )
            b.write_text("Back to [Preamble](core_00.000_preamble.md).\n", encoding="utf-8")

            argv = ["generate_crossref_matrix.py", "--root", str(root), "--output", "out.json"]
            with mock.patch.object(sys, "argv", argv), mock.patch.object(
                gen, "source_markdown_files", return_value=[a, b]
            ):
                with contextlib.redirect_stdout(io.StringIO()):
                    rc = gen.main()
            self.assertEqual(rc, 0)
            payload = json.loads((root / "out.json").read_text(encoding="utf-8"))
            self.assertEqual(fmt.validation_errors(payload), [])
            graph = fmt.expand_graph(payload)
            self.assertEqual(len(graph["nodes"]), 2)
            by_src = {e["source"]: e["targets"] for e in graph["edges"]}
            self.assertEqual(
                by_src["core_00.000_preamble.md"],
                [{"file": "core_01.000_constitutional_map.md", "count": 2, "anchors": ["#s1", "#s2"]}],
            )
            self.assertEqual(
                by_src["core_01.000_constitutional_map.md"],
                [{"file": "core_00.000_preamble.md", "count": 1, "anchors": []}],
            )


if __name__ == "__main__":
    unittest.main()
