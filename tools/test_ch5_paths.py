#!/usr/bin/env python3
"""Unit tests for tools/ch5_paths.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_paths as cp  # noqa: E402


class Ch5PathsTest(unittest.TestCase):
    def test_ch5_all_has_no_duplicates_and_covers_index_apex_and_defs(self) -> None:
        self.assertEqual(len(cp.CH5_ALL), len(set(cp.CH5_ALL)))
        self.assertIn(cp.CH5_INDEX, cp.CH5_ALL)
        for p in (*cp.CH5_APEX, *cp.CH5_DEFS):
            self.assertIn(p, cp.CH5_ALL)

    def test_band_parts_are_subsets_of_ch5_bands_and_all_exist_on_disk(self) -> None:
        bands = set(cp.CH5_BANDS)
        for group in (
            cp.CH5_BAND_A_PARTS,
            cp.CH5_BAND_C_PARTS,
            cp.CH5_BAND_I_PARTS,
            cp.CH5_BAND_O_PARTS,
            cp.CH5_BAND_P_PARTS,
        ):
            for p in group:
                self.assertIn(p, bands)
        for rel in cp.CH5_ALL:
            self.assertTrue((ROOT / rel).is_file(), f"Missing Chapter Three file: {rel}")


if __name__ == "__main__":
    unittest.main()
