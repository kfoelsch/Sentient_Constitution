#!/usr/bin/env python3
"""Unit tests for tools/ch5_cross_file_link_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_cross_file_link_audit as audit  # noqa: E402


class Ch5CrossFileLinkAuditTest(unittest.TestCase):
    def _audit_text(self, text: str, anchors: set[str]) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "doc.md"
            path.write_text(text, encoding="utf-8")
            return audit.audit_file(path, anchors)

    def test_passes_for_exact_and_suffixed_anchors(self) -> None:
        text = (
            "See [Wellbeing](core_05-05_definitions_a_independent.md#wellbeing) "
            "and [Transparency A](core_05o_oversight_definitions.md#transparency-a).\n"
        )
        self.assertEqual(self._audit_text(text, {"wellbeing", "transparency"}), [])

    def test_flags_unresolved_ch5_link(self) -> None:
        text = "Broken [Term](core_05p_participation_definitions.md#missing-slug).\n"
        violations = self._audit_text(text, {"wellbeing"})
        self.assertEqual(len(violations), 1)
        self.assertIn("#missing-slug", violations[0])
        self.assertIn(":1:", violations[0])

    def test_ignores_non_ch5_links(self) -> None:
        text = "Other [Link](core_01.000_foundational.md#nonexistent).\n"
        self.assertEqual(self._audit_text(text, set()), [])

    def test_reports_unreadable_file(self) -> None:
        missing = pathlib.Path("/nonexistent/path/that/does/not/exist.md")
        violations = audit.audit_file(missing, set())
        self.assertEqual(len(violations), 1)
        self.assertIn("error reading file", violations[0])


if __name__ == "__main__":
    unittest.main()
