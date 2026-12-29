#!/usr/bin/env python3
"""Unit tests for tools/translation_link_repair.py using synthetic temp fixtures."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import local_markdown_fragment_audit as mk  # noqa: E402
import translation_audit as ta  # noqa: E402
import translation_link_repair as tlr  # noqa: E402


class TranslationLinkRepairTests(unittest.TestCase):
    def test_strip_prefix_and_fix_fragment(self) -> None:
        self.assertEqual(tlr.strip_prefix("cjs-3125-sample-rule"), "sample-rule")
        self.assertEqual(tlr.strip_prefix("63-other-topic"), "other-topic")

        text = "# 1. Separation of Duties\n## 2. Verified Input Gate\n"
        info = mk.anchor_info(text)
        # Exact match
        self.assertEqual(tlr.fix_fragment("1-separation-of-duties", info), "1-separation-of-duties")
        # SLUG_ALIASES swap (segregation -> separation)
        self.assertEqual(tlr.fix_fragment("1-segregation-of-duties", info), "1-separation-of-duties")
        # Prefix-stripped unique match
        self.assertEqual(tlr.fix_fragment("99-verified-input-gate", info), "2-verified-input-gate")
        # Short stripped key returns None
        self.assertIsNone(tlr.fix_fragment("1-abc", info))

    def test_headings_and_heading_key(self) -> None:
        text = "# 1. Intro\n```md\n# Not a heading\n```\n## Article IV-A Rights\n## Article IV-A Rights\n"
        hs = tlr.headings(text)
        self.assertEqual(len(hs), 3)
        self.assertEqual(hs[1]["slug"], "article-iv-a-rights")
        self.assertEqual(hs[2]["slug"], "article-iv-a-rights-1")
        self.assertEqual(tlr.heading_key(hs[0], True), ("n", 1, "1"))
        self.assertEqual(tlr.heading_key(hs[1], True), ("a", 2, "IV-A"))
        self.assertEqual(
            tlr.heading_key({"level": 2, "text": "Artículo IV-A Derechos"}, False),
            ("a", 2, "IV-A"),
        )

    def test_process_locale_repairs_links_and_injects_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            (root / "core_01.000_sample.md").write_text(
                "# 1. Intro\n## 2. Verified Input Gate\nText.\n",
                encoding="utf-8",
            )
            es_dir = root / "translations" / "es"
            es_dir.mkdir(parents=True)
            (es_dir / "README.md").write_text(
                "| Archivo | Fuente |\n|---|---|\n"
                "| [core_01.000_sample.md](core_01.000_sample.md) | [core_01.000_sample.md](../../core_01.000_sample.md) |\n",
                encoding="utf-8",
            )
            target_file = es_dir / "core_01.000_sample.md"
            target_file.write_text(
                "# 1. Introducción\n"
                "Ver [puerta](core_01.000_sample.md#99-verified-input-gate) y "
                "[sin-coincidencia](core_01.000_sample.md#unknown-section-heading).\n"
                "## 2. Puerta de Entrada Verificada\n",
                encoding="utf-8",
            )

            with mock.patch.object(ta, "ROOT", root), \
                 mock.patch.object(tlr, "ROOT", root), \
                 mock.patch.object(ta, "legacy_core_filename_map", return_value={}), \
                 mock.patch.object(ta, "git_rename_history", return_value={}):
                tlr.RESOLVER = tlr.Resolver()
                tlr.ALIGNER = tlr.Aligner()
                tlr.ANCHORS = tlr.Anchors()

                # Dry run with keep_unmatched=True does not edit files.
                report: list[str] = []
                stats = tlr.process_locale("es", write=False, report=report, keep_unmatched=True)
                self.assertEqual(stats["to-translation+anchor"], 1)
                self.assertEqual(stats["unmatched-preserved"], 1)
                self.assertIn("#99-verified-input-gate", target_file.read_text(encoding="utf-8"))

                # Write mode updates link and injects anchor above aligned translated heading.
                report = []
                stats = tlr.process_locale("es", write=True, report=report, keep_unmatched=True)
                self.assertEqual(stats["anchors-added"], 1)
                updated = target_file.read_text(encoding="utf-8")
                self.assertIn("(#2-verified-input-gate)", updated)
                self.assertIn('<a id="2-verified-input-gate"></a>', updated)
                self.assertIn("#unknown-section-heading", updated)


if __name__ == "__main__":
    unittest.main()
