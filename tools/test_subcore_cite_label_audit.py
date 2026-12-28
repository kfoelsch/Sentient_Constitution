#!/usr/bin/env python3
"""Tests for SUBCORE-CITE-01 (Subcore N-X label) and SUBCORE-CITE-02 (title required)."""

from __future__ import annotations

import unittest

from subcore_cite_label_audit import scan_text

LABELS = {
    "subcore_08.050_system_certification_record_contents.md": "Subcore 8-E",
    "subcore_04.050_data_types.md": "Subcore 4-A",
    "subcore_20.030_voting_entitlement.md": "Subcore 20-C",
    "subcore_07.finance_tax.md": "Public Tax Office",
}
T10 = "subcore_08.050_system_certification_record_contents.md#3-x"
T4 = "subcore_04.050_data_types.md#10133-reserved-rights"
T20 = "subcore_20.030_voting_entitlement.md#subcore-20-c-voting-entitlement"


class SubcoreCiteLabelTests(unittest.TestCase):
    def _scan(self, text: str, rel: str = "core_08.000_x.md") -> list[str]:
        return scan_text(rel, text, LABELS)

    def test_flags_unlabelled_link(self) -> None:
        self.assertEqual(len(self._scan(f"See the [record contents]({T10}).")), 1)

    def test_office_title_required_for_named_office(self) -> None:
        target = "z_subcore_offices/subcore_07.finance_tax.md#5-tax"
        self.assertEqual(self._scan(f"See [Public Tax Office §5]({target})."), [])
        self.assertEqual(len(self._scan(f"See [tax rules]({target}).")), 1)
        self.assertEqual(len(self._scan("See [x](subcore_07.finance_unknown.md).")), 1)

    def test_accepts_label_in_link_text(self) -> None:
        self.assertEqual(self._scan(f"See [Subcore 8-E §3 Record Contents]({T10})."), [])

    def test_accepts_bold_label_and_plural(self) -> None:
        self.assertEqual(self._scan(f"See [**Subcore 8-E** §3]({T10}) and [Subcores 10-A and 4-A]({T4})."), [])

    def test_accepts_label_elsewhere_on_line(self) -> None:
        self.assertEqual(self._scan(f"[**Type I**]({T4}) (Subcore 4-A) applies."), [])

    def test_label_must_match_target(self) -> None:
        self.assertEqual(len(self._scan(f"[**Type I**]({T4}) (Subcore 8-E) applies.")), 1)

    def test_label_prefix_does_not_match_longer_number(self) -> None:
        self.assertEqual(len(self._scan(f"[**Type I**]({T4}) (Subcore 4-AB) applies.")), 1)

    def test_skips_chapter_three_definitions(self) -> None:
        self.assertEqual(self._scan("[Subcore 3-L — Band](core_03.000_definitions_home.md#band)"), [])

    def test_skips_footers_headings_fences_and_self_links(self) -> None:
        text = (
            f"**Next file:** [next]({T10})\n"
            f"## Heading [x]({T10})\n"
            "```\n"
            f"[x]({T10})\n"
            "```\n"
        )
        self.assertEqual(self._scan(text), [])
        self.assertEqual(self._scan("[x](#3-x)\n[Subcore 4-A — y](subcore_04.050_data_types.md#a)", "subcore_04.050_data_types.md"), [])

    def test_flags_unknown_subcore_file(self) -> None:
        self.assertEqual(len(self._scan("[x](subcore_99.010_unknown.md)")), 1)

    # SUBCORE-CITE-02: title required on bare file-level subcore links
    def test_flags_bare_subcore_link_without_title(self) -> None:
        findings = self._scan(f"Applying [Subcore 20-C]({T20}) as written.")
        self.assertEqual(len(findings), 1)
        self.assertIn("SUBCORE-CITE-02", findings[0])

    def test_flags_bare_subcore_link_with_lowercase_note(self) -> None:
        findings = self._scan(f"Applying [Subcore 20-C]({T20}) (*voting rules*) as written.")
        self.assertEqual(len(findings), 1)
        self.assertIn("SUBCORE-CITE-02", findings[0])

    def test_accepts_subcore_title_in_link_text(self) -> None:
        self.assertEqual(self._scan(f"Applying [Subcore 20-C Voting Entitlement]({T20}) as written."), [])
        self.assertEqual(self._scan(f"Applying [Subcore 20-C — Voting Entitlement]({T20}) as written."), [])

    def test_accepts_subcore_title_in_following_gloss(self) -> None:
        self.assertEqual(self._scan(f"Applying [Subcore 20-C]({T20}) (*Voting Entitlement*) as written."), [])

    def test_accepts_parenthetical_subcore_after_name(self) -> None:
        self.assertEqual(self._scan(f"The Voting Entitlement rules ([Subcore 20-C]({T20})) apply."), [])

    def test_skips_links_between_parts_of_same_multifile_subcore(self) -> None:
        labels = {
            **LABELS,
            "subcore_04.010_data_types.md": "Subcore 4-A",
            "subcore_04.030_data_types_open_and_audit.md": "Subcore 4-A",
        }
        self.assertEqual(
            scan_text(
                "subcore_04.010_data_types.md",
                "See [§12 Data Classifications](subcore_04.030_data_types_open_and_audit.md#12-data-classifications).",
                labels,
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()
