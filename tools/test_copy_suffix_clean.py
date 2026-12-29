#!/usr/bin/env python3
"""Unit tests for tools/copy_suffix_clean.py."""

from __future__ import annotations

import contextlib
import io
import pathlib
import subprocess
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import copy_suffix_clean as cleaner  # noqa: E402


class CopySuffixCleanTest(unittest.TestCase):
    def test_find_copies_and_original_of(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "doc.md").write_text("orig", encoding="utf-8")
            copy_file = root / "doc 2.md"
            copy_file.write_text("dup", encoding="utf-8")
            git_dir = root / ".git"
            git_dir.mkdir()
            (git_dir / "ignored 2.md").write_text("skip", encoding="utf-8")

            found = cleaner.find_copies(root)
            self.assertEqual(found, [copy_file])
            self.assertEqual(cleaner.original_of(copy_file), root / "doc.md")

    def test_dry_run_and_write_respect_tracked_and_missing_originals(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / "doc.md").write_text("orig", encoding="utf-8")
            removable = root / "doc 2.md"
            removable.write_text("orig", encoding="utf-8")
            orphan = root / "orphan 2.md"
            orphan.write_text("no original", encoding="utf-8")
            tracked_copy = root / "tracked 2.md"
            tracked_copy.write_text("tracked", encoding="utf-8")
            subprocess.run(["git", "add", "tracked 2.md"], cwd=root, check=True)

            dry_out = io.StringIO()
            with contextlib.redirect_stdout(dry_out):
                rc = cleaner.main(["--root", str(root)])
            self.assertEqual(rc, 0)
            self.assertTrue(removable.exists())
            self.assertIn("would remove: doc 2.md", dry_out.getvalue())
            self.assertIn("KEEP (tracked", dry_out.getvalue())
            self.assertIn("KEEP (original missing)", dry_out.getvalue())

            write_out = io.StringIO()
            with contextlib.redirect_stdout(write_out):
                rc2 = cleaner.main(["--root", str(root), "--write"])
            self.assertEqual(rc2, 0)
            self.assertFalse(removable.exists())
            self.assertTrue(orphan.exists())
            self.assertTrue(tracked_copy.exists())


if __name__ == "__main__":
    unittest.main()
