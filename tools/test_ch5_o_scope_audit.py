#!/usr/bin/env python3
"""Unit tests for tools/ch5_o_scope_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_o_scope_audit as audit  # noqa: E402


class Ch5OScopeAuditTest(unittest.TestCase):
    def _audit_text(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "band.md"
            path.write_text(text, encoding="utf-8")
            return audit.audit_file(path)

    def test_passes_with_in_scope_and_out_of_scope_under_o(self) -> None:
        text = (
            "#### Def.1 Sample Term\n"
            "- **What it is** — concise definition.\n"
            "  - **In scope:** covered cases.\n"
            "  - **Out of scope:** excluded cases.\n"
            "- **How to measure and assess** — primary measure.\n"
        )
        self.assertEqual(self._audit_text(text), [])

    def test_passes_with_dimensional_in_scope_dash_and_legacy_o_e_labels(self) -> None:
        text = (
            "##### Def.2 Child Term\n"
            "- **O:** operational scope.\n"
            "  - In scope — dimension one.\n"
            "  - Out of scope: non-qualifying items.\n"
            "- **E:** evaluation method.\n"
        )
        self.assertEqual(self._audit_text(text), [])

    def test_flags_missing_in_scope(self) -> None:
        text = (
            "#### Def.3 Missing In\n"
            "- **What it is** — concise definition.\n"
            "  - **Out of scope:** excluded cases.\n"
            "- **How to measure and assess** — primary measure.\n"
        )
        violations = self._audit_text(text)
        self.assertEqual(len(violations), 1)
        self.assertIn("Def.3 Missing In", violations[0])
        self.assertIn("missing In scope", violations[0])

    def test_flags_missing_out_of_scope(self) -> None:
        text = (
            "#### Def.4 Missing Out\n"
            "- **O:** operational scope.\n"
            "  - **In scope:** covered cases.\n"
            "- **E:** evaluation method.\n"
        )
        violations = self._audit_text(text)
        self.assertEqual(len(violations), 1)
        self.assertIn("Def.4 Missing Out", violations[0])
        self.assertIn("missing Out of scope", violations[0])

    def test_does_not_count_scope_lines_after_e_boundary(self) -> None:
        text = (
            "#### Def.5 Late Scope\n"
            "- **O:** operational scope.\n"
            "- **E:** evaluation method.\n"
            "  - **In scope:** misplaced under E.\n"
            "  - **Out of scope:** misplaced under E.\n"
        )
        violations = self._audit_text(text)
        self.assertEqual(len(violations), 1)
        self.assertIn("missing In scope / Out of scope", violations[0])

    def test_find_title_before_falls_back_when_no_heading(self) -> None:
        self.assertEqual(audit.find_title_before("- **O:** bare block\n", 0), "(unknown term)")


if __name__ == "__main__":
    unittest.main()
