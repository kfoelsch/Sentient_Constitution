#!/usr/bin/env python3
"""Unit tests for tools/measurement_anchor_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import measurement_anchor_audit as audit  # noqa: E402


class MeasurementAnchorAuditTest(unittest.TestCase):
    def _scan_text(self, rel: str, text: str) -> list[audit.Finding]:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return audit.scan_file(target, root)

    def test_allows_ch3_measurement_links_and_non_removed_preamble_anchors(self) -> None:
        text = (
            "See [Flourishing](definitions/apex_flourishing_aim.md#measuring-flourishing) "
            "and [Purpose](core_00_preamble.md#purpose).\n"
        )
        self.assertEqual(self._scan_text("core_02.000_values_principles.md", text), [])

    def test_flags_link_to_removed_preamble_measurement_anchor(self) -> None:
        text = "Old [Link](core_00_preamble.md#measuring-flourishing).\n"
        findings = self._scan_text("core_02.000_values_principles.md", text)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].kind, "removed_measurement_anchor")
        self.assertEqual(findings[0].line, 1)
        self.assertIn("#measuring-flourishing", findings[0].detail)


if __name__ == "__main__":
    unittest.main()
