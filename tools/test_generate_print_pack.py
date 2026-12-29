#!/usr/bin/env python3
"""Unit tests for tools/generate_print_pack.py."""

from __future__ import annotations

import contextlib
import io
import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import generate_print_pack as gen  # noqa: E402


class GeneratePrintPackTest(unittest.TestCase):
    def test_rebase_links_rewrites_local_and_keeps_external(self) -> None:
        text = (
            "See [Here](#sec), [Peer](core_01.md#a), and [Ext](https://example.org)."
        )
        out = gen.rebase_links(text, "core_00.000_preamble.md", gen.GENERATED_REL)
        self.assertIn("[Here](../../core_00.000_preamble.md#sec)", out)
        self.assertIn("[Peer](../../core_01.md#a)", out)
        self.assertIn("[Ext](https://example.org)", out)

    def test_write_and_check_detects_fresh_and_stale_pack(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "README.md").write_text(
                "| **Corpus edition** | `SC-2026` |\n| **Effective date** | 2026-12-29 |\n",
                encoding="utf-8",
            )
            for rel, _ in gen.PARTS:
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(f"# {p.name}\n\nBody.\n", encoding="utf-8")

            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(gen.main(["--root", str(root), "--write"]), 0)
                self.assertEqual(gen.main(["--root", str(root), "--check"]), 0)

            (root / gen.GENERATED_REL).write_text("stale\n", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(gen.main(["--root", str(root), "--check"]), 1)


if __name__ == "__main__":
    unittest.main()
