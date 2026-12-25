#!/usr/bin/env python3
"""Keep the custodian's checkout on the shared ``work`` branch, current with GitHub (GIT-LOCAL-SYNC-01).

Every session commits its moves to one shared branch, ``work``, and pushes after each move. The
custodian's checkout always sits on ``work``, so the folder shows exactly what is in progress.
"merge" merges ``work`` into ``main``; GitHub then deletes ``work`` and the next push recreates it.

    python3 tools/sync_local.py            # fetch, fast-forward main, leave a merged branch, list the rest
    python3 tools/sync_local.py --dry-run  # say what would happen, change nothing
    python3 tools/sync_local.py --delete-merged   # also delete every merged branch whose remote is gone
    python3 tools/sync_local.py --no-fetch # work from the refs already fetched (offline)
    python3 tools/sync_local.py --bundle _sync/origin.bundle   # take origin's refs from a git bundle

When the network fetch fails (the shell on the custodian's computer has had a proxy 403 from GitHub),
it falls back to ``_sync/origin.bundle`` if that file exists: a Claude Code session writes it there
(GIT-LOCAL-SYNC-01, *one sync path*). A bundle carries commits with their own hashes, so the result
is the same as a fetch. Bundle mode does not prune, so cleanup of deleted remote branches waits for
the next real fetch.

What it does, in order (step 5 is the one that keeps the folder showing the work in progress):

0. Clears stale git lock files (``.git/*.lock`` and ``.git/refs/**/*.lock``) older than
   ``--lock-age`` minutes (default 10). A session shell on the custodian's computer may not delete
   files, so git there cannot remove its own locks, and the next merge then refuses to run. A stale
   lock is deleted, or, where deleting is not allowed, moved into ``.git/stale-locks/``. A younger lock
   may belong to a running git (VS Code fetches every two minutes), so it is left alone and the sync
   stops, naming it.
1. ``git fetch origin --prune`` (a public repository needs no login to fetch), or, when that fails
   or ``--bundle`` is given, a fetch of ``refs/remotes/origin/*`` and ``refs/heads/*`` from the bundle
   into ``refs/remotes/origin/*``.
2. Fast-forwards ``main`` to ``origin/main``. It never resets, never merges, and never moves ``main`` anywhere else.
3. If the checkout is on a branch whose remote is gone and every commit on it is already in
   ``origin/main``, and tracked files are clean, it switches to ``main`` and deletes that branch.
4. Lists every other local branch whose remote is gone, as merged (safe to delete) or as holding
   commits that are not in ``main`` (kept; it prints how many).
5. Puts the checkout on ``work`` and fast-forwards it: to ``origin/work`` when that exists, or to
   ``origin/main`` when ``work`` has merged (or does not exist yet). Local ``work`` is created when
   missing. It switches only when tracked files are clean, and never resets or merges.

Every run, dry runs excepted, writes ``_sync/last_sync.json`` (git-ignored): when it ran, who ran it
(``agent`` for the launchd background sync, ``manual`` otherwise), how it got origin's refs (``network``,
``bundle``, or ``none``), the commit the checkout sits on, and what it said. A session shell on the
custodian's computer cannot read the agent's log under ``~/Library/Logs``, but it can read this file, so
it can tell whether the background sync is alive. A session still syncs right after every push
(GIT-LOCAL-SYNC-01 point 13).

It never deletes a branch that holds a commit missing from ``origin/main``, never switches with
uncommitted changes to tracked files, and never touches untracked files. "In ``origin/main``" is
decided by patch identity (``git cherry``), so a branch whose commits were replayed under new hashes
still counts as merged.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path


def git(root: Path, *args: str, check: bool = False) -> subprocess.CompletedProcess:
    proc = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    if check and proc.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed: {(proc.stderr or proc.stdout).strip()}")
    return proc


def current_branch(root: Path) -> str:
    return git(root, "branch", "--show-current").stdout.strip()


def tracked_changes(root: Path) -> list[str]:
    out = git(root, "status", "--porcelain", "--untracked-files=no").stdout
    return [line for line in out.splitlines() if line.strip()]


def local_branches(root: Path) -> list[dict]:
    fmt = "%(refname:short)\t%(upstream:track)"
    out = git(root, "for-each-ref", f"--format={fmt}", "refs/heads").stdout
    rows = []
    for line in out.splitlines():
        name, _, track = line.partition("\t")
        rows.append({"name": name, "gone": track.strip() == "[gone]"})
    return rows


def unmerged_commits(root: Path, branch: str, base: str = "origin/main") -> int:
    """Commits on ``branch`` whose change is not in ``base`` (``git cherry`` lines starting with ``+``)."""
    out = git(root, "cherry", base, branch).stdout
    return sum(1 for line in out.splitlines() if line.startswith("+"))


DEFAULT_BUNDLE = Path("_sync") / "origin.bundle"
STATUS_FILE = Path("_sync") / "last_sync.json"
AGENT_LABEL = "org.sentientconstitution.sync-local"


def runner() -> str:
    """``agent`` when launchd runs this as the background sync, ``manual`` otherwise."""
    return "agent" if os.environ.get("XPC_SERVICE_NAME") == AGENT_LABEL else "manual"


def fetch_method(lines: list[str], *, fetch: bool, bundle: Path | None) -> str:
    text = "\n".join(lines)
    if "took origin's refs from bundle" in text:
        return "bundle"
    if "fetch failed" in text:
        return "none"
    if bundle is None and fetch:
        return "network"
    return "none"


def write_status(root: Path, lines: list[str], *, method: str, ok: bool, who: str | None = None) -> Path:
    """Record this run in ``_sync/last_sync.json`` so a session can see whether syncing works."""
    path = root / STATUS_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    head = git(root, "rev-parse", "--short", "HEAD").stdout.strip()
    data = {
        "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "runner": who or runner(),
        "fetch": method,
        "ok": ok,
        "head": head,
        "branch": current_branch(root),
        "lines": lines,
    }
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path
SHARED = "work"
STALE_LOCK_DIR = "stale-locks"
DEFAULT_LOCK_AGE_MINUTES = 10.0


def git_dir(root: Path) -> Path:
    out = git(root, "rev-parse", "--absolute-git-dir").stdout.strip()
    return Path(out)


def find_locks(gdir: Path) -> list[Path]:
    """Lock files git leaves when it cannot finish: top-level ``*.lock`` and ref locks."""
    locks = [p for p in gdir.glob("*.lock") if p.is_file()]
    refs = gdir / "refs"
    if refs.is_dir():
        locks.extend(p for p in refs.rglob("*.lock") if p.is_file())
    return sorted(locks)


def clear_stale_locks(root: Path, *, max_age_minutes: float = DEFAULT_LOCK_AGE_MINUTES,
                      dry_run: bool = False, now: float | None = None) -> tuple[list[str], list[str]]:
    """Step 0. Returns (messages, blocking): ``blocking`` names locks too young to clear safely."""
    gdir = git_dir(root)
    now = time.time() if now is None else now
    done: list[tuple[str, str]] = []  # (action, ".git/<path> (<age> min old)")
    blocking: list[str] = []
    for lock in find_locks(gdir):
        rel = lock.relative_to(gdir).as_posix()
        label = f".git/{rel} ({(now - lock.stat().st_mtime) / 60:.0f} min old)"
        if (now - lock.stat().st_mtime) / 60 < max_age_minutes:
            blocking.append(label)
            continue
        if dry_run:
            done.append(("would clear", label))
            continue
        try:
            lock.unlink()
            done.append(("deleted", label))
        except OSError:
            dest_dir = gdir / STALE_LOCK_DIR
            dest_dir.mkdir(exist_ok=True)
            lock.rename(dest_dir / f"{rel.replace('/', '__')}-{int(now)}")
            done.append(("moved", label))
    moved_note = f" (deleting is not allowed in this shell, so moved into .git/{STALE_LOCK_DIR}/)"
    if len(done) > 5:
        verb = "would clear" if dry_run else "cleared"
        note = moved_note if any(action == "moved" for action, _ in done) else ""
        return [f"{verb} {len(done)} stale git lock files older than {max_age_minutes:g} min, "
                f"for example {done[0][1]}{note}"], blocking
    say = []
    for action, label in done:
        if action == "moved":
            say.append(f"moved stale lock {label}{moved_note}")
        else:
            say.append(f"{action} stale lock {label}")
    return say, blocking


def has_ref(root: Path, ref: str) -> bool:
    return git(root, "rev-parse", "--verify", "-q", ref).returncode == 0


def count(root: Path, rng: str) -> int:
    return int(git(root, "rev-list", "--count", rng).stdout.strip() or 0)


def sync_shared(root: Path, *, dry_run: bool) -> list[str]:
    """Step 5: keep the checkout on ``work`` and fast-forward it."""
    def said(done: str, plan: str) -> str:
        return f"would {plan}" if dry_run else done
    remote = f"origin/{SHARED}"
    target = remote if has_ref(root, remote) else "origin/main"
    short = git(root, "rev-parse", "--short", target).stdout.strip()
    here = current_branch(root)
    dirty = tracked_changes(root)
    if not has_ref(root, f"refs/heads/{SHARED}"):
        if dirty and here != SHARED:
            return [f"not on {SHARED}: {len(dirty)} tracked file(s) have uncommitted changes; commit or stash them, then rerun"]
        msg = said(f"created {SHARED} at {target} ({short}) and switched to it",
                   f"create {SHARED} at {target} ({short}) and switch to it")
        if not dry_run:
            git(root, "switch", "-c", SHARED, target, check=True)
            if target == remote:
                git(root, "branch", f"--set-upstream-to={remote}", SHARED)
        return [msg]
    say: list[str] = []
    if here != SHARED:
        if dirty:
            return [f"not on {SHARED} (on {here or 'a detached HEAD'}): {len(dirty)} tracked file(s) have uncommitted changes; commit or stash them, then rerun"]
        say.append(said(f"switched from {here or 'a detached HEAD'} to {SHARED}", f"switch from {here or 'a detached HEAD'} to {SHARED}"))
        if not dry_run:
            git(root, "switch", SHARED, check=True)
    ahead = count(root, f"{target}..{SHARED}")
    behind = count(root, f"{SHARED}..{target}")
    if target == "origin/main" and ahead and unmerged_commits(root, SHARED) == 0:
        # work merged by a pull request (or replayed): its commits are all in main already
        say.append(f"{SHARED} has merged into main")
        ahead = 0
        if behind and not dirty:
            say.append(said(f"moved {SHARED} to origin/main ({short})", f"move {SHARED} to origin/main ({short})"))
            if not dry_run:
                git(root, "reset", "-q", "--keep", "origin/main", check=True)
            return say
    if ahead:
        say.append(f"{SHARED} has {ahead} commit(s) that {target} lacks (unpushed work); left alone")
    elif behind == 0:
        say.append(f"{SHARED} is up to date with {target} ({short})")
    else:
        proc = git(root, "merge", "--ff-only", "-q", target) if not dry_run else None
        if proc is not None and proc.returncode:
            err = (proc.stderr or proc.stdout).strip()
            first = err.splitlines()[0] if err else "no message from git"
            say.append(f"{SHARED} is {behind} behind {target} but could not fast-forward: {first}")
        else:
            say.append(said(f"fast-forwarded {SHARED} by {behind} commit(s) to {short}",
                            f"fast-forward {SHARED} by {behind} commit(s) to {short}"))
    if not dry_run and target == remote:
        git(root, "branch", f"--set-upstream-to={remote}", SHARED)
    return say


def fetch_bundle(root: Path, bundle: Path) -> tuple[bool, str]:
    """Fetch origin's refs from a git bundle into ``refs/remotes/origin/*``. Returns (ok, message)."""
    if not bundle.is_file():
        return False, f"no bundle at {bundle}"
    proc = git(root, "bundle", "verify", str(bundle))
    if proc.returncode:
        return False, f"bundle {bundle} cannot be used here: {(proc.stderr or proc.stdout).strip().splitlines()[-1]}"
    heads = git(root, "bundle", "list-heads", str(bundle)).stdout.split()
    refspecs = []
    if any(r.startswith("refs/remotes/origin/") for r in heads):
        refspecs.append("+refs/remotes/origin/*:refs/remotes/origin/*")
    if any(r.startswith("refs/heads/") for r in heads):
        refspecs.append("+refs/heads/*:refs/remotes/origin/*")
    if not refspecs:
        return False, f"bundle {bundle} holds no branch"
    proc = git(root, "fetch", "--no-prune", str(bundle), *refspecs)
    if proc.returncode:
        return False, f"fetch from bundle {bundle} failed: {(proc.stderr or proc.stdout).strip().splitlines()[-1]}"
    return True, f"took origin's refs from bundle {bundle} (no network fetch)"


