#!/usr/bin/env python3
"""Tests for sync_local (GIT-LOCAL-SYNC-01), run against throwaway git repositories."""

from __future__ import annotations

import atexit
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_local as sl  # noqa: E402


def run(cwd: Path, *args: str) -> str:
    proc = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if proc.returncode:
        raise AssertionError(f"git {' '.join(args)}: {proc.stderr}")
    return proc.stdout.strip()


_TEMPLATE_DIR: tempfile.TemporaryDirectory[str] | None = None
_TEMPLATE_BASE: Path | None = None


def _get_template_base() -> Path:
    global _TEMPLATE_DIR, _TEMPLATE_BASE
    if _TEMPLATE_BASE is not None:
        return _TEMPLATE_BASE
    _TEMPLATE_DIR = tempfile.TemporaryDirectory(prefix="sync-local-tpl-")
    atexit.register(_TEMPLATE_DIR.cleanup)
    base = Path(_TEMPLATE_DIR.name)
    origin = base / "origin.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    other = base / "other"
    subprocess.run(["git", "clone", "-q", str(origin), str(other)], check=True, capture_output=True)
    Repos._identify(other)
    Repos.commit(other, "a.txt", "one\n", "first")
    run(other, "push", "-q", "origin", "main")
    local = base / "local"
    subprocess.run(["git", "clone", "-q", str(origin), str(local)], check=True, capture_output=True)
    Repos._identify(local)
    _TEMPLATE_BASE = base
    return base


class Repos:
    """A bare origin, a local clone, and a second clone that plays the part of GitHub merging."""

    def __init__(self, tmp: str) -> None:
        base = Path(tmp)
        tpl = _get_template_base()
        tpl_origin_str = str(tpl / "origin.git")
        self.origin = base / "origin.git"
        self.other = base / "other"
        self.local = base / "local"
        shutil.copytree(tpl / "origin.git", self.origin)
        shutil.copytree(tpl / "other", self.other)
        shutil.copytree(tpl / "local", self.local)
        new_origin_str = str(self.origin)
        for repo in (self.other, self.local):
            cfg = repo / ".git" / "config"
            cfg.write_text(cfg.read_text(encoding="utf-8").replace(tpl_origin_str, new_origin_str), encoding="utf-8")

    @staticmethod
    def _identify(path: Path) -> None:
        run(path, "config", "user.email", "t@example.com")
        run(path, "config", "user.name", "T")
        run(path, "config", "commit.gpgsign", "false")

    @staticmethod
    def commit(path: Path, name: str, text: str, msg: str) -> None:
        (path / name).write_text(text, encoding="utf-8")
        run(path, "add", name)
        run(path, "commit", "-q", "-m", msg)

    def merge_branch_upstream(self, branch: str) -> None:
        """Merge ``branch`` into origin/main with a merge commit and delete it there, like a merged pull request."""
        run(self.other, "fetch", "-q", "origin")
        run(self.other, "checkout", "-q", "main")
        run(self.other, "pull", "-q", "--ff-only", "origin", "main")
        run(self.other, "merge", "-q", "--no-ff", "-m", f"Merge {branch}", f"origin/{branch}")
        run(self.other, "push", "-q", "origin", "main")
        run(self.origin, "branch", "-q", "-D", branch)


