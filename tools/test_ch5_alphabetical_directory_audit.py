#!/usr/bin/env python3
"""Unit tests for tools/ch5_alphabetical_directory_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_alphabetical_directory_audit as audit  # noqa: E402


class Ch5AlphabeticalDirectoryAuditTest(unittest.TestCase):
    def test_normalize_key_is_case_insensitive(self) -> None:
        self.assertEqual(audit.normalize_key("Alpha"), audit.normalize_key("alpha"))

    def test_collect_section1_headings_extracts_and_stops_at_next_h3(self) -> None:
        lines = [
            "# Chapter Three",
            "### 1. Independent Definitions",
            "",
            "#### Alpha",
            "Body text.",
            "#### Beta",
            "### 2. Clusters",
            "#### Aardvark",
        ]
        self.assertEqual(
            audit.collect_section1_headings(lines),
            [(4, "Alpha"), (6, "Beta")],
        )

    def test_collect_section1_headings_allows_empty_section1(self) -> None:
        lines = [
            "### 1. Independent Definitions",
            "Meta-only section.",
            "### 2. Clusters",
            "#### Zebra",
        ]
        self.assertEqual(audit.collect_section1_headings(lines), [])

    def test_collect_section1_headings_raises_when_missing(self) -> None:
        with self.assertRaises(ValueError):
            audit.collect_section1_headings(["# Chapter Three", "### 2. Clusters"])

    def test_find_order_violations_passes_on_sorted_case_insensitive_items(self) -> None:
        items = [(10, "alpha"), (20, "Beta"), (30, "gamma")]
        self.assertEqual(audit.find_order_violations(items), [])

    def test_find_order_violations_flags_out_of_order_entry(self) -> None:
        items = [(10, "Beta"), (20, "Alpha"), (30, "Gamma")]
        violations = audit.find_order_violations(items)
        self.assertEqual(len(violations), 1)
        self.assertIn("line 20", violations[0])
        self.assertIn("'Alpha' should come before 'Beta'", violations[0])

    def test_audit_file_checks_section1_and_skips_when_absent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ordered = root / "ordered.md"
            ordered.write_text(
                "### 1. Independent Definitions\n\n#### Alpha\n\n#### Beta\n",
                encoding="utf-8",
            )
            self.assertEqual(audit.audit_file(ordered), [])

            no_s1 = root / "no_s1.md"
            no_s1.write_text("### 2. Other\n\n#### Zeta\n\n#### Alpha\n", encoding="utf-8")
            self.assertEqual(audit.audit_file(no_s1), [])

            unsorted = root / "unsorted.md"
            unsorted.write_text(
                "### 1. Independent Definitions\n\n#### Zeta\n\n#### Alpha\n",
                encoding="utf-8",
            )
            violations = audit.audit_file(unsorted)
            self.assertEqual(len(violations), 1)
            self.assertIn("'Alpha' should come before 'Zeta'", violations[0])


if __name__ == "__main__":
    unittest.main()
