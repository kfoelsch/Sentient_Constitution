#!/usr/bin/env python3
"""Unit tests for tools/cjs_odef_format.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import cjs_odef_format as fmt  # noqa: E402


class CjsOdefFormatTest(unittest.TestCase):
    def test_titled_guidepost_entries_detects_titles_and_skips_prose(self) -> None:
        text = (
            "# Heading\n\n"
            "Ordinary sentence ending with a period.\n"
            "- **What it is**\n\n"
            "Sample Entry One\n"
            "*In plain terms: plain gloss.*\n\n"
            "Sample Entry Two\n"
            "- **What it is**\n"
        )
        self.assertEqual(
            fmt.titled_guidepost_entries(text),
            ["Sample Entry One", "Sample Entry Two"],
        )

    def test_guidepost_complete(self) -> None:
        full = (
            "- **What it is**\n"
            "  - **In scope:** covered.\n"
            "  - **Out of scope:** excluded.\n"
            "- **How to measure and assess**\n"
            "  - **Primary measure:** metric.\n"
            "    **Primary assessment:** check.\n"
            "- **What must hold**\n"
            "  - **Primary failure:** breach.\n"
        )
        self.assertEqual(fmt.guidepost_complete(full), (True, True, True))
        self.assertEqual(fmt.guidepost_complete("- **What it is**\n"), (False, False, False))


if __name__ == "__main__":
    unittest.main()
