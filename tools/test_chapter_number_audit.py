#!/usr/bin/env python3
"""Unit tests for tools/chapter_number_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import chapter_number_audit as audit  # noqa: E402


class ChapterNumberAuditTest(unittest.TestCase):
    def test_display_formats_five_digit_machine_number(self) -> None:
        self.assertEqual(audit.display("07010"), "7.010")
        self.assertEqual(audit.display("19040"), "19.040")

    def test_named_office_problems_validates_title_category_filename_and_display_id(self) -> None:
        valid = {
            "core_home": "07",
            "machine_number": "07020",
            "office_title": "Public Tax Office",
            "office_category": "finance",
            "destination_file": f"{audit.OFFICES_DIR}/subcore_07.finance_tax.md",
            "display_id": "Public Tax Office",
        }
        self.assertEqual(audit.named_office_problems(valid), [])

        bad_cat = dict(valid, office_category="bogus")
        self.assertTrue(any("invalid named office" in p for p in audit.named_office_problems(bad_cat)))

        bad_dest = dict(valid, destination_file=f"{audit.OFFICES_DIR}/subcore_07.finance_wrong.md", display_id="Wrong")
        problems = audit.named_office_problems(bad_dest)
        self.assertTrue(any("office filename must be" in p for p in problems))
        self.assertTrue(any("office display id must be its title" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
