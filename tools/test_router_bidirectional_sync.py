#!/usr/bin/env python3
"""Unit tests for tools/router_bidirectional_sync.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import router_bidirectional_sync as sync  # noqa: E402


class RouterBidirectionalSyncTest(unittest.TestCase):
    def test_route_key_same_route_and_route_lines(self) -> None:
        line = "Topic routing (primary owner): **CJS-R01** (*Audit*) in **CJS-0.105 §1**. Mandatory read-with: **CI-4.205**, **CF-15.410**."
        self.assertEqual(sync.route_key(line), ("primary owner", "CJS-R01"))
        self.assertTrue(sync.same_route(line, line.replace(",", ";")))
        self.assertEqual(sync.route_lines("", line), [f"- {line}"])

        four_refs = (
            "Topic routing (primary owner): **CJS-R02** (*Big*). "
            "Mandatory read-with: **CI-4.205**, **CI-4.210**, **CF-15.410**, **CS-4.305**."
        )
        nested = sync.route_lines("", four_refs)
        self.assertEqual(len(nested), 5)
        self.assertEqual(nested[1], "  - **CI-4.205**;")
        self.assertEqual(nested[-1], "  - **CS-4.305**.")

    def test_route_entries_flattens_nested_items_and_skips_group_labels(self) -> None:
        text = (
            "<details>\n"
            "- Topic routing (mandatory read-with): **CJS-R03** (*Topic*):\n"
            "  - **Institutions:**\n"
            "  - **CI-4.205**.\n"
            "</details>\n"
        )
        entries = sync.route_entries(text)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].key, ("mandatory read-with", "CJS-R03"))
        self.assertNotIn("**Institutions:**", entries[0].text)
        self.assertIn("**CI-4.205**", entries[0].text)


if __name__ == "__main__":
    unittest.main()
