#!/usr/bin/env python3
"""Unit tests for tools/impl_link_report.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import impl_link_report as rep  # noqa: E402


class ImplLinkReportTest(unittest.TestCase):
    def test_impl_id_trace_split_implementation_lines_and_links_in(self) -> None:
        self.assertEqual(rep.impl_id("ci_04.205_transparency.md"), "CI-4.205")
        self.assertEqual(rep.impl_id("cf_15.410_panel.md"), "CF-15.410")
        self.assertIsNone(rep.impl_id("core_01.000_constitutional_map.md"))

        lines = [
            "<details>",
            '<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>',
            "- [CI](z_corpus_institutions/ci_04.205.md#s1)",
            "</details>",
            "<details>",
            "<summary>Implementation (non-operative)</summary>",
            "- [CF](z_corpus_forum/cf_15.410.md)",
            "</details>",
            "Body [CS](z_corpus_systems/cs_04.305.md).",
        ]
        trace, rest = rep.trace_and_rest(lines)
        self.assertEqual(rep.links_in(trace), {"z_corpus_institutions/ci_04.205.md"})
        self.assertEqual(rep.links_in(rep.implementation_lines(lines)), {"z_corpus_forum/cf_15.410.md"})
        self.assertIn("z_corpus_systems/cs_04.305.md", rep.links_in(rest))

    def test_render_summarizes_statuses(self) -> None:
        data = {
            "rows": [
                {"file": "a.md", "id": "CI-4.205", "home": "04", "status": "widget", "where": ["core_04.md"], "elsewhere": []},
                {"file": "b.md", "id": "CI-4.210", "home": "04", "status": "none", "where": [], "elsewhere": []},
            ],
            "annexes": ["z_corpus_institutions/ci_00.205.md"],
            "core_by_home": {"04": ["core_04.md"]},
        }
        md = rep.render(data)
        self.assertIn("| 04 | 2 | 1 | 0 | 0 | 0 | 1 | 1 |", md)
        self.assertIn("Named by no core or subcore file at all (1)", md)
        self.assertIn("Registry and scope annexes", md)


if __name__ == "__main__":
    unittest.main()
