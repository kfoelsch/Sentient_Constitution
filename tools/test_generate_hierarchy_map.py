#!/usr/bin/env python3
"""Unit tests for tools/generate_hierarchy_map.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_hierarchy_map as gen  # noqa: E402


class GenerateHierarchyMapTest(unittest.TestCase):
    def test_band_of_build_entry_and_render_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            rel = "band_test_unique.md"
            (root / rel).write_text("#### Def.O-I1 Auditability\nBody.\n", encoding="utf-8")
            defn = {
                "term": "Auditability",
                "source_file": rel,
                "anchor": "#auditability",
                "line_start": 1,
                "category": "independent",
                "cluster_membership": None,
            }
            self.assertEqual(gen.band_of(root, defn), "O")
            entry = gen.build_entry(defn, {"terms": {}, "clusters": {}}, root)
            self.assertEqual(entry["tetrad_leg"], "Oversight")
            self.assertEqual(entry["aim_role"], "independent")
            self.assertEqual(entry["ch00_measurement"], ["3.5 Oversight"])

            overridden = gen.build_entry(
                defn,
                {"terms": {"Auditability": {"primary_aim": "Flourishing", "ch00_measurement": "3.5 Oversight"}}, "clusters": {}},
                root,
            )
            self.assertEqual(overridden["primary_aim"], "Flourishing")
            self.assertEqual(overridden["ch00_measurement"], ["3.5 Oversight"])

            md = gen.render_markdown(
                {"generated_at": "2026-12-29T00:00:00Z", "entry_count": 1, "entries": [overridden]}
            )
            self.assertIn("| Auditability | `band_test_unique.md` | independent | Flourishing | Oversight | 3.5 Oversight | — |", md)


if __name__ == "__main__":
    unittest.main()
