#!/usr/bin/env python3
"""Unit tests for tools/ch5_dac_widget_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_dac_widget_audit as audit  # noqa: E402


class Ch5DacWidgetAuditTest(unittest.TestCase):
    def _audit_widgets(self, text: str, anchors: set[str]) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "consumer.md"
            path.write_text(text, encoding="utf-8")
            return audit.audit_widgets_in_file(path, anchors)

    def test_auto_slug_and_collect_ch5_anchors(self) -> None:
        self.assertEqual(audit.auto_slug("Fairness & Due Process!"), "fairness-due-process")
        anchors = audit.collect_ch5_anchors(
            '<a id="custom-id"></a>\n#### Sample Term\n##### Child (One)\n'
        )
        self.assertIn("custom-id", anchors)
        self.assertIn("sample-term", anchors)
        self.assertIn("child-one", anchors)

    def test_anchor_resolves_for_widget_handles_suffixes(self) -> None:
        anchors = {"wellbeing", "substantive-fairness-constitutional"}
        self.assertTrue(audit.anchor_resolves_for_widget("wellbeing", anchors))
        self.assertTrue(audit.anchor_resolves_for_widget("wellbeing-a", anchors))
        self.assertTrue(audit.anchor_resolves_for_widget("wellbeing-c", anchors))
        self.assertTrue(
            audit.anchor_resolves_for_widget("substantive-fairness-constitutional-a", anchors)
        )
        self.assertFalse(audit.anchor_resolves_for_widget("unknown-term", anchors))

    def test_resolve_entry_slug_prefers_explicit_anchor_across_hr(self) -> None:
        lines = [
            '<a id="explicit-slug"></a>',
            "",
            "---",
            "",
            "#### Different Heading",
        ]
        self.assertEqual(audit.resolve_entry_slug(lines, 4), "explicit-slug")
        self.assertEqual(audit.resolve_entry_slug(["#### Plain Heading"], 0), "plain-heading")

    def test_valid_widget_block_and_inline_definition_pass(self) -> None:
        ch5 = audit.CH5_FILENAME
        text = (
            "<details>\n"
            '<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>\n'
            "\n"
            "*Context note.*\n"
            f"- [Wellbeing]({ch5}#wellbeing) · [O]({ch5}#wellbeing) · [M]({ch5}#wellbeing-a) · [A]({ch5}#wellbeing-a) · [C]({ch5}#wellbeing-c)\n"
            "</details>\n\n"
            f'<strong><span style="color: #2563eb;">Definition:</span></strong> [Wellbeing]({ch5}#wellbeing) · [O]({ch5}#wellbeing) · [M]({ch5}#wellbeing-a) · [A]({ch5}#wellbeing-a) · [C]({ch5}#wellbeing-c)\n'
        )
        self.assertEqual(self._audit_widgets(text, {"wellbeing"}), [])

    def test_flags_unresolved_non_ch5_misshaped_unexpected_and_unterminated(self) -> None:
        ch5 = audit.CH5_FILENAME
        text = (
            "<details>\n"
            '<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>\n'
            f"- [Ghost]({ch5}#ghost) · [O]({ch5}#ghost) · [M]({ch5}#ghost-a) · [A]({ch5}#ghost-a) · [C]({ch5}#ghost-c)\n"
            "- [WrongFile](core_01.000_foundational.md#x) · [O](core_01.000_foundational.md#x) · [M](core_01.000_foundational.md#x) · [A](core_01.000_foundational.md#x) · [C](core_01.000_foundational.md#x)\n"
            f"- [BadRow]({ch5}#wellbeing) · [O]({ch5}#wellbeing)\n"
            "Stray plain prose line.\n"
            "</details>\n"
            '<strong><span style="color: #2563eb;">Definition:</span></strong> malformed inline\n'
            "<details>\n"
            '<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>\n'
        )
        violations = self._audit_widgets(text, {"wellbeing"})
        joined = "\n".join(violations)
        self.assertIn("does not resolve", joined)
        self.assertIn("does not point into Chapter Three", joined)
        self.assertIn("does not match canonical shape", joined)
        self.assertIn("unexpected non-row content", joined)
        self.assertIn("inline 'Definition:' line does not match", joined)
        self.assertIn("unterminated O/M/A/C widget", joined)


if __name__ == "__main__":
    unittest.main()
