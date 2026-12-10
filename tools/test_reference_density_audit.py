#!/usr/bin/env python3
"""Tests for REF-DENSITY-01 (three or more cross-references in one sentence or two adjacent ones)."""

from __future__ import annotations

import unittest

import argparse
import contextlib
import io
import tempfile
from pathlib import Path

from reference_density_audit import SPREAD_REASON, report, scan_text, sentence_refs


class ReferenceDensityTests(unittest.TestCase):
    def test_three_article_cites_flag(self) -> None:
        line = (
            "- Developing status does not narrow **Article VI-A** (*Dignity and Equal Moral Standing*) dignity, "
            "**Article VI-C** (*Nondiscrimination*) non-discrimination, the self-ownership floors of "
            "**Article VII** (*Self-Ownership*), or any other Chapter Four protection."
        )
        self.assertEqual(len(scan_text("core_x.md", line)), 1)

    def test_listed_form_passes(self) -> None:
        text = (
            "- Developing status does not narrow any of these protections:\n"
            "  - dignity under **Article VI-A** (*Dignity and Equal Moral Standing*);\n"
            "  - non-discrimination under **Article VI-C** (*Nondiscrimination*);\n"
            "  - the self-ownership floors of **Article VII** (*Self-Ownership*); or\n"
            "  - any other Chapter Four protection.\n"
        )
        self.assertEqual(scan_text("core_x.md", text), [])

    def test_two_references_pass(self) -> None:
        self.assertEqual(scan_text("core_x.md", "Read **Article VI-A** (*Dignity*) and **Article VI-C** (*Nondiscrimination*)."), [])

    def test_references_spread_across_adjacent_sentences_flag(self) -> None:
        line = (
            "The three narrow gates on this right are in **Article XIII-A** (*Locks*). "
            "**Article XIII-C** (*Recertification*) states a wait, and **Article XIII-D** (*Practice*) "
            "states two further requirements. This Article sets out the right:"
        )
        findings = scan_text("core_x.md", line)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].reason, SPREAD_REASON)
        self.assertEqual(findings[0].count, 3)

    def test_spread_is_reported_once_per_line(self) -> None:
        line = (
            "It follows **Article VI-A** (*A*) and **Article VI-B** (*B*). It also follows **Article VI-C** (*C*). "
            "And **Article VI-D** (*D*) and **Article VI-E** (*E*)."
        )
        self.assertEqual(len(scan_text("core_x.md", line)), 1)

    def test_spread_needs_a_reference_in_each_sentence(self) -> None:
        line = "It follows **Article VI-A** (*A*) and **Article VI-B** (*B*). It is plain. It also follows **Article VI-C** (*C*)."
        self.assertEqual(scan_text("core_x.md", line), [])

    def test_spread_does_not_cross_lines(self) -> None:
        text = "It follows **Article VI-A** (*A*) and **Article VI-B** (*B*).\n\nIt also follows **Article VI-C** (*C*).\n"
        self.assertEqual(scan_text("core_x.md", text), [])

    def test_crowded_sentence_is_not_also_reported_as_spread(self) -> None:
        line = "It follows **Article VI-A** (*A*), **Article VI-B** (*B*), and **Article VI-C** (*C*). See **Article VI-D** (*D*)."
        findings = scan_text("core_x.md", line)
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].reason, "")

    def test_section_cites_and_ids(self) -> None:
        refs = sentence_refs("See Chapter Two §7.1, Subcore 10-D §3.2, and CI-4.240 for the rule.")
        self.assertEqual(len(refs), 3)

    def test_distinct_sections_of_one_corpus_id_count_separately(self) -> None:
        line = ("Structured audit access must remain effective under "
                "**CJS-3.110 §3 (*Oversight*) and CJS-3.115 §3** (*Audit process*) "
                "and **CJS-3.110 §4** (*Transparency*).")
        self.assertEqual(len(sentence_refs(line)), 3)
        self.assertEqual(len(scan_text("core_x.md", line)), 1)

    def test_repeated_same_corpus_section_counts_once(self) -> None:
        line = "See **CJS-3.110 §3** and CJS-3.110 §3 alongside **CJS-3.115 §3**."
        self.assertEqual(len(sentence_refs(line)), 2)
        self.assertEqual(scan_text("core_x.md", line), [])

    def test_slash_pair_is_one_cite(self) -> None:
        self.assertEqual(len(sentence_refs("under **Article VII-A / VII-B** (*Self-Ownership*)")), 1)

    def test_link_with_cite_counts_once(self) -> None:
        refs = sentence_refs("under [**Article VI-B** (*Sentience-Status Adjudication Floor*)](#vi-b-change-while-contested)")
        self.assertEqual(len(refs), 1)

    def test_plain_glossary_links_do_not_count(self) -> None:
        line = "It protects [wellbeing](a.md#wellbeing), [safety](a.md#safety), and [truth](a.md#truth)."
        self.assertEqual(scan_text("core_x.md", line), [])

    def test_titled_links_count(self) -> None:
        line = (
            "It reads with the Chapter Three definition of [*Corpus*](a.md#corpus), "
            "[*Subcore*](a.md#subcore), and [*Edition*](a.md#edition)."
        )
        self.assertEqual(len(scan_text("core_x.md", line)), 1)

    def test_external_links_do_not_count(self) -> None:
        line = "See [*A*](https://a.example), [*B*](https://b.example), and [*C*](https://c.example)."
        self.assertEqual(scan_text("core_x.md", line), [])

    def test_skips_pointer_lines_widgets_headings_and_marker(self) -> None:
        refs = "**Article VI-A** (*A*), **Article VI-B** (*B*), **Article VI-C** (*C*)"
        self.assertEqual(scan_text("core_x.md", f"- Read with: {refs}."), [])
        self.assertEqual(scan_text("core_x.md", f"- Upstream: {refs}."), [])
        self.assertEqual(scan_text("core_x.md", f"<details>\n- {refs}.\n</details>\n"), [])
        self.assertEqual(scan_text("core_x.md", f"#### {refs}"), [])
        self.assertEqual(scan_text("core_x.md", f"| {refs} |"), [])
        self.assertEqual(scan_text("core_x.md", f"It follows {refs}. <!-- ref-density: inline -->"), [])
        self.assertEqual(scan_text("doc_architecture.md", f"It follows {refs}."), [])

    def test_own_subcore_cite_does_not_count(self) -> None:
        text = (
            "# SUBCORE 4-B: INTEGRITY TRIGGERS\n\n"
            "Subcore 4-B carries **Article XV-E** (*Conflicts*) and **Article XV-F** (*Funding Integrity*).\n"
        )
        self.assertEqual(scan_text("subcore_04.060_x.md", text), [])
        self.assertEqual(len(scan_text("core_x.md", text.split("\n", 2)[2])), 1)

    def test_slash_joined_titled_pair_flags(self) -> None:
        line = (
            "- It is also governed by **Article XVI-E** (*High-Autonomy Systems*) / "
            "**Article XVI-F** (*Resilience and Self-Healing Baseline*) continuity."
        )
        found = scan_text("core_x.md", line)
        self.assertEqual(len(found), 1)
        self.assertIn("joined by", found[0].reason)

    def test_slash_between_bare_labels_passes(self) -> None:
        self.assertEqual(scan_text("core_x.md", "It falls under **Article VII-A / VII-B** (*Self-Ownership*)."), [])

    def test_and_joined_titled_pair_passes(self) -> None:
        line = "It falls under **Article VII-A** (*Body*) and **Article VII-B** (*Mind*)."
        self.assertEqual(scan_text("core_x.md", line), [])

    def test_listed_pair_passes(self) -> None:
        text = "It falls under:\n- **Article VII-A** (*Body*); and\n- **Article VII-B** (*Mind*).\n"
        self.assertEqual(scan_text("core_x.md", text), [])

    def test_range_with_inline_list_flags(self) -> None:
        line = "**Articles XI-A** through **XII-A** state the freedoms — conscience, expression, press, and assembly."
        self.assertEqual(len(scan_text("core_x.md", line)), 1)

    def test_range_without_list_or_in_brackets_passes(self) -> None:
        self.assertEqual(scan_text("core_x.md", "**Articles XI-A** through **XII-A** state the freedoms."), [])
        self.assertEqual(scan_text("core_x.md", "Part C (Articles XVI–XXI): systems, security, audit, and innovation."), [])

    def test_plural_titled_pair_flags(self) -> None:
        line = "**Articles XIII-B** (*Non-Imposition*) and **XIII-C** (*Collective Harm*) state the boundaries."
        self.assertEqual(len(scan_text("core_x.md", line)), 1)

    def test_inline_code_does_not_count(self) -> None:
        self.assertEqual(scan_text("core_x.md", "Use `Article VI-A`, `Article VI-B`, and `Article VI-C` as keys."), [])


