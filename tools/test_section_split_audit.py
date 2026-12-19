#!/usr/bin/env python3
"""Tests for SECTION-SPLIT-01 (a section with several major groups is split into subsections)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

import section_split_audit as ssa

TRACE = "<details>\n<summary>Trace</summary>\n\n- **Upstream:**\n- **Read with:**\n\n</details>\n\n<br>\n\n"


def section(body: str, number: str = "3", title: str = "Independence and Placement") -> str:
    return f"### {number}. {title}\n\n{TRACE}*In plain terms: x.*\n\nLead-in.\n\n{body}\n### {int(number) + 1}. Next\n\nText.\n"


def found(text: str, rel: str = "subcore_07.030_public_stewardship_office.md") -> list[str]:
    return [m for _r, _s, m in ssa.check_text(rel, text)]


class SectionSplitTests(unittest.TestCase):
    def test_standalone_labels_flagged(self):
        body = "**Who sits:**\n\n- **Seats:** a.\n\n**Free from pressure:**\n\n- **No direction:** b.\n"
        out = found(section(body))
        self.assertEqual(len(out), 1)
        self.assertIn("'Who sits', 'Free from pressure'", out[0])

    def test_group_items_flagged(self):
        body = "- **What the office publishes:**\n  - **Guidance:** a.\n- **Answer and follow-up:**\n  - **Response:** b.\n"
        self.assertEqual(len(found(section(body, "6", "Stewardship Guidance"))), 1)

    def test_one_group_passes(self):
        body = "- **Its powers:**\n  - **Ask:** a.\n- **Advice:** a run-in item with text is not a group.\n"
        self.assertEqual(found(section(body)), [])

    def test_section_with_subsections_passes(self):
        body = "#### 3.1 Who Sits\n\nLead.\n\n**A:**\n\n- x\n\n**B:**\n\n- y\n"
        self.assertEqual(found(section(body)), [])

    def test_section_one_is_exempt(self):
        body = "**Scope:** The office:\n\n- **Looking ahead:**\n  - a;\n- **Plans:**\n  - b.\n"
        self.assertEqual(found(section(body, "1", "Purpose, Role, and Scope")), [])

    def test_labels_inside_widgets_and_fences_ignored(self):
        body = "<details>\n<summary>x</summary>\n\n**A:**\n\n**B:**\n\n</details>\n\n```\n- **C:**\n- **D:**\n```\n"
        self.assertEqual(found(section(body)), [])

    def test_nested_and_quoted_labels_ignored(self):
        body = "- **Group:**\n  - **Inner one:**\n  - **Inner two:**\n> **Quoted:**\n"
        self.assertEqual(found(section(body)), [])


class BaselineTests(unittest.TestCase):
    def test_new_finding_fails_and_baseline_shrinks(self):
        bad = section("**A:**\n\n- x\n\n**B:**\n\n- y\n")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            f = root / "subcore_07.030_public_stewardship_office.md"
            f.write_text(bad, encoding="utf-8")
            self.assertEqual(len(ssa.audit(root)), 1)
            # --write-baseline only shrinks: it cannot absorb a new finding.
            self.assertEqual(len(ssa.audit(root, shrink=True)), 1)
            ssa.write_initial_baseline(root)
            self.assertEqual(ssa.audit(root), [])
            f.write_text(section("Fixed.\n"), encoding="utf-8")
            self.assertTrue(any("resolved baseline entry" in m for m in ssa.audit(root)))

    def test_copy_artifacts_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "subcore_07.030_public_stewardship_office 2.md").write_text(section("**A:**\n\n**B:**\n"), encoding="utf-8")
            self.assertEqual(ssa.audit(root), [])


if __name__ == "__main__":
    unittest.main()
