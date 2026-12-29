#!/usr/bin/env python3
"""Unit tests for tools/ch5_trace_crosslink_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_trace_crosslink_audit as audit  # noqa: E402


class Ch5TraceCrosslinkAuditTest(unittest.TestCase):
    def _audit_text(self, text: str) -> list[tuple[int, str, str]]:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "doc.md"
            path.write_text(text, encoding="utf-8")
            return audit.audit_file(path)

    def test_allows_inside_details_fences_indented_and_exempt_labels(self) -> None:
        text = (
            "<details>\n"
            "<summary>Trace</summary>\n"
            "- Read with: [Term](x.md#y)\n"
            "**Read-with definitions.** [Term](x.md#y)\n"
            "</details>\n\n"
            "```markdown\n"
            "Read with: [CodeExample](x.md#y)\n"
            "```\n\n"
            "  Read with: indented continuation.\n"
            "- **Primary assessment:** Read with [Term](x.md#y).\n"
            "- **Cluster boundary:** Read with **CJS-3.105**.\n"
        )
        self.assertEqual(self._audit_text(text), [])

    def test_flags_standalone_read_with_and_read_with_definitions(self) -> None:
        text = (
            "Operative prose.\n"
            "Read with: [Term](x.md#y).\n"
            "- **Related:** Read with **CI-4.205**.\n"
            "**Read-with definitions.** [Term](x.md#y).\n"
        )
        violations = self._audit_text(text)
        self.assertEqual(len(violations), 3)
        self.assertEqual((violations[0][0], violations[0][1]), (2, "Read with"))
        self.assertEqual((violations[1][0], violations[1][1]), (3, "Read with"))
        self.assertEqual((violations[2][0], violations[2][1]), (4, "Read-with definitions"))


if __name__ == "__main__":
    unittest.main()
