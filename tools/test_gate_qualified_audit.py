#!/usr/bin/env python3
"""Unit tests for tools/gate_qualified_audit.py (GATE-QUALIFIED-01)."""

from __future__ import annotations

import unittest

from gate_qualified_audit import bare_gate_phrases, scan_text


class GateQualifiedAuditTests(unittest.TestCase):
    def test_flags_bare_gate(self) -> None:
        self.assertEqual(bare_gate_phrases("The plan stops at a gate before widening."), ["a gate"])
        self.assertEqual(bare_gate_phrases("No gate may be skipped."), ["no gate"])
        self.assertEqual(bare_gate_phrases("Pass the gate before deployment."), ["the gate"])
        self.assertEqual(bare_gate_phrases("Each gate requires evidence."), ["each gate"])

    def test_accepts_qualified_gates(self) -> None:
        lines = [
            "Pass the Adoption Transition gate before phase two.",
            "Standing intake enforces the verified-input gate.",
            "Candidates pass the competency gate before the draw.",
            "A Class A system passes the go-live gate.",
            "The certification gate and legitimacy gate both hold.",
            "The outstanding-lock gate and narrow gate apply.",
            "Check the gate of the Adoption Transition plan.",
            "See the gate above for the threshold.",
            "The gate that opens phase two is auditable.",
        ]
        for line in lines:
            self.assertEqual(bare_gate_phrases(line), [], msg=f"unexpected flag on: {line}")

    def test_ignores_code_and_doc_architecture(self) -> None:
        self.assertEqual(scan_text("core_04.060_rights_part_g.md", "```\nthe gate\n```"), [])
        self.assertEqual(scan_text("doc_architecture.md", "Pass the gate."), [])


if __name__ == "__main__":
    unittest.main()
