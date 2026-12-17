#!/usr/bin/env python3
"""Tests for DEF-MEMBER-LIST-01 (definition cluster/topic-group member list grouping)."""

from __future__ import annotations

import unittest

from definition_member_list_audit import MAX_ITEMS, scan_text


class DefinitionMemberListAuditTests(unittest.TestCase):
    def test_accepts_short_flat_list(self) -> None:
        items = "\n".join(f"- [Item {i}](x.md#i{i})" for i in range(1, MAX_ITEMS + 1))
        text = f"**Cluster members.** This cluster comprises:\n\n{items}\n"
        self.assertEqual(scan_text("definitions/x.md", text), [])

    def test_flags_long_flat_cluster_list(self) -> None:
        items = "\n".join(f"- [Item {i}](x.md#i{i})" for i in range(1, MAX_ITEMS + 2))
        text = f"**Cluster members.** This cluster comprises:\n\n{items}\n"
        findings = scan_text("definitions/x.md", text)
        self.assertEqual(len(findings), 1)
        self.assertIn("7 top-level bullets", findings[0].message)

    def test_flags_long_flat_topic_group_list(self) -> None:
        items = "\n".join(f"- [Item {i}](x.md#i{i})" for i in range(1, 10))
        text = f"**Topic group members.** This group comprises:\n{items}\n"
        findings = scan_text("definitions/x.md", text)
        self.assertEqual(len(findings), 1)
        self.assertIn("9 top-level bullets", findings[0].message)

    def test_accepts_categorized_list(self) -> None:
        text = (
            "**Topic group members.** This group comprises:\n"
            "- **Core:**\n"
            "  - [A](x.md#a)\n"
            "  - [B](x.md#b)\n"
            "  - [C](x.md#c)\n"
            "- **Secondary:**\n"
            "  - [D](x.md#d)\n"
            "  - [E](x.md#e)\n"
            "  - [F](x.md#f)\n"
            "  - [G](x.md#g)\n"
        )
        self.assertEqual(scan_text("definitions/x.md", text), [])

    def test_flags_overlong_category(self) -> None:
        subs = "\n".join(f"  - [Item {i}](x.md#i{i})" for i in range(1, MAX_ITEMS + 2))
        text = f"**Cluster members.** This cluster comprises:\n- **Everything:**\n{subs}\n"
        findings = scan_text("definitions/x.md", text)
        self.assertEqual(len(findings), 1)
        self.assertIn("7 direct sub-bullets", findings[0].message)

    def test_ignores_fenced_code_and_unrelated_lists(self) -> None:
        items = "\n".join(f"- Item {i}" for i in range(1, 12))
        text = (
            "```markdown\n"
            "**Cluster members.** This cluster comprises:\n"
            f"{items}\n"
            "```\n\n"
            "**Other list:**\n"
            f"{items}\n"
        )
        self.assertEqual(scan_text("definitions/x.md", text), [])


if __name__ == "__main__":
    unittest.main()
