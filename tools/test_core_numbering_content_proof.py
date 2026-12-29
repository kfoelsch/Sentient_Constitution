#!/usr/bin/env python3
"""Unit tests for tools/core_numbering_content_proof.py."""

from __future__ import annotations

import contextlib
import io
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

import core_numbering_content_proof as proof  # noqa: E402


class CoreNumberingContentProofTests(unittest.TestCase):
    def test_plain_terms_extracts_only_plain_terms_lines(self) -> None:
        text = "# Title\n*In plain terms: first.*\nBody.\n*In plain terms: second.*\n"
        self.assertEqual(
            proof.plain_terms(text),
            ["*In plain terms: first.*", "*In plain terms: second.*"],
        )

    def test_normalized_strips_trace_anchors_links_and_collapses_ids(self) -> None:
        before = (
            "# Title\n"
            "<a id=\"old-anchor\"></a>\n"
            "*In plain terms: hello.*\n"
            "See [old label](legacy.md) and **CJS-1.2** and §7 SAC bridge.\n"
            "<br>\n"
        )
        after = (
            "# Title\n"
            "Core home: Chapter One\n"
            '<details><summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n'
            "body\n"
            "</details>\n"
            "See [old label](new.md) and **CJS-8.005, CJS-8.010, and CJS-8.015** and §6.4 SAC bridge.\n"
        )
        names = {"new.md": "legacy.md"}
        shared = {"CJS-8.005, CJS-8.010, and CJS-8.015": "CJS-1"}
        section_map = {"CJS-8.005 §1": "CJS-1.2"}
        norm_before = proof.normalized(before, names, shared, section_map)
        norm_after = proof.normalized(after, names, shared, section_map)
        self.assertNotIn("Core home:", norm_after)
        self.assertNotIn("In plain terms:", norm_before)
        self.assertIn("<TRACE>", norm_after)
        # Strip <TRACE> line to confirm surrounding prose matches identically.
        self.assertEqual(
            norm_before,
            "\n".join(line for line in norm_after.splitlines() if line != "<TRACE>"),
        )

    def _init_git_repo(self, root: pathlib.Path) -> None:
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
        (root / "tools/architecture").mkdir(parents=True, exist_ok=True)
        (root / "core_01_legacy.md").write_text(
            "# Core One\n*In plain terms: one.*\nSee [Legacy](core_01_legacy.md) and CJS-1.\n",
            encoding="utf-8",
        )
        registry = {
            "chapters": [
                {
                    "layer": "CORE",
                    "original_file": "core_01_legacy.md",
                    "destination_file": "core_01.000_new.md",
                    "display_id": "CORE-1",
                }
            ]
        }
        crosswalk = {"sections": [{"legacy_section_id": "CJS-1.1", "display_id": "CJS-8.005 §1"}]}
        (root / "tools/architecture/chapter_numbers.json").write_text(
            json.dumps(registry), encoding="utf-8"
        )
        (root / "tools/architecture/chapter_crosswalk.json").write_text(
            json.dumps(crosswalk), encoding="utf-8"
        )
        git("add", ".")
        git("commit", "-m", "baseline")
        git("tag", "test-base")

    def test_main_pass_fail_and_missing_baseline(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            self._init_git_repo(root)
            (root / "core_01.000_new.md").write_text(
                "# Core One\n"
                "Core home: Chapter One\n"
                "See [Legacy](core_01.000_new.md) and CJS-8.005.\n"
                "*In plain terms: one.*\n",
                encoding="utf-8",
            )
            buf = io.StringIO()
            with mock.patch.object(
                sys, "argv", ["core_numbering_content_proof.py", "--root", str(root), "--baseline", "test-base"]
            ), contextlib.redirect_stdout(buf):
                rc = proof.main()
            self.assertEqual(rc, 0)
            self.assertIn("PASS", buf.getvalue())

            # Altering actual prose should fail with exit code 1.
            (root / "core_01.000_new.md").write_text(
                "# Core One\nChanged prose.\n*In plain terms: one.*\n",
                encoding="utf-8",
            )
            buf = io.StringIO()
            with mock.patch.object(
                sys, "argv", ["core_numbering_content_proof.py", "--root", str(root), "--baseline", "test-base"]
            ), contextlib.redirect_stdout(buf):
                rc = proof.main()
            self.assertEqual(rc, 1)
            self.assertIn("FAIL", buf.getvalue())

            # Missing baseline ref should fail with exit code 2.
            err = io.StringIO()
            with mock.patch.object(
                sys, "argv", ["core_numbering_content_proof.py", "--root", str(root), "--baseline", "no-such-tag"]
            ), contextlib.redirect_stderr(err):
                rc = proof.main()
            self.assertEqual(rc, 2)
            self.assertIn("cannot read baseline", err.getvalue())


if __name__ == "__main__":
    unittest.main()
