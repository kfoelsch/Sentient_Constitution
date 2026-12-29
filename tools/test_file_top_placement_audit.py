#!/usr/bin/env python3
"""Unit tests for NAV-PLACEMENT-01 (tools/file_top_placement_audit.py)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import file_top_placement_audit as audit


class FileTopPlacementAuditTests(unittest.TestCase):
    def _audit_core(self, text: str, rel: str = "core_01.000_sample.md") -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            return audit.audit_core(p, root)

    def test_passes_valid_core_file_top(self) -> None:
        text = (
            "# Chapter One: Sample\n\n"
            "*Non-operative subtitle:* short subtitle.\n\n"
            "<details>\n"
            f"{audit.PLACEMENT_SUMMARY}\n\n"
            "This file is **part of the Sentient Constitution**.\n"
            "</details>\n\n"
            "## §1 Purpose\n\n"
            "Operative prose here.\n"
        )
        self.assertEqual(self._audit_core(text), [])

    def test_flags_missing_widget_and_visible_binding_banner(self) -> None:
        text = (
            "# Chapter One: Sample\n\n"
            "This file is **part of the Sentient Constitution** and is **binding only together**.\n\n"
            "## §1 Purpose\n"
        )
        findings = self._audit_core(text)
        self.assertTrue(any("expected exactly one file-top Corpus placement widget" in f for f in findings))
        self.assertTrue(any("binding banner must be inside Corpus placement widget" in f for f in findings))

    def test_flags_retired_application_baseline_paragraph(self) -> None:
        text = (
            "# Chapter One: Sample\n\n"
            "<details>\n"
            f"{audit.PLACEMENT_SUMMARY}\n"
            "</details>\n\n"
            "## §1 Purpose\n\n"
            "**Application baseline.** Retired paragraph.\n"
        )
        findings = self._audit_core(text)
        self.assertEqual(len(findings), 1)
        self.assertIn("Application baseline paragraphs are retired", findings[0])

    def test_ignores_archive_files(self) -> None:
        text = "# Archived\n\nVisible prose.\n"
        self.assertEqual(self._audit_core(text, rel="archive/core_01.000_old.md"), [])


if __name__ == "__main__":
    unittest.main()
