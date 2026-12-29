#!/usr/bin/env python3
"""Unit tests for tools/validate_ai_manifests.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import validate_ai_manifests as validator  # noqa: E402


class ValidateAiManifestsTest(unittest.TestCase):
    def test_without_generation_time_strips_nested_timestamps(self) -> None:
        payload = {
            "generated_at": "2026-12-29T00:00:00Z",
            "items": [{"name": "a", "generated_at": "skip"}],
        }
        self.assertEqual(
            validator.without_generation_time(payload),
            {"items": [{"name": "a"}]},
        )

    def test_validate_section_manifest_checks_line_ranges(self) -> None:
        ok = {
            "files": {
                "core_00.md": {
                    "total_lines": 20,
                    "sections": [{"header": "H", "level": 1, "line_start": 1, "line_end": 20}],
                }
            }
        }
        validator.validate_section_manifest(ok)

        bad = {
            "files": {
                "core_00.md": {
                    "total_lines": 10,
                    "sections": [{"header": "H", "level": 1, "line_start": 1, "line_end": 25}],
                }
            }
        }
        with self.assertRaises(SystemExit):
            validator.validate_section_manifest(bad)

    def test_validate_definition_registry_and_id_resolver(self) -> None:
        reg_ok = {
            "definition_count": 1,
            "definitions": [
                {
                    "term": "Wellbeing",
                    "source_file": "definitions/safety.md",
                    "anchor": "#wellbeing",
                    "line_start": 1,
                    "line_end": 10,
                    "category": "independent",
                }
            ],
        }
        validator.validate_definition_registry(reg_ok)

        reg_bad = dict(reg_ok, definition_count=2)
        with self.assertRaises(SystemExit):
            validator.validate_definition_registry(reg_bad)

        resolver_ok = {
            "cannot_narrow_core": True,
            "ids": {"CI-4.205": {"file": "ci.md", "kind": "section"}},
            "topics": [{"id": "CJS-R01", "primary_owners": ["CI-4.205"]}],
            "definitions": [{"term": "Wellbeing"}],
            "steward_doors": {"index": "implementation/steward_owner_clock_index.json"},
        }
        validator.validate_id_resolver(resolver_ok)

        resolver_bad = dict(resolver_ok, cannot_narrow_core=False)
        with self.assertRaises(SystemExit):
            validator.validate_id_resolver(resolver_bad)


if __name__ == "__main__":
    unittest.main()
