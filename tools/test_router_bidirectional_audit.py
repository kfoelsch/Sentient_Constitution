#!/usr/bin/env python3
"""Unit tests for tools/router_bidirectional_audit.py and router_table_lib."""

from __future__ import annotations

import unittest

from router_table_lib import (
    RouterRow,
    extract_section,
    section_has_primary_route,
    section_has_read_with_route,
)


class RouterBidirectionalAuditTests(unittest.TestCase):
    def _sample_row(self) -> RouterRow:
        return RouterRow(
            row_id="CJS-R99",
            topic="Sample topic",
            owner_cell="**CF-15.450** (*Forum Continuity*)",
            read_with_cell="**CI-4.275** (*Adoption Transition*)",
            primary_attach=["CF-15.450"],
            read_with_attach=["CI-4.275"],
        )

    def test_section_has_primary_route_matches_and_rejects(self) -> None:
        row = self._sample_row()
        good = (
            "Topic routing (primary owner): **CJS-R99** (*Sample topic*) "
            "in **CJS-0.105 §1** (*Cross-File Routing*)."
        )
        missing_row = "Topic routing (primary owner): **CJS-R01** in **CJS-0.105 §1**."
        self.assertTrue(section_has_primary_route(good, row))
        self.assertFalse(section_has_primary_route(missing_row, row))

    def test_section_has_read_with_route_requires_row_and_primary_owner(self) -> None:
        row = self._sample_row()
        good = (
            "Topic routing (mandatory read-with): **CJS-R99** (*Sample topic*) "
            "in **CJS-0.105 §1** (*Cross-File Routing*); primary owner **CF-15.450** (*Forum Continuity*)."
        )
        missing_primary = (
            "Topic routing (mandatory read-with): **CJS-R99** in **CJS-0.105 §1**."
        )
        self.assertTrue(section_has_read_with_route(good, row))
        self.assertFalse(section_has_read_with_route(missing_primary, row))

    def test_extract_section_returns_target_heading_block(self) -> None:
        doc = (
            "# CF-15.450: Forum Continuity\n\n"
            "Top body.\n\n"
            "## CF-15.450 §1: First Section\n\n"
            "Section one body.\n\n"
            "## CF-15.450 §2: Second Section\n\n"
            "Section two body.\n"
        )
        s1 = extract_section(doc, "CF-15.450 §1")
        self.assertIsNotNone(s1)
        assert s1 is not None
        self.assertIn("Section one body.", s1)
        self.assertNotIn("Section two body.", s1)


if __name__ == "__main__":
    unittest.main()
