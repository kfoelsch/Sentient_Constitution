#!/usr/bin/env python3
"""Unit tests for tools/trace_widget_numbering.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import trace_widget_numbering as twn  # noqa: E402


class TraceWidgetNumberingTest(unittest.TestCase):
    def test_number_core_links_is_idempotent_and_scoped_to_trace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            src = root / "core_04.000_rights_part_a.md"
            numbers = {"core_02.000_values_principles.md": "2.000"}
            text = (
                "<details>\n"
                '<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n'
                "- Upstream: [Chapter Two §3](core_02.000_values_principles.md#s3)\n"
                "</details>\n"
                "Body [Chapter Two §3](core_02.000_values_principles.md#s3).\n"
            )
            once = twn.transform(text, src, root, numbers, add_numbers=True, nest_references=False)
            self.assertIn("[Chapter Two §3](core_02.000_values_principles.md#s3) (2.000 §3)", once)
            self.assertIn("Body [Chapter Two §3](core_02.000_values_principles.md#s3).\n", once)
            twice = twn.transform(once, src, root, numbers, add_numbers=True, nest_references=False)
            self.assertEqual(once, twice)

    def test_nested_long_lines_splits_four_or_more_refs(self) -> None:
        short = "- See **CI-4.205** and **CF-15.410**.\n"
        self.assertEqual(twn.nested_long_lines(short), short)

        long_line = "- Upstream: **CI-4.205**, **CI-4.210**, **CF-15.410**, **CS-4.305**\n"
        nested = twn.nested_long_lines(long_line)
        self.assertIn("- Upstream:\n", nested)
        self.assertIn("  - **CI-4.205**,", nested)
        self.assertIn("  - **CS-4.305**", nested)


if __name__ == "__main__":
    unittest.main()
