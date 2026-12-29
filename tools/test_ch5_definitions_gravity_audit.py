#!/usr/bin/env python3
"""Unit tests for tools/ch5_definitions_gravity_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_definitions_gravity_audit as audit  # noqa: E402


class Ch5DefinitionsGravityAuditTest(unittest.TestCase):
    def test_clean_definition_and_intro_prose_pass(self) -> None:
        text = (
            "Introductory prose mentioning quorum and standing committee is ignored.\n\n"
            "Sample Term\n"
            "- O: Clear operational meaning without governance machinery.\n"
            "- E: Evidence-based evaluation.\n"
            "- C: Consequence criteria.\n"
        )
        self.assertEqual(audit.audit_blocks(text, "band.md"), [])

    def test_flags_authority_procedure_and_machinery_rules(self) -> None:
        text = (
            "Creepy Term\n"
            "- O: Requires a quorum and veto authority.\n"
            "- E: Must act within 30 calendar days after a public comment period.\n"
            "- C: Escalated through a standing committee and appeal ladder.\n"
        )
        findings = audit.audit_blocks(text, "band.md")
        joined = "\n".join(findings)
        self.assertIn("RS-CH5-GW-001 / authority_quorum", joined)
        self.assertIn("RS-CH5-GW-001 / authority_veto", joined)
        self.assertIn("RS-CH5-GW-002 / procedure_within_n_days", joined)
        self.assertIn("RS-CH5-GW-002 / procedure_public_comment", joined)
        self.assertIn("RS-CH5-GW-003 / machinery_standing_committee", joined)
        self.assertIn("RS-CH5-GW-003 / machinery_appeal_ladder", joined)

    def test_article_density_threshold(self) -> None:
        nine_refs = " ".join(f"Article {r}" for r in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"))
        ok_text = f"Nine Refs\n- O: Cites {nine_refs}.\n"
        self.assertEqual(audit.audit_blocks(ok_text, "band.md"), [])

        ten_refs = f"{nine_refs} Article X"
        bad_text = f"Ten Refs\n- O: Cites {ten_refs}.\n"
        findings = audit.audit_blocks(bad_text, "band.md")
        self.assertEqual(len(findings), 1)
        self.assertIn("RS-CH5-GW-004 / article_density", findings[0])


if __name__ == "__main__":
    unittest.main()
