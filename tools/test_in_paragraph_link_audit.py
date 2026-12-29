#!/usr/bin/env python3
"""Unit tests for LINK-IN-PARA-01 (tools/in_paragraph_link_audit.py)."""

from __future__ import annotations

import unittest

import in_paragraph_link_audit as audit


class InParagraphLinkAuditTests(unittest.TestCase):
    def test_strip_nav_blocks_removes_details_and_inline_definitions(self) -> None:
        text = (
            "<details>\n<summary>Trace</summary>\n[Link](a.md)\n</details>\n"
            '<strong><span style="color: #2563eb;">Definition:</span></strong> [Def](b.md)\n'
            "Operative sentence with [Real](c.md).\n"
        )
        stripped = audit.strip_nav_blocks(text)
        self.assertNotIn("a.md", stripped)
        self.assertNotIn("b.md", stripped)
        self.assertIn("c.md", stripped)

    def test_audit_proof_cases_catches_missing_required_and_forbidden_links(self) -> None:
        text = (
            "## §1 Scope\n\n"
            "This body links [Forbidden](bad.md#x) instead of the required term.\n"
        )
        proofs = [
            {
                "id": "p1",
                "file": "sample.md",
                "heading_contains": "Scope",
                "body_must_contain": ["required fragment"],
                "body_must_not_link_href": ["bad.md"],
            },
            {
                "id": "p2",
                "file": "sample.md",
                "heading_exact": "§9 Missing",
            },
        ]
        findings = audit.audit_proof_cases("sample.md", text, proofs)
        rules = {f.rule for f in findings}
        self.assertEqual(
            rules,
            {"proof-required-missing", "proof-forbidden-link", "proof-section-missing"},
        )

    def test_collect_operative_links_detects_trigger_and_skips_excluded_lines(self) -> None:
        text = (
            "# Heading [Skip](h.md)\n"
            "| Table | [Skip](t.md) |\n"
            "**Next file:** [Skip](n.md)\n"
            "> Quote [Skip](q.md)\n"
            "Must stay consistent with [Rule](r.md).\n"
            "Plain link [Other](o.md).\n"
        )
        hits = audit.collect_operative_links("z_corpus_systems/cs_04.305_sample.md", text)
        self.assertEqual([h.href for h in hits], ["r.md", "o.md"])
        self.assertTrue(hits[0].adopted_implementation)
        self.assertTrue(hits[0].has_trigger)
        self.assertFalse(hits[1].has_trigger)


if __name__ == "__main__":
    unittest.main()
