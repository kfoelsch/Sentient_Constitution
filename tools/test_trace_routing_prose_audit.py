#!/usr/bin/env python3
"""Unit tests for tools/trace_routing_prose_audit.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import trace_routing_prose_audit as audit


class TraceRoutingProseAuditTests(unittest.TestCase):
    def _scan(self, text: str, rel: str = "subcore_08.010_sample.md") -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return audit.audit_file(path, root)

    def test_flags_forbidden_routing_headers_in_operative_prose(self) -> None:
        text = (
            "## Section\n\n"
            "**Also read**\n"
            "- **CI-4.205**\n\n"
            "Read with **CI-4.245** (*Relational coercive control*).\n"
            "- *Read with:* **CS-4.305**\n"
        )
        findings = self._scan(text)
        self.assertEqual(len(findings), 3)
        self.assertIn(":3:", findings[0])
        self.assertIn(":6:", findings[1])
        self.assertIn(":7:", findings[2])

    def test_flags_disguised_read_with_and_heading(self) -> None:
        text = (
            "#### 3.2 Read-with: Companion Files\n\n"
            "Read them with **CI-6.210**.\n"
            "Each rule must be read with **Article III-A**.\n"
            "Read [Chapter Eight](core_08.000_system_alignment_certification_evaluation.md) first.\n"
            "Applies here; where billing applies, also read **CI-4.210 §2**.\n"
        )
        findings = self._scan(text)
        self.assertEqual(len(findings), 5)

    def test_allows_routing_inside_details_fences_and_blockquotes(self) -> None:
        text = (
            "<details>\n"
            "<summary>Trace</summary>\n\n"
            "- Read with:\n"
            "  - **CI-4.245** (*Relational coercive control*).\n"
            "</details>\n\n"
            "```markdown\n"
            "Read with **CI-4.245**.\n"
            "```\n\n"
            "> Read with **CI-4.245**.\n\n"
            "It applies alongside **CI-4.245** (*Relational coercive control*).\n"
        )
        self.assertEqual(self._scan(text), [])


if __name__ == "__main__":
    unittest.main()
