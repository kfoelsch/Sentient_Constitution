#!/usr/bin/env python3
"""Tests for CITE-TITLE-IN-LINK-01 (a linked chapter or subcore cite carries its title inside the link)."""

from __future__ import annotations

import unittest

from cite_title_in_link_audit import cite_first_fix, fix_text, scan_text

SUB = "subcore_07.040_public_information_office.md#subcore-7-d-public-information-office"
CH = "core_07.000_independent_bodies.md#3-what-makes-an-office-or-forum-independent"


class CiteTitleInLinkAuditTests(unittest.TestCase):
    def test_flags_subcore_gloss_after_link(self) -> None:
        findings = scan_text("x.md", f"Statistics come from the [Subcore 7-D]({SUB}) (*Public Information Office*).")
        self.assertEqual(len(findings), 1)
        self.assertIn("CITE-TITLE-IN-LINK-01", findings[0])
        self.assertIn("[Subcore 7-D Public Information Office](…)", findings[0])

    def test_flags_chapter_section_gloss_after_link(self) -> None:
        findings = scan_text("x.md", f"Funding follows [Chapter Seven §3]({CH}) (*What Makes an Office or Forum Independent*).")
        self.assertEqual(len(findings), 1)

    def test_accepts_title_inside_link(self) -> None:
        self.assertEqual(scan_text("x.md", f"See the [Subcore 7-D Public Information Office]({SUB})."), [])
        self.assertEqual(scan_text("x.md", f"See [Chapter Seven §3 What Makes an Office or Forum Independent]({CH})."), [])

    def test_accepts_lowercase_description_and_unlinked_gloss(self) -> None:
        self.assertEqual(scan_text("x.md", f"See [Subcore 7-D]({SUB}) (*who publishes statistics*)."), [])
        self.assertEqual(scan_text("x.md", "Under Chapter Four (*Foundational Rights*), this holds."), [])
        self.assertEqual(scan_text("x.md", "Under **Chapter Two §19.5** (*Contingent Claims*), this holds."), [])

    def test_accepts_gloss_naming_an_item_inside_a_titled_cite(self) -> None:
        line = f"Listed in [Chapter Seven §4 The Offices and Forums This Constitution Creates]({CH}) (*Public Policy Office*)."
        self.assertEqual(scan_text("x.md", line), [])

    def test_flags_gloss_repeating_title_already_in_link(self) -> None:
        line = f"See [Subcore 7-D — Public Information Office]({SUB}) (*Public Information Office*)."
        self.assertEqual(len(scan_text("x.md", line)), 1)
        fixed, n = fix_text("x.md", line)
        self.assertEqual(n, 1)
        self.assertEqual(fixed, f"See [Subcore 7-D — Public Information Office]({SUB}).")

    def test_ignores_code_headings_and_exempt_file(self) -> None:
        line = f"[Subcore 7-D]({SUB}) (*Public Information Office*)"
        self.assertEqual(scan_text("x.md", f"`{line}`"), [])
        self.assertEqual(scan_text("x.md", f"## {line}"), [])
        self.assertEqual(scan_text("x.md", f"```\n{line}\n```"), [])
        self.assertEqual(scan_text("doc_architecture.md", line), [])

    def test_fix_moves_gloss_into_link_and_keeps_bold(self) -> None:
        text = (
            f"From the [Subcore 7-D]({SUB}) (*Public Information Office*) and "
            f"[**Chapter Seven §3**]({CH}) (*What Makes an Office or Forum Independent*).\n"
        )
        fixed, n = fix_text("x.md", text)
        self.assertEqual(n, 2)
        self.assertEqual(
            fixed,
            f"From the [Subcore 7-D Public Information Office]({SUB}) and "
            f"[**Chapter Seven §3 What Makes an Office or Forum Independent**]({CH}).\n",
        )
        self.assertEqual(scan_text("x.md", fixed), [])


    def test_cite_first_flags_and_fixes_description_first_row(self) -> None:
        line = "- which proposals must be evaluated: [§4.1 The Materiality Threshold](#41-x); and"
        findings = scan_text("x.md", line)
        self.assertEqual(len(findings), 1)
        self.assertIn("CITE-FIRST-01", findings[0])
        self.assertEqual(
            cite_first_fix(line), "- [§4.1 The Materiality Threshold](#41-x): which proposals must be evaluated; and"
        )

    def test_cite_first_keeps_gloss_and_handles_bold_cites(self) -> None:
        line = "  - fees: [Article XXIII-G](core_04.md#g) (*Open-Licensing Fees*)."
        self.assertEqual(cite_first_fix(line), "  - [Article XXIII-G](core_04.md#g) (*Open-Licensing Fees*): fees.")
        self.assertEqual(cite_first_fix("- risk patterns: **§11.3** (*Consolidation Ceiling*)."),
                         "- **§11.3** (*Consolidation Ceiling*): risk patterns.")

    def test_cite_first_flags_parenthetical_trailing_cite(self) -> None:
        line = "  - the recertification wait ([**Article XIII-C**](core_04.md#c) (*Recertification*)); and"
        findings = scan_text("x.md", line)
        self.assertEqual(len(findings), 1)
        self.assertIn("CITE-FIRST-01", findings[0])
        self.assertEqual(
            cite_first_fix(line),
            "  - [**Article XIII-C**](core_04.md#c) (*Recertification*): the recertification wait; and",
        )
        self.assertIsNone(cite_first_fix("  - a plain note (for example);"))

    def test_cite_first_flags_several_trailing_cites(self) -> None:
        line = "- stays easy to verify (**Article XX-A** (*Comprehensibility*) and **Article XVIII-A** (*Auditability*));"
        self.assertEqual(
            cite_first_fix(line),
            "- **Article XX-A** (*Comprehensibility*) and **Article XVIII-A** (*Auditability*): stays easy to verify;",
        )

    def test_cite_first_flags_labeled_item(self) -> None:
        line = "- **Procurement capture:** steering a procurement toward a party ([Article XV-A](core_04.md#a) (*Non-Capture Structure*));"
        fixed = "- **Procurement capture** ([Article XV-A](core_04.md#a) (*Non-Capture Structure*)): steering a procurement toward a party;"
        findings = scan_text("x.md", line)
        self.assertEqual(len(findings), 1)
        self.assertIn("CITE-FIRST-01", findings[0])
        self.assertEqual(cite_first_fix(line), fixed)
        self.assertEqual(scan_text("x.md", fixed), [])

    def test_cite_first_labeled_item_keeps_note_and_definition_links(self) -> None:
        self.assertEqual(
            cite_first_fix("- **Pretextual removal:** a removal to retaliate ([Article XV-C](c.md#c) (*Removal for Cause*), its anti-pretext floor)."),
            "- **Pretextual removal** ([Article XV-C](c.md#c) (*Removal for Cause*), its anti-pretext floor): a removal to retaliate.",
        )
        self.assertEqual(
            cite_first_fix("  - **Fraud:** falsifying a filing ([Record Integrity](definitions/a.md#defa-s118-record-integrity)); and"),
            "  - **Fraud** ([Record Integrity](definitions/a.md#defa-s118-record-integrity)): falsifying a filing; and",
        )

    def test_cite_first_ignores_labeled_rules_with_a_source(self) -> None:
        self.assertIsNone(cite_first_fix("- **Gaps:** Track and fix gaps (**Article XVIII-A** (*Auditability*))."))
        self.assertIsNone(cite_first_fix("- **Stay:** the order holds. It ends in a month (**Article XVIII-A** (*Auditability*))."))
        self.assertIsNone(cite_first_fix("- **Every body** publishes its map (**Article XVIII-A** (*Auditability*))."))

    def test_cite_first_ignores_cite_first_rows_and_labeled_fields(self) -> None:
        self.assertIsNone(cite_first_fix("- [§4.1 The Materiality Threshold](#41-x): which proposals must be evaluated;"))
        self.assertIsNone(cite_first_fix("- its outcome measure: [Wellbeing](defs.md#wellbeing);"))
        self.assertIsNone(cite_first_fix("- see the rules in [§4.1 Threshold](#41-x) for details;"))
        self.assertIsNone(cite_first_fix("- **Label:** [§4.1 Threshold](#41-x);"))


if __name__ == "__main__":
    unittest.main()
