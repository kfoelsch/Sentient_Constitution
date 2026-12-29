#!/usr/bin/env python3
"""Unit tests for tools/generate_ch1_principle_definition_map.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_ch1_principle_definition_map as gen  # noqa: E402


class GenerateCh1PrincipleDefinitionMapTest(unittest.TestCase):
    def test_slug_matches_github_heading_slug(self) -> None:
        self.assertEqual(gen.slug("17.7 Duty"), "177-duty")

    def test_anchors_uses_explicit_id_or_heading_slug(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            for name in gen.FILES:
                (root / name).write_text("", encoding="utf-8")
            (root / gen.FILES[0]).write_text(
                '<a id="explicit-id"></a>\n'
                "### 1.1 First Principle\n\n"
                "### 1.2 Second Principle\n",
                encoding="utf-8",
            )
            amap = gen.anchors(root)
            self.assertEqual(amap["1.1"], "explicit-id")
            self.assertEqual(amap["1.2"], "12-second-principle")


if __name__ == "__main__":
    unittest.main()
