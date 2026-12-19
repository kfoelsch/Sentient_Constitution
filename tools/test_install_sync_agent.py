#!/usr/bin/env python3
"""Tests for install_sync_agent (GIT-LOCAL-SYNC-01 point 11): the launchd agent it would write."""

from __future__ import annotations

import io
import plistlib
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import install_sync_agent as isa  # noqa: E402


class AgentTests(unittest.TestCase):

    def test_agent_python_prefers_the_framework_app_on_macos(self) -> None:
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            app = Path(tmp) / "Resources" / "Python.app" / "Contents" / "MacOS" / "Python"
            app.parent.mkdir(parents=True)
            app.write_text("")
            self.assertEqual(isa.agent_python(tmp, "/usr/bin/python3", "darwin"), str(app))
            self.assertEqual(isa.agent_python(tmp, "/usr/bin/python3", "linux"), "/usr/bin/python3")
            self.assertEqual(isa.agent_python(str(Path(tmp) / "none"), "/usr/bin/python3", "darwin"), "/usr/bin/python3")

    def test_unwritable_launch_agents_folder_names_the_fix(self) -> None:
        import os
        import tempfile
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "LaunchAgents"
            folder.mkdir()
            self.assertIsNone(isa.unwritable_folder(folder))
            self.assertIsNone(isa.unwritable_folder(Path(tmp) / "missing"))
            with mock.patch.object(os, "access", return_value=False):
                msg = isa.unwritable_folder(folder)
            self.assertIn("sudo chown", msg)
            self.assertIn(str(folder), msg)
    def test_agent_runs_sync_local_for_this_checkout_every_fifteen_minutes(self) -> None:
        root = Path("/Users/someone/Documents/Repo")
        plist = isa.build_plist(root, "/usr/bin/python3", Path("/Users/someone"))
        self.assertEqual(plist["Label"], isa.LABEL)
        self.assertEqual(plist["ProgramArguments"],
                         ["/usr/bin/python3", str(root / "tools" / "sync_local.py"), "--root", str(root)])
        self.assertEqual(plist["StartInterval"], 900)
        self.assertTrue(plist["RunAtLoad"])
        self.assertIn("/usr/bin", plist["EnvironmentVariables"]["PATH"])
        self.assertTrue(plist["StandardOutPath"].endswith("Library/Logs/sentient-constitution-sync.log"))

    def test_agent_never_passes_flags_that_change_more_than_a_fast_forward(self) -> None:
        plist = isa.build_plist(Path("/r"), "py", Path("/h"))
        self.assertFalse({"--delete-merged", "--lock-age"} & set(plist["ProgramArguments"]))

    def test_print_writes_a_valid_plist_and_changes_nothing(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(isa.main(["--root", str(Path(__file__).resolve().parents[1]), "--print"]), 0)
        self.assertEqual(plistlib.loads(buf.getvalue().encode())["Label"], isa.LABEL)


if __name__ == "__main__":
    unittest.main()
