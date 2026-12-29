#!/usr/bin/env python3
"""Unit tests for tools/ch3_worked_examples.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch3_worked_examples as ex  # noqa: E402


class Ch3WorkedExamplesTest(unittest.TestCase):
    def test_extract_strips_anchors_demotes_headings_and_rewrites_local_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            src = root / "definitions" / "sample.md"
            src.parent.mkdir(parents=True, exist_ok=True)
            src.write_text(
                '<a id="term-a"></a>\n'
                "#### Term A\n"
                '<a id="term-a-o"></a>\n'
                "- **What it is** — See [Other](#term-b).\n"
                "---\n"
                '<a id="term-b"></a>\n'
                "#### Term B\n"
                "- **What it is** — Second.\n",
                encoding="utf-8",
            )
            extracted = ex.extract(root, "definitions/sample.md", "#### Term A")
            self.assertTrue(extracted.startswith("\n---\n\n###### Term A\n"))
            self.assertNotIn('<a id="term-a-o"></a>', extracted)
            self.assertIn("[Other](definitions/sample.md#term-b)", extracted)
            self.assertNotIn("Term B", extracted)

    def test_extract_exits_when_heading_not_found(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "sample.md").write_text("#### Only Term\n", encoding="utf-8")
            with self.assertRaises(SystemExit):
                ex.extract(root, "sample.md", "#### Missing Term")


if __name__ == "__main__":
    unittest.main()
