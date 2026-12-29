#!/usr/bin/env python3
"""Unit tests for tools/emit_architecture_index.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import types
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import emit_architecture_index as gen  # noqa: E402


class EmitArchitectureIndexTest(unittest.TestCase):
    def test_chapter_rows_includes_present_core_and_wrappers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "core_00.000_preamble.md").write_text("# Preamble\n", encoding="utf-8")
            rows = gen.chapter_rows(root)
            files = [r["file"] for r in rows]
            self.assertIn("core_00.000_preamble.md", files)
            self.assertIn("corpus_systems.md", files)

    def test_rebase_relative_links_and_router_row_dict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            src = root / "z_corpus_joint_structure"
            out = root / "doc_architecture" / "generated"
            src.mkdir(parents=True)
            out.mkdir(parents=True)
            text = "See [CF](../z_corpus_forum/cf.md#s1), [Local](#x), and [Web](https://example.org)."
            rebased = gen.rebase_relative_links(text, src, out)
            self.assertIn("[CF](../../z_corpus_forum/cf.md#s1)", rebased)
            self.assertIn("[Local](#x)", rebased)
            self.assertIn("[Web](https://example.org)", rebased)

        row = types.SimpleNamespace(
            row_id="CJS-R01",
            topic="Audit",
            owner_cell=" **CI-6.215** ",
            primary_attach=["CI-6.215"],
        )
        self.assertEqual(
            gen.router_row_dict(row),
            {
                "id": "CJS-R01",
                "topic": "Audit",
                "primary_owner": "**CI-6.215**",
                "primary_attach": ["CI-6.215"],
            },
        )


if __name__ == "__main__":
    unittest.main()