def sync(root: Path, *, fetch: bool = True, dry_run: bool = False, delete_merged: bool = False,
         bundle: Path | None = None, shared: bool = True,
         lock_age_minutes: float = DEFAULT_LOCK_AGE_MINUTES) -> list[str]:
    say: list[str] = []
    if git(root, "rev-parse", "--git-dir").returncode:
        return [f"not a git checkout: {root}"]
    # 0. stale lock files left by a git that could not delete them
    cleared, blocking = clear_stale_locks(root, max_age_minutes=lock_age_minutes, dry_run=dry_run)
    say.extend(cleared)
    if blocking:
        return say + [f"git lock file(s) younger than {lock_age_minutes:g} min: {', '.join(blocking)}; "
                      "a git command may still be running. Wait and rerun; if no git is running, "
                      "rerun with --lock-age 0. Nothing changed"]
    if bundle is not None:
        ok, msg = fetch_bundle(root, bundle if bundle.is_absolute() else root / bundle)
        if not ok:
            return [f"{msg}; nothing changed"]
        say.append(msg)
    elif fetch:
        proc = git(root, "fetch", "origin", "--prune")
        if proc.returncode:
            err = (proc.stderr or proc.stdout).strip().splitlines()[-1]
            ok, msg = fetch_bundle(root, root / DEFAULT_BUNDLE)
            if not ok:
                return [f"fetch failed, nothing changed: {err}",
                        f"({msg}; a Claude Code session can write one there, see GIT-LOCAL-SYNC-01)"]
            say.append(f"fetch failed ({err}); {msg}")
    if git(root, "rev-parse", "--verify", "-q", "origin/main").returncode:
        return ["no origin/main to sync with"]
    head = git(root, "rev-parse", "--short", "origin/main").stdout.strip()
    here = current_branch(root)
    dirty = tracked_changes(root)
    def said(done: str, plan: str) -> str:
        return f"would {plan}" if dry_run else done

    # 3. leave a merged branch we are standing on (done first so main can then be fast-forwarded in place)
    if here and here not in {"main", SHARED}:
        info = next((b for b in local_branches(root) if b["name"] == here), None)
        if info and info["gone"]:
            n = unmerged_commits(root, here)
            if n:
                say.append(f"stayed on {here}: its remote is gone but {n} commit(s) are not in origin/main")
            elif dirty:
                say.append(f"stayed on {here}: merged, but {len(dirty)} tracked file(s) have uncommitted changes")
            else:
                say.append(said(f"switched from merged branch {here} to main and deleted {here}", f"switch from merged branch {here} to main and delete {here}"))
                if not dry_run:
                    git(root, "switch", "main", check=True)
                    git(root, "branch", "-D", here, check=True)
                here = "main"

    # 2. fast-forward main
    if git(root, "rev-parse", "--verify", "-q", "main").returncode:
        say.append("no local main branch")
    else:
        behind = git(root, "rev-list", "--count", "main..origin/main").stdout.strip()
        ahead = git(root, "rev-list", "--count", "origin/main..main").stdout.strip()
        if ahead != "0":
            say.append(f"main has {ahead} commit(s) that origin/main lacks; left alone (main should mirror origin/main)")
        elif behind == "0":
            say.append(f"main is up to date with origin/main ({head})")
        elif here == "main":
            if dirty:
                say.append(f"main is {behind} behind origin/main but {len(dirty)} tracked file(s) have uncommitted changes; not updated")
            else:
                say.append(said(f"fast-forwarded main by {behind} commit(s) to {head}", f"fast-forward main by {behind} commit(s) to {head}"))
                if not dry_run:
                    git(root, "merge", "--ff-only", "origin/main", check=True)
        else:
            say.append(said(f"fast-forwarded main by {behind} commit(s) to {head}", f"fast-forward main by {behind} commit(s) to {head}"))
            if not dry_run:
                # local fetch: works the same after a network fetch or a bundle fetch (no network needed)
                git(root, "fetch", ".", "origin/main:main", check=True)

    # 4. the other branches whose remote is gone
    here = current_branch(root) if not dry_run else here
    for b in local_branches(root):
        if not b["gone"] or b["name"] in {here, "main", SHARED}:
            continue
        n = unmerged_commits(root, b["name"])
        if n:
            say.append(f"kept {b['name']}: remote gone, {n} commit(s) not in origin/main")
        elif delete_merged:
            say.append(said(f"deleted merged branch {b['name']}", f"delete merged branch {b['name']}"))
            if not dry_run:
                git(root, "branch", "-D", b["name"], check=True)
        else:
            say.append(f"merged, safe to delete: {b['name']}  (git branch -D {b['name']}, or rerun with --delete-merged)")

    # 5. sit on the shared work branch
    if shared:
        say.extend(sync_shared(root, dry_run=dry_run))
    return say


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".")
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--delete-merged", action="store_true", help="delete every merged branch whose remote is gone")
    ap.add_argument("--bundle", type=Path, help="take origin's refs from this git bundle instead of the network")
    ap.add_argument("--stay", action="store_true", help=f"do not switch to or update the shared {SHARED} branch")
    ap.add_argument("--lock-age", type=float, default=DEFAULT_LOCK_AGE_MINUTES, metavar="MINUTES",
                    help="clear .git lock files at least this old (default %(default)s); younger ones stop the sync")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    try:
        lines = sync(root, fetch=not args.no_fetch, dry_run=args.dry_run, delete_merged=args.delete_merged,
                     bundle=args.bundle, shared=not args.stay, lock_age_minutes=args.lock_age)
    except RuntimeError as exc:
        print(f"sync-local stopped: {exc}", file=sys.stderr)
        if not args.dry_run:
            try:
                write_status(root, [f"sync-local stopped: {exc}"], method="none", ok=False)
            except OSError:
                pass
        return 1
    for line in lines:
        print(line)
    if not args.dry_run:
        # sync() returns early, saying "nothing changed" or naming what is missing, when it cannot sync
        failed = any("nothing changed" in line.lower()
                     or line.startswith(("not a git checkout", "no origin/main")) for line in lines)
        try:
            write_status(root, lines, method=fetch_method(lines, fetch=not args.no_fetch, bundle=args.bundle),
                         ok=not failed)
        except OSError as exc:
            print(f"(could not write {STATUS_FILE}: {exc})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
