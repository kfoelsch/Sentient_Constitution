#!/usr/bin/env python3
"""Unit tests for tools/subarticle_gloss_audit.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import subarticle_gloss_audit as audit


class SubarticleGlossAuditTests(unittest.TestCase):
    def _scan(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "core_04.000_rights_part_a.md"
            p.write_text(text, encoding="utf-8")
            return audit.scan_file(p)

    def test_passes_when_every_subarticle_has_plain_terms(self) -> None:
        text = (
            "### Article I: Ecological Integrity\n\n"
            "#### Article I-A: Environmental Preconditions\n\n"
            "*In plain terms: everyone needs a livable environment.*\n\n"
            "Body text.\n"
        )
        self.assertEqual(self._scan(text), [])

    def test_flags_subarticle_missing_plain_terms_even_if_next_has_one(self) -> None:
        text = (
            "#### Article I-A: First Subarticle\n\n"
            "Body without gloss.\n\n"
            "#### Article I-B: Second Subarticle\n\n"
            "*In plain terms: second has a gloss.*\n"
        )
        errors = self._scan(text)
        self.assertEqual(len(errors), 1)
        self.assertIn("Article I-A", errors[0])
        self.assertIn(":1:", errors[0])

    def test_stops_subarticle_block_at_higher_heading(self) -> None:
        text = (
            "#### Article II-A: Sample\n\n"
            "Body without gloss.\n\n"
            "### Article III: Next Article\n\n"
            "*In plain terms: belongs to Article III.*\n"
        )
        errors = self._scan(text)
        self.assertEqual(len(errors), 1)
        self.assertIn("Article II-A", errors[0])

    def test_subarticle_gloss_errors_scans_only_rights_parts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "core_04.010_rights_part_b.md").write_text(
                "#### Article VI-A: Missing\n\nNo gloss.\n", encoding="utf-8"
            )
            (root / "core_05.000_charters.md").write_text(
                "#### Article IX-Z: Ignored\n\nNo gloss.\n", encoding="utf-8"
            )
            errors = audit.subarticle_gloss_errors(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("core_04.010_rights_part_b.md", errors[0])


if __name__ == "__main__":
    unittest.main()
