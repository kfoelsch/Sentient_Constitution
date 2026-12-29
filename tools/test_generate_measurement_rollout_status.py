#!/usr/bin/env python3
"""Unit tests for tools/generate_measurement_rollout_status.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_measurement_rollout_status as gen  # noqa: E402


class GenerateMeasurementRolloutStatusTest(unittest.TestCase):
    def test_hierarchy_row_and_render(self) -> None:
        hierarchy = {
            "entries": [
                {"term": "SampleTerm", "aim_role": "leaf", "canonical_file": "band.md"}
            ]
        }
        self.assertEqual(gen.hierarchy_row(hierarchy, "SampleTerm")["aim_role"], "leaf")
        self.assertEqual(gen.hierarchy_row(hierarchy, "Missing"), {})

        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "band.md").write_text(
                "#### SampleTerm\n"
                "- **How to measure and assess**\n"
                "  - **Primary measure:** Metric.\n"
                "    **Primary assessment:** Check.\n"
                "- **What must hold**\n"
                "  - **Primary failure:** Breach.\n",
                encoding="utf-8",
            )
            seeds = {
                "terms": {
                    "SampleTerm": {
                        "status": "approved",
                        "tier_depth": "primary_only",
                        "ch00_category": "Flourishing",
                    }
                }
            }
            registry = {
                "definitions": [
                    {"term": "SampleTerm", "source_file": "band.md", "category": "independent"}
                ]
            }
            md = gen.render(root, seeds, registry, hierarchy)
            self.assertIn("Approved progress: **1/1** terms pass tier audit.", md)
            self.assertIn("## Flourishing", md)
            self.assertIn("| SampleTerm | approved | primary_only | leaf | `band.md` | yes | pass |", md)


if __name__ == "__main__":
    unittest.main()
