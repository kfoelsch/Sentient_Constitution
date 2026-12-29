#!/usr/bin/env python3
"""Unit tests for tools/family_map_lib.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import family_map_lib as lib  # noqa: E402


class FamilyMapLibTest(unittest.TestCase):
    def test_family_files_and_resolve_section_file(self) -> None:
        data = {
            "layers": {
                "ci": {
                    "groups": [
                        {
                            "entries": [
                                {"id": "CI-4.205", "file": "z_corpus_institutions/ci_04.205.md"},
                                {"id": "CI-9.999", "file": "z_corpus_institutions/reserved.md", "status": "reserved"},
                            ]
                        }
                    ]
                }
            },
            "cjs12_section_homes": {"1.2": "z_corpus_joint_structure/cjs_00.110.md"},
            "cs_section_homes": {"4.345": "z_corpus_systems/cs_04.345.md"},
        }
        files = lib.family_files(data)
        self.assertEqual(files["CI-4.205"], "z_corpus_institutions/ci_04.205.md")
        self.assertEqual(files["CI-4"], "z_corpus_institutions/ci_04.205.md")
        self.assertNotIn("CI-9.999", files)
        self.assertIn("CJS-0.105", files)

        self.assertEqual(lib.resolve_section_file(data, "**CI-4.205**"), "z_corpus_institutions/ci_04.205.md")
        self.assertEqual(lib.resolve_section_file(data, "CJS-1.2"), "z_corpus_joint_structure/cjs_00.110.md")
        self.assertEqual(lib.resolve_section_file(data, "CS-4.345"), "z_corpus_systems/cs_04.345.md")


if __name__ == "__main__":
    unittest.main()
