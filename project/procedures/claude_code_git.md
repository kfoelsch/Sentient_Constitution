# Pushing and merging from a Claude Code session

Commands and known problems for a Claude Code session working on this repository. The rules it carries out are in [doc_architecture.md](../../doc_architecture.md#keeping-your-local-copy-current-git-local-sync-01) (GIT-LOCAL-SYNC-01, GIT-PUSH-CL-01, MOVE-NUMBER-01), and the standard procedure for "merge" is in [MEMLOG.md](../MEMLOG.md). Moved here from [AGENTS.md](../../AGENTS.md) on 2026-12-23.

## Steps

The shell on the custodian's computer (`device_bash`) has no GitHub credentials and no `gh`, and has had no network route to GitHub at all (proxy 403). So a Claude Code session does its git work in its own clone:

1. Attach the repo with `add_repo` (owner `kfoelsch`, repo `Sentient_Constitution`, access `push`) and make one shallow clone. Work on `work` as GIT-LOCAL-SYNC-01 describes: fetch, `git switch -C work origin/work`, commit each move, `git -c push.negotiate=true push origin work`. Pushing `work` needs no ask.
2. **Sync the computer after each push:** `make sync-local` on the device, with a fresh `_sync/origin.bundle` when it cannot fetch (GIT-LOCAL-SYNC-01 point 6), and check the commit hash there.
3. **Work that began on the computer** (the custodian's edits or a Codex session) is committed on `work` there. When the computer cannot push it, run `git bundle create _sync/outgoing.bundle origin/work..work` on the device (`origin/main..work` if `origin/work` does not exist), copy it across with `device_stage_files`, and in the clone run `git bundle verify <file>`, `git fetch <file> work:refs/remotes/computer/work`, rebase onto `origin/work` if needed, and push. Do not replay with `git format-patch` and `git am`.
4. `gh pr create` fails in Claude Code sessions because GraphQL is blocked. When the custodian says "merge", open the pull request from `work` with `gh api repos/kfoelsch/Sentient_Constitution/pulls -X POST -f title=... -f head=work -f base=main -F body=@<file>` and write an accurate body that lists the moves on it. Merge with `gh api repos/kfoelsch/Sentient_Constitution/pulls/<n>/merge -X PUT -f merge_method=merge`; the repo uses merge commits titled `Merge pull request #<n> from ...`. GitHub then deletes `work`, and the next move recreates it from `main`.
5. Wait for the `regression` job. If it fails, find the failing audits (`gh api repos/kfoelsch/Sentient_Constitution/actions/runs`, then `.../actions/jobs/<id>/logs`). Read the `Result: FAIL (n gate targets failing)` line and the names of the failing targets, not every `FAIL` line: unit tests print `FAIL` messages on purpose and still pass (the time-window tests print TIME-LOCK-01 lines). Merge only when the check is green. If it fails, repair it or stop and report, even when `main` has the same failure. Run `make corpus-markdown-audit` after the last edit and before pushing: it requires a bold list intro to end in a colon (MD-LIST-INTRO-01), and that rule failed CI once.
6. Afterward, run `make sync-local` on the device (it fast-forwards `main` and keeps the checkout on `work`, which now matches `main`). Then delete the session's bundles and patch files in the project files.

## Lock files on the custodian's computer

Git commands run on the device leave `.git/*.lock` files, because deleting is blocked there. `make sync-local` clears locks older than ten minutes (deleting them, or moving them into `.git/stale-locks/`) and stops, naming any younger one, which a running git may hold (GIT-LOCAL-SYNC-01 point 10).

## Pull request bodies

The Claude Code UI auto-generates PR bodies and can mislabel them (wrong lane, "no change of meaning", wrong model). After a PR is created, correct the body so it says what changed and which files were touched.
