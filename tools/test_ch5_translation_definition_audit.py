#!/usr/bin/env python3
"""Unit tests for tools/ch5_translation_definition_audit.py using synthetic temp fixtures."""

from __future__ import annotations

import contextlib
import io
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_translation_definition_audit as c5  # noqa: E402
import translation_audit as ta  # noqa: E402


class Ch5TranslationDefinitionAuditTests(unittest.TestCase):
    def test_normalize_anchor_and_parse_entries(self) -> None:
        self.assertEqual(c5.normalize_anchor("rights-constitutional"), "rights")
        self.assertEqual(c5.normalize_anchor("rights"), "rights")

        doc = (
            "# Definitions\n"
            f"{c5.DEFINITION_START}\n"
            "- [Alpha](def_a.md#alpha-constitutional)\n"
            "- [NoAnchor](def_a.md)\n"
            f"{c5.CLUSTER_START}\n"
            "- [Cluster](def_a.md#cluster)\n"
        )
        entries = c5.parse_entries(doc, "sample.md")
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].label, "Alpha")
        self.assertEqual(entries[0].target_file, "def_a.md")
        self.assertEqual(entries[0].anchor, "alpha-constitutional")

        with self.assertRaises(ValueError):
            c5.parse_entries("# Missing anchors\n", "bad.md")

    def test_main_pass_and_gap_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()

            def git(*args: str) -> None:
                subprocess.run(
                    ["git", *args],
                    cwd=root,
                    check=True,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )

            git("init")
            git("config", "user.email", "test@example.com")
            git("config", "user.name", "Test User")

            source_idx = root / c5.SOURCE_INDEX
            source_idx.write_text(
                f"# Definitions\n{c5.DEFINITION_START}\n"
                "- [Alpha](def_a.md#alpha)\n"
                f"{c5.CLUSTER_START}\n",
                encoding="utf-8",
            )
            es_dir = root / "translations" / "es"
            es_dir.mkdir(parents=True)
            (es_dir / "README.md").write_text(
                "| Archivo | Fuente |\n|---|---|\n"
                f"| [defs_es.md](defs_es.md) | [{c5.SOURCE_INDEX}](../../{c5.SOURCE_INDEX}) |\n",
                encoding="utf-8",
            )
            (es_dir / "defs_es.md").write_text(
                f"# Definiciones\n{c5.DEFINITION_START}\n"
                "- [Alfa](def_a.md#alpha-constitutional)\n"
                f"{c5.CLUSTER_START}\n",
                encoding="utf-8",
            )
            git("add", ".")
            git("commit", "-m", "initial")

            with mock.patch.object(ta, "ROOT", root), \
                 mock.patch.object(c5, "ROOT", root), \
                 mock.patch.object(c5, "LOCALES", ["es"]), \
                 mock.patch.object(ta, "legacy_core_filename_map", return_value={}), \
                 mock.patch.object(ta, "git_rename_history", return_value={}), \
                 mock.patch.object(sys, "argv", ["ch5_translation_definition_audit.py"]):
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    rc = c5.main()
                self.assertEqual(rc, 0)
                self.assertIn("0 missing / 0 stale", buf.getvalue())

                # Add a new English definition without updating Spanish index -> exit 1.
                source_idx.write_text(
                    f"# Definitions\n{c5.DEFINITION_START}\n"
                    "- [Alpha](def_a.md#alpha)\n"
                    "- [Beta](def_b.md#beta)\n"
                    f"{c5.CLUSTER_START}\n",
                    encoding="utf-8",
                )
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    rc = c5.main()
                self.assertEqual(rc, 1)
                self.assertIn("NEW-MISSING Beta", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