class SyncTests(unittest.TestCase):

    def test_status_file_records_each_run(self) -> None:
        import json, os
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            Repos.commit(r.other, "b.txt", "two\n", "upstream")
            run(r.other, "push", "-q", "origin", "main")
            with mock.patch.dict(os.environ, {"XPC_SERVICE_NAME": sl.AGENT_LABEL}):
                self.assertEqual(sl.main(["--root", str(r.local)]), 0)
            data = json.loads((r.local / sl.STATUS_FILE).read_text())
            self.assertEqual(data["runner"], "agent")
            self.assertEqual(data["fetch"], "network")
            self.assertTrue(data["ok"])
            self.assertEqual(data["head"], run(r.local, "rev-parse", "--short", "HEAD"))
            with mock.patch.dict(os.environ, {"XPC_SERVICE_NAME": "0"}):
                self.assertEqual(sl.main(["--root", str(r.local), "--no-fetch"]), 0)
            data = json.loads((r.local / sl.STATUS_FILE).read_text())
            self.assertEqual((data["runner"], data["fetch"]), ("manual", "none"))

    def test_status_file_marks_a_failed_fetch(self) -> None:
        import json
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "remote", "set-url", "origin", str(Path(tmp) / "missing.git"))
            sl.main(["--root", str(r.local)])
            data = json.loads((r.local / sl.STATUS_FILE).read_text())
            self.assertFalse(data["ok"])
            self.assertEqual(data["fetch"], "none")

    def test_dry_run_writes_no_status_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            sl.main(["--root", str(r.local), "--dry-run"])
            self.assertFalse((r.local / sl.STATUS_FILE).exists())
    def test_merged_branch_is_left_and_deleted_and_main_fast_forwarded(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "feature")
            Repos.commit(r.local, "b.txt", "two\n", "feature commit")
            run(r.local, "push", "-q", "-u", "origin", "feature")
            r.merge_branch_upstream("feature")
            lines = sl.sync(r.local, shared=False)
            self.assertEqual(run(r.local, "branch", "--show-current"), "main")
            self.assertNotIn("feature", run(r.local, "branch", "--list"))
            self.assertEqual(run(r.local, "rev-parse", "main"), run(r.local, "rev-parse", "origin/main"))
            self.assertTrue((r.local / "b.txt").exists())
            self.assertTrue(any("deleted feature" in line for line in lines), lines)

    def test_replayed_commits_with_new_hashes_still_count_as_merged(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "feature")
            Repos.commit(r.local, "b.txt", "two\n", "feature commit")
            run(r.local, "push", "-q", "-u", "origin", "feature")
            # The same change reaches origin/main under a different hash, as a replayed pull request would.
            run(r.other, "fetch", "-q", "origin")
            run(r.other, "checkout", "-q", "main")
            run(r.other, "cherry-pick", "origin/feature")
            run(r.other, "push", "-q", "origin", "main")
            run(r.origin, "branch", "-q", "-D", "feature")
            sl.sync(r.local, shared=False)
            self.assertEqual(run(r.local, "branch", "--show-current"), "main")
            self.assertNotIn("feature", run(r.local, "branch", "--list"))

    def test_branch_with_unmerged_commit_is_never_deleted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "feature")
            Repos.commit(r.local, "b.txt", "two\n", "pushed commit")
            run(r.local, "push", "-q", "-u", "origin", "feature")
            r.merge_branch_upstream("feature")
            Repos.commit(r.local, "c.txt", "three\n", "local only")
            lines = sl.sync(r.local, shared=False)
            self.assertEqual(run(r.local, "branch", "--show-current"), "feature")
            self.assertIn("feature", run(r.local, "branch", "--list"))
            self.assertTrue(any("not in origin/main" in line for line in lines), lines)

    def test_dirty_tracked_file_blocks_switching(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "feature")
            Repos.commit(r.local, "b.txt", "two\n", "feature commit")
            run(r.local, "push", "-q", "-u", "origin", "feature")
            r.merge_branch_upstream("feature")
            (r.local / "a.txt").write_text("edited\n", encoding="utf-8")
            lines = sl.sync(r.local, shared=False)
            self.assertEqual(run(r.local, "branch", "--show-current"), "feature")
            self.assertEqual((r.local / "a.txt").read_text(encoding="utf-8"), "edited\n")
            self.assertTrue(any("uncommitted" in line for line in lines), lines)

    def test_untracked_files_do_not_block(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "feature")
            Repos.commit(r.local, "b.txt", "two\n", "feature commit")
            run(r.local, "push", "-q", "-u", "origin", "feature")
            r.merge_branch_upstream("feature")
            (r.local / "scratch.txt").write_text("keep me\n", encoding="utf-8")
            sl.sync(r.local, shared=False)
            self.assertEqual(run(r.local, "branch", "--show-current"), "main")
            self.assertTrue((r.local / "scratch.txt").exists())

    def test_main_fast_forwards_in_place_and_other_gone_branches_are_listed_not_deleted(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "old")
            Repos.commit(r.local, "b.txt", "two\n", "old work")
            run(r.local, "push", "-q", "-u", "origin", "old")
            run(r.local, "switch", "-q", "main")
            r.merge_branch_upstream("old")
            lines = sl.sync(r.local, shared=False)
            self.assertEqual(run(r.local, "rev-parse", "main"), run(r.local, "rev-parse", "origin/main"))
            self.assertIn("old", run(r.local, "branch", "--list"))                  # listed, not deleted
            self.assertTrue(any("safe to delete: old" in line for line in lines), lines)
            sl.sync(r.local, shared=False, delete_merged=True)
            self.assertNotIn("old", run(r.local, "branch", "--list"))

    def test_dry_run_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            run(r.local, "switch", "-q", "-c", "feature")
            Repos.commit(r.local, "b.txt", "two\n", "feature commit")
            run(r.local, "push", "-q", "-u", "origin", "feature")
            r.merge_branch_upstream("feature")
            lines = sl.sync(r.local, shared=False, dry_run=True)
            self.assertEqual(run(r.local, "branch", "--show-current"), "feature")
            self.assertTrue(any(line.startswith("would ") for line in lines), lines)

    def test_diverged_main_is_left_alone(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            Repos.commit(r.local, "mine.txt", "x\n", "commit on main")
            lines = sl.sync(r.local, shared=False)
            self.assertTrue(any("left alone" in line for line in lines), lines)

    def _bundle_from_other(self, r: Repos, tmp: str) -> Path:
        """Advance origin/main from the other clone and bundle it the way a Claude Code session does."""
        Repos.commit(r.other, "c.txt", "three\n", "upstream commit")
        run(r.other, "push", "-q", "origin", "main")
        run(r.other, "fetch", "-q", "origin")
        base = run(r.local, "rev-parse", "origin/main")
        bundle = Path(tmp) / "origin.bundle"
        run(r.other, "bundle", "create", str(bundle), f"{base}..origin/main")
        return bundle

    def test_bundle_brings_main_across_without_network(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            bundle = self._bundle_from_other(r, tmp)
            run(r.local, "remote", "set-url", "origin", str(Path(tmp) / "unreachable.git"))
            lines = sl.sync(r.local, shared=False, bundle=bundle)
            self.assertTrue(any("from bundle" in line for line in lines), lines)
            self.assertEqual(run(r.local, "rev-parse", "main"), run(r.other, "rev-parse", "origin/main"))

    def test_failed_fetch_falls_back_to_default_bundle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            bundle = self._bundle_from_other(r, tmp)
            run(r.local, "remote", "set-url", "origin", str(Path(tmp) / "unreachable.git"))
            (r.local / "_sync").mkdir()
            bundle.rename(r.local / "_sync" / "origin.bundle")
            lines = sl.sync(r.local, shared=False)
            self.assertTrue(any(line.startswith("fetch failed (") for line in lines), lines)
            self.assertEqual(run(r.local, "rev-parse", "main"), run(r.other, "rev-parse", "origin/main"))

    def test_failed_fetch_without_bundle_changes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            before = run(r.local, "rev-parse", "main")
            run(r.local, "remote", "set-url", "origin", str(Path(tmp) / "unreachable.git"))
            lines = sl.sync(r.local, shared=False)
            self.assertTrue(lines[0].startswith("fetch failed, nothing changed"), lines)
            self.assertEqual(run(r.local, "rev-parse", "main"), before)

    # --- the shared work branch (GIT-LOCAL-SYNC-01, one central folder) ---

    def _push_work(self, r: Repos, name: str) -> None:
        """A session commits a move to the shared branch and pushes it."""
        run(r.other, "fetch", "-q", "origin")
        if run(r.other, "branch", "--list", "work"):
            run(r.other, "switch", "-q", "work")
            if run(r.other, "ls-remote", "origin", "refs/heads/work"):
                run(r.other, "merge", "-q", "--ff-only", "origin/work")
        else:
            run(r.other, "switch", "-q", "-c", "work", "origin/main")
        Repos.commit(r.other, name, name + "\n", "move " + name)
        run(r.other, "push", "-q", "origin", "work")

    def test_checkout_moves_onto_work_and_follows_each_push(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            sl.sync(r.local)
            self.assertEqual(run(r.local, "branch", "--show-current"), "work")
            self.assertTrue((r.local / "m1.txt").exists())
            self._push_work(r, "m2.txt")
            lines = sl.sync(r.local)
            self.assertTrue((r.local / "m2.txt").exists(), lines)
            self.assertEqual(run(r.local, "rev-parse", "HEAD"), run(r.other, "rev-parse", "work"))

    def test_after_merge_and_branch_deletion_work_follows_main(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            sl.sync(r.local)
            r.merge_branch_upstream("work")
            lines = sl.sync(r.local)
            self.assertEqual(run(r.local, "branch", "--show-current"), "work")
            self.assertEqual(run(r.local, "rev-parse", "work"), run(r.local, "rev-parse", "origin/main"), lines)
            self.assertEqual(run(r.local, "rev-parse", "main"), run(r.local, "rev-parse", "origin/main"))
            run(r.other, "branch", "-q", "-D", "work")
            self._push_work(r, "m2.txt")   # the next move recreates work from main
            sl.sync(r.local)
            self.assertTrue((r.local / "m2.txt").exists())

    def test_work_created_from_main_when_nobody_has_pushed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            sl.sync(r.local)
            self.assertEqual(run(r.local, "branch", "--show-current"), "work")
            self.assertEqual(run(r.local, "rev-parse", "work"), run(r.local, "rev-parse", "origin/main"))

    def test_dirty_checkout_is_not_switched_to_work(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            (r.local / "a.txt").write_text("edited\n", encoding="utf-8")
            lines = sl.sync(r.local)
            self.assertEqual(run(r.local, "branch", "--show-current"), "main")
            self.assertTrue(any("uncommitted" in line for line in lines), lines)

    def test_unpushed_commit_on_work_is_left_alone(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            sl.sync(r.local)
            Repos.commit(r.local, "local.txt", "x\n", "local only")
            lines = sl.sync(r.local)
            self.assertTrue(any("unpushed" in line for line in lines), lines)
            self.assertTrue((r.local / "local.txt").exists())

    def test_bundle_carries_work_too(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            run(r.other, "fetch", "-q", "origin")
            base = run(r.local, "rev-parse", "origin/main")
            bundle = Path(tmp) / "origin.bundle"
            run(r.other, "bundle", "create", str(bundle), f"^{base}", "origin/main", "origin/work")
            run(r.local, "remote", "set-url", "origin", str(Path(tmp) / "unreachable.git"))
            run(r.local, "config", "fetch.prune", "true")   # a bundle without main must not prune origin/main
            run(r.other, "bundle", "create", str(bundle), f"^{base}", "origin/work")
            sl.sync(r.local, bundle=bundle)
            self.assertTrue(run(r.local, "rev-parse", "origin/main"))
            self.assertEqual(run(r.local, "branch", "--show-current"), "work")
            self.assertTrue((r.local / "m1.txt").exists())


    def test_bundle_merge_fast_forwards_main_while_on_work(self) -> None:
        """After a merge, main moves while the checkout sits on work; a bundle must be enough."""
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            sl.sync(r.local)
            base_main = run(r.local, "rev-parse", "origin/main")
            base_work = run(r.local, "rev-parse", "origin/work")
            r.merge_branch_upstream("work")
            run(r.other, "fetch", "-q", "origin")
            run(r.other, "push", "-q", "origin", "origin/main:refs/heads/work")
            run(r.other, "fetch", "-q", "origin")
            bundle = Path(tmp) / "origin.bundle"
            run(r.other, "bundle", "create", str(bundle), f"^{base_main}", f"^{base_work}", "origin/main", "origin/work")
            run(r.local, "remote", "set-url", "origin", str(Path(tmp) / "unreachable.git"))
            lines = sl.sync(r.local, bundle=bundle)
            self.assertEqual(run(r.local, "branch", "--show-current"), "work")
            self.assertEqual(run(r.local, "rev-parse", "main"), run(r.other, "rev-parse", "origin/main"), lines)
            self.assertEqual(run(r.local, "rev-parse", "work"), run(r.other, "rev-parse", "origin/main"), lines)


    # --- stale git lock files (a session shell on the computer cannot delete them) ---

    @staticmethod
    def _age(path: Path, minutes: float) -> None:
        import os, time
        t = time.time() - minutes * 60
        os.utime(path, (t, t))

    def test_stale_lock_is_cleared_and_work_fast_forwards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            sl.sync(r.local)
            self._push_work(r, "m2.txt")
            lock = r.local / ".git" / "ORIG_HEAD.lock"
            lock.write_text("", encoding="utf-8")
            self._age(lock, 60)
            lines = sl.sync(r.local)
            self.assertFalse(lock.exists())
            self.assertTrue(any("deleted stale lock .git/ORIG_HEAD.lock" in line for line in lines), lines)
            self.assertEqual(run(r.local, "rev-parse", "HEAD"), run(r.local, "rev-parse", "origin/work"))

    def test_young_lock_stops_the_sync_and_is_left_alone(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            self._push_work(r, "m1.txt")
            sl.sync(r.local)
            before = run(r.local, "rev-parse", "HEAD")
            self._push_work(r, "m2.txt")
            lock = r.local / ".git" / "index.lock"
            lock.write_text("", encoding="utf-8")
            lines = sl.sync(r.local)
            self.assertTrue(lock.exists())
            self.assertIn("may still be running", lines[-1])
            self.assertEqual(run(r.local, "rev-parse", "HEAD"), before)
            lines = sl.sync(r.local, lock_age_minutes=0)
            self.assertFalse(lock.exists())
            self.assertEqual(run(r.local, "rev-parse", "HEAD"), run(r.local, "rev-parse", "origin/work"))

    def test_stale_lock_is_moved_aside_when_deleting_is_not_allowed(self) -> None:
        from unittest import mock
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            ref_dir = r.local / ".git" / "refs" / "heads"
            lock = ref_dir / "main.lock"
            lock.write_text("", encoding="utf-8")
            self._age(lock, 30)
            with mock.patch.object(Path, "unlink", side_effect=PermissionError("Operation not permitted")):
                lines, blocking = sl.clear_stale_locks(r.local)
            self.assertEqual(blocking, [])
            self.assertFalse(lock.exists())
            moved = list((r.local / ".git" / sl.STALE_LOCK_DIR).iterdir())
            self.assertEqual(len(moved), 1)
            self.assertTrue(moved[0].name.startswith("refs__heads__main.lock-"))
            self.assertTrue(any("moved stale lock .git/refs/heads/main.lock" in line for line in lines), lines)

    def test_dry_run_reports_a_stale_lock_without_touching_it(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            r = Repos(tmp)
            lock = r.local / ".git" / "HEAD.lock"
            lock.write_text("", encoding="utf-8")
            self._age(lock, 60)
            lines, _ = sl.clear_stale_locks(r.local, dry_run=True)
            self.assertTrue(lock.exists())
            self.assertTrue(any("would clear stale lock .git/HEAD.lock" in line for line in lines), lines)


if __name__ == "__main__":
    unittest.main()
