#!/usr/bin/env python3
"""Unit tests for tools/ch5_entry_format_audit.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import ch5_entry_format_audit as audit


class Ch5EntryFormatAuditTests(unittest.TestCase):
    def test_audit_redundant_suffix_flags_prose_and_allows_constraint_and_meta(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "subcore_08.010_sample.md"
            p.write_text(
                "# Sample\n\n"
                "Bad ref: [Safety (Constitutional)](safety.md#safety-constitutional).\n"
                "Good constraint: [Safety (Constitutional Constraint)](safety.md#s).\n"
                "Good meta: never append `(Constitutional)` to a term.\n",
                encoding="utf-8",
            )
            violations = audit.audit_redundant_suffix(root)
            self.assertEqual(len(violations), 1)
            self.assertIn(":3:", violations[0])

    def test_title_for_details_walks_past_spacers_and_nonentry_widget(self) -> None:
        lines = [
            "# Oversight Leg",
            "",
            "<details>",
            "<summary>Corpus placement (non-operative): file structure</summary>",
            "Body.",
            "</details>",
            "",
            "<br>",
            "<details>",
            "<summary>Trace</summary>",
            "</details>",
        ]
        resolved = audit.title_for_details(lines, 8)
        self.assertEqual(resolved, (0, "# Oversight Leg"))


if __name__ == "__main__":
    unittest.main()
