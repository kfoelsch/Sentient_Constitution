#!/usr/bin/env python3
"""Unit tests for tools/add_section_anchors.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import add_section_anchors as anc  # noqa: E402


class AddSectionAnchorsTest(unittest.TestCase):
    def test_slug_and_annotate_handles_existing_fences_and_duplicates(self) -> None:
        self.assertEqual(anc.slug("Audit — Scope / Review!"), "audit-scope-review")

        text = (
            "## First Section\n"
            "Body.\n"
            '<a id="already"></a>\n'
            "## Already Anchored\n"
            "```\n"
            "## Inside Fence\n"
            "```\n"
            "### First Section\n"
        )
        out, added = anc.annotate(text)
        self.assertEqual(added, 1)
        self.assertIn('<a id="first-section"></a>\n## First Section', out)
        self.assertEqual(out.count('<a id="first-section"></a>'), 1)
        self.assertNotIn('<a id="inside-fence"></a>', out)
        self.assertNotIn('<a id="already-anchored"></a>', out)


if __name__ == "__main__":
    unittest.main()
