#!/usr/bin/env python3
"""Unit tests for NAV-DAC-12-ORDER (tools/trace_dac_widget_order_audit.py)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import trace_dac_widget_order_audit as audit


class TraceDacWidgetOrderAuditTests(unittest.TestCase):
    def _audit(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            p = root / "subcore_08.010_sample.md"
            p.write_text(text, encoding="utf-8")
            return audit.audit_file(p, root)

    def test_passes_when_dec_widget_immediately_follows_oec_trace(self) -> None:
        text = (
            "#### 3.1 Sample Unit\n\n"
            "<details>\n"
            f"{audit.TRACE_SUMMARY}\n\n"
            "- Read with: [Materiality](x.md) · [O](x.md#o)\n"
            "</details>\n\n"
            "<details>\n"
            f"{audit.DEC_SUMMARY}\n\n"
            "- [Materiality](x.md) · [O](x.md#o) · [M](x.md#m) · [A](x.md#a) · [C](x.md#c)\n"
            "</details>\n\n"
            "*In plain terms: sample.*\n"
        )
        self.assertEqual(self._audit(text), [])

    def test_flags_prose_intervening_between_oec_trace_and_dec_widget(self) -> None:
        text = (
            "#### 3.1 Sample Unit\n\n"
            "<details>\n"
            f"{audit.TRACE_SUMMARY}\n\n"
            "- Read with: [Materiality](x.md) · [O](x.md#o)\n"
            "</details>\n\n"
            "*In plain terms: misplaced gloss.*\n\n"
            "<details>\n"
            f"{audit.DEC_SUMMARY}\n\n"
            "- [Materiality](x.md) · [O](x.md#o) · [M](x.md#m) · [A](x.md#a) · [C](x.md#c)\n"
            "</details>\n"
        )
        findings = self._audit(text)
        self.assertTrue(any("must be followed immediately by a O/M/A/C widget" in f for f in findings))

    def test_exempts_routing_only_trace_without_oec_links(self) -> None:
        text = (
            "#### 3.1 Routing Only\n\n"
            "<details>\n"
            f"{audit.TRACE_SUMMARY}\n\n"
            "- Read with: **CI-4.205** (*Transparency*)\n"
            "</details>\n\n"
            "*In plain terms: allowed directly after non-OEC trace.*\n"
        )
        self.assertEqual(self._audit(text), [])


if __name__ == "__main__":
    unittest.main()
