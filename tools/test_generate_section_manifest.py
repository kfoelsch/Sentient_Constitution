#!/usr/bin/env python3
"""Unit tests for tools/generate_section_manifest.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_section_manifest as gen  # noqa: E402


class GenerateSectionManifestTest(unittest.TestCase):
    def test_pick_section_anchor_prefers_canonical_over_legacy(self) -> None:
        self.assertIsNone(gen.pick_section_anchor([]))
        self.assertEqual(gen.pick_section_anchor(["#a", "#b"]), "#b")
        self.assertEqual(
            gen.pick_section_anchor(["#measuring-flourishing", "#legacy-alias"]),
            "#measuring-flourishing",
        )

    def test_manifest_for_computes_nested_ranges_and_anchors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "doc.md"
            p.write_text(
                '<a id="top"></a>\n'
                "# Chapter\n"
                "Intro.\n"
                "## Section One\n"
                '<a id="sec-one-after"></a>\n'
                "Body.\n"
                "### Sub\n"
                "Sub body.\n"
                "## Section Two\n"
                "End.\n",
                encoding="utf-8",
            )
            m = gen.manifest_for(p)
            self.assertEqual(m["total_lines"], 10)
            self.assertEqual(
                [(s["header"], s["level"], s["line_start"], s["line_end"], s["anchor"]) for s in m["sections"]],
                [
                    ("Chapter", 1, 2, 10, "#top"),
                    ("Section One", 2, 4, 8, "#sec-one-after"),
                    ("Sub", 3, 7, 8, None),
                    ("Section Two", 2, 9, 10, None),
                ],
            )


if __name__ == "__main__":
    unittest.main()
