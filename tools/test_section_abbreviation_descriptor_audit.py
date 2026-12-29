#!/usr/bin/env python3
"""Unit tests for tools/section_abbreviation_descriptor_audit.py."""

from __future__ import annotations

import unittest

import section_abbreviation_descriptor_audit as audit


class SectionAbbreviationDescriptorAuditTests(unittest.TestCase):
    def test_has_descriptor_accepts_parenthetical_and_section_titles(self) -> None:
        self.assertTrue(audit.has_descriptor(" (*Forum continuity*)"))
        self.assertTrue(audit.has_descriptor(" §4 (*Oversight: Transparency Levels*)"))
        self.assertTrue(audit.has_descriptor(" — practice license"))
        self.assertTrue(audit.has_descriptor("](cf_15.450.md) (*Forum continuity*)"))

    def test_scan_line_flags_naked_section_id_and_allows_described_id(self) -> None:
        bad = audit.scan_line("sample.md", 10, "This rule routes through **CF-15.450**.")
        self.assertIsNotNone(bad)
        assert bad is not None
        self.assertEqual(bad.section_id, "CF-15.450")

        good = audit.scan_line(
            "sample.md", 11, "This rule routes through **CF-15.450** (*Forum continuity*)."
        )
        self.assertIsNone(good)

    def test_exempt_lines_skip_tables_headings_and_trace_widgets(self) -> None:
        self.assertTrue(audit.is_exempt_line("## CF-15.450", in_trace_widget=False))
        self.assertTrue(audit.is_exempt_line("| CF-15.450 |", in_trace_widget=False))
        self.assertTrue(audit.is_exempt_line("See CF-15.450.", in_trace_widget=True))
        self.assertFalse(audit.is_exempt_line("See **CF-15.450**.", in_trace_widget=False))


if __name__ == "__main__":
    unittest.main()
