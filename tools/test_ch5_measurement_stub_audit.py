#!/usr/bin/env python3
"""Unit tests for tools/ch5_measurement_stub_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_measurement_stub_audit as audit  # noqa: E402


class Ch5MeasurementStubAuditTest(unittest.TestCase):
    def _audit_text(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "band.md"
            path.write_text(text, encoding="utf-8")
            return audit.audit_file(path)

    def test_flags_legacy_stub_leaf_without_guidepost(self) -> None:
        text = (
            "#### Def.1 Legacy Leaf\n"
            "*Measurements:*\n"
            "- **Primary:** Placeholder supporting measure only.\n"
        )
        warnings = self._audit_text(text)
        self.assertEqual(len(warnings), 1)
        self.assertIn("legacy_stub_leaf", warnings[0])
        self.assertIn("Def.1 Legacy Leaf", warnings[0])

    def test_passes_leaf_when_guidepost_header_is_present(self) -> None:
        text = (
            "#### Def.2 Migrated Leaf\n"
            "- **How to measure and assess** — guidepost block.\n"
            "*Measurements:*\n"
            "- **Primary:** Placeholder supporting measure only.\n"
        )
        self.assertEqual(self._audit_text(text), [])

    def test_flags_cluster_head_child_stub_for_tier_and_family_routing(self) -> None:
        tier_text = (
            "#### Def.3 Tier Cluster\n"
            "*Measurements:*\n"
            "- **Primary:** Main tier measure.\n"
            "- **Secondary:** Backup measure.\n"
            "##### Def.3a Child Term\n"
            "*Measurements:*\n"
            "- **Primary:** Legacy supporting measure stub.\n"
        )
        tier_warnings = self._audit_text(tier_text)
        self.assertEqual(len(tier_warnings), 1)
        self.assertIn("cluster_head_child_stub", tier_warnings[0])

        family_text = (
            "#### Def.4 Family Cluster\n"
            "*Measurements (family routing):*\n"
            "- Routed to family registry.\n"
            "##### Def.4a Child Term\n"
            "*Measurements:*\n"
            "- **Primary:** Legacy supporting measure stub.\n"
        )
        family_warnings = self._audit_text(family_text)
        self.assertEqual(len(family_warnings), 1)
        self.assertIn("cluster_head_child_stub", family_warnings[0])

    def test_passes_cluster_when_child_has_no_stub_or_head_has_no_routing(self) -> None:
        clean_cluster = (
            "#### Def.5 Clean Cluster\n"
            "*Measurements (family routing):*\n"
            "- Routed to family registry.\n"
            "##### Def.5a Clean Child\n"
            "- **How to measure and assess** — inherits cluster routing.\n"
        )
        self.assertEqual(self._audit_text(clean_cluster), [])

        unrouted_head = (
            "#### Def.6 Unrouted Head\n"
            "Plain prose without head routing.\n"
            "##### Def.6a Child\n"
            "*Measurements:*\n"
            "- **Primary:** Legacy supporting measure stub.\n"
        )
        self.assertEqual(self._audit_text(unrouted_head), [])


if __name__ == "__main__":
    unittest.main()
