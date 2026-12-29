#!/usr/bin/env python3
"""Unit tests for tools/ch5_cluster_order_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_cluster_order_audit as audit  # noqa: E402


class Ch5ClusterOrderAuditTest(unittest.TestCase):
    def test_collect_topic_group_entries_stops_at_next_group_and_strips_stars(self) -> None:
        lines = [
            "### Group A",
            "Intro paragraph.",
            "#### Def.1 *Alpha Term*",
            "Body.",
            "#### Non-Def Heading",
            "#### Def.2 Beta Term",
            "### Group B",
            "#### Def.3 Gamma Term",
        ]
        line_no, entries = audit.collect_topic_group_entries(
            lines, "### Group A", {"### Group A", "### Group B"}
        )
        self.assertEqual(line_no, 1)
        self.assertEqual(entries, ["Def.1 Alpha Term", "Def.2 Beta Term"])

    def test_collect_topic_group_entries_raises_when_heading_missing(self) -> None:
        with self.assertRaises(ValueError):
            audit.collect_topic_group_entries(["### Other"], "### Missing", {"### Missing"})

    def test_collect_cluster_members_extracts_links_and_skips_notes(self) -> None:
        lines = [
            "#### 3.1 Sample Cluster",
            "",
            "**Cluster members.** This cluster comprises:",
            "",
            "- [Alpha](#alpha) — first member.",
            "  Indented continuation line.",
            "- **Note:** explanatory bullet without link.",
            "- [Beta](#beta) — second member.",
            "",
            "Trailing paragraph.",
        ]
        line_no, members = audit.collect_cluster_members(lines, "#### 3.1 Sample Cluster")
        self.assertEqual(line_no, 3)
        self.assertEqual(members, ["Alpha", "Beta"])

    def test_collect_cluster_members_raises_on_missing_heading_or_block(self) -> None:
        with self.assertRaises(ValueError):
            audit.collect_cluster_members(["#### 3.2 Other"], "#### 3.1 Missing")

        with self.assertRaises(ValueError):
            audit.collect_cluster_members(
                ["#### 3.1 Sample Cluster", "No members block.", "#### 3.2 Next"],
                "#### 3.1 Sample Cluster",
            )

    def test_find_lines_for_heading_locates_across_files(self) -> None:
        all_lines = {
            "band_a.md": ["# Band A", "### Group A"],
            "band_b.md": ["# Band B", "#### 3.1 Cluster X"],
        }
        fname, lines, idx = audit.find_lines_for_heading(all_lines, "#### 3.1 Cluster X")
        self.assertEqual(fname, "band_b.md")
        self.assertEqual(idx, 1)
        self.assertEqual(lines[idx], "#### 3.1 Cluster X")

        with self.assertRaises(ValueError):
            audit.find_lines_for_heading(all_lines, "#### 3.9 Absent")


if __name__ == "__main__":
    unittest.main()
