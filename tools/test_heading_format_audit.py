#!/usr/bin/env python3
"""Unit tests for tools/heading_format_audit.py (MD-HEADING-FORMAT-01)."""

from __future__ import annotations

import unittest

import heading_format_audit as audit


class HeadingFormatAuditTests(unittest.TestCase):
    def test_clean_markdown_headings_pass(self) -> None:
        text = (
            "### 4. Criticality and Factors\n\n"
            "#### 4.5 Reclassification Requirement\n\n"
            "Regular prose ending in a period.\n"
        )
        self.assertEqual(audit.scan_text("subcore_08.010.md", text), [])

    def test_heading_with_trailing_period_fails(self) -> None:
        text = "#### 4.5 Reclassification Requirement.\n"
        findings = audit.scan_text("subcore_08.010.md", text)
        self.assertEqual(len(findings), 1)
        self.assertIn("heading ends with a period", findings[0].message)

    def test_heading_with_ellipsis_is_allowed(self) -> None:
        text = "### 2. Why Systems...\n"
        self.assertEqual(audit.scan_text("subcore_08.010.md", text), [])

    def test_bold_numbered_subsection_with_period_or_colon_fails(self) -> None:
        text = (
            "**4.5. Reclassification requirement.**\n\n"
            "**7.4. Commercial-use surcharges and reinvestment:**\n"
        )
        findings = audit.scan_text("subcore_08.010.md", text)
        self.assertEqual(len(findings), 2)
        self.assertTrue(all("bold-numbered subsection" in f.message for f in findings))

    def test_ordinary_bold_lead_in_is_allowed(self) -> None:
        text = "**Note:** This is an ordinary bold lead-in.\n"
        self.assertEqual(audit.scan_text("subcore_08.010.md", text), [])

    def test_code_fences_and_details_are_ignored(self) -> None:
        text = (
            "```markdown\n"
            "#### 4.5 Bad Heading.\n"
            "**4.5. Fake subsection.**\n"
            "```\n\n"
            "<details>\n"
            "<summary>Trace</summary>\n\n"
            "**1.1. Inside details.**\n"
            "</details>\n"
        )
        self.assertEqual(audit.scan_text("subcore_08.010.md", text), [])


if __name__ == "__main__":
    unittest.main()
