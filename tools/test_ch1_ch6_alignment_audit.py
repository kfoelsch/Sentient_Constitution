#!/usr/bin/env python3
"""Unit tests for tools/ch1_ch6_alignment_audit.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch1_ch6_alignment_audit as audit  # noqa: E402


class Ch1Ch6AlignmentAuditTest(unittest.TestCase):
    def test_slugify_heading_and_article_family(self) -> None:
        self.assertEqual(audit.slugify_heading("Article I-A: Survival & Dignity"), "article-i-a-survival-dignity")
        self.assertEqual(audit.article_family("I-A"), "survival/resources")
        self.assertEqual(audit.article_family("VI"), "equality/access")
        self.assertEqual(audit.article_family("X-B"), "agency/participation")

    def test_measurement_families_and_infer_ch1_basis(self) -> None:
        families = audit.measurement_families_for(
            "Protects wellbeing, reduces ecological footprint, and requires timely resolution."
        )
        self.assertIn("Wellbeing", families)
        self.assertIn("Ecological Footprint / Environmental Preconditions", families)
        self.assertIn("Timely Resolution", families)

        art = audit.Article(
            article_id="I-A",
            title="Survival and Safety",
            file="core_04.000_rights_part_a.md",
            line=10,
            level=4,
            family="survival/resources",
            body="Ensures survival and safety with transparent disclosure.",
        )
        basis = audit.infer_ch1_basis(art)
        self.assertIn("2", basis)
        self.assertIn("3.1", basis)
        self.assertIn("3.2", basis)

    def test_normalize_target_resolves_local_and_skips_external(self) -> None:
        self.assertIsNone(audit.normalize_target("core_04.000_rights_part_a.md", "https://example.org"))
        self.assertEqual(
            audit.normalize_target("core_04.000_rights_part_a.md", "core_02.000_values_principles.md#s1"),
            ("core_02.000_values_principles.md", "s1"),
        )


if __name__ == "__main__":
    unittest.main()
