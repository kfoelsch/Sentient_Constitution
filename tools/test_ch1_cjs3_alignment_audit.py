#!/usr/bin/env python3
"""Unit tests for tools/ch1_cjs3_alignment_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch1_cjs3_alignment_audit as audit  # noqa: E402


class Ch1Cjs3AlignmentAuditTest(unittest.TestCase):
    def test_load_live_cluster_map_parses_table_and_handles_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            self.assertEqual(audit.load_live_cluster_map(root), {})

            target = root / audit.CLUSTER_MAP_FILE
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                "| Cluster | Name | File | Scope | Frame | Basis |\n"
                "|---|---|---|---|---|---|\n"
                "| **CJS-3.110 §2** | Oversight | f.md | s | f | Chapter Two §3.2, §4 |\n",
                encoding="utf-8",
            )
            self.assertEqual(
                audit.load_live_cluster_map(root),
                {"CJS-3.110 §2": ["3.2", "4"]},
            )

    def test_operational_rule_missing_reports_absent_guidepost_parts(self) -> None:
        complete = audit.OperationalRule("R1", 10, has_o=True, has_e=True, has_c=True)
        self.assertEqual(complete.missing, [])

        partial = audit.OperationalRule("R2", 20, has_o=True, has_e=False, has_c=False)
        self.assertEqual(partial.missing, ["How to measure and assess", "What must hold"])

    def test_extract_direct_refs_basis_refs_and_owner_refs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            auditor = audit.Ch1Cjs3AlignmentAuditor(pathlib.Path(tmp))
            text = (
                "- Chapter Two (*Values and Principles*) basis: §3.2, §6.1\n"
                "See Chapter Two §4 and core_02.000_values_principles.md.\n"
                "Owned by CI and Article IV-A.\n"
            )
            self.assertEqual(auditor._basis_line_refs(text), {"3.2", "6.1"})
            direct = auditor._extract_direct_ch1_refs(text)
            self.assertEqual(direct, ["3.2", "4", "6.1", "linked"])
            owners = auditor._extract_owner_refs(text)
            self.assertIn("CI", owners)
            self.assertIn("Article IV-A", owners)


if __name__ == "__main__":
    unittest.main()
