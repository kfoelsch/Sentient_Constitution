#!/usr/bin/env python3
"""Unit tests for tools/cjs3_cluster_term_order_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import cjs3_cluster_term_order_audit as audit  # noqa: E402


class Cjs3ClusterTermOrderAuditTest(unittest.TestCase):
    def test_sortable_terms_skips_pinned_preface_and_lowercase_floors(self) -> None:
        body = (
            "Role-definition reading rule\n"
            "- **What it is**\n\n"
            "cluster floor title\n"
            "- **What it is**\n\n"
            "Alpha Term\n"
            "- **What it is**\n\n"
            "Beta Term\n"
            "- **What it is**\n"
        )
        self.assertEqual(
            audit.sortable_terms("CJS-3.105 §0 Preface", body),
            ["Alpha Term", "Beta Term"],
        )

    def test_audit_file_passes_sorted_and_flags_unsorted_subsection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            ok = root / "ok.md"
            ok.write_text(
                "## CJS-3.110 §2 Sample\n\n"
                "Alpha Term\n- **What it is**\n\n"
                "Beta Term\n- **What it is**\n",
                encoding="utf-8",
            )
            self.assertEqual(audit.audit_file(root, ok), [])

            bad = root / "bad.md"
            bad.write_text(
                "## CJS-3.110 §2 Sample\n\n"
                "Zeta Term\n- **What it is**\n\n"
                "Alpha Term\n- **What it is**\n",
                encoding="utf-8",
            )
            findings = audit.audit_file(root, bad)
            self.assertEqual(len(findings), 1)
            self.assertIn("CJS-3.110 §2", findings[0])
            self.assertIn("'Alpha Term' should come before 'Zeta Term'", findings[0])


if __name__ == "__main__":
    unittest.main()
