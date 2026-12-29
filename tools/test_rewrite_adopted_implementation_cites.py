#!/usr/bin/env python3
"""Unit tests for tools/rewrite_adopted_implementation_cites.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import rewrite_adopted_implementation_cites as rw  # noqa: E402


class RewriteAdoptedImplementationCitesTest(unittest.TestCase):
    def test_family_token_and_rewrite_text(self) -> None:
        self.assertEqual(rw.family_token("CI-4.205 §2"), "CI-4.205")
        self.assertIsNone(rw.family_token("No token"))

        data = {
            "layers": {
                "ci": {
                    "groups": [
                        {"entries": [{"id": "CI-4.205", "file": "z_corpus_institutions/ci_04.205.md"}]}
                    ]
                }
            }
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            src = root / "core_04.000_rights_part_a.md"
            text = (
                "See `corpus_institutions.md` **CI-4.205** and "
                "[CI-4.205](corpus_institutions.md#s1).\n"
            )
            out = rw.rewrite_text(text, src, root, data)
            self.assertEqual(
                out,
                "See [**CI-4.205**](z_corpus_institutions/ci_04.205.md) and "
                "[**CI-4.205**](z_corpus_institutions/ci_04.205.md).\n",
            )


if __name__ == "__main__":
    unittest.main()
