#!/usr/bin/env python3
"""Unit tests for tools/cjs_operational_cluster_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import cjs_operational_cluster_audit as audit  # noqa: E402


class CjsOperationalClusterAuditTest(unittest.TestCase):
    def test_find_cjs1_inline_odef_clusters_flags_inline_and_exempts_parse_and_pointers(self) -> None:
        body = (
            "Sample Inline Cluster\n"
            "- **What it is**\n"
            "  - **In scope:** X.\n\n"
            "Read with CJS-3.110\n"
            "- **What it is**\n"
        )
        findings = audit.find_cjs1_inline_odef_clusters("CJS-0.110 §1 Scope", body)
        self.assertEqual(len(findings), 1)
        self.assertIn("Sample Inline Cluster", findings[0])

        self.assertEqual(
            audit.find_cjs1_inline_odef_clusters("CJS-3.140 §13 Format", body),
            [],
        )

    def test_audit_operational_legacy_op_lines_flags_legacy_and_passes_guidepost(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            target = root / audit.OPERATIONAL_BAND_FILES[0]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                "Sample Term\n- **What it is**\n  Clean.\n",
                encoding="utf-8",
            )
            self.assertEqual(audit.audit_operational_legacy_op_lines(root), [])

            target.write_text(
                "Legacy Term\n- OP-O: old marker\n- OP-C: old floor\n",
                encoding="utf-8",
            )
            findings = audit.audit_operational_legacy_op_lines(root)
            self.assertEqual(len(findings), 2)
            self.assertIn(":2:", findings[0])
            self.assertIn(":3:", findings[1])

    def test_audit_compass_and_frames_reports_missing_compass_and_incomplete_trace(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            missing_findings = audit.audit_compass_and_frames(root)
            self.assertEqual(len(missing_findings), 1)
            self.assertIn("Missing required file", missing_findings[0])

            compass = root / audit.OPERATIONAL_COMPASS_FILE
            compass.parent.mkdir(parents=True, exist_ok=True)
            compass.write_text(
                "**Cluster map**\n- CJS-3.110 §2 Oversight\n</details>\n",
                encoding="utf-8",
            )
            band = root / audit.OPERATIONAL_BAND_FILES[0]
            band.write_text(
                "## CJS-3.110 §2 Oversight\n"
                "<details>\n"
                '<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n'
                "- Upstream: none.\n"
                "</details>\n",
                encoding="utf-8",
            )
            findings = audit.audit_compass_and_frames(root)
            joined = "\n".join(findings)
            self.assertIn("expected 22", joined)
            self.assertIn("missing Constitutional frame", joined)
            self.assertIn("missing Chapter Two basis", joined)


if __name__ == "__main__":
    unittest.main()
