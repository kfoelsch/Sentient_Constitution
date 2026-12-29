#!/usr/bin/env python3
"""Unit tests for tools/ch4_ch9_pointer_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch4_ch9_pointer_audit as audit  # noqa: E402


class Ch4Ch9PointerAuditTest(unittest.TestCase):
    def test_strip_details_blocks_removes_nested_details(self) -> None:
        text = (
            "Before.\n"
            "<details>\n"
            "<details>\n"
            "trace artifact inside nested details\n"
            "</details>\n"
            "</details>\n"
            "After.\n"
        )
        self.assertEqual(audit._strip_details_blocks(text), "Before.\nAfter.")

    def test_scan_ch8_passes_when_placement_and_upstream_pointers_present(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / audit.CH8_PART_A).write_text(
                "<details>\n"
                "<summary>Corpus placement</summary>\n"
                "- Verification substrate owner: Chapter Four.\n"
                "</details>\n\n"
                "### 12. Transparency, Auditability, and Contestability\n"
                "Per Chapter Four, every trace artifact must be independently reviewable.\n",
                encoding="utf-8",
            )
            (root / audit.CH8_PART_B).write_text(
                "### 1. Outcomes\nThis section does not restate trace artifact rules.\n",
                encoding="utf-8",
            )
            self.assertEqual(audit.scan_ch8(root), [])

    def test_scan_ch8_flags_missing_placement_and_unpointed_restatement(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / audit.CH8_PART_A).write_text(
                "### 12. Transparency, Auditability, and Contestability\n"
                "Every trace artifact must be independently reviewable.\n",
                encoding="utf-8",
            )
            (root / audit.CH8_PART_B).write_text("### 1. Clean\nPlain prose.\n", encoding="utf-8")
            findings = audit.scan_ch8(root)
            joined = "\n".join(findings)
            self.assertIn("corpus placement reader-guidance block not found", joined)
            self.assertIn("restates Subcore 3-C substrate (trace-artifact)", joined)
            self.assertIn("high-coupling verification language", joined)


if __name__ == "__main__":
    unittest.main()
