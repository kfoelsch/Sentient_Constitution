#!/usr/bin/env python3
"""Unit tests for tools/generate_dependency_map.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_dependency_map as gen  # noqa: E402


class GenerateDependencyMapTest(unittest.TestCase):
    def test_node_id_files_for_prefixes_and_render(self) -> None:
        self.assertEqual(gen.node_id("core_00.000_preamble.md"), "core_00_000_preamble_md")
        ch0 = gen.files_for_prefixes(("core_00.",))
        self.assertEqual(ch0, ["core_00.000_preamble.md"])

        mmd = gen.render(TOOLS_DIR.parent)
        self.assertIn("graph TB", mmd)
        self.assertIn('subgraph Core["Core constitutional files"]', mmd)
        self.assertIn('subgraph AdoptedImplementation["Adopted implementation texts"]', mmd)
        self.assertIn("Core --> AdoptedImplementation", mmd)


if __name__ == "__main__":
    unittest.main()
