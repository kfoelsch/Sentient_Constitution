#!/usr/bin/env python3
"""Unit tests for tools/translation_preannouncement.py using synthetic temp fixtures."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import translation_audit as ta  # noqa: E402
import translation_preannouncement as tp  # noqa: E402


class TranslationPreannouncementTests(unittest.TestCase):
    def test_passages_and_target_excerpt(self) -> None:
        before = (
            "# Title\nIntro 1.\nIntro 2.\nIntro 3.\nIntro 4.\n"
            '<a id="sec-1"></a>\n## Section One\nContext A.\nContext B.\nContext C.\nContext D.\nOld line.\n'
            '<a id="sec-2"></a>\n## Section Two\nSame.\n'
        )
        after = (
            "# Title\nIntro 1.\nIntro 2.\nIntro 3.\nIntro 4.\n"
            '<a id="sec-1"></a>\n## Section One\nContext A.\nContext B.\nContext C.\nContext D.\nNew line.\n'
            '<a id="sec-2"></a>\n## Section Two\nSame.\n'
        )
        items = tp.passages(before, after)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].anchors, ["sec-1"])
        self.assertIn("-Old line.", items[0].source_excerpt)
        self.assertIn("+New line.", items[0].source_excerpt)

        with tempfile.TemporaryDirectory() as tmp:
            target = pathlib.Path(tmp) / "es.md"
            target.write_text(
                '<a id="sec-1"></a>\n## Sección Uno\nTexto uno.\n<a id="sec-2"></a>\n## Sección Dos\nTexto dos.\n',
                encoding="utf-8",
            )
            status, excerpt = tp.target_excerpt(target, ["sec-1"])
            self.assertEqual(status, "matched anchor `sec-1`")
            self.assertIn("Texto uno.", excerpt)
            self.assertNotIn("Texto dos.", excerpt)

            status_missing, _ = tp.target_excerpt(target, ["sec-99"])
            self.assertEqual(status_missing, "target anchor missing")

    def test_build_report_on_synthetic_git_repo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()

            def git(*args: str) -> str:
                return subprocess.check_output(
                    ["git", *args],
                    cwd=root,
                    text=True,
                    stderr=subprocess.DEVNULL,
                ).strip()

            git("init")
            git("config", "user.email", "test@example.com")
            git("config", "user.name", "Test User")

            source = root / "core_01.000_sample.md"
            source.write_text(
                "# Title\nIntro 1.\nIntro 2.\nIntro 3.\nIntro 4.\n"
                '<a id="sec-1"></a>\n## Section One\nContext A.\nContext B.\nContext C.\nContext D.\nRights apply.\n',
                encoding="utf-8",
            )
            es_dir = root / "translations" / "es"
            es_dir.mkdir(parents=True)
            (es_dir / "README.md").write_text(
                "| Archivo | Fuente |\n|---|---|\n"
                "| [core_01.000_sample.md](core_01.000_sample.md) | [core_01.000_sample.md](../../core_01.000_sample.md) |\n\n"
                "## Glosario\n\n"
                "| Inglés | Español |\n|---|---|\n"
                "| Rights | Derechos |\n",
                encoding="utf-8",
            )
            es_file = es_dir / "core_01.000_sample.md"
            es_file.write_text(
                '# Título\n<a id="sec-1"></a>\n## Sección Uno\nAplican normas.\n',
                encoding="utf-8",
            )
            git("add", ".")
            git("commit", "-m", "baseline")
            base_rev = git("rev-parse", "HEAD")

            manifest = root / "translations" / "review_status.json"
            manifest.write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "files": [
                            {
                                "locale": "es",
                                "translation_file": "translations/es/core_01.000_sample.md",
                                "source_file": "core_01.000_sample.md",
                                "translation_sha256": tp.sha256(es_file),
                                "source_sha256": tp.sha256(source),
                                "source_revision": base_rev,
                                "reviewer": None,
                                "reviewed_at": None,
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )

            # Edit English source after baseline to create drift.
            source.write_text(
                "# Title\nIntro 1.\nIntro 2.\nIntro 3.\nIntro 4.\n"
                '<a id="sec-1"></a>\n## Section One\nContext A.\nContext B.\nContext C.\nContext D.\nRights apply broadly.\n',
                encoding="utf-8",
            )

            tp._VALID_REFS.clear()
            tp._COMMIT_TIMES.clear()
            with mock.patch.object(ta, "ROOT", root), \
                 mock.patch.object(tp, "ROOT", root), \
                 mock.patch.object(tp, "MANIFEST", manifest), \
                 mock.patch.object(ta, "legacy_core_filename_map", return_value={}), \
                 mock.patch.object(ta, "git_rename_history", return_value={}):
                report = tp.build_report(requested_base=None, locale_filter="es")

            self.assertIn("# Pre-announcement translation resync packet", report)
            self.assertIn("`core_01.000_sample.md`", report)
            self.assertIn("+Rights apply broadly.", report)
            self.assertIn("matched anchor `sec-1`", report)
            self.assertIn("Rights → Derechos", report)


if __name__ == "__main__":
    unittest.main()
