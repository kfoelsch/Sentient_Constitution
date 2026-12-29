#!/usr/bin/env python3
"""Unit tests for tools/disclaimer_inventory_audit.py."""

from __future__ import annotations

import pathlib
import re
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import disclaimer_inventory_audit as audit  # noqa: E402


class DisclaimerInventoryAuditTest(unittest.TestCase):
    def test_clip_normalizes_whitespace_and_truncates(self) -> None:
        self.assertEqual(audit.clip("  a   b\nc  ", 20), "a b c")
        self.assertEqual(audit.clip("abcdefghij", 6), "abcde…")

    def test_collect_oec_blocks_extracts_blocks_and_skips_corpus_placement(self) -> None:
        lines = [
            "<details>",
            "<summary>Corpus placement</summary>",
            "- O: Ignored inside placement block.",
            "</details>",
            "#### Sample Term",
            "- O: Operational meaning.",
            "*Measurements:*",
            "- Primary: Ignored after measurements.",
            "- E: Evaluation text.",
            "- C: Consequence text.",
        ]
        blocks = audit.collect_oec_blocks(lines)
        self.assertEqual([(b[1], b[2]) for b in blocks], [
            ("Sample Term", "O"),
            ("Sample Term", "E"),
            ("Sample Term", "C"),
        ])
        self.assertNotIn("Primary:", blocks[0][3])

    def test_scan_file_applies_canonical_exclude_and_duplicate_clusters(self) -> None:
        themes = [
            audit.Theme(
                id="t1",
                label="Scope Limit",
                patterns=[r"does not create"],
                canonical_home="core_03.000_definitions_home.md",
                default_action="thin",
                notes="",
                canonical_terms=["Canonical Term"],
                compiled=[re.compile(r"does not create", re.IGNORECASE)],
            ),
            audit.Theme(
                id="t2",
                label="Excluded",
                patterns=[r"ignored phrase"],
                canonical_home="core_03.000_definitions_home.md",
                default_action="exclude",
                notes="",
                compiled=[re.compile(r"ignored phrase", re.IGNORECASE)],
            ),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "band.md"
            path.write_text(
                "#### Canonical Term\n"
                "- O: This does not create new powers.\n"
                "- E: This does not create extra duties.\n"
                "#### Other Term\n"
                "- O: This does not create powers and has ignored phrase.\n",
                encoding="utf-8",
            )
            hits = audit.scan_file(path, themes, max_excerpt=120)
            self.assertEqual(len(hits), 3)
            self.assertEqual(hits[0].action, "canonical")
            self.assertEqual(hits[2].action, "thin")
            dupes = audit.duplicate_clusters(hits)
            self.assertEqual(
                dupes,
                [{"term": "Canonical Term", "theme_id": "t1", "components": ["E", "O"]}],
            )


if __name__ == "__main__":
    unittest.main()
