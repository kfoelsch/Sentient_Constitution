#!/usr/bin/env python3
"""Unit tests for tools/owner_discipline_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import owner_discipline_audit as audit  # noqa: E402


class OwnerDisciplineAuditTest(unittest.TestCase):
    def _scan(self, rel: str, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return audit.scan_file(root, target)

    def test_skips_ch3_owners_and_support_docs(self) -> None:
        oec = "O: Definition.\nE: Evaluation.\nC: Consequence.\n"
        self.assertEqual(self._scan("core_03.000_definitions_home.md", oec), [])
        self.assertEqual(self._scan("README.md", oec), [])
        self.assertEqual(self._scan("doc_architecture.md", oec), [])

    def test_flags_competing_oec_block_outside_ch3(self) -> None:
        oec = "### Section\nO: Definition.\nE: Evaluation.\nC: Consequence.\n"
        findings = self._scan("core_04.000_rights_part_a.md", oec)
        self.assertEqual(len(findings), 1)
        self.assertIn("core_04.000_rights_part_a.md:2:", findings[0])
        self.assertIn("competing O/E/C gloss", findings[0])

    def test_ignores_incomplete_or_heading_split_blocks(self) -> None:
        partial = "O: Definition.\nE: Evaluation.\n"
        split = "O: Definition.\n### Next Heading\nE: Eval.\nC: Cons.\n"
        self.assertEqual(self._scan("core_04.000_rights_part_a.md", partial), [])
        self.assertEqual(self._scan("core_04.000_rights_part_a.md", split), [])


if __name__ == "__main__":
    unittest.main()
