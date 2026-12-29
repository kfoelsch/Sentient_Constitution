#!/usr/bin/env python3
"""Unit tests for tools/ch5_measurement_coverage_audit.py."""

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

import ch5_measurement_coverage_audit as audit  # noqa: E402


class Ch5MeasurementCoverageAuditTest(unittest.TestCase):
    def _run(self, seeds: dict, hierarchy: dict) -> tuple[int, str, str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "seeds.json").write_text(json.dumps(seeds), encoding="utf-8")
            (root / "hierarchy.json").write_text(json.dumps(hierarchy), encoding="utf-8")
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            argv = [
                "ch5_measurement_coverage_audit.py",
                "--root",
                str(root),
                "--seeds",
                "seeds.json",
                "--hierarchy",
                "hierarchy.json",
            ]
            with mock.patch.object(sys, "argv", argv):
                with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
                    rc = audit.main()
            return rc, out_buf.getvalue(), err_buf.getvalue()

    def test_aligned_seeds_and_hierarchy_pass(self) -> None:
        seeds = {"terms": {"Wellbeing": {"status": "approved", "ch00_category": "Flourishing"}}}
        hierarchy = {
            "entries": [
                {"term": "Wellbeing", "ch00_measurement": ["Flourishing"]},
                {"term": "Flourishing", "aim_role": "aim_head", "ch00_measurement": ["Flourishing"]},
            ]
        }
        rc, out, err = self._run(seeds, hierarchy)
        self.assertEqual(rc, 0, err)
        self.assertIn("PASS", out)

    def test_flags_pending_missing_mismatched_and_unseeded_leaves(self) -> None:
        seeds = {
            "terms": {
                "PendingTerm": {"status": "pending"},
                "GhostSeed": {"status": "approved", "ch00_category": "Flourishing"},
                "WrongCat": {"status": "approved", "ch00_category": "Oversight"},
            }
        }
        hierarchy = {
            "entries": [
                {"term": "WrongCat", "ch00_measurement": ["Flourishing"]},
                {"term": "UnseededLeaf", "ch00_measurement": ["Continuity"]},
            ]
        }
        rc, _, err = self._run(seeds, hierarchy)
        self.assertEqual(rc, 1)
        self.assertIn("PendingTerm: seed status is not approved", err)
        self.assertIn("GhostSeed: approved seed missing from hierarchy index", err)
        self.assertIn("WrongCat: seed ch00_category 'Oversight' not in hierarchy", err)
        self.assertIn("UnseededLeaf: hierarchy leaf missing approved seed", err)


if __name__ == "__main__":
    unittest.main()
