#!/usr/bin/env python3
"""Unit tests for tools/heading_anchor_href.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import heading_anchor_href as hah  # noqa: E402


class HeadingAnchorHrefTest(unittest.TestCase):
    def test_link_fragment_ids_for_fragment_and_normalize_href(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            sample = root / "sample.md"
            sample.write_text(
                '<a id="stable-id"></a>\n'
                "## Unique Heading\n\n"
                "Body text.\n",
                encoding="utf-8",
            )
            self.assertEqual(hah.link_fragment("sample.md", "stable-id", root), "unique-heading")
            self.assertEqual(hah.link_fragment("sample.md", "unknown-id", root), "unknown-id")
            self.assertEqual(hah.link_fragment("sample.md", "", root), "")
            self.assertEqual(hah.ids_for_fragment(sample, "unique-heading"), ["stable-id"])
            self.assertEqual(hah.ids_for_fragment(sample, "missing"), [])
            self.assertEqual(
                hah.normalize_href(root, "other.md", "sample.md#stable-id"),
                "sample.md#unique-heading",
            )
            self.assertEqual(
                hah.normalize_href(root, "sample.md", "#stable-id"),
                "#unique-heading",
            )
            self.assertEqual(hah.normalize_href(root, "sample.md", "sample.md"), "sample.md")


if __name__ == "__main__":
    unittest.main()
