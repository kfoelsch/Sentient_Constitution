#!/usr/bin/env python3
"""Tests for the Article neighbors widget rule in the widget placement audit (NAV-NEIGHBORS-OPEN-01)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import widget_top_placement_audit as wtpa

TRACE = '<details>\n<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n\n- Upstream: x\n</details>'
SUMMARY = '<summary><strong><span style="color: #2563eb;">Article neighbors (non-operative)</span></strong></summary>'
NEIGHBORS = f"<details>\n{SUMMARY}\n\n- **X:** Read with **Article I**.\n\n</details>"


def findings(body: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        path = root / "core_04.000_demo.md"
        path.write_text(body, encoding="utf-8")
        return wtpa.audit_file(path, root)


def rule(out: list[str]) -> list[str]:
    return [f for f in out if "NAV-NEIGHBORS-OPEN-01" in f]


class NeighborsWidgetPlacementTests(unittest.TestCase):
    def test_collapsed_widget_in_opening_stack_passes(self):
        body = f"# Ch\n\n### Article II: A\n\n{NEIGHBORS}\n\n{TRACE}\n\n<br>\n\nIntro prose.\n\n#### Article II-A: B\n\nText.\n"
        self.assertEqual(rule(findings(body)), [])

    def test_collapsed_widget_in_subarticle_opening_stack_passes(self):
        body = f"# Ch\n\n#### Article II-F: B\n\n{NEIGHBORS}\n\n{TRACE}\n\n<br>\n\nText.\n"
        self.assertEqual(rule(findings(body)), [])

    def test_mid_body_neighbors_widget_fails(self):
        body = f"# Ch\n\n### Article II: A\n\n{TRACE}\n\n<br>\n\nIntro prose.\n\n{NEIGHBORS}\n"
        self.assertTrue(any("not mid-body" in f for f in rule(findings(body))))

    def test_neighbors_widget_outside_an_article_fails(self):
        body = f"# Ch\n\n## 2. Section\n\n{NEIGHBORS}\n\n<br>\n\nProse.\n"
        self.assertTrue(any("Chapter Four Article or subarticle" in f for f in rule(findings(body))))

    def test_any_widget_opened_by_default_fails(self):
        body = f"# Ch\n\n### Article II: A\n\n" + NEIGHBORS.replace("<details>", "<details open>") + "\n\n<br>\n\nProse.\n"
        self.assertTrue(any("do not use <details open>" in f for f in rule(findings(body))))

    def test_two_neighbors_widgets_in_one_unit_fail(self):
        body = f"# Ch\n\n### Article II: A\n\n{NEIGHBORS}\n\n{NEIGHBORS}\n\n<br>\n\nProse.\n"
        self.assertTrue(any("one Article neighbors widget per" in f for f in rule(findings(body))))


if __name__ == "__main__":
    unittest.main()
