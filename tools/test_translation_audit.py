#!/usr/bin/env python3
"""Unit tests for tools/translation_audit.py using synthetic temp fixtures."""

from __future__ import annotations

import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import translation_audit as ta  # noqa: E402


class TranslationAuditUnitTests(unittest.TestCase):
    def test_pure_helpers(self) -> None:
        self.assertTrue(ta.sub_sequence(["a", "c"], ["a", "b", "c"]))
        self.assertFalse(ta.sub_sequence(["c", "a"], ["a", "b", "c"]))

        counts = ta.marker_counts(
            "# H1\n## H2\n- item\n| a | b |\n<details>\n</details>\n```\ncode\n```\n"
        )
        self.assertEqual(counts["heading_levels"], {1: 1, 2: 1})
        self.assertEqual(counts["lists"], 1)
        self.assertEqual(counts["tables"], 1)
        self.assertEqual(counts["details_open"], 1)
        self.assertEqual(counts["details_close"], 1)
        self.assertEqual(counts["fences"], 2)

        self.assertEqual(ta.variants("*Term A* / `Term B` · Term C"), ["Term A", "Term B", "Term C"])
        self.assertEqual(ta.occurrences("AI and ai", "ai"), 2)
        self.assertEqual(ta.occurrences("Rights and rights", "rights"), 2)

    def _build_fixture(self, root: pathlib.Path) -> pathlib.Path:
        (root / "core_01.000_sample.md").write_text(
            '# Title\n<a id="sec-1"></a>\n## Section One\nRights and duties.\n',
            encoding="utf-8",
        )
        es_dir = root / "translations" / "es"
        es_dir.mkdir(parents=True)
        (es_dir / "README.md").write_text(
            "# Español\n\n"
            "| Archivo | Fuente |\n|---|---|\n"
            "| [core_01.000_sample.md](core_01.000_sample.md) | [core_01.000_sample.md](../../core_01.000_sample.md) |\n\n"
            "## Glosario\n\n"
            "| Inglés | Español |\n|---|---|\n"
            "| Rights | Derechos |\n",
            encoding="utf-8",
        )
        (es_dir / "core_01.000_sample.md").write_text(
            '# Título\n<a id="sec-1"></a>\n## Sección Uno\nDerechos y deberes. [Enlace](#sec-1)\n',
            encoding="utf-8",
        )
        return es_dir

    def test_structure_links_terminology_and_manifest_flow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            es_dir = self._build_fixture(root)
            manifest = root / "translations" / "review_status.json"

            with mock.patch.object(ta, "ROOT", root), \
                 mock.patch.object(ta, "legacy_core_filename_map", return_value={}), \
                 mock.patch.object(ta, "git_rename_history", return_value={}), \
                 mock.patch.object(ta, "git_revision", return_value="deadbeef"):
                self.assertEqual(ta.read_glossary(es_dir), [("Rights", "Derechos")])
                pairs, unmapped = ta.translation_pairs("es")
                self.assertEqual(len(pairs), 1)
                self.assertEqual(unmapped, [])

                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    code, problems = ta.structure_audit("es")
                    link_code = ta.link_audit("es")
                    term_code = ta.terminology_audit("es")
                self.assertEqual(code, 0)
                self.assertEqual(problems, [])
                self.assertEqual(link_code, 0)
                self.assertEqual(term_code, 0)

                # Manifest init, freshness pass, review recording, and drift detection.
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(ta.manifest_init(manifest), 0)
                    self.assertEqual(ta.freshness_audit(manifest, "es"), 0)
                    self.assertEqual(
                        ta.record_review(manifest, "es", "translations/es/core_01.000_sample.md", "Alice", True),
                        0,
                    )
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(
                        ta.record_review(manifest, "es", "translations/es/core_01.000_sample.md", "Alice", False),
                        2,
                    )
                data = json.loads(manifest.read_text(encoding="utf-8"))
                self.assertEqual(data["files"][0]["reviewer"], "Alice")

                # Mutating source triggers freshness failure (exit 1).
                (root / "core_01.000_sample.md").write_text(
                    '# Title\n<a id="sec-1"></a>\n## Section One\nUpdated rights.\n',
                    encoding="utf-8",
                )
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    self.assertEqual(ta.freshness_audit(manifest, "es"), 1)
                self.assertIn("source_changed: 1", buf.getvalue())

                # Removing anchor and adding broken link triggers blocking structure + link failures.
                (es_dir / "core_01.000_sample.md").write_text(
                    "# Título\n## Sección Uno\n<details>\n[Broken](missing.md#nope)\n",
                    encoding="utf-8",
                )
                with contextlib.redirect_stdout(io.StringIO()):
                    code, _ = ta.structure_audit("es")
                    link_code = ta.link_audit("es")
                self.assertEqual(code, 1)
                self.assertEqual(link_code, 1)


if __name__ == "__main__":
    unittest.main()
