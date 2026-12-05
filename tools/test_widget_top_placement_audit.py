#!/usr/bin/env python3
"""Tests for the open Article neighbors widget rule in the widget placement audit (NAV-NEIGHBORS-OPEN-01)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import widget_top_placement_audit as wtpa

TRACE = '<details>\n<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n\n- Upstream: x\n</details>'
SUMMARY = '<summary><strong><span style="color: #2563eb;">Article neighbors</span></strong></summary>'
NEIGHBORS = f"<details open>\n{SUMMARY}\n\n- **X:** Read with **Article I**.\n\n</details>"


def findings(body: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = root / "core_04.000_demo.md"
        path.write_text(body, encoding="utf-8")
        return wtpa.audit_file(path, root)


def rule(out: list[str]) -> list[str]:
    return [f for f in out if "NAV-NEIGHBORS-OPEN-01" in f]


class NeighborsWidgetPlacementTests(unittest.TestCase):
    def test_open_widget_after_intro_prose_passes(self):
        body = f"# Ch\n\n### Article II: A\n\n{TRACE}\n\n<br>\n\nIntro prose.\n\n{NEIGHBORS}\n\n#### Article II-A: B\n\nText.\n"
        self.assertEqual(rule(findings(body)), [])

    def test_open_widget_in_subarticle_passes(self):
        body = f"# Ch\n\n#### Article II-F: B\n\n{TRACE}\n\n<br>\n\nText.\n\n{NEIGHBORS}\n"
        self.assertEqual(rule(findings(body)), [])

    def test_open_widget_in_opening_stack_fails(self):
        body = f"# Ch\n\n### Article II: A\n\n{TRACE}\n\n{NEIGHBORS}\n\n<br>\n\nIntro prose.\n"
        self.assertTrue(any("not in the opening stack" in f for f in rule(findings(body))))

    def test_open_widget_outside_an_article_fails(self):
        body = f"# Ch\n\n## 2. Section\n\nProse.\n\n{NEIGHBORS}\n"
        self.assertTrue(any("Chapter Four Article or subarticle" in f for f in rule(findings(body))))

    def test_other_widget_opened_by_default_fails(self):
        body = f"# Ch\n\n### Article II: A\n\nProse.\n\n" + TRACE.replace("<details>", "<details open>") + "\n"
        self.assertTrue(any("only the Article neighbors widget" in f for f in rule(findings(body))))

    def test_two_neighbors_widgets_in_one_unit_fail(self):
        body = f"# Ch\n\n### Article II: A\n\nProse.\n\n{NEIGHBORS}\n\nMore.\n\n{NEIGHBORS}\n"
        self.assertTrue(any("one Article neighbors widget per" in f for f in rule(findings(body))))


if __name__ == "__main__":
    unittest.main()
