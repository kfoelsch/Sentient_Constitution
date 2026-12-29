#!/usr/bin/env python3
"""Unit tests for tools/architecture/inventory_doc_architecture.py."""

from __future__ import annotations

import contextlib
import datetime as dt
import io
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

ARCH_DIR = pathlib.Path(__file__).resolve().parent / "architecture"
if str(ARCH_DIR) not in sys.path:
    sys.path.insert(0, str(ARCH_DIR))

import inventory_doc_architecture as inv  # noqa: E402


class InventoryDocArchitectureTests(unittest.TestCase):
    def test_section_line_counts(self) -> None:
        text = "# Top\nIntro\n## First\nline 1\nline 2\n## Second\nonly one\n"
        self.assertEqual(
            inv.section_line_counts(text),
            [("First", 3), ("Second", 2)],
        )

    def test_scan_references_and_render_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            (root / "doc_architecture.md").write_text(
                "# Doc Architecture\n\n## Rules\nRule body\n\n## Move Log\nEntry\n",
                encoding="utf-8",
            )
            (root / "tools").mkdir()
            (root / "tools/sample.py").write_text(
                "# See doc_architecture.md section 4 and doc_architecture rule 9\n",
                encoding="utf-8",
            )
            (root / "tools/archive").mkdir()
            (root / "tools/archive/old.py").write_text(
                "# doc_architecture.md section 99 should be skipped\n",
                encoding="utf-8",
            )
            (root / "Makefile").write_text(
                "# doc_architecture.md **section 12A**\n",
                encoding="utf-8",
            )
            (root / "README.md").write_text(
                "See architecture_primer.md and doc_architecture.md §2.\n",
                encoding="utf-8",
            )

            refs = inv.scan_references(root)
            self.assertIn("tools/sample.py:1", refs["4"])
            self.assertIn("tools/sample.py:1", refs["9"])
            self.assertIn("Makefile:1", refs["12A"])
            self.assertIn("README.md:1", refs["2"])
            self.assertIn("README.md:1", refs["architecture_primer.md"])
            self.assertNotIn("99", refs)

            report = inv.render_report(root)
            self.assertIn("## Section sizes", report)
            self.assertIn("| Rules | 3 |", report)
            self.assertIn("## External references", report)
            self.assertIn("### 12A", report)

    def test_main_writes_evidence_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            (root / "doc_architecture.md").write_text("# Doc\n## Alpha\nok\n", encoding="utf-8")
            buf = io.StringIO()
            with mock.patch.object(
                sys,
                "argv",
                ["inventory_doc_architecture.py", "--root", str(root), "--write-evidence"],
            ), contextlib.redirect_stdout(buf):
                rc = inv.main()
            self.assertEqual(rc, 0)
            today = dt.date.today().isoformat()
            out_path = root / "evidence" / today / "doc_architecture_inventory.md"
            self.assertTrue(out_path.is_file())
            self.assertIn("| Alpha | 2 |", out_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
