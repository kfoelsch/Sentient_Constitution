#!/usr/bin/env python3
"""Unit tests for tools/ch1_dac_order_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch1_dac_order_audit as audit  # noqa: E402


class Ch1DacOrderAuditTest(unittest.TestCase):
    def test_extract_widget_rows_collects_names_and_skips_annotations(self) -> None:
        lines = [
            "### 1.1 Sample Principle",
            "<details>",
            audit.DEC_SUMMARY,
            "",
            "*Context note.*",
            "- *Grouped heading*",
            "- [Alpha](definitions/a.md#alpha) · [O](...) · [M](...) · [A](...) · [C](...)",
            "- [Beta](definitions/b.md#beta) · [O](...) · [M](...) · [A](...) · [C](...)",
            "</details>",
        ]
        line_no, rows = audit.extract_widget_rows(lines, "### 1.1 Sample Principle")
        self.assertEqual(line_no, 3)
        self.assertEqual(rows, ["Alpha", "Beta"])

    def test_raises_on_missing_heading_or_missing_widget(self) -> None:
        with self.assertRaises(ValueError):
            audit.extract_widget_rows(["### Other"], "### Missing")

        with self.assertRaises(ValueError):
            audit.extract_widget_rows(
                ["### 1.1 Sample", "Prose only.", "### 1.2 Next", audit.DEC_SUMMARY, "</details>"],
                "### 1.1 Sample",
            )

    def test_raises_on_unexpected_content_or_unterminated_widget(self) -> None:
        with self.assertRaises(ValueError):
            audit.extract_widget_rows(
                ["### 1.1 Sample", "<details>", audit.DEC_SUMMARY, "Stray line", "</details>"],
                "### 1.1 Sample",
            )

        with self.assertRaises(ValueError):
            audit.extract_widget_rows(
                ["### 1.1 Sample", "<details>", audit.DEC_SUMMARY, "- [Alpha](a.md#a)"],
                "### 1.1 Sample",
            )


if __name__ == "__main__":
    unittest.main()
