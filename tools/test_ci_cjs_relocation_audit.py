#!/usr/bin/env python3
"""Unit tests for tools/ci_cjs_relocation_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ci_cjs_relocation_audit as audit  # noqa: E402


class CiCjsRelocationAuditTest(unittest.TestCase):
    def test_normalize_and_strip_details(self) -> None:
        self.assertEqual(audit.normalize("  Hello \n\t WORLD  "), "hello world")
        text = "Before.<details>\nHidden trace.\n</details><br><span>After.</span>"
        stripped = audit.strip_details(text)
        self.assertIn("Before.", stripped)
        self.assertIn("After.", stripped)
        self.assertNotIn("Hidden trace.", stripped)

    def test_strip_boilerplate_helpers(self) -> None:
        with_index = "Body.\n\n**Constitutional index (abridged)**\n- Row 1\n\nNext paragraph."
        out_index = audit.strip_constitutional_index(with_index)
        self.assertNotIn("Constitutional index", out_index)
        self.assertIn("Next paragraph.", out_index)

        with_nav = (
            "Operative text.\n"
            "**Previous file:** [Prev](p.md)\n"
            "**Next file:** [Next](n.md)\n"
            "*Corpus alignment:* boilerplate.\n"
        )
        out_nav = audit.strip_navigation_and_alignment(with_nav)
        self.assertIn("Operative text.", out_nav)
        self.assertNotIn("Previous file", out_nav)
        self.assertNotIn("Corpus alignment", out_nav)

        with_reg = (
            "Intro.\n"
            "**Core section families**\n\n"
            "| Section | Topic |\n"
            "|---|---|\n"
            "| **CI-4.205** | Sample |\n"
            "\nAfter."
        )
        out_reg = audit.strip_inst_proto_registry(with_reg)
        self.assertNotIn("CI-4.205", out_reg)
        self.assertIn("After.", out_reg)


if __name__ == "__main__":
    unittest.main()
