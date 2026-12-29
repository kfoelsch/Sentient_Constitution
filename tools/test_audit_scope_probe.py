#!/usr/bin/env python3
"""Unit tests for tools/audit_scope_probe.py."""

from __future__ import annotations

import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import audit_scope_probe as probe  # noqa: E402


class AuditScopeProbeTest(unittest.TestCase):
    def test_audit_targets_excludes_tests_translations_writes_and_never(self) -> None:
        fake_reg = {
            "targets": {
                "good-audit": {"category": "hygiene", "run": "auto", "writes": False},
                "test-target": {"category": "tests", "run": "auto", "writes": False},
                "trans-target": {"category": "translations", "run": "auto", "writes": False},
                "writer-target": {"category": "generated", "run": "auto", "writes": True},
                "disabled-target": {"category": "hygiene", "run": "never", "writes": False},
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            reg_path = pathlib.Path(tmp) / "audit_registry.json"
            reg_path.write_text(json.dumps(fake_reg), encoding="utf-8")
            with mock.patch.object(probe, "AUDIT_REGISTRY", reg_path):
                self.assertEqual(probe.audit_targets(), ["good-audit"])

    def test_static_check_passes_on_repo_and_flags_unclassified_target(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = probe.static_check()
        self.assertEqual(rc, 0, buf.getvalue())
        self.assertIn("PASS: AUDIT-SCOPE-01", buf.getvalue())

        buf2 = io.StringIO()
        with mock.patch.object(probe, "audit_targets", return_value=["unclassified-fake-audit"]):
            with contextlib.redirect_stdout(buf2):
                rc2 = probe.static_check()
        self.assertEqual(rc2, 1)
        self.assertIn("unclassified-fake-audit: audit target is not classified", buf2.getvalue())


if __name__ == "__main__":
    unittest.main()
