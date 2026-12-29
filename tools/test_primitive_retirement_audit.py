#!/usr/bin/env python3
"""Unit tests for tools/primitive_retirement_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import primitive_retirement_audit as audit  # noqa: E402


class PrimitiveRetirementAuditTest(unittest.TestCase):
    def test_clean_file_and_missing_file_return_no_findings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "clean.md").write_text(
                "# Clean\n\nUses current CJS-3.105 and core references.\n",
                encoding="utf-8",
            )
            self.assertEqual(audit.scan_file(root, "clean.md"), [])
            self.assertEqual(audit.scan_file(root, "does_not_exist.md"), [])

    def test_flags_retired_codes_terms_and_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "legacy.md").write_text(
                "Line 1: PRIM1 and PROT2\n"
                "Line 2: CP-PCH1 reference\n"
                "Line 3: legacy primitives in corpus_primitives.md\n"
                "Line 4: INST-PROTO-3 rule\n",
                encoding="utf-8",
            )
            findings = audit.scan_file(root, "legacy.md")
            kinds = {f.kind for f in findings}
            self.assertIn("retired PRIM code", kinds)
            self.assertIn("retired PROT code", kinds)
            self.assertIn("retired CP joint-structure abbreviation", kinds)
            self.assertIn("retired primitive term", kinds)
            self.assertIn("retired corpus_primitives path", kinds)
            self.assertIn("retired INST-PROTO code", kinds)
            self.assertEqual(findings[0].file, "legacy.md")
            self.assertEqual(findings[0].line, 1)


if __name__ == "__main__":
    unittest.main()
