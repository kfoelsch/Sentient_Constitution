#!/usr/bin/env python3
"""Unit tests for tools/definition_separator_format.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import definition_separator_format as fmt  # noqa: E402


class DefinitionSeparatorFormatTest(unittest.TestCase):
    def test_collapse_hr_stacks_and_normalize_heading_separators(self) -> None:
        self.assertEqual(fmt.collapse_hr_stacks("---\n\n---\n\nBody"), "---\n\nBody")

        messy = (
            "#### Term One\n"
            "Body one.\n\n"
            "---\n\n"
            '<a id="term-two"></a>\n\n'
            "---\n\n"
            "#### Term Two\n"
            "Body two.\n"
        )
        normalized = fmt.normalize_heading_separators(messy)
        self.assertEqual(
            fmt.audit_separator_lines(normalized.splitlines(), "band.md"),
            [],
        )
        self.assertIn('---\n\n<a id="term-two"></a>\n\n#### Term Two', normalized)

    def test_audit_separator_lines_flags_stacked_sandwiched_and_missing_blank(self) -> None:
        stacked = ["Body", "", "---", "", "---", "", "#### Next"]
        self.assertTrue(any("stacked '---'" in v for v in fmt.audit_separator_lines(stacked, "f.md")))

        sandwiched = ["Body", "", "---", "", '<a id="x"></a>', "", "---", "", "#### Next"]
        self.assertTrue(any("sandwiched '---'" in v for v in fmt.audit_separator_lines(sandwiched, "f.md")))

        no_blank = ["Body", "---", "", "#### Next"]
        self.assertTrue(any("preceded by a blank line" in v for v in fmt.audit_separator_lines(no_blank, "f.md")))


if __name__ == "__main__":
    unittest.main()
