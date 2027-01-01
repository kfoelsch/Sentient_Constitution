#!/usr/bin/env python3
"""Unit tests for CUSTODIAN-SIGNOFF-01 (tools/custodian_signoff_audit.py)."""

from __future__ import annotations

import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import custodian_signoff_audit as audit
import signoff_versions as versions


class CustodianSignoffAuditTests(unittest.TestCase):
    def _make_repo(self, tmp: str, signed_off: list[str]) -> Path:
        root = Path(tmp)
        files = {
            "core_00.000_preamble.md": "# *Preamble*\n\nLine one.\nLine two.\n",
            "z_subcore_definitions/sample_def.md": "# Sample Def\n\nBody.\n",
            "subcore_08.010_sample.md": "# Subcore 8-A\n\nBody.\n",
            "corpus_forum.md": "# Corpus Forum\n\nBody.\n",
            "README.md": "# README\n\nFront door.\n",
            "guides/overview.md": "# Overview | Guide\n\nText.\n",
        }
        for rel, content in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")

        ledger = root / audit.LEDGER_REL
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(
            json.dumps({"signed_off": signed_off}, indent=2) + "\n",
            encoding="utf-8",
        )
        return root

    def test_passes_and_reports_progress_for_valid_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, ["core_00.000_preamble.md", "README.md"])
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = audit.main(["--root", str(root)])
            self.assertEqual(rc, 0)
            out = buf.getvalue()
            self.assertIn("ADVISORY: SIGN-OFF:", out)
            self.assertIn("Core 1/1 (100.0%f)", out)
            self.assertIn("Support 1/2 (50.0%f)", out)

    def test_fails_on_stale_unknown_ledger_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, ["core_00.000_preamble.md", "nonexistent_file.md"])
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = audit.main(["--root", str(root)])
            self.assertEqual(rc, 1)
            self.assertIn("CUSTODIAN-SIGNOFF-01", buf.getvalue())
            self.assertIn("nonexistent_file.md", buf.getvalue())

    def test_sign_off_and_un_sign_update_sorted_ledger(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, ["core_00.000_preamble.md"])
            with redirect_stdout(io.StringIO()):
                rc = audit.main(
                    [
                        "--root",
                        str(root),
                        "--sign-off",
                        "subcore_08.010_sample.md",
                        "--un-sign",
                        "core_00.000_preamble.md",
                    ]
                )
            self.assertEqual(rc, 0)
            updated = audit.load_ledger(root)["signed_off"]
            self.assertEqual(updated, ["subcore_08.010_sample.md"])

    def test_render_support_inventory_escapes_pipes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, ["README.md"])
            inv = audit.render_support_inventory(root, {"README.md"})
            self.assertIn("Overview \\| Guide", inv)
            self.assertIn("| Signed | [README.md](../../README.md) |", inv)
            self.assertIn("| Pending | [guides/overview.md](../../guides/overview.md) |", inv)

    def _run(self, root: Path, *args: str) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = audit.main(["--root", str(root), *args])
        return rc, buf.getvalue()

    def test_sign_off_stands_after_an_edit_and_the_change_is_listed_until_renewed(self) -> None:
        binding = ["core_00.000_preamble.md", "z_subcore_definitions/sample_def.md", "subcore_08.010_sample.md"]
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, [])
            self.assertEqual(self._run(root, "--require-current")[0], 1)
            self._run(root, *[a for rel in binding for a in ("--sign-off", rel)])
            self.assertEqual(self._run(root, "--require-current")[0], 0)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "hash-object", "-w", *binding], cwd=root, check=True, capture_output=True)

            core = root / binding[0]
            core.write_text("# *Preamble*\n\nLine one.\nLine three.\n", encoding="utf-8")
            rc, out = self._run(root)
            self.assertEqual(rc, 0)
            self.assertIn("Core 1/1 (100.0%f)", out)
            self.assertIn(f"{binding[0]}: 1 passage(s)", out)
            self.assertIn("Line ~~two.~~ **three.**", self._run(root, "--changes", binding[0])[1])
            self.assertEqual(self._run(root, "--require-current")[0], 1)

            self._run(root, "--sign-off", binding[0])
            self.assertEqual(self._run(root, "--require-current")[0], 0)

    def test_changed_file_is_reported_when_the_signed_text_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, [])
            self._run(root, "--sign-off", "README.md")
            (root / "README.md").write_text("# README\n\nNew.\n", encoding="utf-8")
            self.assertIn("README.md: signed text not in this clone", self._run(root)[1])

    def test_signed_file_without_a_recorded_version_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = self._make_repo(tmp, [])
            self._run(root, "--sign-off", "README.md")
            ledger = audit.load_ledger(root)
            ledger["signed_off"].append("corpus_forum.md")
            audit.save_ledger(root, ledger)
            rc, out = self._run(root)
            self.assertEqual(rc, 1)
            self.assertIn("SIGN-OFF-VERSION-01", out)

    def test_wiring_is_left_out_and_words_and_numbers_are_kept(self) -> None:
        old = "# 2. Title\n\nA body must act within 10 days under [Chapter Nine](core_09.md) (*Old*).\n"
        wiring = "# 3. Title\n\n- A **body** must act within 10 days under [Chapter Ten](core_10.md) (*New*).\n"
        self.assertEqual(versions.changes(old, wiring), [])
        for a, b in (("must", "may"), ("10 days", "30 days"), ("must act", "must not act")):
            self.assertEqual(len(versions.changes(old, old.replace(a, b))), 1, (a, b))


if __name__ == "__main__":
    unittest.main()
