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

    def test_run_in_labels_flagged(self):
        body = "**Gift register:** Each body keeps one.\n\n- a\n\n**Gift threshold:** The adopter sets it.\n"
        out = found(section(body, "6", "Gifts"))
        self.assertEqual(len(out), 1)
        self.assertIn("'Gift register', 'Gift threshold'", out[0])

    def test_navigation_and_grounding_lines_are_not_groups(self):
        body = "**Grounded in:** x.\n\n**Previous file:** [a](a.md)\n\n**Next file:** [b](b.md)\n"
        self.assertEqual(found(section(body)), [])

    def test_long_subsection_with_three_groups_flagged(self):
        group = "- **{}:**\n  - " + "word " * 80 + "\n"
        body = "#### 3.1 Inside a Body\n\nLead.\n\n" + "".join(group.format(g) for g in "ABC")
        out = found(section(body))
        self.assertEqual(len(out), 1)
        self.assertIn("§3.1 Inside a Body has 3 major groups", out[0])
        self.assertIn("§3.1.1", out[0])

    def test_short_or_two_group_or_split_subsection_passes(self):
        group = "- **{}:**\n  - " + "word " * 150 + "\n"
        short = "#### 3.1 X\n\nLead.\n\n- **A:**\n  - a\n- **B:**\n  - b\n- **C:**\n  - c\n"
        two = "#### 3.1 X\n\nLead.\n\n" + group.format("A") + group.format("B")
        done = "#### 3.1 X\n\n" + "".join(f"##### 3.1.{i} T\n\n" + group.format("G") for i in (1, 2, 3))
        for body in (short, two, done):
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

    def test_binding_implementation_and_definitions_are_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in ("z_subcore_definitions/example.md", "z_corpus_forum/example.md"):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(section("**A:**\n\n- x\n\n**B:**\n\n- y\n"), encoding="utf-8")
            self.assertEqual(len(ssa.audit(root)), 2)


if __name__ == "__main__":
    unittest.main()
