#!/usr/bin/env python3
"""Unit tests for tools/adopted_implementation_anatomy_audit.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import adopted_implementation_anatomy_audit as audit


class AdoptedImplementationAnatomyAuditTests(unittest.TestCase):
    def _audit(self, text: str, *, strict: bool = False) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "z_corpus_institutions" / "ci_04.205_sample.md"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            return audit.audit_file(p, root, strict=strict)

    def test_passes_valid_adopted_implementation_subfile(self) -> None:
        text = (
            "# CI-4.205: Sample Topic\n\n"
            "<details>\n"
            f"{audit.PLACEMENT_SUMMARY}\n\n"
            "Placement details.\n"
            "</details>\n\n"
            "*In plain terms: short reader summary.*\n\n"
            "Operative paragraph.\n"
        )
        self.assertEqual(self._audit(text, strict=True), [])

    def test_flags_non_h1_missing_placement_and_missing_gloss(self) -> None:
        text = "## CI-4.205: Wrong Heading Level\n\nOperative prose without gloss.\n"
        findings = self._audit(text)
        self.assertTrue(any("must open with an '#' H1 title" in f for f in findings))
        self.assertTrue(any("missing file-top Corpus placement widget" in f for f in findings))
        self.assertTrue(any("needs an '*In plain terms:*' gloss" in f for f in findings))

    def test_strict_mode_requires_family_id_in_h1(self) -> None:
        text = (
            "# Missing Family ID\n\n"
            "<details>\n"
            f"{audit.PLACEMENT_SUMMARY}\n"
            "</details>\n\n"
            "*In plain terms: summary.*\n"
        )
        self.assertEqual(self._audit(text, strict=False), [])
        findings = self._audit(text, strict=True)
        self.assertEqual(len(findings), 1)
        self.assertIn("stable family ID", findings[0])

    def test_flags_self_downstream_trace_line(self) -> None:
        text = (
            "# CI-4.205: Sample\n\n"
            "<details>\n"
            f"{audit.PLACEMENT_SUMMARY}\n"
            "</details>\n\n"
            "*In plain terms: summary.*\n\n"
            "<details>\n"
            f"{audit.TRACE_SUMMARY}\n"
            "- Downstream: this section's local operational requirements.\n"
            "</details>\n"
        )
        findings = self._audit(text)
        self.assertEqual(len(findings), 1)


if __name__ == "__main__":
    unittest.main()
