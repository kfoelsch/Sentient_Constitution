#!/usr/bin/env python3
"""Tests for the Implementation widget audit (NAV-IMPL-WIDGET-01)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

import implementation_widget_audit as iwa

CORE = "core_14.000_demo.md"
OWNER_A = "z_corpus_forum/cf_22.405_alpha.md"
OWNER_B = "z_corpus_forum/cf_22.410_beta.md"
LINK_A = f"[Alpha rules]({OWNER_A}#cf-22405-alpha-rules)"
LINK_B = f"[Beta rules]({OWNER_B}#cf-22410-beta-rules)"
WIDGET_TOP = '<details>\n<summary><strong>Trace</strong></summary>\n\n- Upstream: x\n\n</details>\n\n<br>\n\n'
WIDGET_TOP_NO_BR = '<details>\n<summary><strong>Trace</strong></summary>\n\n- Upstream: x\n\n</details>\n\n'
SUMMARY = '<summary><strong><span style="color: #2563eb;">Implementation (non-operative)</span></strong></summary>'
INLINE_PREFIX = '<strong><span style="color: #2563eb;">Implementation:</span></strong> '
HEADING = "## 2. Default venue"


def inline_line(link: str) -> str:
    return f"{INLINE_PREFIX}{link}.\n\n"


def core_inline(block: str) -> str:
    return f"# CH\n\n{HEADING}\n\n{WIDGET_TOP_NO_BR}{block}Prose begins.\n"


def owner(ident: str, title: str, home: str = "15") -> str:
    return f"# {ident}: {title}\n\nCore home: {home}\n\nBody.\n\n## {ident} §2: Gamma part\n\nSection text.\n"


def widget(*links: str) -> str:
    return "<details>\n" + SUMMARY + "\n\n" + "\n".join(f"- {x}" for x in links) + "\n\n</details>\n<br>\n\n"


def core(block: str) -> str:
    return f"# CH\n\n{HEADING}\n\n{WIDGET_TOP}{block}Prose begins.\n"


def run(core_text: str, owners: list[str], write: bool = False, why: str | None = None):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "tools/architecture").mkdir(parents=True)
        (root / "z_corpus_forum").mkdir()
        chapters = {"chapters": [{"layer": "CORE", "core_home": "15", "destination_file": CORE}]}
        (root / "tools/architecture/chapter_numbers.json").write_text(json.dumps(chapters), encoding="utf-8")
        (root / OWNER_A).write_text(owner("CF-22.405", "Alpha rules"), encoding="utf-8")
        (root / OWNER_B).write_text(owner("CF-22.410", "Beta rules", home="14"), encoding="utf-8")
        (root / CORE).write_text(core_text, encoding="utf-8")
        unit = {"file": CORE, "heading": "2. Default venue", "owners": owners}
        if why:
            unit["why"] = why
        findings, _ = iwa.audit(root, {"units": [unit]}, write=write)
        return findings, (root / CORE).read_text(encoding="utf-8")


class AuditTests(unittest.TestCase):
    def test_single_owner_inline_passes(self):
        findings, _ = run(core_inline(inline_line(LINK_A)), ["CF-22.405"])
        self.assertEqual(findings, [])

    def test_plain_unstyled_inline_fails(self):
        findings, _ = run(core_inline(f"Implementation: {LINK_A}.\n\n"), ["CF-22.405"])
        self.assertTrue(any("blue widget style" in f for f in findings))

    def test_br_before_inline_fails(self):
        findings, _ = run(core(inline_line(LINK_A)), ["CF-22.405"])
        self.assertTrue(any("remove <br> between the preceding widget and the inline Implementation line" in f for f in findings))

    def test_two_owners_widget_passes(self):
        findings, _ = run(core(widget(LINK_A, LINK_B)), ["CF-22.405", "CF-22.410"], why="shared")
        self.assertEqual(findings, [])

    def test_single_owner_widget_fails(self):
        findings, _ = run(core(widget(LINK_A)), ["CF-22.405"])
        self.assertTrue(any("inline" in f for f in findings))

    def test_two_owners_inline_fails(self):
        findings, _ = run(core_inline(f"{INLINE_PREFIX}{LINK_A}; {LINK_B}.\n\n"), ["CF-22.405", "CF-22.410"], why="shared")
        self.assertTrue(any("take a widget" in f for f in findings))

    def test_missing_block_fails(self):
        findings, _ = run(core(""), ["CF-22.405"])
        self.assertTrue(any("missing the inline" in f for f in findings))

    def test_missing_br_fails(self):
        block = widget(LINK_A, LINK_B).replace("</details>\n<br>\n\n", "</details>\n\n")
        findings, _ = run(core(block), ["CF-22.405", "CF-22.410"], why="shared")
        self.assertTrue(any("<br>" in f for f in findings))

    def test_id_label_fails(self):
        block = widget(f"[CF-22.405]({OWNER_A}#cf-22405-alpha-rules)", LINK_B)
        findings, _ = run(core(block), ["CF-22.405", "CF-22.410"], why="shared")
        self.assertTrue(any("is not the owner's title" in f for f in findings))

    def test_section_owner_links_and_names_its_section(self):
        link = f"[Gamma part]({OWNER_A}#cf-22405-2-gamma-part)"
        findings, _ = run(core_inline(inline_line(link)), ["CF-22.405 §2"])
        self.assertEqual(findings, [])

    def test_section_owner_linked_to_the_file_top_fails(self):
        findings, _ = run(core_inline(inline_line(LINK_A)), ["CF-22.405 §2"])
        self.assertTrue(any("not the owner's title" in f for f in findings))
        link = f"[Gamma part]({OWNER_A}#cf-22405-alpha-rules)"
        findings, _ = run(core_inline(inline_line(link)), ["CF-22.405 §2"])
        self.assertTrue(any("the entry links #cf-22405-alpha-rules" in f for f in findings))

    def test_trace_citing_one_section_needs_a_section_owner(self):
        trace = '<details>\n<summary><strong>Trace</strong></summary>\n\n- Downstream: **CF-22.405 §2** (*Gamma part*).\n\n</details>\n\n'
        text = f"# CH\n\n{HEADING}\n\n{trace}{inline_line(LINK_A)}Prose begins.\n"
        findings, _ = run(text, ["CF-22.405"])
        self.assertTrue(any("NAV-IMPL-SECTION-01" in f and "CF-22.405 §2" in f for f in findings))
        link = f"[Gamma part]({OWNER_A}#cf-22405-2-gamma-part)"
        findings, _ = run(text.replace(inline_line(LINK_A), inline_line(link)), ["CF-22.405 §2"])
        self.assertEqual(findings, [])

    def test_dead_anchor_fails(self):
        block = widget(f"[Alpha rules]({OWNER_A}#nowhere)", LINK_B)
        findings, _ = run(core(block), ["CF-22.405", "CF-22.410"], why="shared")
        self.assertTrue(any("not a heading or anchor" in f for f in findings))

    def test_order_differs_fails(self):
        findings, _ = run(core(widget(LINK_B, LINK_A)), ["CF-22.405", "CF-22.410"], why="shared")
        self.assertTrue(any("order or target" in f for f in findings))

    def test_wrong_core_home_needs_why(self):
        findings, _ = run(core(widget(LINK_A, LINK_B)), ["CF-22.405", "CF-22.410"])
        self.assertTrue(any("Core home" in f for f in findings))

    def test_widget_above_trace_fails(self):
        text = f"# CH\n\n{HEADING}\n\n{widget(LINK_A, LINK_B)}{WIDGET_TOP}Prose begins.\n"
        findings, _ = run(text, ["CF-22.405", "CF-22.410"], why="shared")
        self.assertTrue(any("last in the opening stack" in f for f in findings))

    def test_unregistered_line_fails(self):
        text = core_inline(inline_line(LINK_A)) + f"\n{inline_line(LINK_B)}"
        findings, _ = run(text, ["CF-22.405"])
        self.assertTrue(any("not in tools/architecture" in f for f in findings))

    def test_write_inserts_widget_and_line(self):
        findings, text = run(core(""), ["CF-22.405", "CF-22.410"], write=True, why="shared")
        self.assertEqual(findings, [])
        self.assertIn("Implementation (non-operative)", text)
        findings, text = run(core(""), ["CF-22.405"], write=True)
        self.assertEqual(findings, [])
        self.assertIn(f"{INLINE_PREFIX}[Alpha rules]", text)
        self.assertNotIn("<br>", text)

    def test_write_leaves_no_br_between_stacked_widgets(self):
        findings, text = run(core(""), ["CF-22.405", "CF-22.410"], write=True, why="shared")
        self.assertEqual(findings, [])
        between = text.split("</details>", 1)[1].split("<details>", 1)[0]
        self.assertNotIn("<br>", between)
        self.assertEqual(text.count("<br>"), 1)

    def test_prose_implementation_item_outside_a_registered_unit_fails(self):
        text = core_inline(inline_line(LINK_A)) + "\n## 3. Other\n\n- **Implementation detail:** see **CF-22.410** (*Beta rules*).\n"
        findings, _ = run(text, ["CF-22.405"])
        self.assertTrue(any("an 'Implementation' item names CF-22.410" in f for f in findings))

    def test_prose_item_naming_a_file_the_unit_lists_passes(self):
        text = core_inline(inline_line(LINK_A)) + "\n- **Implementation:** working details belong in **CF-22.405 §2** (*Alpha rules*).\n"
        findings, _ = run(text, ["CF-22.405"])
        self.assertEqual(findings, [])

    def test_prose_list_under_a_label_line_is_read(self):
        text = core_inline(inline_line(LINK_A)) + "\n**Implementation custody:**\n\n- **Where:** in these files:\n  - **CF-22.410** (*Beta rules*).\n"
        findings, _ = run(text, ["CF-22.405"])
        self.assertTrue(any("names CF-22.410" in f for f in findings))

    def test_prose_item_inside_a_widget_or_without_a_file_passes(self):
        trace = "<details>\n<summary><strong>Trace</strong></summary>\n\n- Implementation owner: **CF-22.410** (*Beta rules*).\n\n</details>\n"
        text = core_inline(inline_line(LINK_A)) + "\n## 3. Other\n\n" + trace + "\n- **Implementation layer:** left to adopted implementation text.\n"
        findings, _ = run(text, ["CF-22.405"])
        self.assertEqual(findings, [])

    def test_subcore_files_are_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tools/architecture").mkdir(parents=True)
            (root / "tools/architecture/chapter_numbers.json").write_text(json.dumps({"chapters": []}), encoding="utf-8")
            (root / "subcore_14.010_demo.md").write_text("# S\n\n## 1. Part\n\n- **Implementation detail:** **CF-22.410** owns it.\n", encoding="utf-8")
            findings, _ = iwa.audit(root, {"units": []})
            self.assertTrue(any(f.startswith("subcore_14.010_demo.md:5:") for f in findings))

    def test_trace_implementation_owner_line_covers_a_definition_entry(self):
        trace = "<details>\n<summary><strong>Trace</strong></summary>\n\n- Implementation owner: **CF-22.410** (*Beta rules*).\n\n</details>\n\n<br>\n\n"
        text = core_inline(inline_line(LINK_A)) + "\n##### Term\n\n" + trace + "- **Implementation routing:** governed by **CF-22.410** (*Beta rules*).\n"
        findings, _ = run(text, ["CF-22.405"])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
