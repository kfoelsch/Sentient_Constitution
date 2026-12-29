#!/usr/bin/env python3
"""Unit tests for tools/router_table_lib.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import router_table_lib as lib  # noqa: E402


class RouterTableLibTest(unittest.TestCase):
    def test_parse_ids_ranges_and_prune_redundant_parents(self) -> None:
        self.assertEqual(lib.parse_section_id("CI-4.205 §2"), "CI-4.205 §2")
        self.assertIsNone(lib.parse_section_id("Not an ID"))

        self.assertEqual(
            lib.parse_primary_owner_ids("**CI-4.205**–**CI-4.207**"),
            ["CI-4.205", "CI-4.206", "CI-4.207"],
        )
        self.assertEqual(lib.primary_attach_ids("**CI-4.205**–**CI-4.207**"), ["CI-4"])
        self.assertEqual(lib.prune_redundant_parents(["CI-4", "CI-4.205", "CF-15.410"]), ["CI-4.205", "CF-15.410"])

    def test_extract_section_title_domain_and_routing_lines(self) -> None:
        doc = (
            "## CI-4.205: Transparency\n"
            "Body one.\n"
            "### Sub\n"
            "Sub body.\n"
            "## CI-4.210: Revenue\n"
            "Body two.\n"
        )
        sec = lib.extract_section(doc, "CI-4.205")
        self.assertIsNotNone(sec)
        assert sec is not None
        self.assertIn("Sub body.", sec)
        self.assertNotIn("Body two.", sec)
        self.assertEqual(lib.section_title(doc, "CI-4.205"), "Transparency")
        self.assertEqual(lib.short_topic("  a  b  c  ", limit=4), "a b…")

        row = lib.RouterRow(
            row_id="CJS-R01",
            topic="Audit trails",
            owner_cell="**CI-4.205**",
            read_with_cell="**CF-15.410**",
            primary_attach=["CI-4.205"],
            read_with_attach=["CF-15.410"],
        )
        self.assertEqual(lib.router_domain(row), "Institutional governance")
        self.assertIn("Topic routing (primary owner): **CJS-R01**", lib.primary_owner_line(row))
        self.assertIn("Topic routing (mandatory read-with): **CJS-R01**", lib.read_with_line(row))


if __name__ == "__main__":
    unittest.main()
