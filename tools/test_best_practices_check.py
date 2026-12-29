#!/usr/bin/env python3
"""Unit tests for tools/best_practices_check.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import best_practices_check as audit  # noqa: E402


class BestPracticesCheckTest(unittest.TestCase):
    def test_has_all_patterns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "doc.md"
            self.assertFalse(audit.has_all_patterns(p, ["alpha"]))
            p.write_text("alpha and beta", encoding="utf-8")
            self.assertTrue(audit.has_all_patterns(p, ["alpha", "beta"]))
            self.assertFalse(audit.has_all_patterns(p, ["alpha", "gamma"]))

    def test_materialize_reviews_returns_all_domains_on_empty_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            reviews = audit.materialize_reviews(pathlib.Path(tmp))
            self.assertEqual(len(reviews), len(audit.REVIEWS))
            self.assertEqual(
                [r.domain for r in reviews],
                [r.domain for r in audit.REVIEWS],
            )


if __name__ == "__main__":
    unittest.main()
