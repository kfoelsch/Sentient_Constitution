#!/usr/bin/env python3
"""Unit tests for tools/scoring_v1.py."""

from __future__ import annotations

import contextlib
import io
import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import scoring_v1 as scoring  # noqa: E402


class ScoringV1Test(unittest.TestCase):
    def test_weights_sum_to_one_and_overall_computes_weighted_average(self) -> None:
        self.assertAlmostEqual(sum(scoring.WEIGHTS.values()), 1.0)
        uniform = {k: 8.4 for k in scoring.WEIGHTS}
        self.assertAlmostEqual(scoring.overall(uniform), 8.4)

        varied = {
            "rights": 10.0,
            "contestability": 8.0,
            "enforcement": 6.0,
            "boundary": 8.0,
            "epistemic": 8.0,
            "continuity": 10.0,
        }
        expected = 0.25 * 10 + 0.15 * 8 + 0.20 * 6 + 0.15 * 8 + 0.15 * 8 + 0.10 * 10
        self.assertAlmostEqual(scoring.overall(varied), expected)

    def test_validate_bounds(self) -> None:
        scoring.validate("rights", 0.0)
        scoring.validate("rights", 10.0)
        for bad in (-0.1, 10.1):
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as ctx:
                    scoring.validate("rights", bad)
            self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
