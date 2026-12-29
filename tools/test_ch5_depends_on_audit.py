#!/usr/bin/env python3
"""Unit tests for tools/ch5_depends_on_audit.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import ch5_depends_on_audit as audit


class Ch5DependsOnAuditTests(unittest.TestCase):
    def _audit(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample_def.md"
            p.write_text(text, encoding="utf-8")
            return audit.audit_file(p)

    def test_flags_depends_on_link_duplicated_in_secondary_measure(self) -> None:
        text = (
            "#### Sample Term\n\n"
            "- **What it is**\n"
            "  - **In scope:** covered.\n"
            "  - **Depends on:** [Materiality](materiality_and_scrutiny.md#m).\n"
            "- **How to measure and assess**\n"
            "  - **Primary measure:** primary.\n"
            "  - **Secondary measure:** [Materiality](materiality_and_scrutiny.md#m).\n"
        )
        warnings = self._audit(text)
        self.assertEqual(len(warnings), 1)
        self.assertIn("Sample Term", warnings[0])
        self.assertIn("materiality_and_scrutiny.md#m", warnings[0])

    def test_passes_when_depends_on_and_measure_links_are_distinct(self) -> None:
        text = (
            "#### Sample Term\n\n"
            "- **What it is**\n"
            "  - **Depends on:** [Auditability](transparency_and_audit.md#a).\n"
            "- **How to measure and assess**\n"
            "  - **Secondary measure:** [Materiality](materiality_and_scrutiny.md#m).\n\n"
            "#### Second Term\n\n"
            "- **What it is**\n"
            "  - **Depends on:** [Materiality](materiality_and_scrutiny.md#m).\n"
            "- **How to measure and assess**\n"
            "  - **Secondary measure:** [Auditability](transparency_and_audit.md#a).\n"
        )
        self.assertEqual(self._audit(text), [])


if __name__ == "__main__":
    unittest.main()