class ReferenceDensityBaselineTests(unittest.TestCase):
    CROWDED = (
        "- It does not narrow **Article VI-A** (*Dignity and Equal Moral Standing*), "
        "**Article VI-C** (*Nondiscrimination*), or **Article VII** (*Self-Ownership*).\n"
    )
    OTHER = (
        "- It is read with **Article IX-A** (*Likeness*), **Article IX-B** (*Data*), "
        "and **Article IX-C** (*Publication*).\n"
    )

    def _args(self, **kw):
        base = dict(paths=None, ignore_baseline=False, strict=False, advisory=False,
                    write_baseline=False, limit=0)
        base.update(kw)
        return argparse.Namespace(**base)

    def _run(self, root, text, **kw):
        findings = scan_text("core_x.md", text)
        with contextlib.redirect_stdout(io.StringIO()):
            return report(root, findings, self._args(**kw))

    def test_baseline_is_shrink_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(self._run(root, self.CROWDED, write_baseline=True), 0)
            # an old finding in the baseline passes
            self.assertEqual(self._run(root, self.CROWDED), 0)
            # a new crowded sentence fails even with the baseline
            self.assertEqual(self._run(root, self.CROWDED + self.OTHER), 1)
            # fixing the old finding leaves a stale entry, which fails until the baseline shrinks
            self.assertEqual(self._run(root, "- Fixed.\n"), 1)
            self.assertEqual(self._run(root, "- Fixed.\n", write_baseline=True), 0)
            self.assertEqual(self._run(root, "- Fixed.\n"), 0)

    def test_strict_ignores_the_baseline(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._run(root, self.CROWDED, write_baseline=True)
            self.assertEqual(self._run(root, self.CROWDED, strict=True), 1)
            self.assertEqual(self._run(root, self.CROWDED, strict=True, advisory=True), 0)


if __name__ == "__main__":
    unittest.main()
