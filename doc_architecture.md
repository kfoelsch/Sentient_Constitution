# Constitution document architecture

This file is the **editor map** for the Sentient Constitution corpus. It does **not** bind unless a valid adopting instrument expressly incorporates it. Constitutional readers start at [README.md](README.md).

**Binding text** lives in the numbered `core_*` files (inventory in [README.md](README.md)), [corpus_joint_structure.md](corpus_joint_structure.md), [corpus_systems.md](corpus_systems.md), [corpus_institutions.md](corpus_institutions.md), and [corpus_forum.md](corpus_forum.md). **Corpus** is defined in [**Def.I1** (*Corpus and Authority Stack*)](z_subcore_definitions/corpus_and_authority.md#defi1-corpus-and-authority-stack). Edition labels and custody metadata: [README.md](README.md).

Retired architecture sections **14–19** (worklist, adoption appendix, document control) → [archive/ARCHITECTURE_ADOPTION_APPENDIX_ARCHIVED_2026-05-08.md](archive/ARCHITECTURE_ADOPTION_APPENDIX_ARCHIVED_2026-05-08.md) and [archive/ARCHITECTURE_WORKLIST_ARCHIVED_2026-05-08.md](archive/ARCHITECTURE_WORKLIST_ARCHIVED_2026-05-08.md). Completed measurement and companion-anatomy rollout notes → [archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md](archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md).

---

## 1. Purpose

- **Avoid duplication** — owner routing in **section 2**; definitions protocol in **section 4**.
- **Preserve dependency order** — edit order in **section 8**.
- **Track gaps** — stable IDs via `make architecture-index` ([generated index](doc_architecture/generated/stable_id_index.md)).
- **Keep headings, anchors, and cross-references consistent** so audits and editors can navigate. This corpus is **pre-release**: one current fragment id per heading; do not keep fossil or legacy redirect anchors. Auxiliary exports (PDF, plain text) are **non-authoritative** derivatives.

**Review commands:** `make regression` / `make regression-full` (includes measurement-tier, measurement-coverage, and steward-door lockstep audits). Before publication cuts: `make hierarchy-map && make ch5-measurement-tier-audit && make ch5-measurement-coverage-audit`. Steward cards: [implementation/STEWARD_ENTRY_DOORS.md](implementation/STEWARD_ENTRY_DOORS.md). Adoption process path (process support; not itself adoption): [implementation/adoption/](implementation/adoption).

### Canonical filename convention

- `snake_case` canonical filenames (no spaces; no `%20` links).
- Numbered files use `layer_CC.LSS_suffix.md`: the two-digit chapter home, a literal dot, and the three-digit within-home/layer slot. Examples: `core_00.000_preamble.md`, `core_02.000_values_principles.md`, `subcore_03.030_burden_traceability_verification.md`, `core_03.000_definitions_home.md`, `core_04.000_rights_part_a.md`, and `core_10.005_standing_measurement.md`. Adopted implementation examples include `cjs_03.105_cross_implementation_operational_terms.md` and `cs_04.305_information_types_and_handling.md`. The machine registry keeps the five-digit `CCLSS` value; filenames and reader references visibly group it as `CC.LSS`.
- Adopted implementation families (**NAV-IMPL-FILENAME-01**): numbered `cjs_` / `cs_` / `ci_` / `cf_` files share a numeric prefix only when they are parts of the same chapter. The undifferenced `layer_NN_*.md` name is the chapter home. Extra same-chapter files take a discriminator — glued letter (`cjs_03.110_oversight_operations.md`) or CS part letter (`cs_02_a_*.md`). Family `01` is the unique scope page for that layer. Different chapters get different numbers (`cjs_19.105_drafting_contracts.md`, `cjs_06.105_support_hosting_classification.md`). Gate: `make adopted-implementation-filename-audit`.
- Full inventory: [README.md](README.md). The Preamble heading and Chapter Two numeric headings (`CHAPTER 02`, the values and principles chapter, formerly Chapter One) remain the numeric-heading exception.

### Copy-suffixed duplicate files (FILE-COPY-SUFFIX-01)

A file named like another file plus a space and a number before the extension (`core_05.000_charters 2.md` beside `core_05.000_charters.md`) is a copy made by a file manager, sync client, or editor. It is not part of the corpus.

- **Free removal:** Such a file may be deleted at any time, by anyone, without a reference audit, evidence record, or edition record. Nothing may depend on it.
- **Original wins:** The file without the suffix is the only canonical file. Never merge from a copy, cite it, link to it, or regenerate from it. If a copy holds a change worth keeping, port that change into the original by hand and delete the copy.
- **Check first:** Remove it only when the original exists and the copy is not tracked by git (`git ls-files` does not list it). A tracked file with this naming pattern is a filename-convention defect under **Canonical filename convention**, not a free removal.
- **Tools:** Scripts and audits should ignore these files. A bulk edit such as `make edition-bump` that touches one has changed nothing that matters.
- **Automation:** `make copy-suffix-clean` runs `tools/copy_suffix_clean.py --write`, which deletes every copy that passes the check above and reports, without deleting, any tracked copy or any copy whose original is missing; `make copy-suffix-check` is the dry run. The versioned pre-commit hook `.githooks/pre-commit` runs it right before every commit, after the conflict-marker audit; `make install-hooks` turns the hook on in a checkout (`git config core.hooksPath .githooks`). The hook never blocks a commit over a copy, and a copy it cannot delete is reported and left alone. `.gitignore` keeps copies out of `git add` but does not delete them. The check is not part of `make regression`, because sync clients recreate copies at any time.

### Rename readiness gate

Filename renames require: reference audit, same-change link updates, dated evidence under `evidence/<date>/`, compatibility decision, and edition/custody record. Until the gate passes, candidate names stay planning-only.

### Branch naming (GIT-BRANCH-NAME-01)

A branch name tells reviewers what the work is. It should describe the work the branch carries now, not the first task it was created for.

**The shared `work` branch is the exception (custodian decision, 2026-11-19).** Sessions working for the custodian commit to one shared branch named `work` (GIT-LOCAL-SYNC-01, *one central folder*), so its name names no single piece of work. The rules below apply to any other branch: a contributor's branch, or one the custodian asks for to hold work back from `work`.

**Shape.** `<type>/<scope>-<what-changes>`: lowercase, hyphens, no spaces, short enough to read in a branch list (about 50 characters).

- **Type** matches the commit prefix: `docs`, `plain-language`, `restructure`, `fix`, `tools`, `chore`.
- **Scope** is the chapter, article, or lane: `ch06`, `ch1c`, `lane-c`.
- **What changes** is the specific work, such as `article-xxx-restraint`.
- Examples: `docs/ch06-article-xxx-restraint`, `restructure/ch06-article-xxiii-part-split`, `tools/branch-name-check`.

**Check at the start of every new session (branches other than `work`).** Before the first commit, run `git branch --show-current` and compare the name to the task for this session. Check again before opening a pull request. A new session (human or AI) is where a stale name usually starts, because it picks up whatever branch was left checked out.

**When to change the name.**

- The branch name describes earlier work and this session is doing something different. Example: `restructure-justice-article-xxiii-part-split` now carries Article XXXI commits.
- The new work is unrelated to the commits already on the branch. Start a new branch from `main` instead of renaming, so each branch stays about one piece of work.
- The name is vague (`fix`, `updates`, `wip`) or has no scope.

**When to leave it alone.**

- `main`, `work`, and any branch someone else created or is using.
- A branch that already has an open pull request. Renaming it on the remote closes that pull request, so ask the custodian first.
- A name that is already accurate. Do not rename for style alone.

**How.**

- Not yet pushed: `git branch -m <new-name>`.
- Pushed, no pull request open: `git branch -m <new-name>`, then `git push origin -u <new-name>`, then `git push origin --delete <old-name>`.
- New work from `main`: `git switch main && git pull && git switch -c <new-name>`.

When a branch is renamed, say so in the first message of the session or in the pull request description, with the old name, so the history stays traceable.

Gate: manual. [CONTRIBUTING.md](CONTRIBUTING.md) leaves contributor branch names free-form; this rule governs the custodian's and AI sessions' working branches.

### Keeping your local copy current (GIT-LOCAL-SYNC-01)

A local checkout that falls behind `origin/main` shows old text, builds generated files from old sources, and turns the next merge into a conflict in files nobody edited by hand. Keep it current.

**One central folder: the shared `work` branch (custodian decision, 2026-11-19, replacing the per-branch route of the same day).** The custodian reads and checks the work in VS Code in the checkout on the custodian's computer, so that folder must always show exactly what is in progress, without hunting through branches or copies. Several workers edit at once (Claude Code threads in their own workspace clones, Codex on the custodian's computer), and the link from a Claude Code session to the computer drops. So:

1. **One working branch.** All work in progress goes on one shared branch, `work`. GitHub's `origin/work` is the record of work in progress and `origin/main` the record of merged work. A session's own clone, patch files, and file copies in the project files are never the record.
2. **The custodian's checkout always sits on `work`.** `make sync-local` puts it there and fast-forwards it to `origin/work`. When `work` has just merged (GitHub deletes the branch after a merge) it follows `origin/main` until the next move recreates `work`. It never switches with uncommitted changes to tracked files, and never resets or merges the custodian's own commits.
3. **Each move: update, commit, push, sync, then report.** In its clone a session runs `git fetch origin` and `git switch -C work origin/work` (or `origin/main` when `origin/work` does not exist), makes the move, commits, and pushes (`git push origin work`). If the push is refused because another session pushed first, `git pull --rebase origin work`, resolve (below), rerun `make preflight`, and push again; never force-push `work`. Then it runs `make sync-local` on the custodian's computer and checks that `git rev-parse --short HEAD` there shows the commit it pushed. A move is not reported as done until the checkout shows it; if the computer cannot be reached, the reply says so plainly and the session syncs as soon as it is back.
4. **Two sessions at once** share the branch: each fetches before it starts a move and rebases on top of the other's push. Move-log entries both appended at the end of `doc_architecture.md` conflict only in placement: keep both and renumber this session's entry to follow the other's (MOVE-NUMBER-01). Generated files (`ai_corpus/indexes/*`, `doc_architecture/generated/*`) are never resolved by hand: take either side and regenerate. A session that needs to edit the same paragraph another session is in the middle of says so in its reply instead of overwriting it.
5. **"merge" merges `work` into `main`**, with everything on it, through a pull request from `work` (the **Merge** procedure in `project/MEMLOG.md`). If the custodian wants one piece held back, the session that owns it moves those commits to a separately named branch first (GIT-BRANCH-NAME-01).
6. **When the computer cannot reach GitHub** (the shell a session gets there has had a proxy 403), the session brings both branches across in one bundle. In its clone: `git fetch --depth=200 origin main work`, then `git bundle create /mnt/project-files/sync/origin.bundle ^<checkout's origin/main> origin/main origin/work` (the checkout's value from `git rev-parse origin/main` on the device), copy it to `<checkout>/_sync/origin.bundle` with `device_commit_files` (`force` true, since it replaces the last one), and run `make sync-local` there; it uses the bundle when the fetch fails. `_sync/` is ignored by git and holds one file.
7. **The checkout changes only through git.** Never copy corpus, draft, or generated files into the checkout one at a time: no `sync-<n>` folders, no `device_commit_files` of a repository file, no patch applied by hand, no draft written straight into the folder. Drafts for the custodian to read are committed to `work` under `project/plans/`.
8. **Work that starts on the computer** (the custodian's own edits in VS Code, or a Codex session there) is committed on `work` there and pushed from there when the computer can push. When it cannot, `git bundle create _sync/outgoing.bundle origin/work..work` (or `origin/main..work`), and a Claude Code session fetches the bundle into its clone (the hashes stay the same), rebases if needed, and pushes.
9. **Nothing piles up.** Bundles go only in `_sync/`. A session leaves no `sync-<n>` folders, deletes its patch files and bundles in the project files once the work is on GitHub, and leaves no other branch on GitHub except one the custodian asked for.
10. **Sessions run no git on the computer except `make sync-local` (custodian decision, 2026-12-15).** The shell a session gets on the custodian's computer may not delete files, so any git command there that writes (merge, commit, switch, stash, pull) can leave a `.git/*.lock` file it could not remove, and the next sync then stops. So a session runs only `make sync-local` there, plus read-only checks (`git status`, `git log`, `git rev-parse`), with standing custodian permission to run `make sync-local`, including cleanup of Git lock files older than ten minutes. Sessions need no repeat deletion approval unless the custodian revokes this permission. `make sync-local` clears lock files older than ten minutes first (deleting them, or moving them into `.git/stale-locks/` where deleting is not allowed) and stops, naming the lock, when one is younger, since VS Code's background fetch may hold it. When a sync cannot fast-forward it prints git's own reason. Drafts a session prepares for the computer are committed to `work` in its own clone (point 7), never left as uncommitted edits in the checkout.
11. **The computer keeps itself current (custodian decision, 2026-12-15).** A session can sync the checkout only while it is linked, so the custodian's Mac also runs `make sync-local` on its own, every 15 minutes and at login, through a launchd agent that `make install-sync-agent` sets up (run once in the custodian's own Terminal; `make sync-agent-status` shows whether it is loaded and the last lines of its log, `make uninstall-sync-agent` removes it). The Mac's own shell can fetch from GitHub, so no bundle is needed there. Because `sync-local` only fast-forwards, the agent never touches local work; when the checkout holds uncommitted or unpushed work, the log says so and nothing changes.
12. **Every agent has its own folder; the custodian's checkout only receives (custodian decision, 2026-12-15).** The custodian runs several sessions across several agents at once (Claude Code sessions in their workspace, Codex and others on the computer, translation work). Uncommitted or unpushed work in the custodian's checkout stops every sync, so everyone's changes stop arriving. So: a Claude Code session works in its own clone (point 3). An agent on the computer works in its own git worktree beside the checkout, one per agent, on branch `agent/<name>` (`make agent-worktree AGENT=<name>` creates `../<checkout>-<name>` from `origin/work`; `make translation-worktree` is the same for `AGENT=translation`), never in the checkout itself, and two agents never share a worktree. To land work: in the worktree commit, `git fetch origin`, `git rebase origin/work`, take the move number from `origin/work` at that moment rather than when the work started (MOVE-NUMBER-01), and `git push origin HEAD:work`; if the push is refused, rebase, renumber and push again. When the computer cannot push, `git bundle create <checkout>/_sync/outgoing.bundle origin/work..HEAD` and a Claude Code session carries it (point 8). After a push, the agent starts its next piece of work with `git rebase origin/work` in its worktree.
13. **Every push is synced at once, and no move is reported done until the checkout shows it (custodian decision, 2026-12-25, replacing the background-sync exception of 2026-12-18).** The custodian reads changes as they are made. So right after every push, and before it reports, a session syncs the checkout itself (point 3), with the bundle of point 6 when the computer cannot fetch, and checks `git rev-parse --short HEAD` there. The background sync (point 11) is a backup and never replaces this step, however recently it ran. If the session's device tools are missing, it first asks to relink the computer (in Claude Code projects, `connect_device`), which often reconnects at once, and syncs. If the computer still cannot be reached, the reply says plainly that the checkout has not caught up. A session does not tell the custodian that the background sync will pick a change up unless `_sync/last_sync.json` on the computer, which `make sync-local` writes on every run, shows that it is working.

**Check at the start of every session, and again before a pull request.** Run `git fetch origin`, then `git status -sb` and `git log --oneline HEAD..origin/main`. If the second command prints anything, the checkout is behind.

**What to do.**

- **`main`:** keep it a pure mirror of `origin/main`. Fast-forward it without checking it out: `git fetch origin main:main`. Never commit on it.
- **A work branch:** after any pull request merges (yours or someone else's) and before pushing more commits, run `git merge origin/main`.
- **Dirty working tree:** if uncommitted generated files block the merge, run `git restore ai_corpus doc_architecture/generated`, merge, then regenerate (below). Commit or stash hand-edited source files first.
- **Conflicts in generated files** (`ai_corpus/indexes/*`, `doc_architecture/generated/*`): never resolve these by hand. Take main's version (`git checkout --theirs <file>`), then run `make plain-terms-edition boundary-chunks print-pack reader-accessibility ai-corpus-sync` and commit the result.
- **Unrelated work:** start it from current `main` (`git fetch origin main:main && git switch -c <new-name> main`), not from whatever branch is checked out.
- **After a push or merge: `make sync-local`.** It fetches with `--prune`, fast-forwards `main`, and, when you are on a branch whose remote is gone and whose commits are all in `origin/main`, switches to `main` and deletes that branch. It lists any other branch whose remote is gone, and it never deletes a branch that holds a commit missing from `main`, never switches with uncommitted changes to tracked files, and never touches untracked files. `python3 tools/sync_local.py --dry-run` fetches and reports without changing anything; `--delete-merged` also deletes the other merged branches. A public repository needs no login to fetch, so this works from any shell, including the one on the custodian's computer; updating files there needs the deletion approval described in point 10.
- **On the custodian's own computer: install the background sync once (`make install-sync-agent`, point 11), and run `make sync-local` by hand after each merge if you want it at once.** Open a terminal in the repository folder and run `make sync-local` once a pull request has merged, whether you merged it or a Claude Code session did. It is safe to run at any time: it only fast-forwards `main`, deletes a branch that is fully merged, and lists any other branch whose remote is gone. A session linked to the computer runs it there too, but a session cannot reach the computer while it is off or its Claude app is closed, so a session that could not run it says so in its final reply and the step is yours.
- **After a push from a Claude Code session.** Work that started on the computer reaches GitHub through a git bundle when the computer cannot push (point 8 above, and [Pushing and merging from a Claude Code session](project/procedures/claude_code_git.md)), which keeps the commit hashes, so the old branch is simply merged and `make sync-local` deletes it. If commits were replayed instead (from patches), `origin/main` holds the same changes under new hashes: do **not** merge `origin/main` into the old branch, because the same edits arrive twice and can conflict. `sync-local` still treats that branch as merged, because it compares changes with `git cherry -v origin/main <old-branch>` (a `-` line is already in `main`, a `+` line is local work that is not). If any line starts with `+`, copy that work to a new branch from `main` first (`git switch -c <new-name> main`, then `git cherry-pick` those commits).
- **When the computer cannot be reached or cannot fetch (custodian decision, 2026-11-18; route changed 2026-11-19).** If a session loses its link to the custodian's computer, the work is already safe on `origin/work` (point 3 above). The session says in every reply that changes files that the checkout has not caught up, and runs `make sync-local` there as soon as the link is back, with `_sync/origin.bundle` when the computer cannot fetch (point 6). Work is not finished until the custodian's checkout shows it.
- **Keep it current without asking.** `make install-hooks` sets `fetch.prune true` and `pull.ff only` for the checkout. In VS Code, the workspace settings `git.autofetch` (true), `git.autofetchPeriod` (120 seconds), `git.pruneOnFetch` (true), `git.fetchOnPull` (true), and `git.branchProtection` (`["main"]`, with `git.branchProtectionPrompt` set to `alwaysCommitToNewBranch`) fetch in the background, drop branches that GitHub deleted, and stop commits on `main`. They live in the local `.vscode/settings.json`, which is not tracked (a tracked copy would collide with the untracked one on the next pull). At the start of a session an agent runs `python3 tools/sync_local.py --dry-run` and says if the checkout is behind.
- **Always on the current branch (custodian decision, 2026-10-13).** The checkout is always on a branch that contains the latest `origin/main`. A branch whose pull request has merged is finished: do not leave the checkout on it and do not commit more to it. Start the next piece of work from current `main` as above. If the checkout is on an older or merged branch with uncommitted work, stash it (`git stash push -u -m "<what it is>"`), switch, and restore it only if it is still needed. Never commit stale work onto a stale branch.

**Why.** Pull requests that touch corpus text regenerate the same derived files, so any two open branches conflict there. Merging `origin/main` often keeps that conflict to one small, mechanical step.

Gate: manual. Pairs with GIT-BRANCH-NAME-01, since the same start-of-session check covers both.

### Reporting a commit (GIT-PUSH-CL-01)

Every time a session commits, the closing message names the branch and whether it is pushed.

- **A Claude Code session pushes `work` after each commit** (`git push origin work`), so that GitHub holds the work and the custodian's checkout can show it (GIT-LOCAL-SYNC-01, *one central folder*; custodian decision, 2026-11-19). It does not merge into `main`, or open a pull request for merging, until the custodian asks ("merge") — **with one standing exception (`SIGN-OFF-MERGE-01`, custodian decision 2026-12-17):** whenever the custodian signs off (or re-signs off) on a file, the session records the sign-off, runs `make audit-report`, commits and pushes `work`, opens the PR, waits for green CI, merges `work` into `main`, runs `make sync-local`, and reports the custodian sign-off status automatically without waiting for a separate "merge" prompt. The status report is the full table that `make custodian-signoff-audit` prints, run on the merged text: files signed, files left, and lines signed for Core, Definitions, Subcore, Corpus, Support, and the total. A one-line summary does not replace it (custodian decision, 2026-12-25).
- **A session that cannot push** (for example Codex on the custodian's computer without credentials) gives the exact push command instead: `git push -u origin <branch-name>` for a first push, `git push` after.
- Name the branch the commit is on, and say if the branch is behind `origin/main`.

Gate: manual. Pairs with GIT-LOCAL-SYNC-01 and GIT-BRANCH-NAME-01.

### Automatic move log (MOVE-LOG-AUTO-01)

When a session changes corpus text, a rule, an audit, or generated structure, add its entry to the numbered move log at the end of this file in the same sitting, without being asked.

One entry per decision, in the style of the latest entries: the next number in words, a short title and the date, who decided (for example "custodian, asked in session"), and what changed and why. State any effect on a rule plainly (a new must or should, a wider or narrower scope, a new audit rule) and name the matching edits elsewhere. Wording-only or layout-only changes may share one entry per sitting, marked as such.

Then regenerate the affected generated files and run `make audit-report` before reporting completion, and tell the custodian the entry number in the final reply.

The entry is the record of the decision and its reasoning: do not also write a separate implementation or evaluation doc for the same move under the Claude project (`claude/`). Write a project doc only when the custodian asks for a plan, report or evaluation, or when the material is too long for a log entry.

Gate: manual. Pairs with MOVE-NUMBER-01 and MOVE-LOG-ARCHIVE-01.

### Move numbers across parallel sessions (MOVE-NUMBER-01)

Several sessions add move-log entries at the same time (on 2026-11-19 a Codex sweep merged moves 680 to 755 while a Claude Code session held its own move 680). The one shared log is the move log in `doc_architecture.md` on `origin/work` (on `origin/main` when `work` does not exist).

- **Take the next number from the shared log:** fetch, start the move from `origin/work` (GIT-LOCAL-SYNC-01 point 3), and use the number after the highest one there, never one from a session's own older copy or another session's report.
- **If the push is refused** because another session pushed first, rebase and renumber this move to follow theirs before pushing again. Pushed numbers are final.
- **Report the number as pushed**, and say so if it changed from a number given earlier.

Gate: manual. Pairs with MOVE-LOG-AUTO-01 and GIT-LOCAL-SYNC-01.

### Keeping the move log short (MOVE-LOG-ARCHIVE-01)

The live move log keeps at most 50 numbered entries, and `TODO.md` keeps no checked items (custodian decision, 2026-12-13). `make archive-logs` runs `tools/archive_logs.py`, which:

- **Moves old entries:** moves every move-log entry older than the newest 50 to `archive/DOC_ARCHITECTURE_MOVES_<first>-<last>_ARCHIVED_<date>.md` and leaves a *Historical moves* pointer naming the base commit (a second run on the same date extends and renames that day's file);
- **Moves checked TODO items:** moves every checked `- [x]` item in `TODO.md` to `archive/TODO_RESOLVED_<date>.md` and lists that file under *Archives*; and
- **Keeps links working:** prefixes relative links in the moved text with `../`, and changes no wording.

`make audit-report` runs it first, so the logs are trimmed whenever the full check runs. It prints the moves whose wording suggests open work (*pending*, *still open*, *not done*); carry any that are genuinely open into `TODO.md`. An automatic run adds no move-log entry of its own; the pointer line is its record.

Gate: automatic (`make audit-report`). Pairs with MOVE-LOG-AUTO-01 and FILE-SIZE-01.

---

## 2. Corpus roles (single source of truth)

**Numbering note:** When a passage says only “Chapter Fifteen,” disambiguate by filename — see [README.md](README.md).

**Constitutional owner layers:** canonical positive register — [Chapter One — constitutional owner register](core_01.000_constitutional_map.md#6-principles-definitions-and-rights) (sections 4–9). The table below is the editorial mirror; substantive owner non-relocation discipline lives under [Authority Stack and Internal Hierarchy](z_subcore_definitions/corpus_and_authority.md#defi11-authority-stack-and-internal-hierarchy). **Binding owner claims** at chapter openings follow **OWNER-OPENING-01** in **section 4**.

| Layer | Primary home | Routing |
|--------|--------------|---------|
| Values, definition mechanics, definitions | Sentient Constitution `core_*` Ch 1–5 | [README.md](README.md) reading order |
| Rights (Articles I–XXXII) | Ch 6 | `core_06.0*_rights_part_*.md`; titles via `make reference-audit` |
| System and Institutional Charters | Ch 7 | `core_05.000_charters.md`; the System Charter and Institutional Charter floor (a System Charter for each system of Class L or above, an Institutional Charter for each institution that runs more than one system; voluntary for Class P), the minimum contents of each, the Charter Role Map as the published seat map, and changes and versions; the 12-field template stays in CI-3.6 and the lane map in CI-3.2 |
| Functional independence and separation of duties | Ch 8 | `core_06.000_functional_independence_separation_of_duties.md`; four-seat floor, Materially Binding Act Record minimum, control-line independence, published placement, substitutes, proportionate merged hosting, emergency departures, and wrong-seat routing |
| System alignment certification | Ch 9 | `core_08.000_system_alignment_certification_evaluation.md` (Part A — evaluation); `core_08.005_system_alignment_certification_record_process.md` (Part B — forum process and outcomes); `core_08.010_system_alignment_certification_record_recertification.md` (Part C — record, recertification, and standing bridge). Part A opens the chapter; there is no index file. The worked illustrations are in the systems family, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (CS-8.320). Under **oversight**, oversight requires auditing (**Article XIX** / [Auditability](z_subcore_definitions/transparency_and_audit.md#defo11-auditability) / **[CJS-3.3 audit process home](z_corpus_joint_structure/cjs_03.115_audit_process.md#cjs-3115-3-audit-process-home-odef3)** and **CJS-3.3**–**CJS-3.5** OP annexes); Ch 9 is one especially large, high-stakes audit process among others — not the sole auditing home. |
| Institutional alignment certification | Ch 10 | `core_09.000_institutional_alignment_certification.md`; the same six phases as Ch 9 for an Institution, under the same section numbers (§1–§11); §4 and §5 point to Ch 9 §4 and §5; cites each System Certification Record by link and is not a license |
| Standing records (Question 1) | Ch 11 | `core_10.000_standing_assessment.md`; verified facts, standing records, custody, and handling |
| Standing measurement (Question 2) | Ch 12 | `core_11.000_standing_measurement.md`; Contribution Axis / Violation Axis measurement, descriptors, slots, and the unified LEQU scale |
| Standing integration and effects (Question 3) | Ch 13 | `core_12.000_standing_integration.md`; violation, correction, and prevention before contribution gates, with lock design and enforcement, then final effect, restoration, and enforcement |
| Anti-constitutional-misconduct designation | Ch 14 | `core_13.000_misconduct_designation.md` (Part A — designation criteria and safeguards); `core_13.005_misconduct_pattern_applications.md` (Part B — named pattern applications); designation only for qualifying fixed Ch 11 Violation Axis slot 7–9 findings |
| Forums (constitutional) | Ch 23 | `core_22.000_forum.md` (Part A — forum supervision and standards, default venue and primary stakes, forum cases, transfer and anti-self-judging; §§1–5); `core_23.000_forum_families_escalation_timeliness_support.md` (Part B — forum family definitions, escalation and questions for ruling, timely resolution, forum support; §§6–9). Section numbers run straight through both Parts. [README navigation](README.md#standing-pipeline-and-forums) |
| Governance / amendment / incorporation | Ch 16–20 | `core_15.000_governance.md`, `core_16.000_non_regression.md`, `core_17.000_expansion_supremacy.md`, `core_18.000_amendment_ratification.md`, `core_19.000_incorporation.md` |
| Cross-implementation joint structure | CJS | **CJS-0.1** (*Topic router*) |
| Systems, institutions, forum operations | CS / CI / CF | Adopted implementation wrappers + subfiles |

**Footer policy:** `make footer-audit`. Optional `*Corpus alignment:*` cites [README.md](README.md) edition metadata and [*Corpus*](z_subcore_definitions/corpus_and_authority.md#defi13-corpus).

**Authority stack:** (1) numbered `core_*` constitutional source; (2) incorporated implementation within adoption scope; (3) this map and process docs unless explicitly adopted; (4) Sentient Constitution meaning controls operational layers — see [Authority Stack and Internal Hierarchy](z_subcore_definitions/corpus_and_authority.md#defi11-authority-stack-and-internal-hierarchy).

### Project trial records (TRIAL-RECORD-01)

Keep a [project trial register](project/trials/README.md) for live project pilots and scenario tests run with the custodian. File each test in the same sitting. Give it the next unused ID from that register, link the case, and link follow-ups in both directions. Preserve the original result when later assumptions or evidence change. A routine edit counts only when being tested as a pilot.

Use the register's short template. Distinguish observed work, role-play, and hypothetical decisions. Record the source revision, actual authority, burden, reader response, evidence, gaps, and next test. Link existing evidence instead of copying private conversations or sensitive case material. A trial entry confers no authority, adoption, certification, or standing effect. It cannot substitute for independent review or a verified event in a separate evaluation protocol. The move log tracks project changes and points to the filed tests.

---

## 3. Boundary rules

1. **Core owns** normative *why* and *what* (values, rights, definitions, meta obligations).
2. **Implementation files own** *how* (taxonomies, protocols, institutions, forums, joint interlocks).
3. **No duplicate definitions** across layers — implementation files *apply* Chapter Three terms.
4. **Stricter wins** where the corpus already says so; core values and rights prevail over conflicting operational wording.
5. **Chapter Four implements detail** for Articles I–XXXII; do not invent parallel Rights Floors in implementation files.

### Three-tier placement test (TIER-PLACE-01)

**Decision (custodian, 2026-11-20, in the project thread; 817th and 818th moves).** The Constitution is moving to three tiers, so every sentence has one home. Ask of each sentence, in order:

1. **Does a sentient need it to know what they are owed or what they may contest?** Then its plain statement is **core**: the chapter's purpose and why it exists, plain-terms lines, and one line for every guarantee (each right, who decides and who may contest, each floor and bound, each bar, and each consequence). Core is written to be read.
2. **Must it be the same for every adopter, but is it detail a reader can skip?** Then it is **subcore**: the full text of guarantees and procedure that may not vary, such as detailed tests, sequences, seat placements, record contents, venue tables, the full Chapter Three definition entries, and each public office's operating rules. A subcore file has the same force and the same amendment route as the core (Chapter Twenty-Nine), binds every adopter without separate incorporation, belongs to one chapter, and may not narrow it. Subcore is written to be relied on.
3. **May it properly differ between adopters by scale or setting?** Then it is **corpus**: staffing, forms, templates, sharing arrangements, worked examples, and reference methods, binding as adopted under Chapter Thirty-One. Corpus is written to be adopted.

**Rules that go with the test.**

- **One line stays.** Moving the full text of a guarantee to the subcore never removes it from the core: the core keeps a one-line statement and links the subcore text.
- **More protective reading.** Where a core line and its subcore text seem to differ, the reading more protective of the affected sentient controls, and the gap is logged as a drafting defect.
- **Guarantee check.** Every move between tiers lists each guarantee sentence before and after the move, and records the list in the move entry.
- **Files.** Numbered subcore files sit at the repository root, except Chapter Seven office files in `z_subcore_offices/`; Chapter Three definition files sit in `z_subcore_definitions/`. Numbered files are named `subcore_<chapter>.<nnn>_<slug>.md`. Chapter Seven office files are named `subcore_07.<category>_<office>.md`; their titles replace lettered citations. The chapter lists its files.

**Where it stands.** The test is in force for new drafting. The subcore tier was created in the 820th move (step 2 of `core_reorganization_plan_2026-11-20.md`, completed and preserved in git history); no subcore file exists yet, and no audit enforces the test itself. `tools/corpus_paths.py` adds every `subcore_*` file to the binding scope, so the audits that read that scope cover the subcore from the first file. Tools that read only `CORE_FILES` or glob `core_*.md` directly (the generators for the plain-terms edition, print pack, Pages site, and boundary chunks, and a few structural audits) are brought in when the first subcore file lands in step 3.

---

## 4. Project-wide definitions protocol (pinned)

Machine-checkable rules: [tools/architecture/rule_registry.json](tools/architecture/rule_registry.json). Audit catalog: [implementation/AUTOMATED_REFERENCE_CHECKING.md](implementation/AUTOMATED_REFERENCE_CHECKING.md). Lexical guardrails: [tools/architecture/lexical_guardrails.json](tools/architecture/lexical_guardrails.json).

### What counts as a definition

- **Hard definitions:** Ch 2–3 ([`subcore_03.010_definition_structure.md`](subcore_03.010_definition_structure.md)); Ch 4 ([`subcore_03.030_burden_traceability_verification.md`](subcore_03.030_burden_traceability_verification.md)); Chapter Three §2–§4 (single-home rule in §2).
- **Values language:** Preamble §1 — [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad), [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) (**Flourishing** / **Continuity**), and [material stake](core_00.000_preamble.md#material-stake) at principle layer; Chapter Three O/M/A/C for Tetrad legs ([Participation](z_subcore_definitions/apex_participation_leg.md#participation-constitutional), [Oversight](z_subcore_definitions/apex_oversight_leg.md#oversight-constitutional), [Accountability](z_subcore_definitions/apex_accountability_leg.md#accountability), [Timeliness](z_subcore_definitions/apex_timeliness_leg.md#timeliness-constitutional)) and aims ([Flourishing](z_subcore_definitions/apex_flourishing_aim.md#flourishing-constitutional), [Continuity (Constitutional Aim)](z_subcore_definitions/apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim)); Chapter Two develops those aims into operative principles. **Reading arc:** §§1–11 develop the Flourishing and Continuity aims → §§12–14 address interaction, override limits, and interpretation → §§15–17 develop stewardship and governance → §18 evaluates the whole system → §19 addresses incentives and capture → **§20 Integrated Application** is the capstone. Use **Continuity aim** when naming the constitutional aim; reserve bare *continuity* for operational uses elsewhere.
- **Measurement frame (Preamble §2):** Eight constitutional measurement categories in [Measurements Overview](core_00.000_preamble.md#2-measurements-overview) link directly to their Chapter Three **measurement-family homes** (category column) and to canonical definitions (subcategory column); the family table, constitutional use, and definition routing live on the Chapter Three homes. **Family-home map:** Threshold/scaling and Oversight → [`z_subcore_definitions/apex_oversight_leg.md`](z_subcore_definitions/apex_oversight_leg.md#measuring-oversight-preamble-measurement-family); Flourishing → [`z_subcore_definitions/apex_flourishing_aim.md`](z_subcore_definitions/apex_flourishing_aim.md#measuring-flourishing-preamble-measurement-family); Continuity → [`z_subcore_definitions/apex_continuity_aim.md`](z_subcore_definitions/apex_continuity_aim.md#measuring-continuity-preamble-measurement-family); Participation → [`z_subcore_definitions/apex_participation_leg.md`](z_subcore_definitions/apex_participation_leg.md#measuring-participation-preamble-measurement-family); Accountability → [`z_subcore_definitions/apex_accountability_leg.md`](z_subcore_definitions/apex_accountability_leg.md#measuring-accountability); Timeliness → [`z_subcore_definitions/apex_timeliness_leg.md`](z_subcore_definitions/apex_timeliness_leg.md#measuring-timeliness); Constitutional Performance → [`z_subcore_definitions/apex_constitutional_performance.md`](z_subcore_definitions/apex_constitutional_performance.md#measuring-constitutional-performance). Home-section anchors use the `#…-measurement-family` suffix (skipped as non-leaf routing anchors by `make ch5-measurement-coverage-audit`). [§3.1 Using Measurements in Governance](core_00.000_preamble.md#31-using-measurements-in-governance) routes measurement → certification (Chapter Eight), standing records (Chapter Ten), remedy (Chapter Twelve), forum review (Chapter Fourteen). **Standing measurement** (Chapter Ten contribution/violation axis measurement) is a *process* concept distinct from **constitutional measurement** categories (Preamble §2), which supply the evidentiary frame for what gets verified before records enter the standing pipeline.
- **Standing:** Chapter Ten owns Question 1 (**verified** standing records) and Chapter Eleven owns Question 2 (Contribution Axis / Violation Axis measurement). Chapter Twelve accepts those inputs as immutable and owns Question 3 integration and effects. Chapter Thirteen owns designation only. Chapter Fourteen forums may **open, update, or correct** standing records — or **set a bad record aside on challenge** — from verified findings. Boundary gloss: a **filed case** is not standing by itself. Prefer **case** (forum matter / dispute filing) over **claim** in that contrast; keep **claim** for dispute-phase inventory labels (*unadjudicated claims*) and other established senses.
- **Rights:** Chapter Four; implementation files **cite** articles.
- **Joint operational terms:** `corpus_joint_structure.md` only — route via **CJS-0.1**.
- **Operational taxonomies:** **CS-2**, **CS-3**, **CS-4** and named protocols.

### CJS owner rule

Use **CJS** only for cross-implementation interface terms with no stable single-file home. Reusable joint terms → **CJS-3** clusters; **CJS-2** interlocks point to **CJS-3** and the primary owner named in **CJS-0.1**. Escalate to Chapter Three when constitutional meaning is at stake.

### Chapter Three admission gate

Keep constitutional concept + O/M/A/C boundary only; cite owner homes for institutional machinery. **`make ch5-definitions-gravity-audit`** (blocking).

**Band layout:** Part A ([`core_03.000_definitions_home.md`](core_03.000_definitions_home.md)) holds the compass, alphabetical directory, and dependent-cluster rules. Canonical O/M/A/C homes for constitutional aims and Tetrad legs live in **`core_05.0*_apex_*`** files — [Flourishing](z_subcore_definitions/apex_flourishing_aim.md), [Continuity](z_subcore_definitions/apex_continuity_aim.md), [Accountability](z_subcore_definitions/apex_accountability_leg.md), [Oversight](z_subcore_definitions/apex_oversight_leg.md), [Participation](z_subcore_definitions/apex_participation_leg.md), [Timeliness](z_subcore_definitions/apex_timeliness_leg.md). Leaf definition bodies live in **`core_05.0*_band_*`** band files — **Oversight** [`core_03.000_definitions_home.md`](core_03.000_definitions_home.md) (**Def.O1–Def.O2**), **Participation** [`core_03.000_definitions_home.md`](core_03.000_definitions_home.md) (**Def.P1–Def.P4**), **Accountability** [`core_03.000_definitions_home.md`](core_03.000_definitions_home.md) (**Def.A1–Def.A4**), **Continuity** [`core_03.000_definitions_home.md`](core_03.000_definitions_home.md) (**Def.C1–Def.C4**), **Integrative** [`core_03.000_definitions_home.md`](core_03.000_definitions_home.md) (**Def.I1**). Each defs file contains Independent, Semi-independent, and Dependent cluster entries assigned to that band. A sixth cross-cutting file, the **Constitutional Performance** band [`z_subcore_definitions/apex_constitutional_performance.md`](z_subcore_definitions/apex_constitutional_performance.md), is only the measurement-family home for that Preamble category (instrumental to both aims, not a Tetrad leg); its leaf definitions keep canonical homes in the **Continuity** band because they are Continuity-band stewardship / shared-system-capacity / proportionality–burden–efficiency cluster members — family home ≠ leaf home (parallel to Timeliness vs. Accountability). Leaves relocate to the Performance file only on an express, dated placement decision. Retired Part B/C paths live under [`archive/core_ch5_retired/`](archive/core_ch5_retired/README.md) only.

### Editorial rule registry

| Rule ID | Summary | Gate |
|---------|---------|------|
| NAV-TRACE-08–10 | Trace placement and contents | `make ch10-trace-audit`, `make trace-routing-prose-audit` |
| NAV-READER-06 | Reader-guidance widget placement | `make widget-top-placement-audit` |
| NAV-WIDGET-TOP-01 | File-top / section-opening widget stack | `make widget-top-placement-audit` |
| NAV-DAC-12 | O/M/A/C widget discipline, including no visible placement commentary | `make ch5-dac-widget-audit`, `make nav-widget-spacer-audit`, `make plain-language-audit` (placement commentary) |
| NAV-DAC-12-ORDER | Trace → O/M/A/C placement | `make trace-dac-widget-order-audit` |
| NAV-DAC-12-SPACER | One `<br>` after the last widget of a stack, none between stacked widgets; none after inline `Definition:` | `make nav-widget-spacer-audit`, `make nav-widget-spacer-audit-test` |
| NAV-DAC-12-MARKDOWN | Blank lines around Markdown list content inside O/M/A/C `<details>` widgets | `make nav-widget-spacer-audit`, `make nav-widget-spacer-audit-test` |
| NAV-IMPL-WIDGET-01 | Implementation widget and inline line | `make implementation-widget-audit` |
| NAV-IMPL-SECTION-01 | An Implementation row links the section that carries the unit out when the Trace cites one section of the file | `make implementation-widget-audit`, `make implementation-widget-audit-test` |
| NAV-IMPL-PROSE-01 | No implementation pointers in core and subcore body text: labeled implementation items and "see …" sentences go in the widget; custody, routing, and duties stay | `make implementation-prose-audit`, `make implementation-prose-audit-test` |
| ART-TOPIC-PARA-01 | Opening topic statements in Chapter Four Articles and subarticles belong in plain topic paragraphs, not buried under a boilerplate lead-in (`This Article covers…:`) + first bullet (`- **What this Article does:**`, `- **Floors:**`, `- **The floor:**`, or a bullet echoing the heading) | Manual (see **Article topic paragraphs (ART-TOPIC-PARA-01)**) |
| CORE-NAME-01 | Reader text names the two binding layers in plain words, **the core** (the Preamble and the numbered chapters) and **the subcore**, not by file pattern ("numbered `core_*` files", "`subcore_*` files"); file patterns stay only where the text is about files themselves (file maps, hosting and build notes, tools, maintainer docs) | Manual (custodian decision, 2026-12-12; move 1541) |
| CONSISTENCY-CHECK-01 | Consistency check before the custodian edits a file: compare with the core, the rest of the subcore, the implementation corpora, and house style; group long lists; split sections that hold several topics; make sub-bullets complete the line above them; promote buried topic paragraphs; relocate implementation pointers to the Implementation widget or line; run the plain-wording pre-pass (split packed bullets, say it instead of naming it, one name per thing, link and complete); report gaps ranked, with meaning changes held for sign-off | Manual, with `LONG_LIST_FOCUS=<file> make long-bullet-list-audit` and `SECTION_SPLIT_FOCUS=<file> make section-split-audit-list` (see **Consistency check before editing (CONSISTENCY-CHECK-01)**) |
| NAV-NEIGHBORS-OPEN-01 | The open, mid-body *Article neighbors* widget: the only `<details open>`, in a Chapter Four Article or subarticle after its opening stack and intro prose, once per unit, no `<br>` after it | `make widget-top-placement-audit`, `make widget-top-placement-audit-test`, `make nav-widget-spacer-audit` |
| ARTICLE-NEIGHBORS-WIDGET-01, ARTICLE-NEIGHBORS-ORIENT-01, ARTICLE-NEIGHBORS-SELF-01 | The *Article neighbors (non-operative)* widget is collapsed by default in the opening widget stack (before Trace, after Reader guidance if present), holds orientation only (no rule wording), and lists no Article's own subarticles | `make article-neighbors-self-audit`, `make article-neighbors-self-audit-test` |
| NAV-DAC-CH1-ORDER | Chapter Two O/M/A/C row order | `make ch1-dac-order-audit` |
| NAV-PLACEMENT-01 | File-top Corpus placement widget | `make file-top-placement-audit` |
| FILE-COPY-SUFFIX-01 | Copy-suffixed duplicate files (`name 2.ext`) are not corpus and may be removed freely | `make copy-suffix-check` (list), `make copy-suffix-clean` (delete); not part of `make regression`; see [Copy-suffixed duplicate files](#copy-suffixed-duplicate-files-file-copy-suffix-01) |
| NAV-IMPL-LANDING-01 | Implementation-corpus wrapper landing page | Manual (see **section 4**) |
| NAV-IMPL-SCOPE-01 | Implementation `*-1` scope/boundary page format | Manual (see **section 4**) |
| NAV-IMPL-SUBFILE-01 | Adopted implementation subfile anatomy: H1, placement widget, owner line, gloss | `make adopted-implementation-anatomy-audit`, `make file-top-placement-audit-adopted-implementation`, `make owner-line-audit` (owner sentence) |
| NAV-IMPL-FILENAME-01 | Adopted implementation files share a numeric prefix only as same-chapter parts | `make adopted-implementation-filename-audit` |
| GIT-BRANCH-NAME-01 | A git branch is named for the work it carries (`<type>/<scope>-<what-changes>`). Sessions working for the custodian stay on `work`, which is never renamed. For any other branch, at the start of a new session and again before a pull request, check the name against the work; rename it, or start a fresh branch from `main`, when it no longer fits. | Manual (see **Branch naming (GIT-BRANCH-NAME-01)**) |
| GIT-LOCAL-SYNC-01 | One central folder: all work in progress goes on the shared branch `work`, and the custodian's checkout always sits on it. Each move: fetch, start from `origin/work`, commit, push (rebase and retry if refused; never force-push), run `make sync-local` on the computer right after every push (never left to the background sync), and report the move done only when the checkout shows the pushed commit. `make sync-local` puts the checkout on `work` and fast-forwards it, from GitHub or, when the computer cannot fetch, from `_sync/origin.bundle`; no file-by-file copies into the checkout. "merge" merges `work` into `main`. Regenerate rather than hand-resolve generated files. When the computer cannot be reached, say so in every reply that changes files and sync it as soon as it can be reached. A session runs no git on the computer except `make sync-local` and read-only checks; `make sync-local` clears stale `.git/*.lock` files first. The custodian's Mac also runs it every 15 minutes (`make install-sync-agent`), and every agent on the computer works in its own worktree (`make agent-worktree AGENT=<name>`), never in the checkout. | Manual (see **Keeping your local copy current (GIT-LOCAL-SYNC-01)**) |
| GIT-PUSH-CL-01 | Every commit is reported with its branch. A Claude Code session pushes `work` after each commit; merging into `main` waits for the custodian's "merge". A session that cannot push gives the exact push command. | Manual (see **Reporting a commit (GIT-PUSH-CL-01)**) |
| MOVE-LOG-AUTO-01 | A session that changes corpus text, a rule, an audit, or generated structure adds its numbered move-log entry in the same sitting, without being asked, one entry per decision, and names the entry number in its final reply. The entry is the record; no separate implementation doc | manual |
| MOVE-NUMBER-01 | The shared move log is the one on `origin/work`. Take the next number from there at the start of each move; if a push is refused, rebase and renumber before pushing again. Pushed numbers are final. | Manual (see **Move numbers across parallel sessions (MOVE-NUMBER-01)**) |
| MOVE-LOG-ARCHIVE-01 | The live move log keeps at most 50 entries and `TODO.md` keeps no checked items; `make archive-logs` (run first by `make audit-report`) moves the rest to dated files under `archive/`. | Automatic (see **Keeping the move log short (MOVE-LOG-ARCHIVE-01)**) |
| ROOT-LAYOUT-01 | The repository root holds only the public door and the numbered corpus. Plain-language companions go in `project/plain_language/`, drafts and WIP files go under `project/`, and git bundles (`*.bundle`) never belong in the repository. | `make root-layout-audit`; `python3 tools/root_layout_audit.py --fix` moves plain-language files |
| FILE-SIZE-01 | No file in the repository is larger than 1 MB (1,000,000 bytes). Split it, compact it, or keep it out of the repository; dated evidence snapshots are deleted rather than exempted. | `make file-size-audit` |
| FRONT-DOOR-01 | The front doors (README, START_HERE, AGENTS, llms.txt, docs/index.md, CONTRIBUTING, ANNOUNCEMENT) say only what the corpus supports. Edition string, effective date and steward pin agree; the edition label is a date that moves only at a merge into `main` or at release, and may lag between them (`make edition-bump`; `make front-door-freshness` compares it with today and is run when the label is moved, `EDITION_TRACKS_DATE=0` in the Makefile ends that at the announcement cut); pre-release status agrees; "Chapters 1-N" and "N articles" match the `core_NN` files and the Rights Floor headings; the language bar matches `translations/`; README and ANNOUNCEMENT quote the Two Fundamental Questions exactly as the Preamble words them; every backticked `make` target and `tools/` path exists; START_HERE's ranked situations and non-fits match FIT_SITUATIONS one for one; LICENSE authorship appears in README and docs/index.md; the doors point at each other; required sections exist; no list links one target twice; the generated reader files README links are tracked. When you change what a door counts or quotes, change the door in the same commit. | `make front-door-audit`; `make front-door-freshness` also runs the generated-file `-check` targets (part of `make regression-full`) |
| FRONT-DOOR-LABEL-01 | Section labels in link text on public-facing pages (START_HERE, AGENTS, CONTRIBUTING, docs/index.md, VISION, FAQ, guides, steward doors, the adoption kits and easy-entry guides, ANNOUNCEMENT) match the number of the heading they link, the same as in the core. These pages used to be skipped as "history", so renumbering left readers with labels such as "Chapter Two §16.1.1" for what is now §17.1. | `make section-label-anchor-audit` |
| NAV-PRE-RELEASE-FRAGMENT-01 | Pre-release: one current fragment id per heading; no fossil or legacy redirect anchors | `make fossil-anchor-audit` |
| TERM-SYSTEM-CLASS-01 | Chapter Eight says "system class", not a bare "class" (named levels such as "Class B" are fine); headings are in Chicago headline case ("System Class Scaling and Escalation") | `make system-class-term-audit` (Chapter Eight and its registered subcores); `python3 tools/apply_system_class_term.py --dry-run` to preview a fix |
| MD-LIST-INTRO-01 | Bold list-intro lead-in ends with `:` not `.`: standalone (`**Record and showing:**`), heading-echo run-in (`**Symmetric costly constraints:**`), or list-item label (`- **Not standing:**`). The run-in labels directly under a `§1 Purpose, Role, and Scope` heading (`**Purpose:**`, `**Role:**`, `**Chapter scope:**`, `**Subcore scope:**`, `**Out of scope:**`) also end in `:`, whether or not a list follows. Other non-echo run-ins (`**Admission scope.**`) are out of scope. | `make corpus-markdown-audit` |
| MD-GLOSS-CLOSE-01 | An italic `*In plain terms: ...` gloss paragraph ends with a closing `*`. A missing closer renders a literal leading asterisk and drops the italics. | `make corpus-markdown-audit` |
| MD-HEADING-TOPIC-01 | Numbered section's first body-prose line (after widgets and `*In plain terms*` gloss) must not restate that heading as a topic sentence (`**[§13.2 Title](#…):**`). Heading-echo run-in labels are MD-HEADING-RUNIN-01. | `make heading-echo-topic-audit` |
| MD-HEADING-RUNIN-01 | A section's first body line must not open with a bold run-in label that restates its own heading (`**Governance as authorized structure.**` under `#### 11.1 Governance as Authorized Structure`). Bold terms used as a sentence subject, and labels that add a distinct idea, are out of scope. | `make heading-runin-echo-audit` |
| MD-LABEL-ECHO-01 | A list item's bold label must not be restated by its own body (`- **Is invalid:** The seat is invalid.`). Fold the item into its neighbour or write a label that names a distinct idea. A row containing only a linked section title also fails when its label repeats words in that title; explanatory pointers and other cross-reference rows remain out of scope. Blocking in `make regression`. | `make list-label-echo-audit` |
| ARTICLE-LIST-ORDER-01 | A list whose items each open with a Chapter Four Article or subarticle cite runs in Article order: by roman numeral, then subarticle letter, the whole Article before its subarticles. Where the order carries meaning (priority, precedence, a sequence of steps, a cascade), put `<!-- article-order: REASON -->` on its own line just before the list. Blocking in `make regression`. | `make article-list-order-audit` |
| CHAPTER-S1-PURPOSE-01 | Each numbered core chapter and subcore lead file opens with the exact heading `### 1. Purpose, Role, and Scope`. Visible lead-ins appear in order, each on its own line, optionally after an anchor. Use `**Purpose:**`, `**Role:**`, then `**Chapter scope:**` for core or `**Subcore scope:**` for subcore. The Preamble and continuation parts do not repeat this opening. New findings and stale baseline entries block regression. | `make chapter-s1-purpose-audit` |
| PLAIN-TERMS-FIRST-01 | Under any heading in the binding corpus, an `*In plain terms:*` gloss, when the unit has one, is the first thing the reader meets after the unit's opening stack (anchors, `<br>`, `---`, HTML comments, collapsed widgets such as Trace, O/M/A/C, Implementation, and Reader guidance, and their inline one-item `Definition:`, `Implementation:`, and `Core home:` lines). Prose, a bold label, a list, a table, a chart, or a quote before it fails. The owner sentence (OWNER-OPENING-01, or an implementation file's `This file is the … home for …` or `… implementation text for …`), with any list it introduces, may come first. Blocking (`make regression`); `python3 tools/plain_terms_first_audit.py --fix` moves a one-line gloss to the front. | `make plain-terms-first-audit` |
| CHAPTER-S2-WHY-01 | Every core chapter lead file (`core_NN.000`) and every subcore lead file has a `### 2. Why …` section holding a `**Grounded in:**` label on its own line, followed by a bulleted list. **Exempt:** the Preamble and Chapter Two. Blocking (`make regression`). | `make chapter-s2-why-audit` |
| MD-SECTION-LEAD-01 | A section's first body line (after widgets, spacers, callouts, and `*In plain terms*` gloss) is lead-in prose, not a bare list item. Container sections whose first content is a child heading are out of scope. **Carve-out:** Chapter Three definition files (`core_05.*.md`), whose entries open with O / E / C bullets by design. Blocking (`make regression`). | `make section-bullet-lead-audit` |
| MD-HEADING-FORMAT-01 | Markdown headings (`#`–`######`) in the binding corpus may not end in a trailing period (excluding `...` ellipses), and numbered subsections use real Markdown headings (`#### N.K Title`) rather than standalone bold-numbered lines (`**N.K. Title.**`). Older bold-numbered subsections sit in the shrink-only baseline `tools/architecture/baselines/heading_format.json`. Blocking (`make regression`). | `make heading-format-audit` |
| SECTION-SPLIT-01 | A numbered section (`### N.`) with no numbered subsections may not hold two or more **major groups**: a bold label standing alone as a paragraph (`**Who sits:**`), a top-level list item that is only a bold label ending in a colon (`- **What the office publishes:**`) with its content nested under it, or a paragraph that opens with a bold label (`**Gift register:** Each covered body keeps …`). A numbered subsection (`#### N.M`) with no `#####` headings is held to the same rule once it has three or more groups and at least 200 words. Split such a section into `#### N.1`, `#### N.2`, … one per group, each opening with a lead-in sentence (MD-SECTION-LEAD-01). Section 1 (*Purpose, Role, and Scope*) is exempt, and labels inside widgets, code fences, block quotes, or nested lists do not count. Scope: the full binding corpus. Older cases are in the shrink-only baseline `tools/architecture/baselines/section_split.json` (115 when the rule began; restarted at 223 when move 2539 widened the rule); `make section-split-audit-list` lists every candidate, and `SECTION_SPLIT_FOCUS=<file>` limits it to one file. Blocking (`make regression`). | `make section-split-audit` |
| EMERGENCY-SECTION-01 | A section about an emergency is a numbered top-level section (`### N.`) of its file, never a subsection (`#### N.M`) of another topic, so that a reader in a hurry finds it in the table of contents. It covers any section that says when an emergency starts or ends, what may be done during one, what pauses, or who acts. Place it directly after the section it relates to, give it a Trace block and an `*In plain terms: ...*` line, list it in the file's scope in section 1, and split it into `#### N.1`, `#### N.2`, … when it holds two or more major groups (SECTION-SPLIT-01). A section that starts or ends an emergency by its own rule runs in this order: what happens, what triggers it, who declares or certifies it and how it ends, then special cases such as starting early. Where the emergency costs money or needs goods, the section says which reserve pays (Chapter Eighteen §8.6 *Unlocking Reserve Funding*, or the body's own) and cites Chapter Eighteen §8.5 (*Emergency Production Orders*) rather than restating either. A section that only limits emergencies declared elsewhere keeps its own order. Exempt: Rights Articles; Chapter Three definitions; a principle, contact list, or other rule that only mentions emergencies (Chapter Two §15.8 *Emergency Reserve Roster*, Subcore 19-A §3.1.7); and implementation corpora, where the emergency rule may stay beside the procedure it changes. Scope: `core_*` and `subcore_*` files. | Manual, when a section is added or renamed |
| MD-SUBSECTION-ONE-01 | A numbered section or subsection may have exactly one numbered subsection. Do not add a second subsection, split the content, or fold the single child into its parent only to avoid a lone child. The numbered heading earns its place when other text cites that part, or when it holds a self-contained block (a table or checklist) that the parent points to. No audit flags a lone child; 16 exist across 10 `core_*` files as of the 357th move. | Manual (editorial convention; nothing in `make regression` checks it) |
| VIS-CHART-READABILITY-01 | Mermaid chart boxes with a title and explanatory content use `<br/><br/>` between the title and content for a blank visual line. | Manual (see **Chart readability standard** below) |
| VIS-CHART-THEME-02 | Reader-facing Mermaid nodes use dark slate fills (`#1e293b`), white labels (`#ffffff`), and the shared semantic-outline palette (with `#0f172a` fills on styled subgraph containers); do not use transparent fills (`fill:none`) with white labels or rely on renderer-default label colors. | Manual (see **Chart color and theme standard** below) |
| VIS-CHART-SYNC-03 | When an Article or subarticle is renumbered, renamed, added, moved, split, or removed, update every reader-facing Mermaid chart that lists it so numbers, titles, and bullets match the current headings. | Manual (see **Chart sync on renumbering (VIS-CHART-SYNC-03)**) |
| VIS-CHART-ORIENT-04 | Mermaid flowcharts flow top to bottom (`flowchart TB`); a left-to-right, right-to-left, or bottom-up chart needs a stated exception. | `make chart-orientation-audit` (in `make regression`) |
| VIS-CHART-CENTER-05 | Mermaid flowcharts keep boxes horizontally centered on one another: a node sits centered under its parent, or under the midpoint of its parents; a node that fans out to a row of siblings is centered over the row; a node that the row converges on is centered under it. Exceptions need a stated reason. | Manual (see **Chart centering standard** below) |
| VIS-CHART-CROSSING-06 | Mermaid flowchart links must not cross one another. Rearrange nodes, end a loop at a pair of on-page connector circles (**VIS-CHART-SYMBOLS-08**) instead of drawing a long link back up the chart, or merge parallel paths into one box before publishing. No exceptions. | Manual (see **Chart crossing standard** below) |
| VIS-CHART-EXTERNAL-07 | In a chart about one chapter's process or structure, a box for a process owned outside that chapter uses the subroutine shape (`[[ ]]`), says it is outside the chapter, and connects with a dotted link; when one section hands off, that section goes on the link label. Corpus-wide map charts are out of scope. | Manual (see **Chart external-process standard** below) |
| VIS-CHART-SYMBOLS-08 | Mermaid flowcharts follow standard flowchart symbols (ISO 5807) wherever Mermaid can draw them: rectangle for a step, diamond for a decision, double-barred box for a predefined process defined elsewhere, and matching lettered circles (on-page connectors) for a loopback or a jump. Corpus-specific conventions apply only where no standard symbol exists. | Manual (see **Chart symbol standard** below) |
| VIS-CHART-SECNUM-09 | In a Mermaid chart box that cites a section, the section number comes first: at the start of the title line, before the title (`§5 Publish the office-holder statement`), never after it behind a dash (`Publish the office-holder statement — §5`) or as a trailing note. A content line that carries its own section number starts with it. | `make chart-section-number-audit` (in `make regression`) |
| OWNER-OPENING-01 | Binding constitutional-owner opening statement | `make owner-line-audit` (also covers the NAV-IMPL-SUBFILE-01 owner sentence) |
| OWNER-OPENING-02 | Only ownership/front matter before section 1 in chapter and subcore files | `make owner-line-audit` |
| OMAC-LIST-01 | Prose naming a definition's O, A, or C components also names Measurement (M) | `make omac-list-audit` |
| EXAMPLES-LINK-01 | Core chapters and subcores link their worked-example files in Trace and at the close | `make examples-link-audit` |
| LINK-IN-PARA-14 | Load-bearing in-paragraph links | `make in-paragraph-link-audit` |
| LINK-OFF-CORPUS-15 | Link destinations stay in-repository in binding text; no machine-local targets anywhere | `make external-link-audit` (inventory: `make external-link-audit-report`) |
| IMPL-ROUTE-01 | Core-to-implementation routing: one plain pointer sentence to the family subfile that actually holds the mechanics; no generic implement / not-narrow restatement; no layer-relationship lead-ins | `make plain-language-audit` (lead-in phrases); manual (generic tails, pointer truth) |
| SUPPORT-DOC-POINTER-01 | Binding corpus must not depend on `doc_architecture` or a README section for meaning or routing | `make support-doc-pointer-audit` |
| CH5-GRAVITY | Chapter Three admission / de-bundling | `make ch5-definitions-gravity-audit` |
| CH5-ORDER-01 | Chapter Three editorial order | `make ch5-cluster-order-audit`, `make ch5-entry-format-audit`, `make ch5-constitutional-cluster-audit` |
| CH5-SINGLE-DEF | One visible definition per term | `make ch5-single-definition-audit` |
| LEX-GUARDRAILS | Vocabulary and capitalization | `make lexical-vocabulary-audit` |
| TIME-NAME-01 | A time window is named by its kind of time: window, target, bound, term, interval, period, or span. "Clock" does not name a specific window, "cadence" does not name a length, and "response window" means the Chartered Party's window to answer only. | `make lexical-vocabulary-audit` (rule `avoid-window-clock-names`); see [Time-window names (TIME-NAME-01)](#time-window-names-time-name-01); list of names: [CJS-0.4](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cjs-0105-4-time-window-names) |
| ADOPT-TRANS-01 | The period in which an adopter moves from legacy to constitutional operation is the Chapter Three defined term **Adoption Transition**, written with both words capitalized. The bare named phrases (transition window, plan, authority, and the like) are not used for it. Other senses of "transition" (class change, labor displacement, mode or state change, vendor or format migration) stay ordinary words. | `make lexical-vocabulary-audit` (rule `avoid-bare-adoption-transition`); definition: [Adoption Transition](z_subcore_definitions/adoption_and_transition.md#defc-i2-adoption-transition) |
| TRANS-SENSE-01 | A system moving to a higher-obligation track is a **step-up**, a stopgap recognizing arrangement for a sentient is **interim recognition**, a stopgap during amendment is an **interim step** or **interim measure**, and control or operation passing to another party is a **handoff**. The bare phrases (transition to higher or full, transition toward, transition triggers, sandbox transition, transitional recognition, arrangements, regimes, steps, or measures, transition continuity, continuity-preserving transition, safe transition paths, transition lifecycle) are not used. | `make lexical-vocabulary-audit` (rule `avoid-transition-senses`); see moves 150 and 151 |
| TIME-REF-01 | Every time reference in the binding text (a number with a unit, or "reasonable period", "promptly", "as soon as feasible") shows its logic in the same sentence: it names a bound kind (outer bound, intake target, certification interval, and so on) and the tier or class that sets it, or it uses a registered fixed-period name. A registered scaled window (response window, resolution window) is a bound kind, but a number beside it still needs the tier or class that sets it. Older references are baselined and the list only shrinks. The vocabulary is in `tools/time_reference_registry.json`. | `make time-reference-audit` (backlog: `make time-reference-backlog`) |
| TIME-LOCK-01 | Every copy of the tier windows follows its owner. The outer bounds are owned by Chapter Fourteen §7 (*Tier outer bound*) and the intake targets by CF-12.3.1. The Chapter Five §1.6 summary table (response window = intake target, resolution window = outer bound) and the sentences that quote the intake figures are derived copies, listed in `tools/time_window_lockstep_registry.json`. The audit reads the owners, checks that they agree with each other, rebuilds each copy, and fails on drift or on a registered copy it cannot find. `--fix` rewrites drifted copies from the owners and never settles a conflict between owners. | `make time-window-lockstep-audit` (repair: `make time-window-lockstep-fix`, then `make architecture-index ai-corpus-sync plain-terms-edition boundary-chunks`) |
| TERM-BODY-01 | A body that verifies, authorizes, or decides a question for others is an **authority** (record-opening authority, Backup Record Authority, restricted information authority, verifying authority). A body that enters and holds a record is a **custodian**, and a body that files and receipts is a **registrar**. "Verifier" is not a name, and "office" names a unit or a post, not a body with a job. | `make lexical-vocabulary-audit` (rule `avoid-verifier`); see [Names for bodies that verify, hold, and file (TERM-BODY-01)](#names-for-bodies-that-verify-hold-and-file-term-body-01) |
| VIOLATION-FINDING-01 | On a line about violations, standing locks, Interim Holds, sanctions, or misconduct, a bare "finding" ("a verified finding", "the finding it rested on") says **violation finding** when a finding of violation is meant; any other finding is qualified (component finding, cause finding). "Finding of violation", a back-reference after a "violation finding" on the same line, and "finding profile / authority / basis" are not matched. Older uses sit in a shrink-only baseline. | `make violation-finding-audit` (`tools/violation_finding_audit.py`; `--ignore-baseline` lists the backlog, `--write-baseline` rewrites it after fixes); tests: `make violation-finding-audit-test` |
| BODY-QUALIFIED-01 | The noun "body" says which kind of body it is (**public body**, **enforcement body**, **governing body**, **covered body**), or a plainer word takes its place (*institution*, *office*, *forum*); a bare "the body", "a body", "each body", "another body", "its own body", "named body", "specified body", "select bodies", or "choose a governing body" fails. "Body of ...", the physical body, section headings, and link text (which must match a title) are not matched. Use independent offices and forums for the shared category and independent offices for offices alone, including in headings and link labels. Older uses sit in a shrink-only baseline. | `make body-qualified-audit` (`tools/body_qualified_audit.py`; `--ignore-baseline` lists the backlog, `--report` counts per file, `--write-baseline` rewrites it after fixes); tests: `make body-qualified-audit-test` |
| GROUND-QUALIFIED-01 | The noun "ground" says which kind of ground it is (**denial ground**, **revocation ground**, **reopening ground**, **System ground**, **institutional ground**, a **joint ground**) or "ground for ..."; a bare "a ground", "the grounds", "that ground", "its own ground", or "stated ground" fails. The verb ("a rule that grounds the duty", "may ground a denial") and "common ground" are not matched. Older uses sit in a shrink-only baseline. | `make ground-qualified-audit` (`tools/ground_qualified_audit.py`; `--ignore-baseline` lists the backlog, `--report` counts per file, `--write-baseline` rewrites it after fixes); tests: `make ground-qualified-audit-test` |
| RECORD-QUALIFIED-01 | On a line that names a System record and also speaks of an Institution, or names an Institution's record and also speaks of a System, a bare "the record", "this record" or "that record" says which: the **Institutional Certification Record** or the **System Certification Record**. A line that names one kind of record, "the record seat", and "record-keeping" are not matched. No baseline (the six older lines were fixed). | `make record-qualified-audit` (`tools/record_qualified_audit.py`); tests: `make record-qualified-audit-test` |
| RECORD-KIND-01 | The noun "record" says which kind of record it is (**standing record**, with its contribution, violation, operator and stakeholder forms; **Forum Case Record**; **System Certification Record**; **Institutional Certification Record**; or another named record such as a classification record) or "record of ..."; a bare "the record", "a record", "that record", "its own record", "the same record", "a single record" or "the official record" fails. Inside a chapter about one kind, the word says it each time it stands alone (Chapter Ten says *standing record*, Chapter Eight *System Certification Record*, Chapter Nine *Institutional Certification Record*). **Official record** is accepted as a kind: it is Chapter Three's Record Integrity category for any record a constitutional process relies on. The defined seat names (**record custodian**, **record-opening authority**, **record seat**, **record span**, **record holder**), the verb ("must record the reasons"), "on record", and a sentence-initial "Records ..." are not matched. The baseline is empty: every older use was named in the 292nd move, and a new bare use anywhere fails. | `make record-kind-audit` (`tools/record_kind_audit.py`; `--ignore-baseline` lists the backlog, `--report` counts per file, `--write-baseline` rewrites it after fixes); tests: `make record-kind-audit-test` |
| SCOPE-QUALIFIED-01 | The noun "scope" says whose or which scope it is (**chartered scope**, **admission scope**, **release scope**, **enforceability scope**, or another word that names the kind) or "scope of ..."; a bare "the scope", "that scope", "its scope", "a scope", "its own scope", "the whole scope" or "a narrow scope" fails. Inside a chapter about one kind, the word says it each time it stands alone (Chapter Five says *chartered scope*). The field labels **In scope:**, **Out of scope:** and **Admission scope:**, a following pointer or relative clause ("the scope above", "the scope each cluster states", "the scope it is supervised under"), "scope of ..." and "scope for ...", scope as a modifier (scope document, scope cap, scope creep), and the verb are not matched. Chapter Three has no exemption: the labels that fill its definitions are not matched, and every older bare use there was qualified in the 311th to 314th moves. The baseline is empty: a new bare use anywhere fails. | `make scope-qualified-audit` (`tools/scope_qualified_audit.py`; `--ignore-baseline` lists the backlog, `--report` counts per file, `--write-baseline` rewrites it after fixes); tests: `make scope-qualified-audit-test` |
| CRITERION-NAMED-01 | A numbered anti-constitutional-misconduct criterion carries the name of every criterion it cites, in a parenthetical right after the number: "criterion 3 (*Material rollback effect*)", "criteria 1 and 2 (*Willful deceptive intent* and *Knowing falsification or suppression*)", and a range such as "criteria 1–4" names each of the four. The names are the six Chapter Thirteen §4.3 gives (**Willful deceptive intent**, **Knowing falsification or suppression**, **Material rollback effect**, **Causally significant conduct**, **Insurrection or material forcible subversion**, **Operative nullification**). A list introduction that ends in a colon and is followed within twelve lines by the numbered definition lines of every criterion it cites is accepted, which is how §3.3 introduces them. The audit also fails when §3.3 stops giving one of the six names. There is no baseline: a new unnamed number anywhere fails, and every older use was named in the 472nd move. | `make criterion-named-audit` (`tools/criterion_named_audit.py`; `--fix` inserts the names, `--report` counts per file); tests: `make criterion-named-audit-test` |
| PUSH-NAMED-01 | A numbered Adoption Transition push carries its exact Subcore 4-G name in a parenthetical right after the number: "**Push 3** (*Build Constitutional Public Institutions*)". A heading, link label, or chart label uses "Push 3: Build Constitutional Public Institutions" instead. A bare number, a shortened or different name, and a grouped number ("Pushes 1, 3, and 4") fail. The names are read from the Subcore 4-G section headings, and the audit fails if one of the five headings is missing or repeated. There is no baseline. | `make push-named-audit` (`tools/push_named_audit.py`; `--fix` inserts the names, `--report` counts per file); tests: `make push-named-audit-test` |
| CH10-DUPLICATION-01 | A Chapter Nine sentence of eight words or more that is a near-verbatim copy of Chapter Eight Parts A, B, or C says it once and points to Chapter Eight, or is summarized and keeps only what differs for an Institution. "Near-verbatim" means 85% alike as word sequences after *Institution*, *Institutional*, *System*, *operator*, and *governing authority* are read as one word and links, emphasis, and list markers are dropped. Trace and reader-guide widgets, code fences, and sentences under eight words are not read. Plain-terms lines and older copies sit in a shrink-only baseline (`tools/architecture/baselines/ch10_duplication.json`). | `make ch10-duplication-audit` (`tools/ch10_duplication_audit.py`; `--report` prints the share per section, `--ignore-baseline` lists every near-copy, `--write-baseline` accepts the current copies); tests: `make ch10-duplication-audit-test` |
| AUDIT-REGISTRY-01 | Every audit-like `make` target has one entry in `tools/architecture/audit_registry.json`: its category, whether the report runs it, and whether it writes files. A new audit is registered in the same change. | `make audit-registry-check`; report: `make audit-report` (see [Audit registry and report (AUDIT-REGISTRY-01)](#audit-registry-and-report-audit-registry-01)) |
| PREFLIGHT-01 | Before committing corpus text, run `make preflight`: the gate audits that are read-only, minus the unit tests of the audit scripts, printing failures only and refreshing nothing. Before reporting completion, run the full `make audit-report`. Preflight is a convenience for the commit, not a gate, and AUDIT-SCOPE-01 still holds: each audit reads the whole corpus. | `make preflight`; full check: `make audit-report` (see [Audit registry and report (AUDIT-REGISTRY-01)](#audit-registry-and-report-audit-registry-01)) |
| AUDIT-AUTOFIX-01 | Formatting, lexical, and citation audit findings are repaired by the agent without per-item sign-off, followed by affected audits and the full gate report. Preserve meaning and use canonical sources; escalate only an unresolved substantive choice. | Standing agent workflow; see [Automatic audit repairs](#automatic-audit-repairs-audit-autofix-01) |
| AUDIT-SCOPE-01 | Every audit, structural audits included, runs against the entire corpus at a minimum. Rules carry no file lists, gates are never changed-only, older findings sit in shrink-only baselines, and each audit declares its scope in `tools/architecture/audit_scope_registry.json`. The blanket exemption is `doc_architecture.md` (its dated move log). | `make audit-scope-check` (gate), `make audit-scope-probe` (measures what each audit reads), `make lexical-vocabulary-audit`; see [Audit scope](#audit-scope-audit-scope-01) |
| EDIT-LIVE-01 | Until the announcement, a request to rewrite, reword, clarify, insert, or fix corpus text is carried out in the file in the same reply, not offered as a draft awaiting a second go-ahead. Meaning choices (duties, authority, thresholds, clocks, scope) are presented, not made. | Standing agent workflow; see [Edit the document live](#edit-the-document-live-edit-live-01) |
| AUDIT-EVIDENCE-RETENTION-01 | Audit output under `evidence/<date>/` keeps only the newest two runs of each audit family; an audit run deletes the third-to-last. Only files named in `tools/architecture/audit_evidence_retention.json` are touched, so hand-written records in the same folders stay. | `make evidence-prune` (also runs after every evidence-writing audit target); tests: `make audit-report-test` |
| GLOSS-SUBARTICLE | Chapter Four `*In plain terms:*` on subarticles | `make subarticle-gloss-audit` |
| GLOSS-ARTICLE-NEIGHBORS | Chapter Four `*Article neighbors:*` article-intro coordination | editorial pattern in **section 4** |
| OWNER-SINGLE-HOME | Competing O/M/A/C gloss heuristics | `make owner-discipline-audit` |
| DEF-APPROPRIATENESS | Unified definition placement (core vs CJS-3 vs implementation) | `make definition-appropriateness-audit` (advisory; ledger at `evidence/definition_audit/ledger.json`) |
| REF-ARTICLES | Article titles and Roman numerals; prose cite gloss per **section 7** | `make reference-audit` |
| MEAS-ANCHOR | No links to removed Preamble §3 `#measuring-*` category anchors | `make measurement-anchor-audit` |
| MEAS-DEF-01 | Definition-anchored measurement tiers inform A/C authoring | `make ch5-measurement-tier-audit` and `make ch5-measurement-coverage-audit`; seeds at [tools/architecture/measurement_tier_seeds.json](tools/architecture/measurement_tier_seeds.json); editorial progress report (not corpus text): [doc_architecture/generated/measurement_rollout_status.md](doc_architecture/generated/measurement_rollout_status.md) |
| CH5-HIER-01 | Definition hierarchy layers, tags, and placement rules | `make hierarchy-map` (generated index) |
| CH9-PROCESS-ORDER-01 | System alignment certification sections (Chapters Eight to Ten) follow the order the certification work is done, in six phases | Manual (see **section 4**); links and anchors by `make local-markdown-fragment-audit`, `make section-label-anchor-audit`, `make fossil-anchor-audit` |
| ROUTER-CJS01 | Cross-implementation routing | `make router-bidirectional-audit` |

Historical O/M/A/C rollout: [archive/doc_architecture_decision_log/DEC_WIDGET_AND_NAV_DECISIONS_2026-04-16_2026-06-15.md](archive/doc_architecture_decision_log/DEC_WIDGET_AND_NAV_DECISIONS_2026-04-16_2026-06-15.md).

### Reader-guidance placement (NAV-READER-06)

Collapsed **Reader guidance (non-operative)** widgets give readers orientation without creating, narrowing, or relocating binding obligations.

**Placement rule:**

- **Chapter-level or part-level orientation** belongs at the chapter or part opening: after the file-top **Corpus placement** widget and chapter/part heading, and before the first operative purpose, rule, article, or numbered section.
- In split-chapter files, a part-position widget belongs immediately after that file's chapter/part heading and before the part's first operative section.
- **Local reader guidance** may appear later only when it explains a specific nearby table, directory, crosswalk, routing index, example set, or other local navigation aid. It should stay adjacent to the material it explains.
- Keep general reading-order notes, layer routing, architecture maps, and warnings against moving text out of the binding text itself. Put them in the opening reader-guidance widgets.
- Reader-guidance widgets use the standard blue collapsed `<details>` styling and carry **(non-operative)** in the summary. They do not restate that they bind nothing. That principle is stated once, in the [Preamble's corpus-placement widget](core_00.000_preamble.md), and applies to every non-operative widget.

Enforced (with **NAV-WIDGET-TOP-01**) by `make widget-top-placement-audit`: chapter/part Reader guidance and file-level Trace / O/M/A/C must stay in one contiguous opening stack (blank lines only between widgets — no `<br>`, owner/home lines, or other prose between them) before ordinary operative prose; when a section's direct content carries Trace / O/M/A/C, those widgets open the unit (after optional anchors and opening Reader guidance). Child-section widgets and bold run-in local Traces (for example `**8.3. …**`) do not count against the parent.

### Link destination standard (LINK-OFF-CORPUS-15)

Link targets are held to two standards, because the two layers are read differently.

**Binding corpus** — `core_*` files and adopted implementation text link **inside the repository only**: a relative path, optionally with a `#fragment`, or a bare `#fragment` in the same file. An absolute URL, a protocol-relative URL, a root-absolute path, or any other URI scheme fails. The instrument must read the same from a clone, the print pack, and the Pages render, and no reader may be sent off the corpus to learn what a provision says.

**Maintained support documents** — README, START_HERE, `docs/`, `implementation/`, and the rest may cite external sources with ordinary `http(s)` or `mailto` links. The GitHub Pages door in `docs/` is the standing example.

**Machine-local targets fail everywhere.** A `file://` URL, an editor preview URL (`vscode-resource`, `vscode-cdn`, `vscode-webview`, `file+`), a home-directory or drive-letter path (`/Users/…`, `~/…`, `C:\…`), an editor workspace path (`/.cursor/`, `/.vscode/`), or a `localhost` URL resolves on one machine only. These usually arrive by copying a rendered preview URL out of an editor: an editor's Markdown preview rewrites a correct relative link into a webview resource URL at render time, so a preview URL is evidence about the preview, not about the file. Check the source line before treating one as a defect.

**Staying in-repository is not the whole test.** A link can be in-repository and still route out of the instrument. Binding text must not send a reader into a **support document** to find where a constitutional step lives: `doc_architecture.md` and the README both classify themselves as process / map support, so a deep link such as `README.md#standing-pipeline-and-forums` routes through a map that cannot bind. Cite the owner chapter, or the Preamble chain map at [§6.2 How the full chain fits together](core_01.000_constitutional_map.md#82-how-the-full-chain-fits-together). Bare `README.md` links stay allowed for what the README owns: reading order, the binding/support split, edition and document-control identifiers, and the reading-chain footer. **SUPPORT-DOC-POINTER-01** enforces this.

Dated records (`evidence/`, `evaluation/`, `project/MEMLOG.md`, `project/TODO.md`), generated trees, `archive/`, and `translations/` stay outside the blocking scope: they record what was true when written. `make external-link-audit-report` inventories them, along with every allowed external citation, without failing.

### Chart readability standard

Mermaid chart boxes that contain a title and explanatory content must separate them with a blank visual line: use two HTML line breaks (`<br/><br/>`) after the title before the content. This is a presentation standard for readability; it does not change the chart's relationships or authority. Example: `A["Title<br/><br/>Content"]`.

### Chart color and theme standard (VIS-CHART-THEME-02)

Reader-facing Mermaid diagrams use **dark slate fills (`#1e293b`) with white text (`#ffffff`) and explicit colored outlines**. Do not use `fill:none` with white labels (which disappears on light-mode canvases) and do not rely on a renderer's default text color (which can produce white text over a pale fill or black text over a dark canvas).

**Shared semantic-outline palette:**

- **Neutral / input / context** — slate `#64748b`
- **Authority / source / official record** — blue `#2563eb`
- **Participation / affected sentients** — teal `#0f766e`
- **Systems / certification / operational implementation** — green `#16a34a`
- **Verification / contest / forum review** — orange `#ea580c`
- **Standing / accountability finding / misconduct** — rose `#db2777`
- **Effect / remedy / restoration / constitutional change** — purple `#9333ea`

Assign a node by its primary role in the diagram. Color is a reusable visual cue, not a claim of authority, severity, sequence, or normative priority; relationship labels and nearby prose continue to carry that meaning. Nodes without a clear semantic role use slate.

- **Regular nodes:** use `fill:#1e293b`, `color:#ffffff`, and the palette's outline color (`stroke:<hex>`).
- **Standalone borderless header nodes** (nodes with `stroke:none` and visible text): use `fill:#1e293b,stroke:none,color:#ffffff`.
- **Styled subgraph containers** (subgraphs with a visible white title): use `fill:#0f172a`, `color:#ffffff`, and the outline color, so nested `#1e293b` nodes stand out cleanly and any nested borderless row-label subgraphs keep readable white text on `#0f172a`.
- **Unstyled layout-only subgraphs** (blank titles used only for alignment): remain `fill:none,stroke:none` with no `color` declaration.

Example:

```mermaid
flowchart TB
    A["Source record"] --> B["Review route"] --> C["Named effect"]
    style A fill:#1e293b,stroke:#2563eb,color:#ffffff
    style B fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```

Explicit dark fills paired with `#ffffff` labels maintain high contrast across both light-mode and dark-mode viewers (GitHub, VS Code, GitHub Pages, and static exports) without depending on canvas color or theme defaults.

### Chart orientation standard (VIS-CHART-ORIENT-04)

Mermaid charts flow **top to bottom**. Start every flowchart with `flowchart TB`. Do not use `LR`, `RL`, or `BT` unless the chart records an exception. `TD` is the same direction as `TB` and is accepted in existing charts; write `TB` in new ones.

**Why.** Top to bottom reads as levels or bands: each band is a layer or stage a reader works down through, in the same direction the page scrolls. It keeps one reading direction across the corpus, and most existing charts already follow it.

**Exceptions.** An exception needs a stated reason in the sentence that introduces the chart, or in a caption. Accepted reasons:

- a sequence of many short steps where top to bottom would make one very tall, thin column and left to right fits the page width;
- a side-by-side comparison where the columns carry the meaning.

A chart that is merely easier to draw another way is not an exception.

**Layout tips.** To keep related nodes in a horizontal band inside a top-to-bottom chart:

- Put the band in a `subgraph` and give it `direction LR`.
- Link a band to the next band (`V --> L`), not to a node inside it. A link from an outside node to an inner node makes Mermaid ignore the band's `direction`.
- Use an invisible link (`a ~~~ b ~~~ c`) to force nodes into one row when the renderer wraps them.
- To center a node when a long link pulls the layout to one side, see **Chart centering standard (VIS-CHART-CENTER-05)** below.

**Scope.** This standard covers flowcharts, the only Mermaid type the corpus uses. It sits beside **VIS-CHART-READABILITY-01** (title and content spacing) and **VIS-CHART-THEME-02** (dark slate node fills, white labels, palette outlines), **VIS-CHART-CENTER-05** (horizontal centering), **VIS-CHART-CROSSING-06** (no crossing links), **VIS-CHART-EXTERNAL-07** (outside processes), and **VIS-CHART-SYMBOLS-08** (standard flowchart symbols); a chart meets all seven.

**Check.** `make chart-orientation-audit` scans the full chart-bearing corpus scope. For an allowed non-default direction, put a reason-bearing Mermaid comment immediately after the direction line: `%% VIS-CHART-ORIENT-04 exception: side-by-side comparison`. The audit checks that the exception is stated; the reason must still fit one of the accepted cases above.

**Existing charts.** On 2026-09-30, outside `translations/`, `archive/`, `evidence/`, `evaluation/`, and the generated site, the corpus held 41 `TB`, 1 `TD`, and 7 `LR` flowcharts. Two of the `LR` charts were this document's own example and the process-system-institution diagrams, both since converted. The other five (`project/VISION.md`, `guides/RECORD_OVERVIEW.md`, `CONTRIBUTING.md`, `implementation/PROCESS_PIPELINES_READER.md`, and the generated print pack) and the `TD` chart in `core_14.000_forum.md` were converted to `TB` in the 2026-10-06 sweep; the print pack follows its sources. Translation copies are not part of the sweep and are brought into line when each translation is next updated.

### Chart centering standard (VIS-CHART-CENTER-05)

Boxes in a Mermaid chart are **horizontally centered on one another**. A chart that reads as symmetric about a vertical axis is easier to scan, and it shows the structure: a box off to one side looks like it belongs to a different branch.

- **Single chain.** A box that follows one parent sits directly under it, and a box that leads to one child sits directly over it.
- **Fan-out.** When a box leads to a row of siblings, it is centered over the row.
- **Convergence.** When a row of siblings leads to one box, that box is centered under the row, and any box below it stays on the same axis.
- **Side links.** A link that skips a level (for example a dotted "serves" link from a top box to the last box) must not drag the boxes it passes off the axis.

**Why.** Mermaid's automatic layout centers a box on its parents' and children's *average* position. A single long link adds a hidden stop at every level it crosses, and that pulls the boxes toward its side.

**How to fix an off-center chart.**

1. Render the chart (see **Check**) and measure each box's horizontal center.
2. Add invisible spacer nodes on the side opposite the pull and chain them with invisible links: `CAP ~~~ GL ~~~ GE ~~~ GF`. Define each spacer with a blank label (`GL["&nbsp;"]`) and style it with no fill, no outline, and a label color that matches the canvas (`style GL fill:none,stroke:none,color:#111111`).
3. To center a box that the long link also reaches, link a spacer to it as well (`GE ~~~ FL`).
4. Widen a spacer with extra `&nbsp;` to move the result a few pixels, then render again.
5. **Balance with invisible links.** An invisible link between two real boxes can steer the layout without a spacer node. Link a box on one side to a box at the same level on the other side (`Rec ~~~ S`) so a parent centers over the whole row, and lengthen an invisible link (`O ~~~~ Ch`) so a side box lands on the row it belongs with. Invisible links carry no meaning; keep them out of any audit of chart contents.
6. **Balance the whole figure, not just the chain.** A chart can have every box on one axis and still look off-center, because the page centers the figure's full width. Measure the axis against the SVG `viewBox` (axis minus left edge versus right edge minus axis); the two should match within a few pixels. The usual cause is a wide side box or edge label on one side. Narrow it with `<br/>` breaks in the box text and in the long link's label, then re-measure. Re-measure under several fonts (Trebuchet, Carlito, FreeSans, Inter, DejaVu Sans); the sides should stay within about 15px, because the reader's font is not the renderer's. A gate that must come before a step (for example the published challenge path before forum sign-off) goes on the main line, not on a side branch, and its exit is stated in its box text rather than drawn as a long side link.

Spacer nodes carry no meaning. Keep them out of the chart's caption and out of any audit of chart contents. Keep them out of the **VIS-CHART-SYNC-03** list of boxes that must match headings.

**Exceptions.** A chart whose meaning comes from asymmetry (a timeline, or a main path with a short side branch) may be off-axis; say so in the caption or the sentence that introduces it. A chart that is merely harder to balance is not an exception.

**Check.** Manual. Render the chart with Mermaid and confirm the centers. A small tolerance is fine (a few pixels). Do not hand-tune a chart whose automatic layout is already centered. Spacers add noise.

**Reference example.** The Continuity diagram in `core_02.000_values_principles.md` (§8): the top two boxes, §12, and the Flourishing box share one axis centered between §10 and §11, and the "means toward" link runs down the right side.

**Existing charts.** Swept on 2026-10-06 for every English-source chart outside `translations/`, `archive/`, `evidence/`, and the generated site; new and edited charts must comply when written. Translation copies are brought into line when each translation is next updated.

### Chart crossing standard (VIS-CHART-CROSSING-06)

Links in a Mermaid chart **must not cross**. A crossing makes a reader stop and trace which line goes where, and it can suggest a relationship the chart does not mean. Edge labels count as part of their link; a link may not run through another link's label.

**How to remove a crossing.**

1. **Reorder.** Mermaid places sibling boxes roughly in the order their links are written. Write the links so that a side branch sits on the side it leads to (for example, the left-hand outcome first when its path continues down the left).
2. **Use connectors for loops.** A long link from near the bottom of a chart back up to an earlier box almost always crosses something, and Mermaid may also reverse the whole layout to fit it. Use a pair of matching on-page connector circles instead (**VIS-CHART-SYMBOLS-08**): the loop ends at a lettered circle, and the same letter feeds the box where the flow re-enters.
3. **Merge parallel paths.** When several paths lead to the same next step, send them to one shared box rather than drawing separate links onward from each.
4. **Lengthen a side link.** A longer link (`-..->` or `---->`) moves a side box down a level so it sits beside the row it belongs with, which often clears a crossing and helps centering under **VIS-CHART-CENTER-05**.
5. **Link bands, not inner boxes,** as **VIS-CHART-ORIENT-04** describes; links into the middle of a band cross easily.

**Exceptions.** None. If a chart cannot be drawn without crossing links, split it into two charts or simplify it.

**Check.** Manual. Render the chart with Mermaid and look for crossing lines before publishing.

**Reference example.** The certification process chart in `core_08.000_system_alignment_certification_evaluation.md` (§1.1): the two outcome branches converge on one recertification box, and the cycle ends at connector circle A, which re-enters above Phase I (§2), rather than a line looping back to the top.

**Existing charts.** Swept on 2026-10-06 for every English-source chart outside `translations/`, `archive/`, `evidence/`, and the generated site; new and edited charts must comply when written. Translation copies are brought into line when each translation is next updated.

### Chart external-process standard (VIS-CHART-EXTERNAL-07)

In a chart about one chapter's process or structure, a box that stands for a process **owned outside that chapter** — another chapter, an implementation corpus, or an outside body — must look different from the chart's own steps, so readers can see where the chapter's authority ends. Other Parts of the same chapter are not outside it (Chapter Eight's chart treats Part B as its own).

- **Shape.** Use Mermaid's subroutine shape, `X[["…"]]`, which draws double side bars — the standard flowchart symbol for a predefined process (**VIS-CHART-SYMBOLS-08**). Do not use a dashed outline: dashed outlines mark grouping containers (for example the Non-Negotiable band in `core_02.000_values_principles.md`).
- **Label.** Name the outside owner or process and say it is outside the chapter, for example with a line "Outside this chapter" (two `<br/>` per **VIS-CHART-READABILITY-01**). Do not put this chapter's section numbers in the outside box.
- **Link.** Connect it with a dotted link (`-.->`, or `-..->` when a longer link helps layout). When one section of this chapter makes the hand-off, put that section on the link label (for example "§8 — verified inputs only").
- **Color.** Outline by role under **VIS-CHART-THEME-02**, like any other box.

**Scope.** Corpus-wide map charts whose boxes are all chapters or corpora (for example the chapter map in `core_00.000_preamble.md`, the dependency graph in this document, or `implementation/PROCESS_PIPELINES_READER.md`) are out of scope: there is no single owning chapter for a box to sit outside of.

**Reference examples.** The certification process chart in `core_08.000_system_alignment_certification_evaluation.md` (§1.1): "Chapter Ten — Standing records" is a subroutine box reached by a dotted link labeled with the §8 gate. The Chapter Four overview chart in `core_04.000_rights_part_a.md` (and its copy in `guides/CONCEPTUAL_OVERVIEW.md`): later governance, measurement, certification, forums, remedy, and implementation sit outside Chapter Four, reached by dotted links. The dispute-sequencing chart in `core_14.000_forum.md` (and the forum-families chart in `guides/CONCEPTUAL_OVERVIEW.md`): the published Stakeholder System Participation challenge path is owned outside Chapter Fourteen.

**Check.** Manual. Render the chart and confirm every outside process uses the subroutine shape and every subroutine box is an outside process.

**Existing charts.** Swept on 2026-10-06 for every English-source chart outside `translations/`, `archive/`, `evidence/`, and the generated site; new and edited charts must comply when written. Translation copies are brought into line when each translation is next updated.

### Chart symbol standard (VIS-CHART-SYMBOLS-08)

Mermaid flowcharts follow **standard flowchart symbols** (ISO 5807, the same shapes most readers already know) wherever Mermaid can draw them. Invent a corpus-specific convention only where no standard symbol exists, and record it in this document.

| Meaning | Standard symbol | Mermaid |
|---------|-----------------|---------|
| Step or process | Rectangle | `X["…"]` |
| Decision | Diamond | `X{"…"}` |
| Predefined process defined elsewhere | Rectangle with double side bars | `X[["…"]]` (see **VIS-CHART-EXTERNAL-07**) |
| Start or end (terminator) | Rounded "stadium" | `X(["…"])` |
| Document or record | Wavy-bottom document | Not drawn reliably on all renderers; use a rectangle |
| Loopback or jump on the same chart (on-page connector) | Small circle with a letter | `A1((A))` … `A2((A))` |
| Jump to another page or file (off-page connector) | Home-plate pentagon | No built-in shape; use the predefined-process box with the destination named |

**Connectors.** A loop or long jump leaves the flow at a lettered circle and re-enters at a circle with the same letter, placed just before the box where the flow resumes. Use A, B, C… for separate loops in one chart. Connector circles take the slate outline under **VIS-CHART-THEME-02** and carry no other text. Connectors are the default fix for loops under **VIS-CHART-CROSSING-06**.

**Grouping.** Subgraph bands and dashed-outline group containers are Mermaid conventions, not ISO symbols; keep using them as described above.

**Reference example.** The certification process chart in `core_08.000_system_alignment_certification_evaluation.md` (§1.1): rectangles for steps, a diamond for the outcome, a predefined-process box for Chapter Ten, and connector A for the return to classification.

**Check.** Manual. Render the chart and confirm each shape matches its meaning.

**Existing charts.** Swept on 2026-10-06 for every English-source chart outside `translations/`, `archive/`, `evidence/`, and the generated site; new and edited charts must comply when written. Translation copies are brought into line when each translation is next updated.

### Chart section-number standard (VIS-CHART-SECNUM-09)

A chart box that cites a section puts the number **first**, so a reader finds it in the same place on every box and can scan down the left edge of a chart for the sections it covers.

- **Title line.** Start with the number, then the title: `§7 Keep it true`, `§3, §4 Publish its System Charter or Institutional Charter`, `§3.1–§3.4 IIa — Always`. When a phase or part label is also in the title, the number still comes first: `§9–§9.2 Phase VIa, Operate and recertify`.
- **Not after the title.** Do not trail the number behind a dash (`Keep it true — §7`), after a comma (`IIa, §3.1–§3.4`), or in parentheses at the end (`Non-Negotiable (§2.1)`). A title that wraps onto a second line with `<br/>` keeps the number at the start of the first line.
- **Content lines.** A content line that is about one section starts with that number too (`§2 You don't need anyone's permission to start`). A bullet may open with its number (`• §3.1 Fairness`).
- **Out of scope.** Edge labels (`-->|"Becomes material — §1"|`) are not boxes. A cite qualified by another document (`CS-4 §10`, `Chapter Eight §3`) names a section elsewhere. An inline cross-reference in running content (`carried downstream (§18, §19)`) is prose, and Article numbers (`Article VI`) are not section numbers. A box with no section number needs none.
- **Layers.** This sits beside **VIS-CHART-READABILITY-01** (title, blank line, content) and **VIS-CHART-SYNC-03** (numbers match the current headings).

**Check.** `make chart-section-number-audit` scans the Mermaid blocks in the binding corpus, `CONTRIBUTING.md`, `guides/`, and `implementation/` (title-line and trailing-cite checks), with `make chart-section-number-audit-test` for the rule's own tests. Both run in `make regression`. Translation copies, `archive/`, `evidence/`, and the generated site stay outside the scan and follow the translation re-sync.

**Existing charts.** Swept on 2026-10-18: the Chapter Five §1.6 chart, the two Chapter Eight process charts (Parts A and B), and the *Non-Negotiable* box in Chapter Two §2 and its copy in `guides/CONCEPTUAL_OVERVIEW.md` were rewritten to put the number first. Chapter Two's other boxes already did.

### Constitutional owner opening statement (OWNER-OPENING-01)

Each numbered owner-layer chapter states **who owns what** in one binding operative sentence at the chapter opening — not inside collapsed widgets and not buried in **§1 Purpose, Role, and Scope**.

**Canonical register:** substantive owner homes live in the [Chapter One — constitutional owner register](core_01.000_constitutional_map.md#6-principles-definitions-and-rights) (sections 4–9); non-relocation discipline lives under [Authority Stack and Internal Hierarchy](z_subcore_definitions/corpus_and_authority.md#defi11-authority-stack-and-internal-hierarchy). The opening sentence is the chapter's positive owner claim; the Chapter One register is the cross-chapter index.

**Placement rule (stack order):**

1. `#` chapter title (and optional `*Non-operative subtitle:*`).
2. File-top **Corpus placement** widget.
3. Chapter- or part-level **Reader guidance** widget(s), when present.
4. Chapter-opening **Trace** widget (when the file carries a chapter-level Trace before numbered sections).
5. **Binding owner opening line** — operative prose, visible without expanding widgets.
6. **Section 1** (`### 1. …`). Nothing visible sits between the owner line and section 1 except front matter (anchors, `<br>`, `---`, a `Part` heading, an HTML comment) (**OWNER-OPENING-02**). The chapter's `*In plain terms:*` gloss goes inside section 1, as the first line under its heading; orientation prose or charts go in section 1 or in a reader-guidance widget.
7. Later numbered sections — section-level Trace / O/M/A/C under each heading in the order already required by **NAV-TRACE-08–10** and **NAV-DAC-12-ORDER**.

Each numbered `core_*` chapter file is one chapter (or one named part). Repeat steps 2–6 at the file's chapter/part opening: that chapter's reader-guidance widget (if any), then its chapter-opening Trace (if any), then its binding owner line, then section 1.

**Formula:**

`Chapter <Roman or spelled-out number> is the constitutional owner of **<domain>**.`

When one registry row splits across **part files** within the same chapter number (e.g. **Chapter Eight Part A / Part B**), use:

`Chapter <N>, Part <letter>, is the constitutional owner of **<domain>**.`

- State the **owner domain** only — unqualified. Do **not** append **where material** to the owner claim; materiality triggers belong on evaluation sections inside the chapter.
- Do **not** append em-dash or trailing clauses that restate procedural, evaluative, or verification detail on the owner sentence; put that in **§1 Purpose, Role, and Scope**, Trace, or the sibling part's home.
- Keep the owner sentence to one line when possible. Long domain lists may use a short trailing phrase (`including …`) only when the registry row requires it.
- **Sibling-part pointer (split chapters only):** after the owner claim, one optional second sentence may route readers to the sibling part's domain — by pointer only, without restating substantive obligations (example: `Record contents … are in **Part B**`; `Evaluation requirements are in **Part A**`).
- **Do not** fold layer-discipline routing (`Layer discipline is under …`, `read with Authority Stack`) into the owner line — that belongs in Trace **Read with:** bullets or in layer-scope sections.

**Widget vs operative split:**

- Either opening widget may include a `**Constitutional owner:**` bullet to help readers find their way. This covers **Corpus placement** and **Reader guidance** widgets. That bullet does not bind, and it does **not** replace the binding opening line.
- State the owner claim **once** in operative prose at the chapter opening. Remove duplicate owner sentences from **§1** openings and from layer-scope sections unless the later text adds a **boundary** rule (what the chapter does **not** own), not a second owner claim.

**Split owner layers:** when one registry row spans two or more files — the standing pipeline (**Chapters 10–12**); system alignment certification (**Chapter 8 Parts A, B, and C**) — each file gets its own opening line scoped to what that file owns: verified records in Chapter Ten, measurement in Chapter Eleven, integration and standing effects in Chapter Twelve, designation only in Chapter Thirteen; evaluation in Part A, forum process and outcomes in Part B, record/recertification/standing bridge in Part C.

**Part files, band files, and files that own nothing (2026-10-20).** The binding owner line is visible in every `core_*` file, not only in the first file of a chapter.

- A chapter that runs across part files gives each part its own line in the part formula: Chapter Two Parts A to C, Chapter Four Parts B to F (Part A keeps the chapter-level claim), and Chapter Eight Parts A, B, and D.
- The Chapter Three hub states the chapter claim. Each band file and each apex (Tetrad leg or aim) file states its own: `Chapter Three, <name>, is the constitutional owner of …`. A claim that appears only inside the Corpus placement widget does not count, because that widget does not bind.
- The Preamble states what it owns: the Model, the measurement categories, and this register.
- A reading index or an illustration file that adds no rule says that it owns no rule and names the files that own the topic. This covers Chapter Eight Part C and the Chapters Ten to Fourteen vignettes.
- The owner line comes before the *In plain terms* gloss (step 5 before step 7 above). Chapters Ten and Twelve had the order reversed and were corrected.

**Gate (2026-10-20):** `make owner-line-audit` (**OWNER-OPENING-01**). It reads every `core_*` and `subcore_*` file outside collapsed widgets and requires one claim line: `is the constitutional owner of` with the domain in bold, or `owns no rule` for the two files in its `CORE_NON_OWNER` list. The line must come before the first gloss and the first section heading, start with the chapter, registered Subcore ID, or office title (and the Part letter when the file name has one; Chapter Four Part A is the one exception), not end in "where material", and appear once. The raw line is also checked before the bold markers are stripped: it must have balanced `**`, and no stray comma may sit between the chapter name and "is the constitutional owner of" (leftovers of a removed `**Part X**` label, such as "Chapter Nine**, is the …"). A new `core_*` file is checked as soon as it exists. The same gate runs **OWNER-OPENING-02** on every `core_*` and `subcore_*` file that has a `### 1.` heading: outside collapsed widgets, only the `#` title, anchors, a `*Non-operative subtitle:*` line, `<br>`, `---`, a `Part` heading, an HTML comment, and the owner paragraph (with a list directly under it) may come before section 1. A plain-terms gloss, orientation prose, a chart, or any other text there is flagged once per file. The Preamble is exempt, because its opening text is binding prose. The same gate runs **OWNER-OPENING-04** on every `core_*` and `subcore_*` file: the owner claim is stated once, so a later line that names the same owner and repeats "is the constitutional owner of" fails, wherever it sits. The usual case is a §1 `**Role:**` paragraph that opens with the claim; it keeps only its other text (`**Role:** Where it sits:`), as in [Public Root-Cause Evaluation Office](z_subcore_offices/subcore_07.technical_root_cause_evaluation.md#public-root-cause-evaluation-office). **Placement is never grandfathered (2026-12-26):** an owner line that exists but sits inside section 1, or after the first gloss, or is malformed, fails in every `core_*` and `subcore_*` file. The `owner_parity` baseline may hold only a subcore file that has no owner line yet, and "this chapter" used for a subcore. The seven `z_subcore_definitions/apex_*.md` files follow the same placement (**OWNER-OPENING-03**). **Institution files:** the Chapter Seven Independent Offices and Forums (the office files in `z_subcore_offices/`) are never grandfathered by the `owner_parity` baseline. Each states its owner line after the Corpus placement widget and before section 1, and any OWNER-OPENING-01 finding in one of them fails the gate. Tests: `make owner-line-audit-test`.

**Examples (reference pattern):** [Chapter Eight](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) and [Subcore 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#subcore-8-d-system-alignment-certification--forum-process-and-outcomes) (split registry row; sibling-part pointers); [Chapter Four](core_04.000_rights_part_a.md#chapter-four-foundational-rights) (after reader guidance); [Chapter Fourteen](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) (reader guidance moved before the opening line).

### Worked-example links (EXAMPLES-LINK-01)

A core chapter or subcore that has worked examples in a corpus file links to them twice, so a reader finds them from the opening and again at the close.

- **Registry:** `tools/architecture/example_files.json` lists each example file (today CS-8.320 and CJS-10.105) and the core files it illustrates. An example file owns no rule; the registry says which chapters it serves.
- **Opening:** a `- Worked examples (they add no rule):` bullet in the chapter's Trace widget. It is a Trace line and is never placed in or beside the constitutional owner line, so an example file is not named as an owner.
- **Close:** a `*Worked examples (they add no rule):*` line directly under the footer rule, above the Previous and Next links, so it reads as a note on the whole chapter and not as part of the last section. The line belongs to the footer block, and `tools/footer_audit.py` keeps it when it rebuilds the footer. Chapter Eight Part A carries no end footer, so its line stays at the end of the file. A line above the rule, below the Next link, or inside a collapsed widget, does not count.
- **Name the sections:** the Trace bullet and the closing line name the sections of the example file the chapter uses, not only the file.
- **Back links and anchors:** each example file links to every core or subcore file registered for it, and every link from any corpus file into an example file must land on a real heading or anchor.

**Gate:** `make examples-link-audit` (**EXAMPLES-LINK-01**), with `make examples-link-audit-test`. It reads every corpus file. A registered chapter missing either link fails; so does a chapter that links in one place and not the other, whether or not it is registered. A new example file is added to the registry in the same change.

### Article topic paragraphs (ART-TOPIC-PARA-01)

A Chapter Four Article or subarticle opens with a plain **topic paragraph** immediately after `*In plain terms:*` rather than burying its core statement inside a boilerplate lead-in and first bullet:

- **Promote buried topic bullets.** Do not open an Article or subarticle with a boilerplate wrapper (`This Article covers…:`, `This Article sets out…:`) followed by a first bullet whose job is to state the Article's core rule or definition (for example `- **What this Article does:**`, `- **Floors:**`, `- **The floor:**`, or a first bullet whose bold label merely repeats the Article's title). Promote that opening statement into a plain topic paragraph and un-indent its sub-items as top-level bullets where appropriate.
- **Keep real sibling lists as lists.** Where an opening lead-in genuinely introduces two or more parallel, distinct top-level rules or categories (rather than wrapping the Article's main definition inside a single first bullet), keep the sibling list.

### Implementation widget (NAV-IMPL-WIDGET-01)

A collapsed **Implementation (non-operative)** widget names the implementation files that carry out the section or Article it opens. It adds no duty. It does not replace a sentence in the operative text that hands detail to an implementation file (for example "governed by CI-4.205"); that sentence stays where it is.

- **What to list.** The files that own the detail for that unit, not every file the unit cites. Shared machinery cited as "read with" is not listed. A file may appear under more than one unit. A unit may not list a file whose Core home is a different chapter unless the registry gives a `why`.
- **Form follows count, as the O/M/A/C widget does.** **Two or more** owners: a collapsed widget with the summary `Implementation (non-operative)`, one bullet per owner in registry order. **Exactly one** owner: a single inline `Implementation:` line, no widget. **None:** nothing.
- **Rows show titles, not IDs.** Each row is `[Title](path#anchor)`, where the title is the file's own title (its heading after the ID) and the anchor is its first heading. An ID label is not used because it does not read well for a human and some files have no ID heading.
- **Land on the text that carries it out (NAV-IMPL-SECTION-01, since move 1291).** Where one section of a file does the work, the registry names that section (`"CI-21.205 §7"`), and the row shows that section's title and links its heading, so the link does not drop the reader at the top of a long file. The audit requires it when the unit's Trace cites exactly one section of a file the registry lists whole; a file the unit uses as a whole stays bare.
- **Placement.** Under the owning unit's heading, last in the opening stack: after Trace and after O/M/A/C when the unit has them, before the unit's first prose and its *In plain terms* gloss.
- **Spacing.** The widget joins the stack under the unit's heading, so a unit with Trace and O/M/A/C has Trace, O/M/A/C, Implementation widget, and one `<br>` after the Implementation widget, none between the widgets (NAV-DAC-12-SPACER). The inline line has no `<br>` of its own and follows the stack's `<br>`.
- **No prose lists of implementation files.** A body item labeled "Implementation…:" ("Implementation:", "Implementation detail:", "Implementation routing:", "Implementation custody:", and the like) that names an implementation file by its CI, CS, CJS, or CF ID must sit in a unit whose widget or inline line lists that file. A list that only points to files goes in the widget; an operative sentence that hands detail to a file, or says which file holds which matter, stays in the body once the widget lists the file. Lines inside a widget are not read for this, and a Chapter Three definition entry, whose opening stack follows its own format, names the file instead on an "Implementation owner" line of its Trace. Subcore units may be registered, with a `why` for each owner, since a subcore file has no Core home of its own (since move 1282).
- **Registry.** `tools/architecture/implementation_map.json` lists each unit (core file, heading, owner IDs in order). A new unit is added to the registry in the same change; `python3 tools/implementation_widget_audit.py --write` inserts the block for a registered unit that has none.

**Gate:** `make implementation-widget-audit` (**NAV-IMPL-WIDGET-01**), with `make implementation-widget-audit-test`. It reads every corpus file. It fails when a registered unit has no block, the form does not match the count, a row's order, title, or anchor differs from the registry, the widget sits out of order or lacks its `<br>`, an owner's Core home differs without a `why`, any Implementation widget or line appears that the registry does not list, or an "Implementation…" body item names a file its unit's widget does not list. It reads the `core_*`, `subcore_*`, and `corpus_*` files (subcore files since move 1282). Coverage, meaning implementation files named in no unit, is reported and not gated while the rollout is partial (`make impl-link-report` shows the rest). Worked-example links stay under **EXAMPLES-LINK-01**.

**Pointers versus rules (NAV-IMPL-PROSE-01, since move 1285).** In core and subcore body text, naming an implementation file is either navigation or a rule, and only the rule belongs in the body:

- **Navigation goes in the widget.** An item labeled "Implementation…:" or "Where the details live:" (and its variants) that names a CI, CS, CJS, or CF file, even when the widget already lists the file. A sentence that names the file only to send the reader there: "see CS-…", "further detail is in CI-…", "the mechanics live in CF-…", "is spelled out in CI-…", "for how … see CS-…", and any sentence that only says where the detail is kept: "lives in", "sits in", "appears in", "is set out in", "is listed in", "is kept in", "is found in" ("Numeric tables live in CF-…", since move 1287). Register the file for the unit (NAV-IMPL-WIDGET-01) and drop the pointer, or reword it to name the subcore or say "the implementation text listed for this section".
- **Rules stay.** A sentence that states custody ("are governed by CI-…", "go to implementation text under Chapter Twenty-Five"), routing ("goes first to CF-…"), or a duty (must, may, shall, cannot, binds, applies) about the file is operative and stays where it is, naming the file. So does a sentence that says which file holds the operative text ("Operative threshold-setting rules live in CJS-…") and an item labeled "Canonical owner:", which assigns custody clause by clause.
- **Where-labels and "sets out" pointers go to the widgets too (since move 1290).** A body label whose only job is to say where rules or details are kept ("Where the rules live:", "Where the detail lives:", "Where the working details belong:", "Detailed rules:") is flagged whatever it names, a subcore and a chapter included, and so is a sentence whose subject is a link to another document and which only says it "sets out how" or "sets out in full" something. A pointer to a subcore or chapter goes in the Trace "Read with" line, with a few words on what it covers; a pointer to a CI, CS, CJS, or CF file goes in the Implementation widget or line. An item that states custody or a duty stays in the body under a label that names its rule ("No narrowing:", "Left to implementation text:"). "This section sets out how…" describes the section itself and is not a pointer.
- **Routing labels and file lists go to the widget too (since move 1323).** A body item labeled "Institutional routing:", "Implementation routing:", or "Enforcement and routing:" (or any label ending in one of those) that names a CI, CS, CJS, or CF file in its own line or its sub-items is flagged, and so is a list intro whose items are nothing but implementation documents ("Detailed rules are governed by:" followed by **CI-…**, **CJS-…**, **CF-…** items). A rule the item carries stays in the body as a plain sentence under a label that names it. A list that is the object of a rule ("subject to …", "scaled to impact under:", "contrary to:", "must meet:") stays.
- **Enforcement pointers go to the Trace (since move 1338).** A body item labeled "Enforcement:", "Routing:", or "How it is enforced:" whose only content is that something is enforced, routed, governed, or handled under a section of another core or subcore file ("Fabricated voices and flooding are integrity triggers, enforced under [Subcore 4-F §4 …]") is flagged. Subcore 4-F and other binding sections are not implementation files, so the pointer goes in the Trace "Read with, for enforcement" line, not the Implementation widget. An item that states a duty (must, may, shall, cannot, never, only, no one) stays in the body.
- **Relocate leftover Article implementation pointers (since move 1400).** In Chapter Four Articles and subarticles, any remaining prose pointer ("The practical details are in…", "Numeric … tables: [CF-…]", or a bare list of `CI-*` / `CS-*` / `CF-*` files) or body bullet labeled `**Institutional implementation:**` must be relocated into the unit's registered `Implementation:` line or `Implementation (non-operative)` widget in `tools/architecture/implementation_map.json`. Any operative custody sentence that states which file governs a specific duty stays in the body under a rule label once the unit's widget or inline line lists that file.
- **Worked examples stay.** A "Worked examples" line points to illustrations that add no rule and sits beside the rule it illustrates (EXAMPLES-LINK-01).

**Gate:** `make implementation-prose-audit` (**NAV-IMPL-PROSE-01**), with `make implementation-prose-audit-test`. It reads every `core_*` and `subcore_*` file outside widgets, fences, headings, the inline `Implementation:` line, and Trace-style lines; implementation files route among their own layer and are not read. Older findings sit in the shrink-only baseline `implementation_prose`.

### O/M/A/C widget template (NAV-DAC-12)

Collapsed **Definitions (O · M · A · C)** widget (same blue `<details>` styling as Trace). Trace carries routing only (`Upstream:`, `Downstream:`, `Read with:`); the Definitions widget carries Chapter Three O/M/A/C jump links at the point of invocation.

**When to attach**

- Attach where a section **materially invokes** Chapter Three concepts as working terms in its own substantive claims — not roadmap enumeration of terms treated downstream in named sections (*roadmap exclusion*; see archived decision log).
- **Two or more** invoked concepts → collapsible O/M/A/C widget.
- **Exactly one** invoked concept → single-line inline **`Definition:`** (no collapsible widget).
- **No visible placement commentary.** Operative prose must not explain where O/M/A/C anchors sit or why a roadmap sentence carries none (`this is where the Article operatively invokes them`, `roadmap pointer only`, `does not re-invoke`, `canonical Chapter Three anchors … appear in`). Placement speaks for itself; readers reach the anchors by opening the widget. Flagged by `make plain-language-audit`.

**Placement under the owning `###`–`#####` unit (NAV-DAC-12-ORDER)**

1. **With Trace** — O/M/A/C widget or inline `Definition:` immediately follows Trace `</details>`; only blank lines may intervene. Enforced by `make trace-dac-widget-order-audit` when Trace carries Chapter Three `· [O]` read-with links.
2. **Without Trace** — O/M/A/C widget is the **first substantive block under the heading**, before `*In plain terms:*` and operative prose. Legacy `<a id="…"></a>` anchors may follow the widget block (after its closing `</details>` and spacer). Example: Chapter Two `#### 5.2 Voluntary Discontinuation and Exit Rights`.

**Spacer (NAV-DAC-12-SPACER)**

- Collapsible O/M/A/C widget: `<br>` after `</details>` before operative prose.
- Inline `Definition:` line: **no** `<br>` (standard paragraph break only).
- **Stacked widgets share one `<br>`.** When widgets follow one another under a heading (Trace, O/M/A/C, Implementation, reader guidance, placement), the `<br>` goes only after the last of them, never between two. Enforced by `make nav-widget-spacer-audit`, with `make nav-widget-spacer-audit-test`.
- **The open *Article neighbors* widget takes no `<br>`** (NAV-NEIGHBORS-OPEN-01). It is not part of a stack: it sits mid-body, open, and the next heading or paragraph follows it after one blank line. See [Article neighbors gloss](#article-neighbors-gloss-gloss-article-neighbors).

**Inside the widget**

- **Markdown list boundaries (NAV-DAC-12-MARKDOWN):** leave a blank line after the `Definitions (O · M · A · C)` summary and before `</details>` so Markdown renders the linked rows as a list inside the HTML block. Enforced across the binding corpus by `make nav-widget-spacer-audit` and its test target.
- **Row shape (enforced by `make ch5-dac-widget-audit`):** each row is  
  `- [Name](core_05…#slug) · [O](…) · [M](…) · [A](…) · [C](…)`.
  Measurement (M) targets `#{slug}-m` when that anchor exists (aim and Tetrad-leg apex heads); otherwise M shares the assessment-region target `#{slug}-a` with A (leaf guidepost form interweaves M with A under **How to measure and assess**).
- **Annotation prose (optional, non-row):** italic-label lines such as `*Scope.*`, `*Definition home.*`, or `*Cluster-head home.*` may appear as plain paragraphs inside the widget before the row list. They are **not** list bullets and must not mimic row shape.
- **Chapter Two row order:** functional reasoning order, not alphabetical — config in [tools/architecture/ch1_dac_order.json](tools/architecture/ch1_dac_order.json); `make ch1-dac-order-audit`.

**Do not** put `Definitions:` lines inside Trace (2026-04-16 O/M/A/C split). **Do not** use visible group labels as fake list rows inside O/M/A/C widgets.

<a id="measurement-informed-ec-meas-def-01"></a>
### Measurement-informed A/C (MEAS-DEF-01)

*Component-letter note (2026-07): the Assessment component was formerly labelled **Evaluative (E)** with `#{term}-e` anchors; it is now **Assessment (A)** with `#{term}-a` anchors, so the entry model reads **O/M/A/C**. The legacy `measurement-informed-ec-meas-def-01` section anchor above is preserved for stable inbound links.*

Preamble [§2](core_00.000_preamble.md#2-measurements-overview) names constitutional **measurement categories** and **families** — plain questions that orient review. On canonical Chapter Three definition homes these surface as an explicit **Measurement (M)** register that is **interwoven with Assessment (A)** inside the assessment region — the **O/M/A/C** entry model. M carries measurement routing (which measure applies at each tier); A carries the matching assessment duty; C still carries what must hold in practice.

To keep the model legible for non-specialist readers, definition homes present O/M/A/C through **reader-facing guidepost headers** rather than bare letter markers: **What it is** (O), **How to measure and assess** (M interwoven with A), and **What must hold** (C), optionally opened by an italic `*In plain terms: …*` one-line gloss. Every sub-bullet uses a single **bold run-in label ending with a colon** followed by regular prose, for consistency and scannability: `**In scope:**` / `**Out of scope:**` under **What it is**, with optional `**Depends on:**` for constitutive prerequisites (see [Subcore 3-A §3.1](subcore_03.010_definition_structure.md#31-ontological-components-o--what-it-is)); `**Primary measure:**` on the tier bullet with `**Primary assessment:**` on an unbulleted continuation line directly beneath (and likewise `**Secondary …**` / `**Tertiary …**`, in tier order, omitting tiers not present) under **How to measure and assess**; and `**Primary failure:**` / `**Secondary failure:**` / `**Tertiary failure:**` under **What must hold**. The `#{term}-a` and `#{term}-c` anchors are preserved immediately above the measure/assess and must-hold headers, so Subcore 3-A's O/M/A/C structure and every cross-file `#{term}-a` / `#{term}-c` link remain intact behind the friendlier labels.

**Design intent**

- **Preamble** keeps category-level orientation and plain-language questions; it indexes outward to definition owners rather than duplicating full measurement prose.
- **Chapter Three** carries operative measurement discipline: which measures apply to each term, how assessment must run, and what failure looks like when measures are gamed or untraceable.
- **Aim and band file rollups** (for example [Constitutional Aim decomposition](z_subcore_definitions/apex_flourishing_aim.md#constitutional-aim-decomposition)) route to definition homes; they do not restate per-term measurement tiers once those tiers live on the definition entry.

**Relationship to Subcore 3-A**

| Component | Measurement role |
|-----------|------------------|
| **O** (*What it is*) | What the term is — mandatory `**In scope:**` / `**Out of scope:**` sub-bullets carry the concept and boundaries (consolidated or dimensional). `**Out of scope:**` names adjacent concepts, sibling homes, or ordinary cases outside the matter — not hollow labels, paper substitutes, or failure modes (those belong under `**Primary failure:**` in C; see [Subcore 3-A §3.1](subcore_03.010_definition_structure.md#31-ontological-components-o--what-it-is)). Optional `**Depends on:**` lists constitutively required canonical definitions (bounds, floors, alignment targets); omit when dependencies are the phenomenon named in **In scope** (for example reliance relationships under [Dependency](z_subcore_definitions/efficiency_capacity_dependency.md#defc-s32-dependency)) or when the linked term is the definitional subject rather than a prerequisite (for example [Material Impact](z_subcore_definitions/materiality_and_scrutiny.md#defo-s14-material-impact) under [Materiality](z_subcore_definitions/materiality_and_scrutiny.md#defo-s16-materiality)). `**Depends on:**` carries only *upstream* prerequisites and must not duplicate the joint-invocation rules under [Chapter Three §4.1 Joint invocation and satisfaction](core_03.000_definitions_home.md#41-joint-invocation-and-satisfaction) or co-measures under **How to measure and assess**; inverse relationships (downstream consumers via `Downstream:`, the parent group via `Cluster component:`, and a head's `Cluster members (family routing):`) live in the Trace block. Do not duplicate the concept across the header and In scope; do not encode metrics, proxies, assessment co-measures, or Trace routing in O. |
| **M** (in *How to measure and assess*) | Which measure applies at each tier — Preamble category routing and Chapter Three co-measure links, stated on the `**Primary measure:**` (etc.) label. Interwoven with A; not a pass/fail outcome. |
| **A** (in *How to measure and assess*) | How the term must be assessed — the `**Primary assessment:**` (etc.) label paired with each tier's measure (primary trace, secondary co-measures, tertiary integrity checks). A specifies assessment scope and conditions; it does not prescribe pass/fail outcomes. |
| **C** (*What must hold*) | What must hold in practice — observable satisfaction and failure modes, stated on `**Primary failure:**` (etc.) labels aligned to primary, secondary, and tertiary measurement duties. |

**Tier semantics** (declared per canonical definition home; scope-qualified when a term serves multiple aims or Tetrad legs)

| Tier | A duty | C duty |
|------|--------|--------|
| **Primary** | Main evidentiary trace for this term in this owner scope — what evaluators must assess first. | Non-compliance when the primary measure is untraceable, hollow, or contradicted by full functional conditions. |
| **Secondary** | Co-measures that must be included when evaluating the primary — scope expansion, not optional read-with decoration. | Non-compliance when primary indicators appear stable but secondary degradation defeats the term. |
| **Tertiary** | Anti-proxy, metric-integrity, and verification-boundary checks — especially where throughput, engagement, self-report, or formal classification substitutes for outcome evidence. | Non-compliance when proxies are treated as dispositive, divergence is ignored, or correction is refused after material divergence is observable. |

Not every definition requires all three tiers. Independent building blocks may declare **primary only**. Cluster heads may carry family-level tiers; leaf entries inherit unless they state a narrower or broader boundary.

**Entry placement** (Chapter Three leaf definition, guidepost O/M/A/C model)

1. Trace `</details>` → `<br>` (existing NAV-DAC-12-SPACER discipline where applicable).
2. **Plain-terms lead** (optional) — a single italic `*In plain terms: …*` sentence giving a non-specialist the gist before the structured components.
3. **O** — `- **What it is**` header; the concept and boundaries live in mandatory In scope / Out of scope sub-bullets (at least one In scope, consolidated `- **In scope:**` or dimensional `- **In scope — {dimension}:**`, and one `- **Out of scope:**`). Optional `- **Depends on:**` when constitutive prerequisites should be separated from the core concept ([Subcore 3-A §3.1](subcore_03.010_definition_structure.md#31-ontological-components-o--what-it-is)). No duplication of the concept on the header line.
4. **M/A interwoven** — `<a id="{term}-a"></a>` then a `- **How to measure and assess**` header; under it, one bullet per tier with the measure on the tier bullet and the assessment on an unbulleted continuation line beneath it — `- **Primary measure:** …` then (indented four spaces) `**Primary assessment:** …`, then `- **Secondary measure:** …`, then `- **Tertiary measure:** …` (each with its paired `**{Tier} assessment:**` line; omit tiers not present). No `*Measurements:*` header and no bare `- A:` marker. Link Preamble category homes and Chapter Three co-measure terms on the `**{Tier} measure:**` label.

**Primary measure house wording.** On `**Primary measure:**` lines, lead with the linked measurement-family name(s), then the compass plain question in italics — not architecture role tags:

- Good: `- **Primary measure:** [Oversight measurement family](z_subcore_definitions/apex_oversight_leg.md#oversight-measurement-family) — *Can sentients see, verify, and rely on what systems represent?*`
- Dual-family: join families with `and` and join questions with ` / `.
- Do **not** put `supporting measure`, `constituent measure`, `primary owner`, `split-placement`, or similar role jargon after the em dash. Keep those in Trace or the generated hierarchy index when specialists need them.
- Compass questions live in [Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map). Term-specific how-to-measure detail belongs on `**Primary assessment:**`, not on the measure line.
- Exception: already-plain term-specific glosses (for example Accountability/Timeliness lines that say what the pair checks in that entry) may keep that gloss after linked family names.
- `**Secondary measure:**` / `**Tertiary measure:**` may stay shorter (named co-measures / integrity checks); plain-question form is mandatory on Primary.
5. **C** — `<a id="{term}-c"></a>` then a `- **What must hold**` header; satisfaction rule (where applicable) plus tier-aligned failure modes using `**Primary failure:**`, `**Secondary failure:**`, and `**Tertiary failure:**` sublabels when multiple tiers apply.

**Guidepost form (current).** Reader-facing guidepost headers (**What it is** / **How to measure and assess** / **What must hold**), bold run-in sublabels, and `#{term}-a` / `#{term}-c` anchor placement are the **corpus norm** on Chapter Three leaf definitions. Aim and Tetrad-leg apex heads may use letter markers (`- O:` / `- M:` / `- A:` / `- C:`) or the same guidepost headers. Do not author new `*Measurements:*` blocks. Live coverage: [measurement_rollout_status.md](doc_architecture/generated/measurement_rollout_status.md). Completed wave notes: [archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md](archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md).

**CJS-3 oDef form.** Joint operational definition entries use the same reader-facing guidepost headers and bold run-in sublabels as Chapter Three leaves, under the binding parse rules in **CJS-1.13**–**CJS-1.14**. They remain **oDef** / **CJS-3** joint operational rules — not Chapter Three **Def.*** Independent Definitions. On **oDef** entries, `**Primary measure:**` names the auditable control, record, evidence object, or operational check the term turns on; it does not invent Preamble or Chapter Three measurement-family leads unless the entry already points there.

**Family vs definition**

- Where a Preamble family maps 1:1 to a term ([Wellbeing](z_subcore_definitions/safety_resilience_emergency.md#defc-s69-wellbeing), [Materiality](z_subcore_definitions/materiality_and_scrutiny.md#defo-s16-materiality)), tiers attach on that definition entry.
- Where a family is a cluster label ("Safety, harm, and risk," "Survival-floor access"), the **cluster head** carries family routing on the header's final `*Measurements (family routing):*` line (see **Cluster-header order** under Definition hierarchy); leaves inherit or override explicitly.

**Distinct from standing measurement.** [Subcore 10-B](subcore_10.020_standing_assessment.md) Contribution Axis / Violation Axis measurement is a *process* concept. Constitutional measurement categories (Preamble §2) supply the evidentiary frame for what gets verified before records enter the standing pipeline — see **section 4** measurement frame bullet.

**Pilot exemplar:** [Wellbeing](z_subcore_definitions/safety_resilience_emergency.md#defc-s69-wellbeing) — primary Flourishing outcome measure with secondary harm/risk/agency co-measures and tertiary [Proxy Divergence](z_subcore_definitions/materiality_and_scrutiny.md#defo-s19-proxy-divergence) discipline.

Optional `**Depends on:**` under **What it is** lists constitutive prerequisites only; see [Subcore 3-A §3.1](subcore_03.010_definition_structure.md#31-ontological-components-o--what-it-is). Seed file: [measurement_tier_seeds.json](tools/architecture/measurement_tier_seeds.json). Audits: `make ch5-measurement-tier-audit`, `make ch5-measurement-coverage-audit`, `make measurement-rollout-status`.

### Definition hierarchy (CH5-HIER-01)

Chapter Three organizes **224 canonical definitions** across principle layer, constitutional **aim heads**, Tetrad **band files**, taxonomy (independent / semi-independent / dependent), clusters, and leaf O/M/A/C entries. Partial maps already exist (compass, measurement crosswalk, alphabetical directory); this rule pins the **layer model** and the **generated hierarchy index** that unifies them.

**Layer stack** (top → bottom)

1. **Principle layer** — [Preamble §1](core_00.000_preamble.md#the-model): [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad), [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims), [material stake](core_00.000_preamble.md#material-stake).
2. **Aim and leg apex files** — dedicated files hold canonical O/M/A/C plus decomposition routing only: [Flourishing aim](z_subcore_definitions/apex_flourishing_aim.md), [Continuity aim](z_subcore_definitions/apex_continuity_aim.md), [Oversight leg](z_subcore_definitions/apex_oversight_leg.md), [Participation leg](z_subcore_definitions/apex_participation_leg.md), [Accountability leg](z_subcore_definitions/apex_accountability_leg.md), [Timeliness leg](z_subcore_definitions/apex_timeliness_leg.md). Filename prefix `core_05.0*_apex_` sorts before band files.
3. **Tetrad band files** — substantive owner files (`core_05.0*_band_*`): [Oversight](core_03.000_definitions_home.md), [Participation](core_03.000_definitions_home.md), [Accountability](core_03.000_definitions_home.md), [Continuity band](core_03.000_definitions_home.md), [Integrative](core_03.000_definitions_home.md), [Performance](z_subcore_definitions/apex_constitutional_performance.md).
4. **Taxonomy** — within each band: Independent → Semi-independent → Dependent clusters (Chapter Three §3–§4).
5. **Clusters** — dependent clusters identified as **Def.{band}{n}** (Oversight **Def.O***, Participation **Def.P***, Accountability **Def.A***, Continuity **Def.C***, Integrative **Def.I***; cite as **Def.O1** (*Title*)) and semi-independent topic groups (`**Semi-independent context**` heads). **Cluster-header order** (top → bottom):
   1. Cluster framing — `**Semi-independent context** (component definitions may still operate outside joint-invocation scope):` for semi-independent topic groups, or the dependent-cluster joint-invocation / `**Admission scope.**` block (plus any cluster-specific framing such as system-class or principle-layer interface notes).
   2. Member list — `**Topic group members.**` or `**Cluster members.**` (and any non-measurement header notes that must accompany the member list, such as `**Evaluation measure.**` or `**Anti-bypass.**`).
   3. **Measurements last** — `*Measurements (family routing):* Measured under the {family}. Find the concrete measures on the member definitions below.` Optional cluster-specific read-withs (for example CS-9) may trail on the same Measurements line. Do **not** link editorial progress reports (including `measurement_rollout_status.md`) from corpus Measurements lines. Do not place Measurements above the member list, and do not place Topic group / Cluster members after Measurements.

**Anti-bypass house wording.** Cluster-local applications of the [Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle) use the label `**Anti-bypass.**` (or `- **Anti-bypass:**` in Dependent cluster context blocks). State the cluster's **Compartments** and the duties they must not defeat; do not restate the general rule. Do **not** open with `Under [Joint invocation and satisfaction], …` — that meta-rule already applies to every dependent cluster via [Chapter Three §4](core_03.000_definitions_home.md#4-dependent-cluster-rules). Prefer a single terminal cite: `See [§14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle).`
6. **Leaf definitions** — canonical `####` O/M/A/C entries (one visible label per term).

**Orthogonal tags** (per term in [generated hierarchy index](doc_architecture/generated/definition_hierarchy.md))

| Tag | Meaning |
|-----|---------|
| `canonical_file` | Substantive owner file — does not move for searchability |
| `tetrad_leg` | Oversight, Participation, Accountability, Timeliness, Integrative, or cross-leg |
| `primary_aim` | Flourishing, Continuity, or cross-cutting |
| `aim_role` | `aim_head`, `constituent`, `outcome_measure`, `tetrad_leg_head`, `measurement_family_member`, `cluster_member`, `independent` |
| `ch00_measurement` | One or more Preamble §2 measurement categories (seed keys `3.1`–`3.8`) |
| `cluster_id` | Owning cluster or topic-group anchor |
| `definition_class` | independent / semi_independent / dependent_cluster |

**Placement rules**

- **File home** = substantive owner (band file). Split placement is normal: a term may measure **Flourishing** while living in the **Continuity** band (example: [Wellbeing](z_subcore_definitions/safety_resilience_emergency.md#defc-s69-wellbeing) — `outcome_measure` under **Flourishing**, not a constituent).
- **Aim files** route only — O/M/A/C for the aim head, decomposition links, measurement-family index (link-only). Never duplicate leaf O/M/A/C bodies in aim files.
- **Constituents vs outcome measures** — constituents are named in [Preamble §1](core_00.000_preamble.md#two-constitutional-aims) for each aim (Flourishing: truth, safety, trustworthiness, meaningful agency). Outcome measures (for example **Wellbeing**) track whether the aim is achieved; they are linked from Constitutional Aim decomposition but defined in band files.
- **Searchability** — use [definition_hierarchy.md](doc_architecture/generated/definition_hierarchy.md) and [definition_registry.json](ai_corpus/indexes/definition_registry.json); do not relocate binding text into aim files for editor search convenience.
- **File-adjacent topic-group numbering (`DEF-FILE-ADJACENT-ID-01`, custodian decision 2026-12-17)** — when a leg or band's semi-independent topic groups span multiple `z_subcore_definitions/*.md` files, assign their `Def.<Leg>-S<n>` numbers so that the topic groups inside any single file are **adjacent and in ascending numerical order** (for example, `Def.A-S1`–`Def.A-S2` in `accountability_and_redress.md`, `Def.A-S3`–`Def.A-S4` in `governance_architecture.md`, `Def.A-S5`–`Def.A-S6` in `markets_incentives_innovation.md`). Readers should never see an unexplained ID gap inside one file. Within each topic group, `#### Def.*` member entries remain in strict alphabetical order by title.

**Generated artifacts:** `make hierarchy-map` → `doc_architecture/generated/definition_hierarchy.json` and `.md`. Seed overrides: [tools/architecture/hierarchy_overrides.json](tools/architecture/hierarchy_overrides.json).

### Article neighbors gloss (GLOSS-ARTICLE-NEIGHBORS)

The *Article neighbors* widget — visible, article-scoped coordination prose for average readers. It explains how the current article sits next to neighboring articles, chapters, or interpretive hubs — extension, governance split, mutual reinforcement, certification non-substitution, or hub routing **without narrowing** upstream Rights Floors. It is orientation, not rules (ARTICLE-NEIGHBORS-ORIENT-01).

**Form (ARTICLE-NEIGHBORS-WIDGET-01, NAV-NEIGHBORS-OPEN-01).** It follows the default widget rules: collapsed by default (`<details>`, never `<details open>`), in the blue bold house style with the summary `Article neighbors (non-operative)`, sitting in the opening widget stack of a `### Article …` or `#### Article …` unit (before `Trace`, after `Reader guidance (non-operative)` if present), at most once per unit. Blank lines go after the summary and before `</details>` so the Markdown inside renders, and one `<br>` follows the last widget of the opening stack:

```html
<details>
<summary><strong><span style="color: #2563eb;">Article neighbors (non-operative)</span></strong></summary>

- **Label:** Read with **Article N** (*Title*).

</details>
<br>
```

A widget whose coordination is one short sentence holds that sentence as a paragraph instead of a list. Every widget in the Constitution stays collapsed (`<details>`). Boundary chunks keep it inside its Article's chunk (they never split a widget). The plain-terms edition and the print pack carry only the *In plain terms* glosses and the Rights Floor one-liners, so they never held neighbors text and are unchanged.

**Distinct from Trace.** Trace `Read with:` carries mandatory corpus routing for integrators and auditors (`Upstream:`, `Downstream:`, `Read with:`). The *Article neighbors* widget is reader-facing orientation in visible article prose. It does not replace Trace routing or CJS-0.1 integrator tables.

**Typical intro stack** (when an article carries aims/tetrad framing):

1. `*In plain terms:*`
2. `This Article states **constitutional floors**…` + **Flourishing** / **Continuity** bullets where used
3. Tetrad block — `Legitimate pursuit runs through the Constitutional Tetrad, scaled to material stake:` followed by four bullets: **Participation**, **Oversight**, **Accountability**, **Timeliness** (match **Article III** intro style).
4. `*Article structure:*` — where used, the Article's own subarticles and what each states, in the Article's own words, leading each bullet with the subarticle name (`- **Article X-A** (*Title*) ...`) rather than the description.
5. Subarticles (`#### Article …`)

The collapsed *Article neighbors (non-operative)* widget sits in the opening widget stack above `*In plain terms:*` (before `Trace`, after `Reader guidance (non-operative)` if present). Rule items that the Article states about its neighbors (for example "both apply without either narrowing the other") stay in the Article body.

**When to use**

- Neighboring articles govern part of the floor while this article carries the rest.
- This article extends an upstream article without narrowing it.
- Certification, challenge, interpretive-hub, or info-sphere articles must be read together without substitution.
- Article placement or sequencing materially affects how neighboring floors apply.

**Do not** use the *Article neighbors* widget for operative rights bullets, Trace contents, O/M/A/C widget rows, or implementation-owner routing to `corpus_systems` / `corpus_institutions` unless that routing is expressed as article-to-article coordination for readers. A rule about a neighbor goes in the Article body as its own bold item, with a "read with…" or "see…" pointer left in the widget; `make article-neighbors-self-audit` flags must, may not, shall, applies to (apply to), binds (bind), and cannot inside the widget (**ARTICLE-NEIGHBORS-ORIENT-01**).

**Do not** list the article itself or its own subarticles as neighbors: an Article is not its own neighbor. Subarticles belong to their parent article; list them under `*Article structure:*`, just before the *Article neighbors* widget, or describe them in the subarticles themselves. An item may still name one of the article's own subarticles when it explains how that subarticle is read with another article. Subarticles of *other* articles may be cited when explaining coordination with that article. A subarticle's own *Article neighbors* widget may name its sibling subarticles. `make article-neighbors-self-audit` enforces this at Article level (**ARTICLE-NEIGHBORS-SELF-01**; blocking, in `make regression`).

### File-top placement template (NAV-PLACEMENT-01)

One collapsed **Corpus placement** widget per audited file top. Summary label: **`Corpus placement (non-operative): file structure and reading rules`** (same blue `<details>` styling as Trace and Reader guidance).

**Visible before the first section heading (or first operative registry section):**

- `#` title. For core chapter files this is the chapter/part heading itself (e.g. `# PREAMBLE / FOUNDATIONAL REQUIREMENTS`, `# CHAPTER FOUR: FOUNDATIONAL RIGHTS`). Chapter Three band/aim files keep their descriptive `#` band title.
- Optional `<a id="chapter-…"></a>` anchors immediately above the `#` title carry the chapter/part anchors; an optional `*Non-operative subtitle:*` line may sit directly beneath the title.
- On implementation `*_00_registry_and_reading_rules.md` files only: one-line `*In plain terms:*` registry-annex gloss (not a second front door; see **NAV-IMPL-LANDING-01**).
- In this order: the placement widget; any file- or part-level reader-guidance widget; the chapter-opening **Trace** widget, if there is one; the **binding constitutional-owner opening line**, if the file is an owner-layer chapter (see **OWNER-OPENING-01**); then `<br>`. Section 1 follows; the chapter's `*In plain terms:*` gloss sits inside it (**OWNER-OPENING-02**). No `---` rule sits between the title and the widgets.

**Inside the placement widget (non-operative):**

- `core_*` — binding-together notice, which chapter/part/band the file holds, README reading-order pointer, and file-sequence navigation (**Next**, **Upstream**, **Previous**) when present. A `**Constitutional owner:**` bullet may appear here or in the reader-guidance widget to help navigation; it does not bind. The **binding** owner claim still appears in the main text, after the opening widgets and any chapter-opening Trace (**OWNER-OPENING-01**).
- `*_00_registry` — edition and effective date, core vs implementation status, four-layer map (**CJS** / **CS** / **CI** / **CF**), navigation wrapper / reader-landing link, **CJS-1.3** pointer, and routing-anchor indexes previously split across multiple reader-guidance widgets.

**Do not keep visible at file top:** **Application baseline**, upstream inheritance boilerplate, or pipeline routing that duplicates the Corpus placement widget, chapter reader-guidance widgets, or [README.md](README.md). Chapter-specific scope boundaries and anti-substitution notes belong in the Corpus placement widget (file-level) or in chapter reader-guidance widgets.

### Implementation-corpus landing pages (NAV-IMPL-LANDING-01)

The four root wrappers are the **only** human landings for their layers:

| Wrapper | Layer | Default next |
|---|---|---|
| [corpus_joint_structure.md](corpus_joint_structure.md) | **CJS** | `cjs_reader_guide.md` (non-operative how-to-read), then `cjs_01_*` |
| [corpus_systems.md](corpus_systems.md) | **CS** | `cs_01_*` |
| [corpus_institutions.md](corpus_institutions.md) | **CI** | `ci_01_*` |
| [corpus_forum.md](corpus_forum.md) | **CF** | `cf_01_*` |

Each `*_00_registry_and_reading_rules.md` is a **registry annex** (identifier rules, reserved-family notes, optional routing detail) — not a second front door and **not** a second table of contents. The human family index is generated onto the four wrappers from [tools/architecture/family_map.json](tools/architecture/family_map.json) (`make family-map-indexes` / `make family-map-audit`). Default sequential reading is **wrapper → `*-1` scope file**. **CJS** inserts a non-operative [joint-structure reader guide](z_corpus_joint_structure/cjs_reader_guide.md) between the wrapper and `cjs_01_*`; that file is how-to-read only and is not a second landing. Footer audit treats `*_00` as side-path annexes (`tools/footer_audit.py`). **CI-2** and **CF-2** are reserved family IDs (routing lives in the annex); do not renumber later families to close those holes.

**Visible stack (in this order):**

1. `#` plain-language title (not editor jargon alone).
2. One-line `*In plain terms:*` gloss.
3. **Scope:** conceptual lifecycle bullets (what this layer is for) — not a reprint of the section-family index. End with one meta bullet pointing to the collapsed index for file-level detail.
4. **Does not:** boundary bullets (what this layer refuses to own or redefine).
5. **Implements from the core files:** short linked list of core chapters/articles this layer operationalizes (prefer ascending chapter order).
6. **Siblings:** Core [README](README.md) first, then peer domain wrappers, then joint structure (or, on the CJS landing, the three domain wrappers plus the topic-router reader index).
7. **Binding:** one plain statement — when incorporated under [Chapter Nineteen](core_23.000_incorporation.md), these rules bind as implementation detail; they must satisfy the Sentient Constitution and must not override or narrow it.
8. **Already know your topic?** pointer to the collapsed index and/or registry annex.

**Collapsed (non-operative) widgets, after the visible stack:**

- **Compatibility and authority** — edition alignment, compatibility entrypoint, authority note.
- **Layer index** — grouped stable family → authoritative subfile table generated from `family_map.json` (the machine-oriented TOC). Groups are reader maps (taxonomy vs protocols; machinery vs domain interfaces), not new corpora.

**Closing (immediately before the navigation footer):**

9. **What to do now:** continue to the next file for this layer’s boundary (what it owns here vs what remains in the Constitution or other implementation folders). **CJS** may add that most readers need later sections only when cited — not the folder front to back.
10. `---` then **`Next file:`** to the layer’s `*-1` scope file. **CJS** points
**Next file:** at [cjs_reader_guide.md](z_corpus_joint_structure/cjs_reader_guide.md); that guide then points at `cjs_01_*`.

**Do not** leave compatibility notes, authority boilerplate, edition stamps, or the full family index visible above the orientation stack. **Do not** treat `*_00` as the default next hop from the wrapper.

**Single sources:** global edition and reading order in [README.md](README.md); implementation shared contract in **CJS-1.3**; section-family registries remain in `*_00` annex files; human landings remain the four wrappers under this rule.

### Implementation scope/boundary pages (NAV-IMPL-SCOPE-01)

Each layer’s first substantive file (`cjs_01_*`, `cs_01_*`, `ci_01_*`, `cf_01_*`) is the **scope and boundary** page: what that layer owns, what it does not, and where to continue. Default sequential reading is **wrapper → `*-1` → later family files**. **CJS** default sequential reading is **wrapper → reader guide → `cjs_01_*` → later family files**.

**Visible stack (in this order):**

1. `## XXI-1: Scope, purpose, and boundary interface` (or the layer’s established `*-1` title).
2. Collapsed **Trace**, then collapsed **Definitions (O · M · A · C)**.
3. One-line `*In plain terms:*` — what this layer is for.
4. **What this layer owns** — bullets naming the layer’s operative homes.
5. **What this layer does not own** — bullets naming the correct home after an em dash (core chapters, sibling layers, or **CJS** as applicable).
6. **Read next** — short pointers to the next substantive file, the `*_00` registry annex if needed, and any CJS-owned shared contract / reading-order homes. Prefer a collapsed **Reader guidance (non-operative): Read next** widget when the list is orientation-only (see **NAV-READER-06**); keep it as visible bullets only when a short binding continue-here cue is still needed.

**Subsections under `*-1`:**

- Add `### XXI-1.n` only for **layer-unique** elaboration that does not belong in the owns / does-not-own lists.
- **CJS-only** substance that other layers must cite — purpose of the joint layer / implementation-corpus gateway (**CJS-1.0**), identifier rules including **oDef** / **Def** and the constitutional-vs-joint-operational-definition distinction (**CJS-1.1**), shared contract (**CJS-1.3**), and parse mechanics for **oDef** (**CJS-1.13**–**CJS-1.14**) — lives in **CJS-1** (and its subsections). Parse mechanics live in [cjs_03.140_odef_parse_mechanics.md](z_corpus_joint_structure/cjs_03.140_odef_parse_mechanics.md); drafting contracts (**CJS-1.7**–**CJS-1.8.1**) live in [cjs_31.105_drafting_contracts.md](z_corpus_joint_structure/cjs_23.105_drafting_contracts.md). **CS** / **CI** / **CF** point to those homes; they do not restate them. Applicability, combined satisfaction, the default **CJS → CS → CI → CF** reading stack, and the [Fullest Protective Effect](z_subcore_definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect) rule among jointly applicable incorporated obligations live in **Chapter Two §15.4.4** and **§8.4.3**; CJS cites those homes and does not restate them. Non-operative how-to-read for average humans lives in [cjs_reader_guide.md](z_corpus_joint_structure/cjs_reader_guide.md) only.
- Do **not** restate owns / does-not-own lists inside a `*-1.1` subsection when the file-level lists already state them.

**Placement rules:**

| Content | Home |
|---|---|
| What the layer owns / does not own | File-level lists on that layer’s `*-1` |
| Purpose of the joint layer / implementation-corpus gateway | **CJS-1.0** only |
| Default cross-layer reading stack | **Chapter Two §15.4.4** only |
| Constitutional vs joint operational definitions | **CJS-1.1** only (other layers may keep one short pointer bullet) |
| Shared implementation-corpus contract | **CJS-1.3** only |
| Applicability, combined satisfaction, and the [Fullest Protective Effect](z_subcore_definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect) rule for jointly applicable incorporated obligations | **Chapter Two §15.4.4** / **§8.4.3** (CJS-0.1 identifies which files the facts require) |
| Identifier / label rules | **CJS-1.1** + each layer’s `*_00` registry annex (**oDef.*n*** = **CJS-3.*n***; Chapter Three **Def.*** separate) |
| Parse mechanics (guidepost **What it is** / **How to measure and assess** / **What must hold**; **oDef** clusters) | **CJS-1.13**–**CJS-1.14** in [cjs_03.140_odef_parse_mechanics.md](z_corpus_joint_structure/cjs_03.140_odef_parse_mechanics.md) |
| Specialty classification examples | Owner taxonomy file (for example **CS-3**), not the `*-1` boundary page |

**Trace Upstream** for `*-1` boundary pages should cite the joint-application home (**Chapter Two §15.4.4**), the identifier / **Def.*** / **oDef** home (**CJS-1.1**), or the relevant core chapter — not **CJS-1.3** unless the subsection is itself the shared-contract owner.

**Do not** keep a second **Quick orientation** that restates owns / does-not-own or reprints apply-CJS boilerplate already covered by **Read next** and **CJS-1.3**.

**Reference shapes:** [CS-1](z_corpus_systems/cs_00.310_scope_purpose_identifier_rules.md); [CJS-1](z_corpus_joint_structure/cjs_00.110_scope_purpose_boundary_interface.md); [CI-1](z_corpus_institutions/ci_00.210_scope_purpose_legitimacy_interface.md); [CF-1](z_corpus_forum/cf_00.410_scope_authority_boundary_rules.md).

### Adopted implementation filenames (NAV-IMPL-FILENAME-01)

Numbered implementation subfiles are chapter labels. A reader scanning `z_corpus_joint_structure/` must be able to tell which files are one chapter and which are not.

**Share a numeric prefix only as parts of the same chapter:**

| Shape | Role | Examples |
|---|---|---|
| `layer_NN_*.md` | Unique chapter home | `cjs_19.110_specific_joint_interlocks.md`, `cjs_03.105_cross_implementation_operational_terms.md` |
| `layer_NNx_*.md` | Extra same-chapter file (glued letter) | `cjs_03.110_oversight_operations.md`, `cjs_03.115_audit_process.md` |
| `layer_NN_a_*.md` | Extra same-chapter file (CS part letter) | `cs_04.305_information_types_and_handling.md`, `cs_04.310_data_classifications.md` |

**Do not** give two undifferenced files the same number (`cjs_02_foo.md` and `cjs_02_bar.md`). **Do not** reuse a chapter number for a different family (`CJS-1.9` is not `cjs_02_*`). Family `01` is the unique scope/boundary page for that layer — no `cjs_01_*` adopted implementation files. Stable section IDs (**CJS-2.1**, **CJS-1.9**) stay put when a file is renamed.

Gate: `make adopted-implementation-filename-audit` (in `make regression`).

### Pre-release fragment ids (NAV-PRE-RELEASE-FRAGMENT-01)

This corpus is **pre-release**. Keep one current fragment id per heading. When a section is dropped or renumbered, retarget every live citation and delete the old `<a id>` — do not leave redirect or fossil anchors. Dated `archive/` and `evaluation/results/` files remain historical record.

Gate: `make fossil-anchor-audit` (in `make regression`).

### Chart sync on renumbering (VIS-CHART-SYNC-03)

Mermaid chart labels are plain text, so link and anchor audits do not catch a chart that has drifted from the headings it summarizes. Whenever an Article or subarticle is renumbered, renamed, added, moved, split, or removed, check every reader-facing Mermaid chart that lists Articles and update it in the same change:

- **Where the charts live:** the Part overview charts at the top of each Chapter Four file (`core_04.000_rights_part_a.md` through `core_04.015_rights_part_d.md`), the chapter-wide Part map in `core_04.000_rights_part_a.md`, and their copies in `guides/CONCEPTUAL_OVERVIEW.md`. Search for other charts with `grep -rn "Article" --include=*.md` inside ` ```mermaid ` blocks.
- **What to match:** each node's Article number and title, its bullet list against the current subarticle headings, row labels such as `Articles VI–VII`, and Part ranges such as `Articles VI–XIV`.
- **Layout:** when the number of Articles in a Part changes, rebuild the row grid (and any invisible-link chain that positions nodes) rather than just relabeling, so no Article is dropped from the chart.
- **Translations:** localized charts follow the translation re-sync, not the English change.

Gate: manual. Charts must also keep **VIS-CHART-READABILITY-01** and **VIS-CHART-THEME-02**.

### Checking a renumbering against its base (ARTICLE-RENUMBER-CHECK-01)

A move that renumbers or reorders Articles follows [the Article renumbering procedure](project/plans/article_renumbering_procedure.md). Before it is committed, `make article-renumber-check BASE=<commit> MAP=<old=new,…> PART=<Rights file>` must pass. It checks the working tree against the commit the move started from:

- **Permutation:** in every changed file, the count of each Article numeral is an exact permutation of its count at base (ranges expanded).
- **Verbatim blocks:** each moved Article block is unchanged apart from its numbers.
- **Untouched files:** translations and the archive are unchanged, and dated history changes only in link targets, retargeted by heading title.
- **Anchors and companions:** every Article anchor resolves, and no plain-language companion is renamed or renumbered unless it belonged to its Article at base.

Pass a file changed on purpose with `--allow` and name it in the move log.

Gate: by hand during the move, because the check needs the base commit. Its tests run in `make regression` (`make article-renumber-check-test`).

### Chapter Eight process order (CH9-PROCESS-ORDER-01)

**Decision (2026-10-07, before the pre-release announcement).** The sections of system alignment certification are numbered in the order the certification work is done, in six phases (five when first reordered; the Record phase was moved after Decide and an Operate phase added the same day; a third move on 2026-10-08 changed what sits in Frame and Operate). The numbers were moved before the announcement, not after, because once outside readers cite sections, a renumbering costs every citation (NAV-PRE-RELEASE-FRAGMENT-01 forbids redirect anchors, so a later move could not be softened). Only order, labels, and links changed. No obligation was added, dropped, or reworded; a clause-level inventory (`tools/obligation_inventory_diff.py`) shows the same clauses before and after. The work was first one chapter in Parts A, B, and C. Since the final chapter structure (the 492nd move) the three Parts are **Chapter Eight**, **Chapter Nine**, and **Chapter Ten**, and each chapter numbers its sections from §1. Section numbers below are as of 2026-11-14.

| Phase | Sections | Chapter |
|-------|----------|---------|
| I. Frame | §3 System Class Evaluation | Chapter Eight |
| II. Evaluate | **IIa, always:** §4 Whole-System Certification Evaluation (§4.1–§4.5); **IIb, when implicated:** §5 Evaluations Where Implicated (§5.1–§5.3); **IIc, when triggered:** §6 Rights-Floor and Domain Evaluations (§6.1–§6.6) | Chapter Eight |
| III. Review | §2 Forum Process (§2.1 Forum Supervision and Component Roles; §2.2 Supervisory Sequence; §2.3 Contestability Chain; §2.4 Anti-Bypass) | Chapter Nine |
| IV. Decide | §3 Certification Outcomes (§3.1 Go-Live Gate, §3.2 Certification Defects and Correction, §3.3 Remediation Readiness, §3.4 Denial and Revocation, §3.5 Effects of Denial and Revocation) | Chapter Nine |
| V. Record | §2 System Certification Record (§2.1 Minimum Record Contents; §2.2 Transparency and Auditability of the System Certification Record) | Chapter Ten |
| VI. Operate | **VIa, operate and recertify:** §3 Recertification and Reopening (§3.1 Recertification Schedule and the New System Certification Record; §3.2 Reopening Triggers; §3.3 Provisional and Full Certification; §3.4 Non-Evasion) and §4 Challenging a Certification (§4.1 When the Path Opens; §4.2 Contestability Paths); **VIb, standing bridge:** §5 Relationship to Standing | Chapter Ten |

Chapter Eight's §1 Purpose, Role, and Scope and §2 Why System Alignment Certification Exists precede the phases (§2 was added on 2026-11-14, see the four hundred and ninety-ninth move). Chapters Nine and Ten each open with §1 Purpose, Role, and Scope. Institutional alignment certification (Chapters Eleven to Thirteen) follows the same phase order with the same top-level section numbers (§2 to §6 in Chapters Eight and Eleven, §2 and §3 in Chapters Nine and Twelve, §2 to §5 in Chapters Ten and Thirteen); subsections differ. The illustrations in CS-8.320 are numbered by that file's own sections.

### Chapter section 2: why the chapter exists (CHAPTER-S2-WHY-01)

**Decision (custodian, 2026-11-14, asked in session).** Each chapter is moving to a standard first two sections. **§1 Purpose, Role, and Scope** says what the chapter is for, where it sits, and what it covers. **§2** is the detailed explanation of **why the chapter exists**: the question or problem the chapter answers, the reasons for its approach, and how it carries the Aims and the Tetrad legs. A chapter's §2 is named for that job, in the form **Why [the chapter's subject] Exists** (or the same idea in the chapter's own terms), and the work that follows starts at §3. A reader who stops at §2 should know why the chapter is there.

**Where it stands.** Chapter Six §2 *Why the Jobs Are Separated* (with §2.1 *Why Four Seats*), Chapter Eight §2 *Why System Alignment Certification Exists*, and Chapter Eleven §2 *Why Institutional Alignment Certification Exists* follow it. Chapter Eight's and Chapter Eleven's old §1.1 and §1.2 (§1.3 in Chapter Eleven) became §2.1 and §2.2 (§2.3), and Chapters Eight and Eleven keep the same section numbers (their §3 to §6 match). Chapter Four §2 *The Rights Floor and Its Duties* and Chapter Three §2 are not yet named in this form. This paragraph records the state on 2026-11-14. **Update 2026-11-20 (823rd and 832nd moves):** every chapter lead file except Chapter Two (principle text) and every subcore file now has a §2 *Why …* with a **Grounded in:** list, and `make chapter-s2-why-audit` enforces the heading and the list (blocking, part of `make regression` and `make preflight`). The Preamble is not a chapter and is out of scope.

**Grounded-in list (custodian, 2026-11-19, asked in session).** A chapter's §2 states its grounding in a visible **Grounded in:** block, not in prose. The block is a bulleted list with two groups, each item on its own line with its link: **Chapter Two principles:** (the Chapter Two sections the chapter serves) and **Chapter Four Articles:** (the Articles it carries). The run-in label `**Grounded in:**` stands on its own line and ends in `:`, as **MD-LIST-INTRO-01** requires. The upstream principles and Articles move out of the chapter's Trace widget into this block; the downstream and read-with lists stay in the widget. This applies to every chapter as its §2 is brought to the standard. First used in the Public Finance Office and Public Information Office drafts in `project/plans/`. No audit enforces it yet; the planned section-2 audit in TODO.md should check the bulleted form.

**Historical moves 1–243:** The original change records are preserved in [archive/DOC_ARCHITECTURE_MOVES_001-243_ARCHIVED_2026-11-03.md](archive/DOC_ARCHITECTURE_MOVES_001-243_ARCHIVED_2026-11-03.md). The current phase order is summarized above; moves 244–369 are in [archive/DOC_ARCHITECTURE_MOVES_244-369_ARCHIVED_2026-11-08.md](archive/DOC_ARCHITECTURE_MOVES_244-369_ARCHIVED_2026-11-08.md); moves from 370 onward remain below, in section 12.

### Adopted implementation subfile anatomy (NAV-IMPL-SUBFILE-01)

Every substantive `CJS` / `CS` / `CI` / `CF` subfile opens the way a numbered `core_*` file does, so a reader arriving from a citation lands on a title and a sentence rather than on collapsed routing widgets.

**Visible stack (in this order):**

1. `<a id="xx-n"></a>` and an `#` H1 carrying the stable family ID and a title — `# CF-13: Forum continuity`.
2. Collapsed **Corpus placement** widget: layer, binding status, and where to start reading.
3. One-line **owner sentence** in operative position — `This file is the forum implementation home for **CF-13**.`
4. One file-level collapsed **Trace**, then **Definitions (O · M · A · C)** where the file invokes Chapter Three terms.
5. One-line `*In plain terms:*` gloss for the file.
6. `##` sections, each with an `<a id="...">` anchor, then its own `*In plain terms:*` gloss before the operative prose.

**Section-level widgets are the exception, not the default.** A section-level **Trace** survives only where it carries routing that cannot be derived from the file-level block — chiefly a `Topic routing (primary owner):` bullet that `make router-bidirectional-audit` requires inside the owning section slice. A section-level **DAC** survives only where that section invokes Chapter Three terms beyond the file-level set. Three line shapes are prohibited outright, because they state nothing a reader could not already see:

- `- Downstream: this section's local operational requirements for **X**.` where `X` is the enclosing section;
- `- Read with: **X**.` naming only the enclosing section;
- an `- Upstream:` line byte-identical to the file-level Trace.

**Owner sentence rules (2026-10-20).**

- Registry annexes (`cf_00`, `ci_00`, `cs_00`, `cjs_00`) carry the same sentence for their `-0` family. It sits after the file-top widgets, because the widget-top audit does not allow operative prose before them.
- Part files use the same opener: `This file is the systems implementation home for **CS-2** (*…*), **Part A**. It owns **…**.`
- When one family number spans several files, each file says which part it holds and points to the others: CJS-1 across `cjs_01`, `cjs_04`, `cjs_05`, and `cjs_06`; CJS-3 between the hub and the operations files; CJS-3.3 between `cjs_03o` and `cjs_03u`.
- The names in the sentence are the heading names. A sentence that names an ID the file does not hold, or gives it another section's name, is a defect. CJS-1.7 and CJS-1.9 carried another section's name in 11 places and were corrected.
- A cited ID must carry its name (**CORPUS-REF-NAME-01**), so the sentence points at files, or names each section in full, and does not use bare ID ranges.
- A file that is reader guidance only says so in its opening sentence (`cjs_reader_guide.md` does).

**Gate (2026-10-20):** `make owner-line-audit` also reads every CJS, CS, CI, and CF subfile: the visible sentence comes before the first `##` heading, its layer word and ID prefix match the folder, every ID in its first sentence is a heading ID in the same file, and no two files claim the same ID and Part letter. `cjs_reader_guide.md` and `cf_14.475_sentience_status_record.md` are the two listed exceptions (`IMPL_EXEMPT`), each with the sentence it must keep.

**Heading grammar is one language.** CI, CF, CJS, and CS family files all use `## XXII-n.m Title` (example: `## CS-7.3 Mandatory validation record`). Cite that ID as **CS-7.3**, not **CS-7 §3**. CS files keep the older `<a id="1-purpose-and-role">` slugs as compatibility aliases beside the `cs-n-m-…` ids.

**Heading depth carries no meaning.** Markdown slugs derive from heading text, not depth, so promoting `### CF-13.1 Rights-Floor continuity rule` to `##` leaves `#cf-121-rights-floor-continuity-rule` unchanged and breaks no inbound reference. Prefer an explicit `<a id="...">` above the heading so the link survives a later rewording; `make architecture-index` regenerates the stable-ID index from these.

**Domain-interface local-duty pattern (CI-16–CI-25).** Domain CI files do not restate CJS-3, Chapter Three, or Chapter Four floors as if they originated here. After the file gloss they use:

1. **Quick orientation** — short bullets for what this file is for.
2. *Shared rules live elsewhere.* — pointers only (CJS-3 clusters, Chapter Three terms, Chapter Four articles, sibling CI machinery).
3. **Apply** / a **local owner-duty map** — what this institution must name, file, and maintain.

CS-5–CS-14 and CF specialist / continuity files use a lighter version of the same split: one purpose sentence, then what this file adds versus what it cites.

**Reference shapes:** [CI-16](z_corpus_institutions/ci_04.220_neurodiversity_disability_justice_trauma_informed_participation.md) for the domain local-duty pattern; [CS-2 Part A](z_corpus_systems/cs_04.305_information_types_and_handling.md) for numbered sections with anchors; [CS-4](z_corpus_systems/cs_19.305_critical_system_stewardship.md) and [CS-9](z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md) for files rebuilt from unstructured prose.

**Supporting tools** (one-shot migration helpers, not gates): `tools/prune_adopted_implementation_scaffolding.py`, `tools/promote_cs_topic_labels.py`, `tools/add_section_anchors.py`, `tools/collapse_pronoun_chains.py`, `tools/debold_shouting_prose.py`, `tools/insert_section_glosses.py`. Wording changes to operative text are gated on `tools/obligation_inventory_diff.py` (`make obligation-snapshot` before, `make obligation-diff` after).

<a id="plain-language-vocabulary-guardrails"></a>
### Plain-Language Vocabulary Guardrails

Capitalize **Constitutional Tetrad**, **Two Constitutional Aims**, **Flourishing**, **Continuity** (constitutional aim sense), **material stake**, **Wellbeing**, **Safety**, **Truth**, **Rights Floor**, **Foundational Rights**, **Constitutional Contract Layer**, and **Stakeholder System Participation** when they name constitutional layers. Do not use `cure` (or `cured`, `uncured`, `curing`, `curable`) anywhere in the binding corpus: prefer **resolve**, **resolved**, or **resolution** for the clock and deadline sense, and **fix**, **correct**, or **settle** for the remedy sense (`make lexical-vocabulary-audit`, rule `avoid-cure-family`). Avoid bare **drift** for stewardship, governance, incentive, or alignment divergence — prefer **misalignment** or **constitutional misalignment**; retain **anti-drift**, **classification drift**, **version drift**, and other established custody or certification compounds. Forum/standing boundary gloss: a **filed case** is not standing by itself — prefer **case** over **claim** in that contrast. Names for the scope instruments: (1) Chapter Three **System Charter** — published scope instrument of one system ([z_subcore_definitions/systems_institutions_charters.md#defc-s911-system-charter](z_subcore_definitions/systems_institutions_charters.md#defc-s911-system-charter)); (2) Chapter Three **Institutional Charter** — published scope instrument of an institution that runs more than one system, holding their System Charters and the reason it runs them ([z_subcore_definitions/systems_institutions_charters.md#defc-s96-institutional-charter](z_subcore_definitions/systems_institutions_charters.md#defc-s96-institutional-charter)); (3) Chapter Three **Constitutional Charter** — polity-authorization instrument, as in the Chapter Fifteen **treaty, compact, or Constitutional Charter** family ([z_subcore_definitions/systems_institutions_charters.md#defc-s94-constitutional-charter](z_subcore_definitions/systems_institutions_charters.md#defc-s94-constitutional-charter)); (4) verb forms such as **hold a charter over** / legacy **supervise, charter, or …** — authorizing control. Do not use a bare Charter for any of the three instruments: name which one. Do not use a bare charter for the Constitution or Corpus itself. Prefer **Preamble** over **Chapter Zero** / **Chapter 00** when naming [`core_00.000_preamble.md`](core_00.000_preamble.md). Avoid bare **pathway** / **pathways** in every sense — each use must say which kind of pathway it is. In the standing/privilege sense prefer **named pathway**, **named privilege pathway**, or a type prefix from Chapter Twelve §5.2 (`trust`, `role`, `authority`, `credit`, `oversight`, `recognition`, `stewardship`, `governance-voting`, `stakeholder-participation`); for process routes prefer **challenge**, **review**, **appeal**, **remedy**, **redress**, **contest**, **dispute-resolution**, **participation**, or **self-service** pathways; for causal analysis prefer **causal**, **harm**, **risk**, or **interaction** pathways. Generic adjectives (*accessible*, *independent*, *credible*, *paper*) and determiners do not qualify; `pathway-…` prefix compounds (`pathway-specific`, `pathway-scoped`) take the qualifier too (`named-pathway-specific`). Enforced by `avoid-bare-pathway` in `tools/lexical_vocabulary_audit.py`. Do **not** invent **clearance pathway** or **lock pathway** as house terms (clearance and locks open or close a named pathway). Avoid **named-pathway result**: state whether a **specific role, authority, or access** is open, limited, or blocked, and name the **verified reason**. Leave already-qualified families alone: **Capture of Resolution Pathways**; challenge / review / appeal / remedy / redress / contest pathways; restorative / restoration pathways; causal or system compounds (`harm pathway`, `reward pathway`, and similar); and established titles such as **Role-Depth and Material-Responsibility Pathways**. **Governance layers:** name **Constitutional Contract Layer** (who may govern, by what **legitimacy mechanism**, on what durable terms) vs **Stakeholder System Participation** (voice inside already-authorized systems). Canonical split: [Preamble §3.2](core_00.000_preamble.md#32-governance-layers). Avoid **stakeholder governance**, **constitutional governance** as layer labels, **governance layer mechanism**, and **stakeholder-layer**. Keep finding-profile codes **CCL** / **SSP** / **INT** as audit shorthand; keep **governance-layer discipline** as the Preamble §3.2 nickname. Full tables: [tools/architecture/lexical_guardrails.json](tools/architecture/lexical_guardrails.json). Forum vocabulary: [.cursor/rules/sentient-constitution.mdc](.cursor/rules/sentient-constitution.mdc). Reader briefs in [`implementation/adoption/easy_entry/`](implementation/adoption/easy_entry) have a **scoped** jargon list (`easy_entry_jargon` in that JSON; `make easy-entry-jargon-audit`); do not import those terms into the global vocabulary table.

### Time-window names (TIME-NAME-01)

A time window is named by its kind of time. The last word of the name says which kind.

| Last word | Kind of time | Current names |
|---|---|---|
| **window** | Time allowed to act, counted from a trigger | response window, resolution window, restore-challenge window, prompt-review window, containment window, correction window, notice window, declaration window, transition window, tier window, host replacement window |
| **target** | A non-binding stage goal inside a window | stage target, intake target |
| **bound** | The longest a measure may last; it lapses on its own | tier outer bound, hold lapse date |
| **term** | The fixed life of an order, office, or grant | order term |
| **interval** | The length between recurring checks | certification interval, provisional interval |
| **period** | Time during which a rule applies or something is watched | cooling-off period, watch period, retention period |
| **span** | The time a record covers | record span |

Rules:

- **Clock is not a name.** Use it only in plain idiom ("the applicable clock", "published clocks") and for how a window runs (starts, keeps running, stalls). The retired names are tier clock, response clock, restore-challenge clock, transition clock, recertification clock, and resolution clock.
- **Cadence is not a length.** *Review cadence* stays as the name of the Chapter Fourteen rule that sets the intervals. The lengths are the certification interval, the provisional interval, the audit midpoint, and the audit advance allowance.
- **"Response window" means the Chartered Party's window to answer only** (Chapter Five §1.6 and §7; CI-14.3). It takes the length of the matching tier's intake target, and the **resolution window** takes the matching tier's outer bound. Neither is the time to begin review of a hold or an order (the **prompt-review window**) or the time to finish a matter (the **tier window**: a tier's stage targets and its outer bound together).
- **Promptly is not a length.** Where owner text says promptly and names no window, it states a duty of diligence. It implies no tier, level, or window, and it does not excuse delay. It is the sibling of "Cadence is not a length". The three uses that stay open on purpose are the Article V Timeliness aim, the Chapter Ten Diligence credit, and the Chapter Thirteen Part A good-faith drafting carve-out; the TIME-REF-01 registry lists the first and the last in `qualitative_on_purpose`, each with its reason.
- **Prompt review is a window.** Where text requires a measure, order, hold, stay, or interim decision to be reviewed promptly, the time to begin review is the **prompt-review window**: the intake-target length of the matching tier, counted as a compliance line (Chapter Fourteen §7 *Prompt review*). Prompt intake and preservation mean the intake target. Prompt notice means notice with the measure or inside the restore-challenge window.
- **"Reasonable" periods are the Tier B outer bound.** Where owner text asks for a "reasonable" period or timeframe (Articles II-E and XXI-C, CS-3, CS-4, CS-5, CS-9), it means 14 days, the Tier B outer bound (the forum response time for a Tier B matter), whatever class or tier applies. It is a ceiling, and no new window name is created.
- **Never use the word `cure`.** The 30-day window is the resolution window (see Plain-Language Vocabulary Guardrails).
- **Stage targets are not compliance lines.** The tier outer bound is. A stage that runs past its target is not itself non-compliant (Chapter Fourteen §7).
- **Units.** Calendar days unless the text says otherwise. A week is seven days. No business days.
- **Dated move logs keep the wording they used.** The audit skips this file.

The list of names and their owners is [CJS-0.4](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cjs-0105-4-time-window-names). It is non-operative and carries no lengths, so the owner files stay the only clock table. This rule governs wording only.

### Names for bodies that verify, hold, and file (TERM-BODY-01)

A body is named by the job it does on an act, and the last word of the name says which job.

| Last word | Job | Current names |
|---|---|---|
| **authority** | Verifies, authorizes, or decides a question for others, and gives reasons | record-opening authority, Backup Record Authority, restricted information authority, verifying authority, records-recognition authority |
| **custodian** | Enters, holds, and versions a record; never verifies it | record custodian |
| **registrar** | Takes in a filing or result, checks that it is whole, gives a receipt, and keeps the register; decides nothing and grants no permission | Institutional registrar, local registrar, Integrity registrar |

Rules:

- **Vehicle is not a name.** The corpus never defined it. Say what is meant: an *entity* for a successor, controlled, or nominee- or shell-held entity, or that a sentient *used an institution to carry out a violation*. The word is banned in the binding text, the implementation files, the guides, and the front doors (`make lexical-vocabulary-audit`, rule `avoid-vehicle`); the literal sense (*hazardous materials and vehicles*, *motor vehicle*) is allowed.
- **Verifier is not a name.** A body or sentient in the verify-or-authorize seat is a *verifying authority*. The word is banned in the binding text, the implementation files, the guides, and the front doors (`make lexical-vocabulary-audit`, rule `avoid-verifier`). The contributor role *Register verifier* in CONTRIBUTING.md is a project role and keeps its name.
- **Bullet is formatting, not substance (BULLET-WORD-01).** Constitutional text never calls a rule a *bullet*. Name the thing itself: the rule, condition, provision, or list (*this provision*, *the next provision*, *the Best-interest standard provision*, *operative paragraphs and lists*). The word is banned in the numbered `core_*` and `subcore_*` files and the `corpus_*` implementation files (`make lexical-vocabulary-audit`, rule `avoid-bullet`); tooling, guides, AGENTS.md, and this file use it for markdown and keep it.
- **Salience is jargon.** Do not use *salience* or *salient*, alone or in a compound such as *high-salience*. Say what is meant: *important*, *serious*, *high risk*, or *needs special care*. For what a system makes sentients notice, say *attention*. The word is banned in the binding text, the implementation files, the guides, and the front doors (`make lexical-vocabulary-audit`, rule `avoid-salience-family`).
- **Disparate impact is jargon.** Do not use the phrase, with or without a hyphen. Say *unequal impact*, or say what happens: a rule keeps hitting one group harder than others. The defined term is *Protected Characteristic Proxying and Unequal Impact*. The phrase is banned in the binding text, the implementation files, the guides, and the front doors (`make lexical-vocabulary-audit`, rule `avoid-disparate-impact`).
- **American spelling by default (SPELLING-US-01).** New and rewritten English text uses American spelling (*license*, *behavior*, *organization*, *defense*, *center*, *judgment*). Quoted titles, names, and text quoted from outside sources keep their own spelling. Older British spellings already in the corpus are not swept automatically; change them when the surrounding text is edited, or in a sweep the custodian asks for. Translations are out of scope. `make spelling-us-audit` (`tools/spelling_us_audit.py`) fails on a spelling a sweep has removed, such as *licence*, *centre*, *defence* or *labour* (add a word to its `BLOCKED` list after a sweep), and counts older British spellings without failing. A line that quotes an outside name in its own spelling can carry `<!-- spelling-us: keep -->`.
- **Three or more cross-references make a list (REF-DENSITY-01, blocking with a shrink-only baseline).** A sentence that names three or more other parts of the corpus inline puts them in a list, or in sub-items, after a lead-in that ends with a colon. Each item holds one reference. A reference is an Article cite (with its title gloss, and "Article VII-A / VII-B" counts as one cite), a Chapter or Subcore section cite (Chapter Two §7.1, Subcore 10-D §3.2), a corpus ID (CI-4.240, CS-8.305, CJS-3.140, CF-16.415), or a link to a corpus file whose text is a cite or a title in italics or bold. A subcore file's bare cite of itself is not counted. The audit also flags two titled references joined by a slash (**Article XVI-E** (*…*) / **Article XVI-F** (*…*)), even though they are only two: put them in a short list and say "and" or "or". A slash between two bare labels ("Article VII-A / VII-B") and two singular titled references joined by "and" ("Article X (*…*) and Article Y (*…*)") are not flagged. The audit also flags an Article range in running text, outside brackets, followed by an inline list of three or more items, and a plural "Articles" with two titled cites where the second is a bare numeral ("Articles XIII-B (*…*) and XIII-C (*…*)"). Two adjacent sentences on one line, each with at least one reference, that hold three or more distinct references between them are also flagged, once per line ("… are in **Article XIII-A**. **Article XIII-C** states …, and **Article XIII-D** states …"; since move 1276): splitting a crowded sentence in two does not make it easier to follow. A plain glossary link on a word in running text does not count, and neither does a link to an outside site. Headings, tables, code, the Trace and Definitions widgets, and the Upstream, Downstream, Read with, Cluster component and Topic-group home pointer lines are not read. Where a sentence reads better inline, the line may carry `<!-- ref-density: inline -->`. `make reference-density-audit` (`tools/reference_density_audit.py`) is part of `make regression`, so preflight runs it (since move 1271). Findings that existed when it became blocking sit in a shrink-only baseline, `tools/architecture/baselines/reference_density.json` (AUDIT-SCOPE-01): a new or rewritten crowded sentence fails, and so does a baseline entry whose sentence has been fixed, until `--write-baseline` drops it. Never add entries by hand. `--ignore-baseline` lists the whole backlog, `--report` counts findings per file, `--advisory` reports without failing, and `--strict` ignores the baseline. Chapter Four has no baselined findings. Its unit tests (`make reference-density-audit-test`), including one that the baseline can only shrink, are in the gate.
- **Long lists get group headings (STRUCTURE-DENSITY-01, advisory).** An unbroken list of eight or more top-level list items (labeled or unlabeled), or of five or more with twenty-five or more list items counting sub-items, should be grouped under a few bold labels or category bullets with nested sub-items. A top-level list item, or a sub-item at any depth, whose own text is more than 120 words should be broken up. A heading, a bold group label or other unindented text ends a list. Code, tables and the Trace and Definitions widgets are not read, and `<!-- structure-density: keep -->` opts out a list (on its first item), a top-level item or a sub-item. `make structure-density-audit` (`tools/structure_density_audit.py`) prints each finding and exits 0. It runs in the gate with its unit tests (`make structure-density-audit-test`) but cannot fail it, and `make audit-report` shows its counts under "Advisory".
- **Office is a unit or a post, not a job.** Use *office* for a unit inside a body or the holder of a post (office-holder, an office in the Material Control Line, the offices a Charter Role Map places). Do not use it as the name of a body that verifies or decides; say *authority*. This is not machine-checked, because the word has many legitimate uses.
- **Authority is also power.** "Published authority to rely on the record" and "governing authority" use the word for power. When one sentence needs both, call the body a *body* and keep *authority* for the role or the power: an independent institution with published authority to rely on the record acts as the verifying authority.
- **A registrar stays a registrar, and a custodian stays a custodian.** A registrar is a clerk by design (CF-5.5, CF-5.6) and is not renamed an authority.

### Audit registry and report (AUDIT-REGISTRY-01)

`make regression` is the gate. It is one flat list, and each target prints its own command and directory lines. `make audit-report` runs the same targets quietly and prints one row per category, then expands only the targets that failed (the failing lines, the lines under them, and the command to re-run). On a green run the whole report is a dozen lines.

Before running audits, the report refreshes the five AI corpus indexes whenever `ai-manifest-validate` is selected. All candidate outputs are generated and validated first; only missing, invalid, or stale files are replaced, ignoring generation timestamps. Refresh finishes before parallel checks begin, and a refresh failure stops the run. `--list` and `--check-registry` do not refresh anything. Use `--no-refresh` to audit the existing indexes without updating them; direct `make regression` and `make ai-manifest-validate` retain their check-only behavior. Refreshed indexes should be committed with their source changes.

| Command | What it does |
|---|---|
| `make audit-report` | The `make regression` targets, grouped by category, four at a time |
| `make preflight` | Fast read-only pass before a commit (PREFLIGHT-01): the gate audits without the unit tests of the audit scripts and without targets that write files, failures only, and no refresh of the AI indexes (a stale index is reported, not rewritten). About a minute, against about a minute and a half for the full report. Equivalent to `python3 tools/audit_report.py --root . --preflight` |
| `make audit-report-all` | Also the audits outside the gate (translations, readability, generated-file checks, and others). A failure outside the gate is marked `*` and does not change the exit status |
| `python3 tools/audit_report.py --root . --category links,ch5` | Only those categories. Also `--only-failing`, `--json`, `--slowest N`, `--jobs N`, `--list` (categories and targets, nothing run), `--strict` |
| `make audit-registry-check` | Fails when an audit target has no registry entry, an entry has no target, or a category is unknown. It is part of `make regression` |

The registry (`tools/architecture/audit_registry.json`) gives every audit-like target (a name with audit, check, validate, or freshness, a name ending in -test, and everything in `make regression`) three fields:

- **category**, one of the eleven below;
- **run**: `auto`, or `never` for a target that writes a report or evidence file instead of passing or failing;
- **writes**: `true` when the target changes files while it runs. Those targets run one at a time, after the read-only targets. Today they are the alignment and relocation audits and `todo-close-check`, which write dated files under `evidence/` on every run.

| Category id | What belongs there |
|---|---|
| `hygiene` | Root layout, file size, conflict markers, copy-suffixed files, front doors, the TODO close check, this registry |
| `links` | Reference integrity, fragments, anchors, section labels, cite names, link audits, routers |
| `layout` | Markdown structure: widgets, footers, headings, implementation-file anatomy, family maps, `doc_architecture` sections |
| `ch5` | Chapter Three definitions and measurements |
| `vocab` | Lexical guardrails, plain language, jargon, readability, prose continuity |
| `time` | TIME-REF-01 and TIME-LOCK-01 |
| `alignment` | Cross-chapter alignment, steward-door lockstep, cluster order, relocation, owner discipline |
| `records` | The scenario catalog and the record validators |
| `generated` | Manifests, indexes, the plain-terms edition, boundary chunks, print pack, pages site, and their freshness checks |
| `translations` | The translation audits (outside the gate while translations are paused) |
| `tests` | Unit tests of the audit scripts |

Rules:

- **Register in the same change.** A new audit target is added to the registry with its category when it is added to the Makefile. `make audit-registry-check` is the reminder.
- **Report, do not duplicate.** The report script runs `make <target>`. It holds no audit logic of its own, so a target passes or fails the same way under `make regression` and under `make audit-report`.
- **Measure `writes`; do not guess.** Run the target and see whether any file changed (ignoring `.DS_Store`).

### Automatic audit repairs (AUDIT-AUTOFIX-01)

Steward decision, 2026-10-20: formatting, lexical, and citation findings are **auto-fixable**. An agent that encounters them repairs the source and reruns the audits without asking for individual sign-off. This applies to numbered core files as well as maintained implementation and support text, provided the repair preserves meaning. It is an agent workflow; it does not imply that each audit script implements `--fix`.

| Finding class | Authorized repairs |
|---|---|
| Formatting | Markdown layout, list indentation, spacing, widgets, repeated heading labels, and section lead-ins. Recast existing text as prose where needed while preserving each condition and its scope. |
| Lexical | Apply the established preferred term, casing, or fully qualified name using the definition and local context. |
| Citations | Restore canonical file, fragment, section title, number, and label when the intended source is unambiguous. |
| Related source-backed clarification | Name an existing time bound or tier explicitly when the governing source already supplies it; preserve its length, trigger, and effect. |

Repair findings, rerun affected audits, inspect the diff, regenerate affected generated files, and run `make audit-report` before declaring completion. If a repair introduces another mechanical finding, repair that too and rerun the affected audit. Report any remaining failure accurately; a repair authorization is not a waiver of the gate.

Do not weaken an audit, alter its baseline, or add an exemption to hide a finding. A target's category alone does not authorize changing constitutional meaning. If the intended source or replacement is ambiguous, or the repair would change a duty, authority, threshold, clock, or applicability, complete the independent repairs and present the specific substantive choice. Existing translation restrictions remain in force; English audit cleanup does not authorize translation edits, sync, or commits. Commit and push authorization is unchanged.

### Audit scope (AUDIT-SCOPE-01)

Custodian decision, 2026-10-30, extended 2026-10-31: **every audit runs against the entire corpus at a minimum, structural audits included.** A rule is not limited to the chapter or file where its concern first appeared. When a new rule is added it covers all scanned files from the start, and the existing wording is brought into line in the same sitting.

- **No file lists in a rule.** A lexical rule does not carry an allowlist of files. Where the corpus holds a legitimate use, the rule is taught to recognize it (a verb sense, a defined term, an ordinary degree sense, the Chapter Three entry opener) and the real uses are reworded. Recognize a use by its content, not by its file name.
- **Hand-kept lists follow the files.** `CORE_FILES`, `CH5_ALL`, the reading chain in `tools/footer_audit.py`, and the Chapter Four file set are each checked against the files on disk, so a new file cannot slip out of every audit.
- **No changed-only gate.** A gate recipe never uses `--changed-only`; that flag is for pre-commit use. A finding that predates a widening may go into a shrink-only baseline (`tools/architecture/baselines/`, helper `tools/audit_baseline.py`; both baselines are empty today): a finding not in the baseline fails, and a baseline entry whose problem is fixed fails until it is deleted. A baseline is a backlog listed in the move log, never grown by hand, and emptied as soon as the repairs are made.
- **Every audit declares its scope.** `tools/architecture/audit_scope_registry.json` gives each audit one scope: `corpus` (reads every corpus file), `corpus-except` (names the files it skips and why), `format-owned` (a format that exists only in the named files), `generator` (freshness of a generated file), or `not-file-based`. `make audit-scope-check` is the gate: the registry is complete, the file lists match the disk, and no recipe is changed-only. `make audit-scope-probe` runs every audit under a file-open hook and fails when one reads less than it declares. It is slow and sits outside the gate.
- **Exemptions are narrow.** The blanket exemption is `doc_architecture.md`, whose dated move log keeps the wording each move used, plus the paths each audit already excludes by design (translation drafts, dated records, `archive/`). A new `corpus-except` or `format-owned` entry is a custodian decision recorded here.
- **Reword, do not weaken.** When widening finds uses of a banned or restricted word, the agent rewords them under AUDIT-AUTOFIX-01 and does not delete the rule or its tests.

### Pending tests (PENDING-TESTS-01)

Custodian decision, 2026-12-15: **a form or template the custodian marks as waiting for testing stays visible in the audit report until it is tested.**

- **The ledger:** `tools/architecture/pending_tests.json` lists each file marked as waiting for testing and each form in it (each `## <ID> §N` section), with status `pending` or `tested`.
- **The mark in the file:** a listed file carries a **Testing status:** line in its placement block saying it is waiting for testing.
- **The audit:** `make pending-tests-audit` (category *Pending tests* in `make audit-report`) prints one advisory line per pending form and does not fail on pending forms. It fails when the ledger and the files disagree: a marked file that is not in the ledger, a listed file without the mark, a section missing from the ledger, a listed section missing from the file, or a name that differs.
- **Closing a test:** when a form has been tested, set its status to `tested` with the date and a pointer to the evidence. When every form in a file is tested, remove the file entry and the status line together, in one move.

Gate: `make pending-tests-audit` and `make pending-tests-audit-test` run in `make regression`.

### Edit the document live (EDIT-LIVE-01)

Custodian decision, 2026-10-26: **until the announcement, edits are made live in the document.** When the custodian asks an agent to rewrite, reword, clarify, insert, or fix corpus text, the agent makes the edit in the file in the same reply, in its own clone or worktree and never in the custodian's checkout (GIT-LOCAL-SYNC-01), and shows what changed. It does not present a draft and wait for a second request to insert it.

- **Questions are not edit requests.** A question about what a sentence means is answered in the reply and the file is left alone. If the answer suggests a rewrite, the agent may offer it and insert it on request.
- **Meaning choices are presented.** If the edit would change a duty, authority, threshold, clock, or scope, or there is more than one source-backed way to say it, the agent presents that choice and makes the independent edits. This is the same line AUDIT-AUTOFIX-01 draws.
- **Translations are excluded.** The *Translation* standing decisions in [project/MEMLOG.md](project/MEMLOG.md) still govern.
- **Committed, logged, audited.** The edit is committed and pushed to `work` right away, without waiting to be asked; only merging into `main` waits for the custodian (GIT-PUSH-CL-01; custodian decision, 2026-12-23). It is logged under MOVE-LOG-AUTO-01, and the affected audits and `make audit-report` are run before the agent reports completion.
- **Ends at the announcement.** After the announcement the `CONTRIBUTING.md` lanes apply, and this rule is reviewed then.

### Consistency check before editing (CONSISTENCY-CHECK-01)

Custodian decision, 2026-12-11: **before the custodian edits a corpus file, an agent runs a consistency check on it.** The pre-announcement pass over every `subcore_*` file uses it first, and it serves for any file the custodian asks about later. The agent stays one file ahead of the custodian, so the next report is ready when the custodian moves on, and keeps the status of each file in a tracker (for the subcore pass, [`project/reviews/subcore_consistency_tracker.md`](project/reviews/subcore_consistency_tracker.md): Not checked, Checked, Custodian editing, Done).

**What the check compares the file against:**

- **The core:** the file's own chapter, its entry in the [Chapter One owner register](core_01.000_constitutional_map.md#6-principles-definitions-and-rights), and every core provision it cites or restates. A restatement must match the core and may not narrow it.
- **Its own chapter's subcore and the rest of the subcore:** ownership lines (no two files claiming the same rule, and no circular "see the other file"), cross-references, shared terms, and parallel files (a Chapter Nine certification file is read against its Chapter Eight twin).
- **The implementation corpora** (CJS, CS, CI, CF) that cite the file: they apply it and do not redefine it.
- **House style:**
  - the file-top placement block names the chapter as **Upstream:** and gives **Downstream:** links;
  - a subcore file follows the core file layout (placement block, §1 *Purpose, Role, and Scope*, a *Why* section, plain-terms lines, Trace blocks, previous and next links), with one difference: it calls itself "this Subcore", never "this chapter", and its §1 labels are **Purpose:**, **Role:**, and **Subcore scope:** where a core chapter has **Chapter scope:**. "Chapter" means a numbered core chapter only, so a cite that begins "Chapter Ten" always lands on core text and one that begins "Subcore 8-E" on subcore text;
  - each section has an *In plain terms* line and its Trace block, links use canonical anchors, and cites name the current home and section title.
  - the binding layers are named in plain words, **the core** and **the subcore**, not by file pattern ([CORE-NAME-01](#editorial-rule-registry)).

**Five layout fixes made in every checked file:**

- **Long lists, heavy bullets, overlong prose, and inline lists are fixed (LONG-LIST-01, STRUCTURE-DENSITY-01).** Run `LONG_LIST_FOCUS=<file> make long-bullet-list-audit` and `python3 tools/structure_density_audit.py --root . --paths <file>`. Group every flat list of 5+ sibling items (`MANY = 5`), split any bullet over 70 words (`WORDS = 70`) into subbullets (such as `May:` / `Must not:`), break any operational prose paragraph over 100 words (`PROSE_WORDS = 100`) or stating 3+ distinct requirements/fields into bullets, and break any bullet or prose line packing 3+ semicolons / 4+ inline clauses (`SEMICOLONS = 3`) — plus comma-packed enumerations in opening paragraphs and `Held by, for example:` blocks — into bullets or sub-items until the focused audits pass.
- **Sections that hold several topics are split (SECTION-SPLIT-01).** Run `SECTION_SPLIT_FOCUS=<file> make section-split-audit-list` first and report every section it lists, with the subsections proposed for each. It lists older cases in the baseline too, which `make section-split-audit` passes silently, so a passing audit does not mean there is nothing to split (move 2539).
- **Sub-bullets complete the line above them.** Read each sub-list with its lead-in as one sentence. Where a sub-item does not follow from its lead-in, such as two references under a rule about disputes, rewrite the lead-in or move the sub-item into its own sentence. No audit checks this, so look for it by reading (move 2539).
- **Buried topic paragraphs are promoted.** Where a section's or list's main statement sits inside a list item, or a list ends with an item that states the rule for the whole list, that statement moves into the opening paragraph and the list keeps only real siblings. This extends [ART-TOPIC-PARA-01](#article-topic-paragraphs-art-topic-para-01) from Chapter Four Articles to every file the check covers.
- **Implementation pointers are relocated (NAV-IMPL-WIDGET-01, NAV-IMPL-PROSE-01).** A pointer to a CI, CS, CJS, or CF file that sits in body text, a plain-terms line, or a Trace line, and only says where detail lives, moves to the unit's `Implementation:` line or *Implementation (non-operative)* widget: register the owner for the unit in `tools/architecture/implementation_map.json`, run `python3 tools/implementation_widget_audit.py --root . --write`, and drop or reword the pointer. A widget row that does not belong to its unit moves to the unit it serves. A sentence that states custody, routing, or a duty about the file stays in the body. Look for these by reading, because `make implementation-prose-audit` does not read plain-terms or Trace lines.

All five are layout only and change no meaning. They go in with the file's other cleanup.

**Entry template for Chapter Three definition entries.** Custodian decision, 2026-12-11, after the Subcore 3-M pilot: when the check reaches a band, apex, or home file, each entry's labeled lines follow one shape, so a reader finds the same thing in the same place.

- **In scope:**
  - **Covers** says what the term reaches; it may end with an "It includes:" or "It governs:" list.
  - **Rule** says what must hold; it may hold labeled sub-items.
  - **Not a defense** lists the descriptions or excuses that do not excuse an act, where the entry has one. A separate **Excludes** label is dropped, because Out of scope does that job.
- **Out of scope:** one sub-item per exclusion, opened with a sentence such as "this entry does not govern:".
- **Measures and failures:**
  - the measurement family goes on the label line, with each question as its own sub-item;
  - failure items are sub-items, grouped under category labels when there are more than four.
- **Trace and implementation:**
  - Trace gives one link per sub-item, grouped by kind;
  - CS, CI, CJS, and CF owners go in the Implementation line or widget, not in the entry text.
- **Labels and length:** variant labels become the standard ones, and each bullet stays under about 350 characters.
- **Plain wording:** write for an average reader. Avoid jargon such as "framing" or "leaf" and bare corpus abbreviations; say what happens and who does it, and prefer a short list with a lead-in sentence to a long semicolon chain.

**Plain-wording pre-pass.** Custodian decision, 2026-12-12, from the requests the custodian made most often during the Subcore 3-M line-by-line pass. Before the custodian reads a file, the agent applies these fixes and lists them in the report, so the custodian's pass is mostly approval:

- **Split packed bullets.** Every bullet the focused long-list audit marks as HEAVY-BULLET (over about 350 visible characters) or INLINE-LIST (several items run together with semicolons or commas) becomes a lead-in and labeled sub-items, one item per line.
- **Say it, don't name it.** Rewrite in plain words wherever the text:
  - gives a count without the items ("all five required elements"): name them;
  - cites a rule by name in place of what the rule says ("under the weight-limit rules"): say what it requires, then link it;
  - uses compressed shorthand ("inverts supremacy ordering", "higher kinds", "a kind label", "defaulting to compliant status"): say what happens and who does it, with an example where it helps.
- **One name per thing.** Use the project's chosen term everywhere: **stewards**, not "agents", for those who run or govern systems; **the core** and **the subcore** ([CORE-NAME-01](#editorial-rule-registry)); **system class** or **institution class**, never a bare "class". When the custodian picks a new term, sweep the whole corpus in one move rather than file by file.
- **Link and complete.** Link every chapter, section, or subcore named in running text, with the link text naming it. For each entry, check that it names what the core says it depends on (data types, owning principles, the procedure that applies) and add what is missing; an addition that changes meaning is held for sign-off.
- **Batch the edits.** During the custodian's pass, apply several requested edits per commit and sync; commit and sync after each message only when the custodian asks for it.

**Repeatable editing patterns (custodian review, 2026-12-16/17).** Apply these in every pre-edit check and cleanup pass:

- **Noun headings in logical order:** bold sub-bullet headers use noun phrases (**Independence**, **Attribution**, **Versioning**, **Access** — not *Attributable*, *Versioned*, *Reachable*) arranged in logical or lifecycle flow; member lists are grouped into categories (max 6 categories × 6 sub-bullets, `DEF-MEMBER-LIST-01`) with the core category first and the rest + sub-bullets alphabetized.
- **Clean entry structure and file openers:** every `z_subcore_definitions/*.md` file opens with a visible Chapter Three ownership statement (`OWNER-OPENING-03`); topic-group IDs inside one file stay adjacent and ascending (`DEF-FILE-ADJACENT-ID-01`); `#### Def.*` entries inside a topic group stay strictly alphabetical; **Not a defense** states only rejected excuses (never stray permissions); **Covers** and **Rule** do not repeat each other; and no prose legacy-anchor redirect stubs remain pre-release (`NAV-PRE-RELEASE-FRAGMENT-01`).
- **Sharp lines and concrete names:** qualify titles that collide with another domain (`Proposal Publication Integrity` vs. *Scientific Publication Integrity*); draw an explicit dividing line between similar neighboring terms (`Freeze` condition-bound vs. `Interim Hold` clock-bound; `Negligence` passive failure vs. `Obstruction` knowing sabotage); define recurring operational phrases inline (`official record path`); name both **SAC** and **IAC** (and Chapters Eight and Nine) instead of vague phrases like "the canonical certification process"; link relevant **Chapter Seven public offices** (such as `Subcore 7-L — Public Remedy and Restoration Office`); and specify **Type O / Type S / Type I / Type N** posture on record definitions that hold mixed public and sensitive facts.
- **Technology neutrality in core/subcore:** state required properties (such as *tamper-evident where feasible*) in constitutional text; place illustrative mechanisms (signed append-only logs, hash chains, blockchains) in the implementation layer (`CS-*` / `CI-*` / `CJS-*`).
- **Subcore 6-A review additions (2026-12-22):**
  - **Check §1 / §2 headings without trusting baselines:** run `python3 tools/chapter_s1_purpose_audit.py --root . --ignore-baseline` and `python3 tools/chapter_s2_why_audit.py --root .` on the file so legacy baselines do not hide a missing `### 1. Purpose, Role, and Scope` or `### 2. Why …` section.
  - **Deduplicate against core and flag parallel layers:** replace subcore restatements of rules already owned by the parent core chapter with a concise pointer back to the core owner (keeping only genuinely subcore-specific rules), and flag any redundant parallel concept (such as "constitutional lanes" beside **Seats** and the **Charter Role Map**) for retirement.
  - **Break long flat sections into numbered subsections:** where a section carries multiple distinct topics, role/seat profiles, or rule groups, break it into numbered `####` / `#####` subsections with concise lead-in sentences rather than stacking prose or bold pseudo-headings.
  - **No UI-metaphor jargon in binding text:** avoid `"card"`, `"pasted card"`, and `"widget"` in `core_*`, `subcore_*`, and `z_subcore_definitions/*`; use plain durable terms (*copied summary*, *summary*, *local guide*).
  - **Verify data-type posture and emergency/reviewer alignment:** never imply a conditional public-release loophole for non-accessible **Type N** data (**Article VII-B**; public-redaction rules that preserve independent reviewer access apply to **Type G**, **Type S**, and **Type I** under Subcore 4-A §7); align emergency/continuity sections with Chapter Six §8, Chapter Seventeen §6, Chapter Eighteen §8 (assembly confirmation/revocation), and `Def.C-S5.5 Temporary Continuity Authority`, and name who conducts independent review instead of leaving it passive.
- **Public Risk Office review additions (2026-12-23):**
  - **Replace stale parent-section pointers:** when a core chapter has been split into numbered subsections (especially Subcore 7-A `§3.1–§3.8` and `§7.1–§7.6`), replace italic sub-label cites to the parent section (such as *"*Apart from other Independent Offices and Forums* in Chapter Seven §3"*) with direct subsection links — `local-markdown-fragment-audit` cannot catch those because the parent anchor still exists.
  - **Bidirectional `*Works with:*` check on Chapter Seven subcores:** cross-check each `subcore_07.*` file's *Working with the Other Offices* section in both directions against [Chapter Seven §8 The Offices and Forums This Constitution Creates](core_07.000_independent_bodies.md#8-the-offices-and-forums-this-constitution-creates) and newer sibling offices (Public Standards Office, Public Root-Cause Evaluation Office, Public Health Office).
  - **Link bare internal `§X (*Title*)` cites:** convert unlinked internal section references into clickable `[§X Title](#anchor)` links so `local-markdown-fragment-audit` catches breaks automatically if sections are renumbered or consolidated.
  - **Lift universal floors upstream and qualify passive actors:** when a subcore states a general good-governance guarantee (such as open basis, named-party public reply, or protection from removal for good-faith work) that belongs to all Independent Offices and Forums or all public institutions, flag it as a **Decision** to lift to Chapter Seven or Subcore 20-A; and verify that passive terms (*removal*, *licensing*, *review*) explicitly name who is protected or acting.

**Report format.** One message per file, in this order:

1. the outcome in a line or two;
2. **What works**, briefly;
3. **Decisions**: each gap that *changes meaning*, most important first, with the recommended fix;
4. **Cleanup**: the number of cleanup fixes only, not the list (custodian decision, 2026-12-13: "It's the decisions I need to engage with");
5. slips noticed in other files (core included), listed separately; and
6. what the custodian needs to decide.

**Meaning versus cleanup.** A fix *changes meaning* when it would change a duty, authority, threshold, clock, or scope, or move which file owns a rule (the line AUDIT-AUTOFIX-01 and EDIT-LIVE-01 draw). Those wait for the custodian's sign-off. Everything else is cleanup or wiring: links, anchors, labels, stale pointers, house style, list grouping, topic-paragraph promotion, and relocating implementation pointers. Cleanup is applied after the custodian says go.

**During the check, the file is not edited.** When the fixes are applied, the agent runs `make preflight`, the focused long-list audit, and `make audit-report`, logs the move (MOVE-LOG-AUTO-01), pushes `work`, and syncs the custodian's checkout (GIT-LOCAL-SYNC-01).

### Order and single-home discipline

Chapter Three editorial order: `make ch5-entry-format-audit`, `make ch5-alphabetical-directory-audit`, `make ch5-cluster-order-audit`, `make ch5-constitutional-cluster-audit`. For drift-prone concepts: one canonical paragraph (**section 2**; **CJS-0.1**); elsewhere pointers only.

**Definition separators (CH5-FORMAT).** Chapter Three band, apex, and home files use **one** Markdown horizontal rule between reader units (leaf entries, taxonomy `###` sections, and cluster / topic-group heads). Canonical shape:

```
[end of previous unit]

---

<a id="entry-slug"></a>

#### Title
```

- Exactly one `---` at each unit boundary. Do not stack `---` lines. Do not place a second `---` between an entry's own `<a id>` anchors and its title.
- One blank line before `---` (CommonMark / `make corpus-markdown-audit`) and one blank line after.
- The first `####` under a `###` taxonomy heading does not take its own `---`; the section heading is the break.
- File-top widgets stay free of `---` (**NAV-PLACEMENT-01**). Footer `---` before `**Previous file:**` / `**Next file:**` is unchanged.
- Retired Part B topic-group double-`---` stacks and Part C multi-`---` cluster openers do not apply to the current band files.

CJS-3 `##` cluster sections use the same single-`---` delimiter (see **CJS-1.14**). Do not insert a `---` in front of a `###` component merely because that component carries Trace — that would end the cluster. Enforced by `make ch5-entry-format-audit` and `make cjs-operational-cluster-audit`.

**Precedence:** (1) Sentient Constitution values/rights; (2) Ch 2–3 for term meaning; (3) CS-2/4/5 for Type/Class/steward assignment; (4) the applicable rule with the [Fullest Protective Effect](z_subcore_definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect) where declared.

### Implementation routing line (IMPL-ROUTE-01)

When core text sends readers to adopted implementation text for operational detail, one plain sentence does the job: say what the reader will find there, then cite the family subfile.

**Format:** `<What lives there, in plain words> [is / are] spelled out in [**CS-n**](z_corpus_systems/cs_…md) (*short title*)[, and, where noted, in [**CI-n**](z_corpus_institutions/ci_…md) (*short title*)].`

**Rules**

- **Do not restate the layer rule.** That adopted implementation text implements, and does not narrow, the core is already binding everywhere through the [Preamble — Adopted Implementation Corpus](core_01.000_constitutional_map.md#11-adopted-implementation-corpus) and the Chapter Three [Authority Stack and Internal Hierarchy](z_subcore_definitions/corpus_and_authority.md#defi11-authority-stack-and-internal-hierarchy). Repeating it article by article adds length, not protection. The Chapter Three Non-relocation rule *permits* "must not narrow" integration sentences; this rule says when one earns its place.
- **Exception — specific boundary.** Keep a non-narrowing clause only when it names something specific that implementation may not do to this floor (a named procedure that may not delay a remedy; a named owner layer that may not redefine a threshold). A generic tail such as `… and must not narrow this floor` is not a specific boundary.
- **No layer-relationship lead-ins.** Do not open with `Implementation text supplies procedural detail for …` or follow with `Those owner layers must implement … and must not narrow …`. Say what the reader will find.
- **Pointer truth.** The cited family must actually contain the mechanics the sentence names. If no adopted family covers them yet, do not point at the nearest family: say the mechanics are left to adopted implementation text under [Chapter Nineteen](core_23.000_incorporation.md), and log the gap in [TODO.md](project/TODO.md).
- **Cite the subfile, not the wrapper** (`corpus_systems.md`, `corpus_institutions.md`) — **REF-FAMILY** in **section 7**.
- **Not in Article neighbors.** Implementation routing does not go in `*Article neighbors:*` (**GLOSS-ARTICLE-NEIGHBORS**).

**Audit:** layer-relationship lead-ins are flagged by `make plain-language-audit` (`phrase_rules_for_plain_language_audit` in [lexical_guardrails.json](tools/architecture/lexical_guardrails.json)). Generic not-narrow tails and pointer truth are checked manually on edit.

---

## 5. Stable IDs and routing indexes

### Chapter numbering (CHAPTER-NUMBER-01)

`tools/architecture/chapter_numbers.json` is the source of chapter and file numbers. It has six layers: core chapters and their parts (`CORE`), subcore files attached to a chapter (`SUBCORE`), and the four corpus layers (`CJS`, `CI`, `CS`, `CF`). Core machine IDs are five digits (`22000`); subcore machine IDs carry a `SUB-` prefix and read as a lettered subcore (`SUB-03070`, Subcore 3-J); corpus machine IDs use a layer prefix (`CJS-03115`). Canonical filenames put a literal dot after the two-digit home (`core_22.000_…`, `subcore_03.070_…`, `cjs_03.115_…`), matching reader references (`22.000`, `CJS-3.115`). The registry remains the source of truth; do not infer a number from an arbitrary filename or split digits by locale-sensitive numeric conversion.

To add a chapter or part, add one active registry row with its source identity, layer, core home, slot, reader number, title, and destination path. Keep numbers unique across layers and place the slot in reading order. To move a chapter, change its home and destination in the same row and regenerate links, indexes, and the crosswalk. To retire a chapter, retain its number as retired; never reuse it. To split a chapter, give each resulting file its own row and distinct slot, then map each legacy section against the source manifest. Follow [the chapter renumbering procedure](project/plans/chapter_renumbering_procedure.md) for any move that shifts chapter numbers, subcores, or implementation homes. Run `make chapter-number-audit`, the chapter-numbering migration test, and `make audit-report` after regenerating derived files.

The migration crosswalk is compatibility metadata. Each row keeps its earlier numbers in dated fields: `pre_reorganization_2026_11_20` holds the number before the core reorganization (823rd move), and `pre_subcore_2026_11_20` the number a definition file had before it became a subcore (827th move); translations, `archive/` and `evidence/` still use those older numbers, so map them through these fields rather than by arithmetic. A shared legacy ID without a section or file context resolves to its full destination list; do not choose one destination silently. Source headings and anchors are taken from the generated section manifest and real anchor set.

Do not maintain hand-edited article or implementation maps here.

- **Sentient Constitution chapters:** [README.md](README.md) inventory.
- **Article titles / Roman numerals:** `make reference-audit` / Chapter Four part files.
- **Cross-implementation routing:** **CJS-0.1** in [`cjs_00.105_registry_and_reading_rules.md`](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cjs-01-topic-router-stable-ids); `make router-bidirectional-audit`. Compatibility anchors: [`#cjs-01-cross-file-routing`](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cjs-0105-1-cross-file-routing), [`#cross-file-routing`](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cross-file-routing), [`#cjs-01-topic-router-stable-ids`](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cjs-01-topic-router-stable-ids).
- **Generated stable-ID index:** [doc_architecture/generated/stable_id_index.md](doc_architecture/generated/stable_id_index.md) via `make architecture-index`.
- **Definition hierarchy index (generated):** [doc_architecture/generated/definition_hierarchy.md](doc_architecture/generated/definition_hierarchy.md) via `make hierarchy-map`; machine JSON alongside. CH5-HIER-01 tag vocabulary in **section 4**.
- **Topic router reader index (generated, human view):** [doc_architecture/generated/topic_router_reader_index.md](doc_architecture/generated/topic_router_reader_index.md) — plain-language grouped index derived from **CJS-0.1** in [`cjs_00.105_registry_and_reading_rules.md`](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md); reading guidance in **CJS-0.1** ([Cross-file routing](z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md#cjs-0105-1-cross-file-routing)). Authoritative mandatory read-with lists remain in the integrator table. Machine twin: [topic_router.json](doc_architecture/generated/topic_router.json). Compact locator including the same rows plus family IDs and definition terms: [`ai_corpus/indexes/id_resolver.json`](ai_corpus/indexes/id_resolver.json) (derived; cannot narrow core).
- **CI-primary router slice (generated, integrator view):** [doc_architecture/generated/ci_primary_router_index.md](doc_architecture/generated/ci_primary_router_index.md) — filter of **CJS-0.1** rows whose primary owner is **CI**; do not duplicate in `z_corpus_institutions/` operative text.
- **Plain-terms edition (generated, non-binding):** [doc_architecture/generated/plain_terms_edition.md](doc_architecture/generated/plain_terms_edition.md) via `make plain-terms-edition` — every core heading, its *In plain terms* gloss where one exists, and one link back to the source span; nothing else copied. Machine twin `plain_terms_edition.json` carries per-file gloss coverage. Freshness: `make plain-terms-edition-check` (advisory). Glosses are reader aids present in the source; the source binds.
- **CJS cluster bands:** Oversight **CJS-3.2–3.6**, Participation **CJS-3.7–3.10**, Accountability **CJS-3.11–3.15**, Continuity **CJS-3.16–3.21**, Integrative **CJS-3.22–3.23** — see [CJS-3.1 compass](z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) and [corpus_joint_structure.md](corpus_joint_structure.md).
- **CS stable IDs:** [z_corpus_systems/cs_00.305_registry_and_reading_rules.md](z_corpus_systems/cs_00.305_registry_and_reading_rules.md).
- **Boundary-respecting retrieval (generated locators):** [boundary_chunks.json](doc_architecture/generated/boundary_chunks.json) via `make boundary-chunks` — heading spans in numbered `core_*` files, never split inside `<details>` or O/M/A/C. Ranked by `python3 tools/corpus_lookup.py retrieve` (token overlap on heading and source span; then `hydrate`). See **Retrieval locators** below.
- **Reader-language editions (shipping order):** [Reader-language editions](#reader-language-editions-shipping-order) — process decision; cannot narrow core.

<a id="retrieval-no-vector-embeddings"></a>
### Retrieval locators (no vector embeddings)

**Decision (2026-09-12).** Vector embeddings over this corpus are **postponed indefinitely**. Revisit only if they become more reliable, or if a better method exists. This file is process support; it cannot narrow core.

**In force.** `retrieve` ranks `boundary_chunks.json` locators by shared tokens in the heading and the source span. It returns file, heading, anchor, and line range — never locator gloss. The next step is `hydrate --file --start --end`. CLI JSON keeps `"not_embeddings": true` and `"embeddings": "postponed_indefinitely"`.

**Why postpone.** Near-duplicate vectors can merge distinct owners. Stale vectors would point at the wrong lines after a core edit. A model pin would add a dependency `make regression` does not have. The chunks exist so naive RAG cannot quote half a definition and invent the rest.

**Do not.** Embed `ai_corpus/indexes/id_resolver.json` or any locator gloss. Treat a similarity score as a duty. Skip `hydrate`.

<a id="reader-language-editions"></a>
### Reader-language editions (shipping order)

**Decision (2026-09-12).** Non-English editions, when they exist, follow the **shipping order** below — not the reach ranking, and not UN official-language prestige. This file is process support; it cannot narrow core. It does not create a translation duty, freeze a locale, or change [Chapter Two §5.2](core_02.000_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty) (*Plain-Language Accessibility*).

**Translation resync drafts (2026-10-15).** When a user asks to update translations and authorizes drafts, translate the changed English prose directly in the working session; an unavailable or rate-limited external translation service is not a reason to stop. Use the current working-tree English when the user specifies it. For translation work that spans multiple locales or substantial passages, use subagents to divide locale batches or source sections; give each batch the same source snapshot, locale glossary, scope, and preservation rules. The primary agent owns integration: check batch coverage, source order, terminology, anchors and links, resolve overlaps, and run the final structure and link audits across the combined changes. Work in manageable sections, preserve IDs, link destinations, code, and Markdown structure, and carry every changed passage into each requested locale. Keep AI-produced text explicitly unreviewed: do not update its review attestation or present structural checks as proof of translation quality. Report any locale or source changes left incomplete. This is workflow guidance for non-binding drafts; English remains controlling.

**Translation source tracking and work limits (custodian decision, 2026-12-15).** In progress and final status updates name each English source file by its repository path. Work on at most two English source files at a time across the primary agent and all subagents. Start another only when a slot becomes free. A source remains active while its assigned pass is underway. Record the completed scope and remaining work before releasing its slot.

Maintain the [translation progress ledger](project/translation_drafts/TRANSLATION_PROGRESS.md) alongside the per-passage drafts and source crosswalks. Record the source commit and SHA-256, section and locale coverage, evidence links, outstanding passages, and review status. Keep the numbered move log as the history of decisions and changes. A draft or structural check never counts as independent fluent review. Recheck the source pin when English changes.

**Per-file translation method evaluation (custodian decision, 2026-12-15).** Before each authorized source-file update, compare the pinned English with the current English and record the source versions, changed-text share, and method choice in the progress ledger. Assess whether existing translations can be aligned reliably, including missing passages, moved text, terminology, links, and review needs. Reuse and remap stable passages when alignment is inexpensive. Translate changed passages from current English, or draft the file afresh when restructuring or missing material makes reuse more costly. Record the reason and any uncertainty for each file. The normalized line comparison in `tools/translation_cost_estimate.py` is a rough proxy. Include reading, integration, and review overhead in the judgment and record actual token usage when available. Reevaluate if the English changes. The two-source limit remains in effect. The custodian requested continuation with subagents on 2026-12-15, resuming the Chapter Three draft passes.

**Translation link repair workflow.** After changing or adding translated files, run `make translation-link-audit` to locate broken local file and fragment links. For a planned batch repair, first run `python3 tools/translation_link_repair.py --locale xx --scope translations/xx/FILE.md --report project/translation_drafts/link-repair-xx.txt`; repeat paths after `--scope` to select more files. The default is a dry run. You may omit `--locale` when the scope paths identify the locales. Without `--scope`, `--locale` processes the whole locale and no locale selection processes all locales. Review every proposed rewrite. The report may identify fragments with no unique current heading, paths it cannot map, and links it would send to English because translated headings cannot be aligned. Resolve uncertain destinations manually. The repairer includes a small explicit map for historical fragments whose current targets were verified; keep that map narrow and source-backed. When applying reviewed repairs to a selected file set, use `--write --keep-unmatched`; this preserves links whose fragments have no current English heading match while still allowing a valid English fallback when a translated heading cannot be aligned. Review the resulting report, then rerun `make translation-link-audit` and `make preflight`. The repairer changes link targets and may insert HTML anchor lines; it does not translate prose. Keep AI-assisted translation status unreviewed. Use the tool as a batch repair for deterministic legacy-path and anchor drift, while treating the audit report as a diagnostic for unresolved or content-level gaps.

<a id="pre-announcement-ai-assisted-checks-current-process"></a>
**Pre-announcement AI-assisted checks (current process).** While the English edit pass is active, the custodian may authorize a scoped AI-assisted draft or resync against a named source snapshot (commit, or working-tree contents and date when edits are uncommitted). Record that snapshot and the locales/files covered in the change summary. For each changed source passage, check every corresponding target passage against English for omissions, additions, altered actors, scope, conditions, exceptions, negation, obligation or permission strength, and certainty. Check terminology against the locale glossary; read the target passage for grammar, natural phrasing, and accidental mixed-language text. Confirm headings, IDs, anchors, links, code, and Markdown structure remain intact with the translation audits. Track coverage by source passage and locale, and leave a clear list of uncovered passages. If the English source changes during the work, reconcile against the newer snapshot before calling the resync current. Record the work as AI-drafted or AI-assisted and **unreviewed**. These checks are an AI self-check for draft quality, not independent review or a claim of semantic certification; do not use `record-review` or change the review manifest's human-review attestation. English remains controlling, and the editions remain non-binding.

**Pre-announcement packet automation.** Run `make translation-preannouncement-check` to compare mapped English files with the source revisions recorded in `translations/review_status.json`, report stale and missing locale files, and print an AI-only packet containing English diff hunks, anchor-matched target passages, glossary surface-form advisories, and per-file structure/link findings. Use `make translation-preannouncement-check TRANSLATION_ARGS="--base REF"` to choose a Git baseline or `TRANSLATION_ARGS="--output project/translation_drafts/FILE.md"` to save the packet. A missing target anchor is reported rather than guessed from translated headings. Link and structure checks cover the whole target file and may include legacy findings outside the changed passage. The command does not draft or approve translations, edit the review manifest, or attest semantic quality; use its prompts and findings as a work queue for the authorized AI-assisted process above.

<a id="post-release-translation-review-and-attestation-process-for-after-announcement"></a>
**Post-release translation review and attestation (process for after announcement).** Review a released translation against one fixed, identified English edition. Prepare a review packet containing the source snapshot, changed English and translated passages, locale glossary, coverage list, and structural/link/terminology audit results. An independent fluent reviewer first compares the translation to English for fidelity, checking omitted or added content and shifts in actors, scope, conditions, exceptions, negation, rights, duties, permissions, and certainty. A second independent fluent reviewer checks natural target-language writing and terminology, and compares substantive passages to English; for rights-bearing or defined-term passages, both reviewers check fidelity. Log each issue with file and section, severity, issue type, source and target excerpts, resolution, and reviewer. Resolve all critical and major issues and reconcile reviewer disagreements with the translation custodian before attesting. Then run the relevant audits and use `record-review` only for the file and hashes the independent human reviewer actually checked. Any later source or translation edit invalidates that file's attestation until it has been checked again and recorded with current hashes. AI checks can prepare and support this review, but cannot act as either independent fluent reviewer.

**Metric (reach).** Rank languages by *literate unread readers*: sentients who can read the language well enough for a written edition and cannot currently read this English corpus well enough to use it. Sources for the 2026-09-12 snapshot: Ethnologue 2025 speaker counts; EF EPI 2025 country bands in each language's core countries; national adult-literacy haircuts. Order-of-magnitude only. Conversational English is not enough for this corpus.

**Reach ranking (findings).** Besides English: (1) Mandarin Chinese, (2) Spanish, (3) Hindi, (4) Arabic (Modern Standard), (5) Indonesian. Hindi and Spanish are close once literacy is applied; Hindi does not stand in for India (Tamil, Telugu, Bengali, Marathi, and others remain separate doors). Arabic here means the shared **written** form, not a spoken dialect. French ranks high by total speakers and is **out of the five**: much of that count already has more English, or lacks French literacy for a constitutional instrument. Next cluster after the five: Portuguese (Brazilian), Bengali, then French, then Urdu. After Urdu, by the same metric: Russian, Japanese, Turkish, Marathi, Vietnamese, Iranian Persian, Telugu, Korean, Tamil, Thai.

**Shipping order (in force).** Translate in this order among the five: (1) Spanish, (2) Hindi, (3) Arabic (MSA), (4) Indonesian, (5) Mandarin Chinese. Relative order among (1)–(4) follows reach. Mandarin stays **in** the five and stays **last** among them.

**Why Mandarin is last to ship.** Mandarin remains first by literate unread readers (~1 billion, Simplified covering most of the gain). A Mandarin edition of this corpus is likely to be treated as subversive under PRC party-state (CCP) standards. That is a reader-safety and project-continuity constraint — not a claim that Mandarin readers matter less, not a drop from the five, and not a narrowing of [Language, Culture, and Heritage](z_subcore_definitions/living_conditions_and_belonging.md#defc-s12-language-culture-and-heritage) under a translation-burden framing. Traditional Chinese (Taiwan / Hong Kong) is a different risk profile; it is not a sixth shipping slot and is not pulled ahead of Spanish, Hindi, Arabic, or Indonesian.

**First slice, any language.** Easy-entry briefs, the [Rights Floor wall sheet](doc_architecture/generated/rights_floor_sheet.md), and the public door ([README.md](README.md), [FAQ](implementation/FAQ.md)) before a full numbered-`core_*` translation. A gloss is not a second constitution; if a translation and the English source appear to disagree, the English numbered `core_*` files win until a later edition says otherwise.

**Spanish Preamble pilot (2026-09-12).** Non-binding reader-language draft of [core_00.000_preamble.md](core_00.000_preamble.md) at [translations/es/core_00_preamble.md](translations/es/core_00_preamble.md) (locale note: [translations/es/README.md](translations/es/README.md)). Token-intensity probe of numbered `core_*` text; not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Hindi Preamble pilot (2026-09-12).** Same status and method: [translations/hi/core_00_preamble.md](translations/hi/core_00_preamble.md) (locale note: [translations/hi/README.md](translations/hi/README.md)). Shipping-order slot (2). Hindi does not stand in for India; Tamil, Telugu, Bengali, Marathi, and others remain separate doors. English source wins on disagreement.

**Arabic (MSA) Preamble pilot (2026-09-12).** Same status and method: [translations/ar/core_00_preamble.md](translations/ar/core_00_preamble.md) (locale note: [translations/ar/README.md](translations/ar/README.md)). Shipping-order slot (3). Modern Standard Arabic is the shared written form, not a spoken dialect. English source wins on disagreement.

**Indonesian Preamble pilot (2026-09-12).** Same status and method: [translations/id/core_00_preamble.md](translations/id/core_00_preamble.md) (locale note: [translations/id/README.md](translations/id/README.md)). Shipping-order slot (4). Bahasa Indonesia does not stand in for Malay, Javanese, Sundanese, or other languages. English source wins on disagreement.

**Mandarin Preamble pilot (2026-09-12).** Same status and method: [translations/zh/core_00_preamble.md](translations/zh/core_00_preamble.md) (locale note: [translations/zh/README.md](translations/zh/README.md)). Shipping-order slot (5), last among the five. Simplified written form. Traditional Chinese is a different risk profile and is not this slot. Token-intensity probe only — not a shipping edition. The reader-safety constraint in **Why Mandarin is last to ship** still applies to any later shipping cut. English source wins on disagreement.

**Portuguese (Brazilian) Preamble pilot (2026-09-12).** Next-cluster probe after the five: [translations/pt/core_00_preamble.md](translations/pt/core_00_preamble.md) (locale note: [translations/pt/README.md](translations/pt/README.md)). Brazilian Portuguese; European Portuguese is a different reach profile and is not this slot. A reader door is not a political intervention. English source wins on disagreement.

**Bengali Preamble pilot (2026-09-12).** Next-cluster probe after the five: [translations/bn/core_00_preamble.md](translations/bn/core_00_preamble.md) (locale note: [translations/bn/README.md](translations/bn/README.md)). Written Bengali; does not freeze a state, and does not stand in for Assamese, Odia, or other doors. Hindi still does not stand in for India. A reader door is not a political intervention. English source wins on disagreement.

**French Preamble pilot (2026-09-12).** Next-cluster probe after the five: [translations/fr/core_00_preamble.md](translations/fr/core_00_preamble.md) (locale note: [translations/fr/README.md](translations/fr/README.md)). International French; does not freeze a country. French is **not** a substitute for Indonesian in the shipping order. A reader door is not a political intervention. English source wins on disagreement.

**Urdu Preamble pilot (2026-09-12).** Next-cluster probe after the five: [translations/ur/core_00_preamble.md](translations/ur/core_00_preamble.md) (locale note: [translations/ur/README.md](translations/ur/README.md)). Standard written Urdu; does not freeze a state, and does not stand in for Hindi. Punjabi, Sindhi, Pashto, and other doors remain separate. A reader door is not a political intervention. English source wins on disagreement.

**Second-cluster Preamble pilots (2026-09-13).** Same status and method as the first nine, ten locales by the same literate-unread metric after Urdu: Russian (`ru`), Japanese (`ja`), Turkish (`tr`), Marathi (`mr`), Vietnamese (`vi`), Iranian Persian (`fa`), Telugu (`te`), Korean (`ko`), Tamil (`ta`), Thai (`th`), at `translations/<locale>/core_00000_preamble.md`. Russian is first by that metric; a Mandarin-style shipping-order delay is not recorded. Japanese is standard written Japanese. Turkish is standard written Turkish; Kurdish remains a separate door. Marathi, Telugu, and Tamil are named Indian doors Hindi does not cover. Iranian Persian is written Farsi; Dari remains a close but separate door. Korean is shared Hangul. Thai does not stand in for Lao. Token-intensity probe; not a shipping edition. A reader door is not a political intervention. English source wins on disagreement.

**Chapter Two Part A pilots (2026-09-12).** Same status and method as the Preamble pilots, same nine locales. Token-intensity probe continues with [core_02.000_values_principles.md](core_02.000_values_principles.md) at `translations/<locale>/core_01000_values_principles.md` (es, hi, ar, id, zh, pt, bn, fr, ur). Each file keeps the English HTML `id`s and adds eight English heading-slug `id`s so internal fragments still resolve after headings are translated. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Two Part A pilots (2026-09-13 second cluster).** Same status and method, same ten second-cluster locales (`ru`, `ja`, `tr`, `mr`, `vi`, `fa`, `te`, `ko`, `ta`, `th`) at `translations/<locale>/core_01000_values_principles.md`. Same eight English heading-slug `id`s. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Two Part B pilots (2026-09-12).** Same status and method, same nine locales, continuing the numbered-`core_*` probe with [core_02.020_interaction_interpretation.md](core_02.020_interaction_interpretation.md) at `translations/<locale>/core_01005_interaction_interpretation.md`. Each file keeps the English HTML `id`s and adds four English heading-slug `id`s so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Part A, and Part C. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Two Part B pilots (2026-09-13 second cluster).** Same status and method, same ten second-cluster locales, at `translations/<locale>/core_01005_interaction_interpretation.md`. Same four English heading-slug `id`s. Same-folder links to the local Preamble, Part A, and Part C. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Two Part C pilots (2026-09-13).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [core_02.040_stewardship_capacity_principles.md](core_02.040_stewardship_capacity_principles.md) at `translations/<locale>/core_01010_stewardship_capacity_principles.md`. Each file keeps the English HTML `id`s and adds three English heading-slug `id`s (`91-consequential-stewardship`, `96-anti-degrading-process`, `1332-consolidation-ceiling-mechanism-adopter-tunable`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Parts A–B, and Subcore 3-A. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Subcore 3-A pilots (2026-09-13).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [subcore_03.010_definition_structure.md](subcore_03.010_definition_structure.md) at `translations/<locale>/core_02000_definition_structure.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (including both GitHub em-dash `--` and collapsed `-` variants on §§1.1–1.4) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter One, and Subcores 3-B to 3-C. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Subcore 3-B pilots (2026-09-13).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [subcore_03.020_definition_integrity.md](subcore_03.020_definition_integrity.md) at `translations/<locale>/core_03000_definition_integrity.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble and Chapters One, Two, and Four. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Subcore 3-C pilots (2026-09-13).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [subcore_03.030_burden_traceability_verification.md](subcore_03.030_burden_traceability_verification.md) at `translations/<locale>/core_04000_burden_traceability_verification.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`1-exclusive-enforcement-and-burden-allocation` through `6-relationship-to-system-alignment-certification`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapters One–Three, and Chapter Three Part A. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Part A pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [core_03.000_definitions_home.md](core_03.000_definitions_home.md) at `translations/<locale>/core_05000_definitions_home.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`canonical-home-and-non-duplication-rule`, `2-dependent-cluster-meta-rules`, `chapter-three-alphabetical-directory-non-operative`, `measurement-crosswalk-reader-guidance`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapters Two and Three, the Accountability Tetrad-leg apex file, the Continuity aim apex file, and the Flourishing aim apex file; remaining Chapter Three apex and band files remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Accountability Tetrad-leg pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [z_subcore_definitions/apex_accountability_leg.md](z_subcore_definitions/apex_accountability_leg.md) at `translations/<locale>/core_05005_apex_accountability_leg.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`chapter-three-definitions-accountability-tetrad-leg`, `tetrad-leg-decomposition`, `measuring-accountability`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter Two Part C, Chapter Three, Chapter Three Part A, and the Continuity aim apex file; remaining Chapter Three apex and band files remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Continuity aim pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [z_subcore_definitions/apex_continuity_aim.md](z_subcore_definitions/apex_continuity_aim.md) at `translations/<locale>/core_05010_apex_continuity_aim.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`chapter-three-definitions-continuity-constitutional-aim`, `constitutional-aim-decomposition`, `measuring-continuity-preamble-measurement-family`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter Two Parts A–C, Chapter Three Part A, the Accountability Tetrad-leg apex file, and the Flourishing aim apex file; remaining Chapter Three apex and band files remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Flourishing aim pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [z_subcore_definitions/apex_flourishing_aim.md](z_subcore_definitions/apex_flourishing_aim.md) at `translations/<locale>/core_05015_apex_flourishing_aim.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`chapter-three-definitions-flourishing`, `constitutional-aim-decomposition`, `measuring-flourishing-preamble-measurement-family`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter Two Parts A–C, Chapter Three Part A, and the Continuity aim apex file; remaining Chapter Three apex and band files, including Oversight, remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Oversight Tetrad-leg pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [z_subcore_definitions/apex_oversight_leg.md](z_subcore_definitions/apex_oversight_leg.md) at `translations/<locale>/core_05020_apex_oversight_leg.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`chapter-three-definitions-oversight-tetrad-leg`, `tetrad-leg-decomposition`, `measuring-oversight-preamble-measurement-family`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter Two Part C, Chapter Three Part A, the Accountability Tetrad-leg apex file, the Flourishing aim apex file, and the Participation Tetrad-leg apex file; remaining Chapter Three band files remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Participation Tetrad-leg pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [z_subcore_definitions/apex_participation_leg.md](z_subcore_definitions/apex_participation_leg.md) at `translations/<locale>/core_05025_apex_participation_leg.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`chapter-three-definitions-participation-tetrad-leg`, `tetrad-leg-decomposition`, `measuring-participation-preamble-measurement-family`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter Two Parts A and C, Chapter Three Part A, the Oversight Tetrad-leg apex file, and the Timeliness Tetrad-leg apex file; remaining Chapter Three band files remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Three Timeliness Tetrad-leg pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [z_subcore_definitions/apex_timeliness_leg.md](z_subcore_definitions/apex_timeliness_leg.md) at `translations/<locale>/core_05030_apex_timeliness_leg.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`chapter-three-definitions-timeliness-tetrad-leg`, `tetrad-leg-decomposition`, `measuring-timeliness`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble, Chapter Three Part A, the Accountability Tetrad-leg apex file, the Oversight Tetrad-leg apex file, and the Participation Tetrad-leg apex file; remaining Chapter Three band files remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Published-edition numbering note (2026-09-18).** The translation pilots below remain pinned to `SC-Corpus-2026.08.09`, before the insertion of the current Chapter Five. Their localized chapter numbers, local filenames, and local fragments therefore retain that edition's numbering. Outbound links route to the current renumbered English files. No translation pilot for the new Chapter Five has yet been issued. <!-- edition-pin: keep -->

**Chapter Five pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with the Chapter Five reading index `core_07_system_alignment_certification.md` (since folded into Part A), Part A [core_07_a_system_alignment_certification_evaluation.md](core_08.000_system_alignment_certification_evaluation.md) (*evaluation*, §1–§10), and Part B [Subcore 8-D — core_07_b_system_alignment_certification_record_process.md](subcore_08.040_system_alignment_certification_forum_process_outcomes.md) (*record and process*, §11–§16) at `translations/<locale>/core_07_system_alignment_certification.md`, `translations/<locale>/core_07_a_system_alignment_certification_evaluation.md`, and `translations/<locale>/core_07_b_system_alignment_certification_record_process.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (including `chapter-five-system-alignment-certification-reading-index`, `chapter-five-part-a-system-alignment-certification--evaluation`, `6-proportionate-cross-system-support-evaluation`, `11-rights-floors-this-chapter-helps-verify`, `chapter-five-part-b-system-alignment-certification--record-and-process`, and `11-system-certification-record`) so internal fragments still resolve after headings are translated. The legacy reopening fragment `16-reopening-drift-and-non-evasion` is kept on Part B. Same-folder links among the reading index, Part A, and Part B, and to the local Preamble through Chapter Four where those locale pilots exist; Chapter Six is piloted in the same locales and next-file links retarget when that locale’s Chapter Six file exists. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Six pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [Subcore 10-B — core_08_standing_assessment.md](subcore_10.020_standing_assessment.md) at `translations/<locale>/core_08_standing_assessment.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (including `chapter-six-contribution-violation-and-standing-model--measurement`, `2-question-1--what-happened`, `4-question-2--how-good-or-bad-was-it`, `5-slot-grammar-and-shared-scaling`, and `7-unified-proportional-lequ-scale--contribution-and-violation-axes`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble through Chapter Five; Chapter Eight is piloted in the same locales and next-file links retarget when that locale’s Chapter Eight file exists. The application-vignette file `core_08-11_application_vignettes.md` is out of scope. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Eight pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [Subcore 10-F — core_09_standing_integration.md](subcore_10.060_standing_integration.md) at `translations/<locale>/core_09_standing_integration.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (including `1-chapter-eight-records-do-not-change`, `2-automatic-integration-review-and-continuity`, `42-prevention--general-standing-locks`, `9-enforcement-realism-and-remedy-systems`, `95-timely-implementation`, and `101-informal-ecological-stewardship--competency-clearance`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble through Chapter Five, and to Chapter Six where that locale’s Chapter Six pilot exists; Chapter Ten is piloted in the same locales and next-file links retarget when that locale’s Chapter Ten file exists. The application-vignette file `core_08-11_application_vignettes.md` is out of scope. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Ten pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [core_10_a_misconduct_designation.md](core_14.000_misconduct_designation.md) and [Subcore 14-A — core_10_b_misconduct_pattern_applications.md](subcore_14.010_misconduct_pattern_applications.md) at `translations/<locale>/core_10_a_misconduct_designation.md` and `translations/<locale>/core_10_b_misconduct_pattern_applications.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (including `chapter-ten-part-a-anti-constitutional-misconduct--designation`, `1-how-designation-decisions-work--continuity-and-tetrad-capture-frame`, `3-violation-axis-s--79-anti-constitutional-designation`, `42-prevention--anti-constitutional-locks`, `chapter-ten-part-b-anti-constitutional-misconduct--pattern-applications`, and `5-pattern-applications-and-criteria-routing--participation-and-pathway-integrity`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble through Chapter Five, to Chapter Six and Chapter Eight where those locale pilots exist, and between Part A and Part B; Chapter Twelve is piloted in the same locales and next-file links retarget when that locale’s Chapter Twelve file exists. The application-vignette file `core_08-11_application_vignettes.md` is out of scope. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Twelve pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [core_11_forum.md](core_15.000_forum.md) at `translations/<locale>/core_11_forum.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (including `1-purpose-and-role--participation-architecture`, `23-forum-case-records-standing-records-and-contests`, `3-transfer-consolidation-and-coordination--continuity-and-anti-capture`, `4-forum-family-definitions--accountability-through-adjudication`, `sentience-status-adjudication-article-vi-b-sentience-status-adjudication-floor-implementation-hook`, and `7-forum-support-before-during-and-after-review--oversight-architecture`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble through Chapter Five, to Chapter Six through Chapter Ten where those locale pilots exist; Chapter Thirteen and the application-vignette file `core_08-11_application_vignettes.md` remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Chapter Fourteen pilots (2026-09-14).** Same status and method, all nineteen locales, continuing the numbered-`core_*` probe with [core_13_non_regression.md](core_20.000_non_regression.md) at `translations/<locale>/core_13_non_regression.md`. Each file keeps the English HTML `id`s and adds English heading-slug `id`s (`1-non-regression-floor`, `2-test-1--substantive-non-regression-validity`, and `3-anti-evasion-clause-and-constitutional-misconduct-referral`) so internal fragments still resolve after headings are translated. Same-folder links to the local Preamble through Chapter Ten, and to Chapter Thirteen and Chapter Three band files where those locale pilots exist; Chapter Fifteen and Chapter Sixteen remain English. Not the first-slice shipping set; not a second constitution. English source wins on disagreement.

**Do not.** Treat shipping order as the reach ranking. Substitute French or another UN language for Indonesian. Ship a Mandarin edition first because it is largest. Use this note to refuse a later Mandarin edition once the first four exist and the risk constraint is re-evaluated.

---

## 6. Dependency graph

```mermaid
flowchart TB
  subgraph sc [Sentient Constitution core Ch 1-19]
    C1[Ch1 Values]
    C5[Ch5 definitions]
    C6[Ch6 Rights Floor]
    C6B[Ch7 System and Institutional Charters]
    C7[Ch9 certification]
    C8[Ch9 Q1/Q2 records + measurement]
    C9[Ch11 Q3 effects]
    C10[Ch12 designation]
    C11[Ch13 forums]
    C16[Ch18 incorporation]
  end
  subgraph cjs [CJS]
    R[CJS-0.1 router]
    P[CJS-2 / CJS-3]
  end
  subgraph impl [CS CI CF]
    OPS[protocols and operations]
  end
  sc --> cjs --> impl
  sc --> impl
  style C1 fill:#1e293b,stroke:#2563eb,color:#ffffff
  style C5 fill:#1e293b,stroke:#2563eb,color:#ffffff
  style C6 fill:#1e293b,stroke:#2563eb,color:#ffffff
  style C6B fill:#1e293b,stroke:#2563eb,color:#ffffff
  style C7 fill:#1e293b,stroke:#16a34a,color:#ffffff
  style C8 fill:#1e293b,stroke:#db2777,color:#ffffff
  style C9 fill:#1e293b,stroke:#9333ea,color:#ffffff
  style C10 fill:#1e293b,stroke:#db2777,color:#ffffff
  style C11 fill:#1e293b,stroke:#ea580c,color:#ffffff
  style C16 fill:#1e293b,stroke:#9333ea,color:#ffffff
  style R fill:#1e293b,stroke:#2563eb,color:#ffffff
  style P fill:#1e293b,stroke:#16a34a,color:#ffffff
  style OPS fill:#1e293b,stroke:#16a34a,color:#ffffff
```

---

## 7. Cross-reference convention

- **Rights:** `Sentient Constitution Ch 6 Art III` or spelled-out article cite.
- **Standing / forums:** Ch 9 for Questions 1 and 2 records and measurement; Ch 11 for Question 3 effects; Ch 12 for designation; Ch 13 for forum supervision and allegations.
- **CJS:** specific **CJS-3.*n*** heading (public cluster ID; **oDef.*n*** is an alias in **CJS-1.1** only); router **CJS-0.1**.
- **CS / CI / CF:** named family or section label in the adopted implementation **subfile**, not the layer wrapper (see **REF-FAMILY** below).

### Adopted implementation family cite gloss (REF-FAMILY)

When an adopted implementation family or subsection is cited in body prose, link the **authoritative subfile** (and optional heading anchor), not the layer wrapper.

**Format:** `[**CI-23**](z_corpus_institutions/ci_23_….md) (*short title*)`

**Rules**

- Cite the subfile + optional `#` anchor when a family file exists. Do not use `` `corpus_institutions.md` **CI-23** `` or `[CJS-3.8](corpus_joint_structure.md)` as the load-bearing cite.
- Subsections use the same grammar as CI/CF: `[**CS-7.3**](z_corpus_systems/cs_07_….md#…) (*title*)`. Legacy **CS-7 §3** remains readable as an alias.
- **CJS-3.*n*** is the public cluster ID. **oDef.*n*** remains an alias declared in **CJS-1.1**; do not invent a second public numbering.
- First load-bearing mention in a section should include the parenthetical short title when the heading is not already visible. Dense routing tables may omit the gloss when the linked heading already states the title.
- Source of truth for family → file: [tools/architecture/family_map.json](tools/architecture/family_map.json). Audit: `make adopted-implementation-cite-audit`.
- **Never cite the wrapper (REF-WRAPPER-01).** The four layer wrappers (`corpus_systems.md`, `corpus_institutions.md`, `corpus_joint_structure.md`, `corpus_forum.md`) are navigation wrappers and hold no rules. Do not link them or name it in body prose, Trace, or Read with lines; cite the subfile that owns the rule (`CS-4.335`, `CI-6.210`, `CJS-3.125`, `CF-14.415`), by id and title. Navigation (file-top notes, Previous/Next file, landing-page pointers, registry annexes) and the incorporation lists in the Preamble and Chapter Nineteen are exempt. Audit: `make wrapper-cite-audit` (blocking in `make regression`; covers all four wrappers; `--wrapper NAME` narrows it).

### Chapter Four article and subarticle cite gloss (REF-ARTICLES-GLOSS)

When a Chapter Four article or subarticle is cited in **body prose** — outside its own `###` / `####` heading line — follow the Roman label with the canonical short title in parentheses:

**Format:** `**Article {label}** (*{title}*)`

Examples: `**Article XIX-C** (*Verification Accessibility*)`; `**Article XXIX-C** (*Timely Resolution and Anti-Delay Floor*)`.

**Rules**

- **{label}** — Roman numeral (`III`) or subarticle label (`XVIII-C`), consistent with `REF-ARTICLES` / `make reference-audit`.
- **{title}** — text after the first colon in the owning heading in `core_06.0*_rights_part_*.md` (`### Article III: …` or `#### Article III-A: …`). Do not repeat the word *Article* inside the parentheses.
- **Combined labels** (`**Article VII-A / VII-B**`): gloss each part, separated by `/`: `(*Self-Ownership of Body* / *Self-Ownership of Mind*)`.
- **Plural cites (REF-ARTICLES-LIST).** A cite that names several Articles uses the same format for each one: bold the label and follow it with its title, with *Articles* written once before the first: `**Articles VI-A** (*Dignity and Equal Moral Standing*) and **VI-C** (*Nondiscrimination*)`. Not `Articles VI-A and VI-C`, `**Articles VI-A** and **VI-C**`, or `**Articles VI-A and VI-C**`. A span (`**Articles I–V**`, `**Articles III-A** through **III-F**`, `**Articles II-A** to **II-F**`) names a range, not a single Article, and needs no title; an Article listed beside a span still does (`**Articles I–IV** and **VI** (*Equal Basic Rights*)`). A plural cite inside a bold run-in label is part of that label and is left as written.
- **Mermaid diagrams:** a label inside a ` ```mermaid ` fence is not body prose. Mermaid draws it as raw text, so bold and italic marks would show as asterisks. Write `Article {label} · {title}` without marks; the audit does not read these lines.
- **Markdown links:** put the gloss on the same mention, after the link: `[Article XVI-B](core_04.030_rights_part_d.md#article-xvii-b-right-to-redress-and-remedy) (*Right to Redress and Remedy*)`.
- **The right title.** The title is the one in the cited label's own heading. A gloss that is another Article's title (`**V-B** (*Resource Allocation, Dependencies, and Ecosystem Funding*)`, Article V's title) is an error.
- **One title per cite.** Never repeat the title after the cite or its link (`**Article V-B** (*Title*) (*Title*)`). Write the cite itself in bold (`**Article V-B**`), not italic (`*Article V-B*`) or bold-italic.
- **First mention in a section** (or in a collapsed Trace / O/M/A/C widget) should include the gloss when the cite is load-bearing. Later mentions in the same `###`–`#####` unit may use the bare label if the reader is already oriented.
- **Headings** (`### Article …`, `#### Article …-…`) already carry the title; do not duplicate the gloss there.
- **Dense routing lists** may omit the gloss only when every entry is a self-explanatory chapter name (for example **Chapter Eight**) or when the same block already states each title on the same line.

**Source of truth:** Chapter Four part-file headings; verified by `make reference-audit`. `make article-cite-gloss-audit` flags a bare cite, a repeated title, a cite wrapped in stray emphasis, a cite glossed with another Article's title, and a plural cite whose named Articles lack their titles anywhere in the binding corpus (the corpus was cleaned on 2026-10-11, so the audit runs in full); `python3 tools/apply_article_cite_gloss.py` fixes them. Tests: `make article-cite-gloss-audit-test`.

### Section-number cite names (SECTION-CITE-NAME-01)

When a `§` or `§§` number is cited in **body prose**, name the section for human readers. A fragment slug is not a title.

**Format (preferred):** `[§19.5 Contingent Claims, Games of Chance, and Event-Contract Markets](core_02.050_governance_incentive_application.md#195-contingent-claims-games-of-chance-and-event-contract-markets)`

**Also named:** unlinked `§11.1 Alignment Requirement`; `[§11.5](#…)` followed by `(*Contingent Claims…*)`.

**Rules**

- Put the heading title **in the link text** (or immediately after an unlinked token). Do not leave `[§11.5](#…)` or `**§§11.1–11.6**` as the only visible cite.
- Ranges name both ends: `[§11.1 Alignment Requirement](#…) through [§11.6 Successor Responsibility and Formal-Structure Non-Escape](#…)`.
- `SECTION-CITE-MATCH-01` still requires the number to match the target heading; this rule only requires a readable name.
- Table rows are scanned like prose. `tools/section_cite_name_table_baseline.json` can grandfather older table cites (a row edit changes its fingerprint, so the row must then be named); it is currently empty. Headings, HTML, blockquotes, code, and `<details>` widgets are out of scope. `make section-cite-name-audit` scans the whole binding corpus in `make regression`; `--changed-only` limits the scan to added lines.

**Audit:** `make section-cite-name-audit`.

### Subcore cite labels (SUBCORE-CITE-01)

A reader should be able to tell from the cite alone whether it points to fixed guarantee text or to standardized detail. Core text is cited as `Chapter Ten §3.1 …`; subcore text is cited as `Subcore 10-A §3.8 …`. The two layers bind with the same force, so the label shows the role of the cited text, not its weight.

**Rules**

- A link into a subcore file outside Chapter Three starts its link text with `Subcore N-X` (or `Subcores`), except that a Chapter Seven office is cited by its title, for example `[Subcore 22-A §5 Default Venue Table](subcore_22.010_….md#5-default-venue-table)`.
- A term link such as `[Subcore 4-D — **Type I**](subcore_04.040_data_types_restricted_and_non_accessible.md#…)` passes when the same line names the label, for example `(Subcore 4-D)`.
- The label comes from the `display_id` in `tools/architecture/chapter_numbers.json` (`S10-A` is `Subcore 10-A`).
- Chapter Three definition files (Subcores 3-A to 3-O) are cited by the defined term and are out of scope, as are footer navigation lines, headings, fenced code, and a link from a file to itself.

**Audit:** `make subcore-cite-label-audit` scans the binding corpus. Tests: `make subcore-cite-label-audit-test`.

### Linked cite titles go inside the link (CITE-TITLE-IN-LINK-01)

A chapter or subcore cite that is a link carries its title inside the link text, so every linked cite reads the same way: `[Public Information Office](z_subcore_offices/subcore_07.records_information.md#public-information-office)`, `[Chapter Seven §3 What Makes a Body Independent](core_07.000_independent_bodies.md#3-what-makes-a-body-independent)`, `[Chapter Twenty Constitutional Contract, Legitimacy, Authorization, and Stewardship](core_19.000_governance.md#chapter-nineteen-constitutional-contract-legitimacy-authorization-and-stewardship)` (custodian decision, 2026-12-19, move 1994).

**Rules**

- Do not write `[Subcore 19-C](…) (*Voting Entitlement*)` or `[Chapter Seven §3](…) (*What Makes a Body Independent*)`. Move the title into the link text. Bold stays around the whole link text: `[**Chapter Two §19.5 Contingent Claims**](…)`.
- An unlinked cite has no link text, so it keeps the gloss: `Chapter Four (*Foundational Rights*)`, `**Chapter Two §19.5** (*…*)`.
- A lowercase gloss is a description, not a title, and is allowed: `[Subcore 10-F](…) (*what automation may finish*)` (SUBCORE-CITE-02 still asks for the title).
- A gloss after a link that already carries its own title names an item inside the cited part and is allowed: `[Chapter Seven §4 The Offices and Forums This Constitution Creates](…) (*Public Policy Office*)`.
- Section-only cites (`[§11.5](#…)`) and Article cites (ARTICLE-CITE-GLOSS-01) are outside this rule.

**Cite first in a list (CITE-FIRST-01):** a list item that pairs a cite with a description puts the cite first and the description after a colon: `- [§4.1 The Materiality Threshold](#41-the-materiality-threshold): which proposals must be evaluated;`. A lowercase description followed by a lone chapter, subcore, Article, section, or implementation-document cite (linked or in bold) — either after a colon or in trailing parentheses (`- the recertification wait ([**Article XIII-C**](…) (*…*));`) — fails; `make cite-title-in-link-audit` checks it (with a shrink-only baseline for legacy rows) and `--fix` swaps the halves. A labeled item keeps its label and puts the cite between the label and the description: `- **Procurement capture** ([Article XV-A](…) (*Non-Capture Structure*)): steering a procurement toward a party;`. Several trailing cites, a note on the last one, and (in labeled items) a Definitions Home link are checked the same way. A labeled item of more than one sentence, or one whose text opens with a capital, is a rule followed by its source and passes. A labeled field whose link is a plain term (`- its outcome measure: [Wellbeing](…)`) is out of scope (move 2000; parenthetical form added move 2193; labeled items and several cites added move 2507).

**Stale numbers (CHAPTER-LINK-NUMBER-01):** a link that names one chapter must point at that chapter's file, so `[Chapter Twenty-Eight](core_20.000_non_regression.md#…)` fails. `make chapter-cite-name-audit` checks it against `tools/architecture/chapter_numbers.json`, with no baseline (move 1995).

**Audit:** `make cite-title-in-link-audit` scans the binding corpus in `make regression`; `python3 tools/cite_title_in_link_audit.py --root . --fix` moves each gloss into its link. There is no baseline: the corpus was brought into line when the rule was added. Tests: `make cite-title-in-link-audit-test`. CHAPTER-CITE-NAME-01 and SUBCORE-CITE-02 now suggest this form in their messages.

### Part-and-section cite names its chapter (PART-CITE-CHAPTER-01)

Chapters Two, Four, Eight, and Thirteen are split into lettered Parts, and the letters repeat from chapter to chapter, so `Part B §7.2` names no section until the reader knows the chapter. Inside the chapter that holds the section the short form is fine. Everywhere else the cite carries the chapter. The same holds for a bare mention with no section number: "the Part A evaluations that Part B lists" in Chapter Nine says nothing until the reader knows it means Chapter Eight.

**Format:** `[Subcore 8-D — Part B §7.2 Certification Defects and Correction](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#42-certification-defects-and-correction)`. The adopted-implementation families keep Parts of their own, and their qualifier is the document ID: `CS-4.310 Part B §9.3 Type O`.

**Rules**

- A `Part A`–`Part F` cite followed by `§` whose target is in another chapter than the citing file names that chapter directly before `Part` (`Chapter Eight Part B`, `Chapter Two, Part A`, `Chapter Eight's Part B`, `Ch9 Part B`, `CS-4.305 Part A`). The qualifier goes inside the link text.
- A later cite in a run inherits the chapter of the one before it when only a connector separates them (`Chapter Eight Part A §3 and Part B §5`). Each linked cite stands alone.
- The qualifier must be the target's chapter (`wrong-chapter`), the Part letter must be the target file's (`part-mismatch`), and an unlinked cite must let its section number and title find the chapter (`unresolved`). Those three are reported without an automatic repair, because each needs a decision.
- A bare mention (`Part A`, `Parts A–C`, `Part A and B`, `Part A or Part B`) follows the same rules. In a file whose own chapter has no such Part it must carry the chapter (`unqualified-part`; the finding lists the chapters the same line cites, as a hint, and is never repaired automatically). A family document that is not itself a lettered Part (`CS-8.320`) may not use a bare letter that both its family chapter and the core chapter of the same number have (`ambiguous-part`). A qualifier that names a Part the chapter lacks is `unknown-part` (`Chapter Nine Part B`, `Chapter Eight (Parts A, B, C, and D)`). A linked bare mention is checked against the file it links to, or to the lettered Part file linked beside it (`[core_02.000_….md](…) (Part A)`): wrong letter is `part-mismatch`, wrong qualifier `wrong-chapter`, a link into another chapter with no qualifier `missing-chapter` (fixed by `--write`). A Part's letter comes from its heading, its `_part_x` file name, or the file's own statement "It contains **Chapter Three, Part A**".
- Link text that names `Chapter N` while the link goes to a core file of another chapter is `link-chapter-mismatch` (never repaired). A link within the file, and a range or list (`Chapters Ten through Fourteen`), are not checked.
- Out of scope: headings, code, this file, dated records under `implementation/` (`…_2026-06-24.md`), and dated change-log table rows (`| 2026-10-12 | …`), which keep the numbering of their day.

**Source of truth:** `tools/architecture/chapter_numbers.json` gives each file's chapter, and the file's own heading or `_part_x` name gives its Part letter. **Audit:** `make part-cite-chapter-audit` (in `make regression`); `python3 tools/part_cite_chapter_audit.py --write` inserts the chapter into every fixable cite; `--all` is a read-only inventory of project drafts, translations, archive, evidence, and generated pages. Tests: `make part-cite-chapter-audit-test`.

### Heading not restated as topic sentence (MD-HEADING-TOPIC-01)

A numbered section's first body-prose line — after Trace / O/M/A/C widgets, `<br>` spacers, and `*In plain terms*` gloss — must not repeat that heading as a topic sentence.

**Fails:** `**§13.2 Pro-Competition and Anti-Domination:**` immediately under `#### 13.2 Pro-Competition and Anti-Domination`.

**Use instead:** a functional lead-in (`**What this subsection does:**`) or a sentence that does not restate the numbered heading.

**Out of scope:** heading-echo run-in labels (`**Symmetric costly constraints:**` — MD-HEADING-RUNIN-01, plus MD-LIST-INTRO-01's colon rule); later self-cites after a real topic sentence; cross-chapter cites that happen to share a number.

**Audit:** `make heading-echo-topic-audit`.

### Heading not restated as a run-in label (MD-HEADING-RUNIN-01)

A section's first body line — after Trace / O/M/A/C widgets, `<br>` spacers, and `*In plain terms*` gloss — must not open with a bold run-in label that says what the heading just said. The reader has already been told the topic; the first line owes them content.

**Fails:** `**Governance as authorized structure.**` under `#### 11.1 Governance as Authorized Structure`; `**Distributed understanding:**` standing above the list under `#### 9.1 Distributed Understanding`; `**Segregation-of-duties principle.**` under `#### 11.2 Segregation of Duties` (adding a generic noun does not make it a new label).

**Use instead:** drop the label and let the sentence or list start (`At principle layer, [Governance](…) is how …`), or write a label that names something the heading does not (`**What this subsection does:**`, `**Plural detection and review:**`).

**Out of scope:** a bold heading term used as the subject of a real sentence (`**[Market Structure](…)** governs whether …`); labels sharing only one content word with the heading; run-in labels anywhere after the first body line.

**Audit:** `make heading-runin-echo-audit`.

---

### Bullet label not restated by its body (MD-LABEL-ECHO-01)

A list item written `- **Label:** body` spends the label on one idea and the body on the detail. When the body only says the label again, the reader gets the same words twice.

**Fails:** `- **Is invalid:** The seat is invalid.` (the body adds one generic noun and nothing else).

**Use instead:** merge the item into the bullet beside it, or give the label a distinct idea and let the body carry the rule.

**How it is flagged:** every content word of the label reappears in the body, in the same order; the body adds at most one other content word; and the whole body is at most 12 words. For a row containing only a linked § title, including a parenthesized link or a list lead-in, it also flags labels whose content words all appear in the linked title. Other bodies that open with `—` or `(`, contain a `§` cite, or end with `:` are skipped, as are fenced code, comments, and Trace (`<details>`) blocks. This word-based check does not detect every paraphrase.

**Audit:** `make list-label-echo-audit` (blocking; `--advisory` reports without failing); unit test `make list-label-echo-audit-test`.

### Lists of Articles in Article order (ARTICLE-LIST-ORDER-01)

When a list's items each open with a Chapter Four Article or subarticle, the items run in Article order: by the Article's roman numeral, then by subarticle letter, with the whole Article before its subarticles (**Article XVI**, then **Article XVI-A**).

**Fails:** **Article XII-B** (*Non-Imposition and Consent in Association*); **Article III-D** (*Safe Working Conditions*); and **Article VI-C** (*Nondiscrimination*), as three bullets in that order.

**Use instead:** III-D, VI-C, XII-B. Rebuild the `;` / `; and` / `.` separators after reordering, and keep any per-item qualifier with its own item.

**Exception:** where the order itself carries meaning (a priority or precedence order, a sequence of steps, a cascade), keep it and put `<!-- article-order: REASON -->` on its own line just before the list, naming the reason (for example `<!-- article-order: precedence -->`). The audit honors the marker only when a reason is given.

**How it is flagged:** a run of two or more sibling list items at the same indent, each opening with an Article cite (bold, linked, or plain), out of order. An item that does not open with an Article cite ends the run; nested lists are separate runs; fenced code is skipped. Articles cited inline in one sentence ("Articles X-B, VI-C, and IX-A") are not checked.

**Audit:** `make article-list-order-audit` (blocking; `--advisory` reports without failing; `--fix` reorders flagged lists in place, but leaves for hand editing a list whose items run on into each other, such as an item ending in "and" or "read with"); unit test `make article-list-order-audit-test`.

---

## 8. Dependency order for editing

1. Ch 1 → Ch 2–4 → Ch 5 → Ch 6 → Ch 7 → Ch 8 → Ch 9 → Ch 10 → Ch 11 → Ch 12 → Ch 13 → Ch 14 → Ch 15–17 → Ch 18 → Ch 19.
2. Then **CJS-2.3** / **CJS-3**, then **CS-2 → CS-3 → CS-4**, then **CS-5 → CS-6 → CS-8 → CS-9**.

Redundancy sweeps: center-out from Chapter Three definitions (**section 12**).

---

## 9. Anti-patterns

- Long operational checklists in the Sentient Constitution without a rights or **CJS-3** hook.
- New rights defined only in implementation files.
- Duplicate Type/Class definitions in Chapter Three (prefer CS-2/CS-3).
- Silent deletion of ambiguous article references.
- Binding text that explains the corpus's own architecture to the reader — where O/M/A/C anchors sit, how owner layers relate, or precedence already stated in Chapter Three and the Preamble (**NAV-DAC-12**, **IMPL-ROUTE-01**).
- Routing pointers to an implementation family that does not contain the named mechanics (**IMPL-ROUTE-01** pointer truth).
- Vector embeddings or naive RAG as a parallel meaning layer (postponed indefinitely; **section 5** *Retrieval locators*).
- Treating the reader-language **shipping** order as the reach ranking, or dropping Mandarin from the five (reach still ranks it first; **section 5** *Reader-language editions*).

---

## 10. Systems file split (executed)

[corpus_systems.md](corpus_systems.md) is a compatibility entrypoint; substantive CS text lives in `z_corpus_systems/` subfiles. **CS-2** is split: Part A (`cs_04.305_information_types_and_handling.md`); Part B (`cs_04.310_data_classifications.md`). Historical notes: [archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md](archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md).

---

## 11. Known cleanup notes

Live citation grammar: **CJS-2** / **CJS-3**; **CS-2** / **CS-3** / **CS-4**. Route cross-implementation choreography to CJS; local doctrine to CS / CI / CF per **section 4**. Completed cleanup notes: [archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md](archive/ARCHITECTURE_ROLLOUT_NOTES_ARCHIVED_2026-08-15.md).

---

## 12. Redundancy, overlap, and attack surface

Definitions hierarchy: **section 4**. Pass logs archived: [archive/doc_architecture_section_13_pass_logs_ARCHIVED_2026-04-29.md](archive/doc_architecture_section_13_pass_logs_ARCHIVED_2026-04-29.md). Overlap themes: [archive/doc_architecture_decision_log/OVERLAP_THEME_TABLE_ARCHIVED_2026-06-15.md](archive/doc_architecture_decision_log/OVERLAP_THEME_TABLE_ARCHIVED_2026-06-15.md).

**Safe redundancy:** one canonical exposition + pointers. **Risky:** two full definitions with different thresholds without declared precedence.

**Ongoing discipline:** grep by theme on major edits; optional `*Corpus alignment:*` footers per [README.md](README.md) and [*Corpus*](z_subcore_definitions/corpus_and_authority.md#defi13-corpus).

**Historical moves 244–369:** Archived 2026-11-08 in [archive/DOC_ARCHITECTURE_MOVES_244-369_ARCHIVED_2026-11-08.md](archive/DOC_ARCHITECTURE_MOVES_244-369_ARCHIVED_2026-11-08.md). Moves from the 370th on follow.

**Historical moves 370–465:** Archived 2026-11-11 in [archive/DOC_ARCHITECTURE_MOVES_370-465_ARCHIVED_2026-11-11.md](archive/DOC_ARCHITECTURE_MOVES_370-465_ARCHIVED_2026-11-11.md). New entries are added below, starting with the 466th move. Entries in the archive keep the section numbers and file names of their dates.

**Historical moves 466–487:** Archived 2026-11-12 in [archive/DOC_ARCHITECTURE_MOVES_466-487_ARCHIVED_2026-11-12.md](archive/DOC_ARCHITECTURE_MOVES_466-487_ARCHIVED_2026-11-12.md). Entries in the archive keep the section numbers and file names of their dates.

**Historical moves 488–497:** Archived 2026-11-14 in [archive/DOC_ARCHITECTURE_MOVES_488-497_ARCHIVED_2026-11-14.md](archive/DOC_ARCHITECTURE_MOVES_488-497_ARCHIVED_2026-11-14.md). Entries in the archive keep the section numbers and file names of their dates.

**Historical moves 498–503:** Archived 2026-11-14 in [archive/DOC_ARCHITECTURE_MOVES_498-503_ARCHIVED_2026-11-14.md](archive/DOC_ARCHITECTURE_MOVES_498-503_ARCHIVED_2026-11-14.md). New entries are added below, starting with the 504th move. Entries in the archive keep the section numbers and file names of their dates.

**Historical moves 504–543:** Archived 2026-11-15 in [archive/DOC_ARCHITECTURE_MOVES_504-543_ARCHIVED_2026-11-15.md](archive/DOC_ARCHITECTURE_MOVES_504-543_ARCHIVED_2026-11-15.md) (base commits `ea06617f`, `1927b0f8`, `daac5100`, `08bb1c03` and `d6df68b0`). Entries in the archive keep the section numbers and file names of their dates.

**Historical moves 544–568:** Archived 2026-11-16 in [archive/DOC_ARCHITECTURE_MOVES_544-568_ARCHIVED_2026-11-16.md](archive/DOC_ARCHITECTURE_MOVES_544-568_ARCHIVED_2026-11-16.md) (base commits `77652691`, `e877bce6`, then `f343a6a0`). Entries in the archive keep the section numbers and file names of their dates.

**Historical moves 569–838:** Archived 2026-11-17 in [archive/DOC_ARCHITECTURE_MOVES_569-649_ARCHIVED_2026-11-17.md](archive/DOC_ARCHITECTURE_MOVES_569-649_ARCHIVED_2026-11-17.md) (base commits `7c20c972`, `83044229`, `a79a82c3`, `8112ba1e` and `00243dd9`; the numbers 588 and 589 are unused) and, for moves 650–651 and 652–663, on 2026-11-18 in [archive/DOC_ARCHITECTURE_MOVES_650-651_ARCHIVED_2026-11-18.md](archive/DOC_ARCHITECTURE_MOVES_650-651_ARCHIVED_2026-11-18.md) (base commit `026b4f96`) and [archive/DOC_ARCHITECTURE_MOVES_652-663_ARCHIVED_2026-11-18.md](archive/DOC_ARCHITECTURE_MOVES_652-663_ARCHIVED_2026-11-18.md) (base commit `3a89bdaf`). New entries are added below, starting with the 664th move. Entries in the archive keep the section numbers and file names of their dates. Moves 664–764 were archived on 2026-11-19 in [archive/DOC_ARCHITECTURE_MOVES_664-764_ARCHIVED_2026-11-19.md](archive/DOC_ARCHITECTURE_MOVES_664-764_ARCHIVED_2026-11-19.md) (base commits `4c22ddff` and `86987dd`; the numbers are final). Moves 765–838 were archived on 2026-11-20 in [archive/DOC_ARCHITECTURE_MOVES_765-838_ARCHIVED_2026-11-20.md](archive/DOC_ARCHITECTURE_MOVES_765-838_ARCHIVED_2026-11-20.md) (base commits `ba0175c`, `70b2698`, `80f6f13`, `0544fbf`, and `8fb4507`; numbers 765–812 are final, and 813–838 were provisional under MOVE-NUMBER-01 when archived). Moves 839–873 were archived on 2026-11-21 in [archive/DOC_ARCHITECTURE_MOVES_839-873_ARCHIVED_2026-11-21.md](archive/DOC_ARCHITECTURE_MOVES_839-873_ARCHIVED_2026-11-21.md) (base commits `e7e0e0d`, `f0b653e`, and `e12c2c5`; the numbers were provisional under MOVE-NUMBER-01 when archived). Moves 874–924 were archived on 2026-11-22 in [archive/DOC_ARCHITECTURE_MOVES_874-924_ARCHIVED_2026-11-22.md](archive/DOC_ARCHITECTURE_MOVES_874-924_ARCHIVED_2026-11-22.md) (base commits `ceeee87`, `0a629ed`, and `a246db4`; the numbers were provisional under MOVE-NUMBER-01 when archived). Moves 925–957 were archived on 2026-11-23 in [archive/DOC_ARCHITECTURE_MOVES_925-957_ARCHIVED_2026-11-23.md](archive/DOC_ARCHITECTURE_MOVES_925-957_ARCHIVED_2026-11-23.md) (base commits `170da7d4`, `8f9719c`, `ab27dfe`, and `100cb93`; the numbers were provisional under MOVE-NUMBER-01 when archived). Moves 958–978 were archived on 2026-11-24 in [archive/DOC_ARCHITECTURE_MOVES_958-978_ARCHIVED_2026-11-24.md](archive/DOC_ARCHITECTURE_MOVES_958-978_ARCHIVED_2026-11-24.md) (base commit `044bc9a`; the numbers were provisional under MOVE-NUMBER-01 when archived). Moves 979–981 were archived on 2026-11-24 in [archive/DOC_ARCHITECTURE_MOVES_979-981_ARCHIVED_2026-11-24.md](archive/DOC_ARCHITECTURE_MOVES_979-981_ARCHIVED_2026-11-24.md) (base commit `6edb8e8`). Moves 982–988 were archived on 2026-11-24 in [archive/DOC_ARCHITECTURE_MOVES_982-988_ARCHIVED_2026-11-24.md](archive/DOC_ARCHITECTURE_MOVES_982-988_ARCHIVED_2026-11-24.md) (base commit `f5cd1237c`). Moves 989–995 were archived on 2026-11-24 in [archive/DOC_ARCHITECTURE_MOVES_989-995_ARCHIVED_2026-11-24.md](archive/DOC_ARCHITECTURE_MOVES_989-995_ARCHIVED_2026-11-24.md) (base commit `4d2ed5249`).

**Historical moves 996–1006:** Archived 2026-11-24 in [archive/DOC_ARCHITECTURE_MOVES_996-1006_ARCHIVED_2026-11-24.md](archive/DOC_ARCHITECTURE_MOVES_996-1006_ARCHIVED_2026-11-24.md). Entries retain their original wording.

**Historical moves 1007–1066:** Archived 2026-11-26 in [archive/DOC_ARCHITECTURE_MOVES_1007-1066_ARCHIVED_2026-11-26.md](archive/DOC_ARCHITECTURE_MOVES_1007-1066_ARCHIVED_2026-11-26.md). Entries retain their original wording.

**Historical moves 1067–1074:** Archived 2026-11-26 in [archive/DOC_ARCHITECTURE_MOVES_1067-1074_ARCHIVED_2026-11-26.md](archive/DOC_ARCHITECTURE_MOVES_1067-1074_ARCHIVED_2026-11-26.md). Entries retain their original wording.

**Historical moves 1075–1086:** Archived 2026-11-26 in [archive/DOC_ARCHITECTURE_MOVES_1075-1086_ARCHIVED_2026-11-26.md](archive/DOC_ARCHITECTURE_MOVES_1075-1086_ARCHIVED_2026-11-26.md). Entries retain their original wording.

**Historical moves 1087–1092:** Archived 2026-11-26 in [archive/DOC_ARCHITECTURE_MOVES_1087-1092_ARCHIVED_2026-11-26.md](archive/DOC_ARCHITECTURE_MOVES_1087-1092_ARCHIVED_2026-11-26.md). Entries retain their original wording.

**Historical moves 1093–1097:** Archived 2026-11-26 in [archive/DOC_ARCHITECTURE_MOVES_1093-1097_ARCHIVED_2026-11-26.md](archive/DOC_ARCHITECTURE_MOVES_1093-1097_ARCHIVED_2026-11-26.md). Entries retain their original wording.

**Historical moves 1098–1108:** Archived 2026-11-26 in [archive/DOC_ARCHITECTURE_MOVES_1098-1108_ARCHIVED_2026-11-26.md](archive/DOC_ARCHITECTURE_MOVES_1098-1108_ARCHIVED_2026-11-26.md). Entries retain their original wording.

**Historical moves 1109–1526:** Archived 2026-12-13 in [archive/DOC_ARCHITECTURE_MOVES_1109-1526_ARCHIVED_2026-12-13.md](archive/DOC_ARCHITECTURE_MOVES_1109-1526_ARCHIVED_2026-12-13.md) (base commit `e24c395`). Entries retain their original wording.

**Historical moves 1527–1789:** Archived 2026-12-14 in [archive/DOC_ARCHITECTURE_MOVES_1527-1789_ARCHIVED_2026-12-14.md](archive/DOC_ARCHITECTURE_MOVES_1527-1789_ARCHIVED_2026-12-14.md) (base commit `6bd832a3e`). Entries retain their original wording.

**Historical moves 1714–1825:** Archived 2026-12-15 in [archive/DOC_ARCHITECTURE_MOVES_1714-1825_ARCHIVED_2026-12-15.md](archive/DOC_ARCHITECTURE_MOVES_1714-1825_ARCHIVED_2026-12-15.md) (base commit `30d4da119`). Entries retain their original wording.

**Historical moves 1826–1857:** Archived 2026-12-16 in [archive/DOC_ARCHITECTURE_MOVES_1826-1857_ARCHIVED_2026-12-16.md](archive/DOC_ARCHITECTURE_MOVES_1826-1857_ARCHIVED_2026-12-16.md) (base commit `d2dc3faba`). Entries retain their original wording.

**Historical moves 1858–1900:** Archived 2026-12-17 in [archive/DOC_ARCHITECTURE_MOVES_1858-1900_ARCHIVED_2026-12-17.md](archive/DOC_ARCHITECTURE_MOVES_1858-1900_ARCHIVED_2026-12-17.md) (base commit `2cfe35e91`). Entries retain their original wording.

**Historical moves 1894–1927:** Archived 2026-12-18 in [archive/DOC_ARCHITECTURE_MOVES_1894-1927_ARCHIVED_2026-12-18.md](archive/DOC_ARCHITECTURE_MOVES_1894-1927_ARCHIVED_2026-12-18.md) (base commit `78481a77`). Entries retain their original wording.

**Historical moves 1928–1969:** Archived 2026-12-19 in [archive/DOC_ARCHITECTURE_MOVES_1928-1969_ARCHIVED_2026-12-19.md](archive/DOC_ARCHITECTURE_MOVES_1928-1969_ARCHIVED_2026-12-19.md) (base commit `ff5438558`). Entries retain their original wording.

**Historical moves 1970–2022:** Archived 2026-12-20 in [archive/DOC_ARCHITECTURE_MOVES_1970-2022_ARCHIVED_2026-12-20.md](archive/DOC_ARCHITECTURE_MOVES_1970-2022_ARCHIVED_2026-12-20.md) (base commit `e8101d7ec`). Entries retain their original wording.

**Historical moves 2023–2061:** Archived 2026-12-21 in [archive/DOC_ARCHITECTURE_MOVES_2023-2061_ARCHIVED_2026-12-21.md](archive/DOC_ARCHITECTURE_MOVES_2023-2061_ARCHIVED_2026-12-21.md) (base commit `3b229af34`). Entries retain their original wording.

**Historical moves 2062–2112:** Archived 2026-12-22 in [archive/DOC_ARCHITECTURE_MOVES_2062-2112_ARCHIVED_2026-12-22.md](archive/DOC_ARCHITECTURE_MOVES_2062-2112_ARCHIVED_2026-12-22.md) (base commit `995c690a4`). Entries retain their original wording.

**Historical moves 2113–2216:** Archived 2026-12-23 in [archive/DOC_ARCHITECTURE_MOVES_2113-2216_ARCHIVED_2026-12-23.md](archive/DOC_ARCHITECTURE_MOVES_2113-2216_ARCHIVED_2026-12-23.md) (base commit `52cf7348d`). Entries retain their original wording.

**Historical moves 2217–2344:** Archived 2026-12-24 in [archive/DOC_ARCHITECTURE_MOVES_2217-2344_ARCHIVED_2026-12-24.md](archive/DOC_ARCHITECTURE_MOVES_2217-2344_ARCHIVED_2026-12-24.md) (base commit `309c7c3f2`). Entries retain their original wording.

**Historical moves 2296–2511:** Archived 2026-12-25 in [archive/DOC_ARCHITECTURE_MOVES_2296-2511_ARCHIVED_2026-12-25.md](archive/DOC_ARCHITECTURE_MOVES_2296-2511_ARCHIVED_2026-12-25.md) (base commit `38bc5a907`). Entries retain their original wording.

**Historical moves 2481–2633:** Archived 2026-12-26 in [archive/DOC_ARCHITECTURE_MOVES_2481-2633_ARCHIVED_2026-12-26.md](archive/DOC_ARCHITECTURE_MOVES_2481-2633_ARCHIVED_2026-12-26.md) (base commit `0a3519486`). Entries retain their original wording.

**Historical moves 2626–2812:** Archived 2026-12-27 in [archive/DOC_ARCHITECTURE_MOVES_2626-2812_ARCHIVED_2026-12-27.md](archive/DOC_ARCHITECTURE_MOVES_2626-2812_ARCHIVED_2026-12-27.md) (base commit `27e5f83a1b`). Entries retain their original wording.

**Historical moves 2813–2890:** Archived 2026-12-28 in [archive/DOC_ARCHITECTURE_MOVES_2813-2890_ARCHIVED_2026-12-28.md](archive/DOC_ARCHITECTURE_MOVES_2813-2890_ARCHIVED_2026-12-28.md) (base commit `7905011e`). Entries retain their original wording.

**Historical moves 2891–2999:** Archived 2026-12-29 in [archive/DOC_ARCHITECTURE_MOVES_2891-2999_ARCHIVED_2026-12-29.md](archive/DOC_ARCHITECTURE_MOVES_2891-2999_ARCHIVED_2026-12-29.md) (base commit `b4bcb93a0a`). Entries retain their original wording.

**Historical moves 3017–3028:** Archived 2026-12-30 in [archive/DOC_ARCHITECTURE_MOVES_3017-3028_ARCHIVED_2026-12-30.md](archive/DOC_ARCHITECTURE_MOVES_3017-3028_ARCHIVED_2026-12-30.md) (base commit `7e6a38304`). Entries retain their original wording.

**Three thousand one hundred and thirty-second move (Split 24 longest remaining score-12 unsigned pure-prose very-long-sentence readability candidates — readability top-candidates batch 38, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 24 score-12 unsigned pure-prose `very-long-sentence` candidates (40–41 words) across 21 files (`subcore_08.020_system_alignment_certification_evaluation.md`, `subcore_12.010_special_locks.md`, `subcore_15.020_forum_case_seats_contest_routing.md`, `subcore_16.020_stage_targets_outer_bounds.md`, `subcore_17.010_taxation.md`, `subcore_19.070_public_function_handover.md` (2), `subcore_20.010_non_regression_determinations.md`, `z_corpus_forum/cf_15.420_appeal_secondary_review_exhaustion_pathways.md`, `z_corpus_forum/cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md`, `z_corpus_forum/cf_15.445_performance_backlog_publication_accessibility.md`, `z_corpus_institutions/ci_08.210_classification_linked_institutional_obligations.md`, `z_corpus_joint_structure/cjs_03.125_accountability_operations.md`, `z_corpus_joint_structure/cjs_03.140_odef_parse_mechanics.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (2), `z_subcore_definitions/governance_architecture.md`, `z_subcore_definitions/sentience_and_personhood.md`, `z_subcore_offices/subcore_07.finance_monetary.md`, `z_subcore_offices/subcore_07.finance_reserve.md`, `z_subcore_offices/subcore_07.oversight_exceptional_powers_review.md`, `z_subcore_offices/subcore_07.records_disclosure.md`, and `z_subcore_offices/subcore_07.technical_research_evaluation.md` (2), reducing the score-12 unsigned pure-prose `very-long-sentence` backlog below 100 to 91); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and thirty-third move (Keep a youth seat and a Public Backup Office seat among the auditors of each drawing facility, custodian, asked in session, 2026-12-30; changes meaning).** At the custodian's request, the auditors in Subcore 19-D §9.5 always include at least one holder of a Youth Seat and at least one member of the Public Backup Office's reserve corps. Each facility has at least three auditors, because a Youth Seat must be a minority of the seats. The Public Backup Office and Public Audit Office files say the same.

**Three thousand one hundred and thirty-fourth move (Split 30 longest remaining score-12 unsigned pure-prose very-long-sentence readability candidates — readability top-candidates batch 39, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 score-12 unsigned pure-prose `very-long-sentence` candidates (40 words) across 23 files (`subcore_08.020_system_alignment_certification_evaluation.md`, `subcore_08.070_duties_by_system_class.md`, `subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md`, `subcore_09.060_institutional_alignment_certification_records_recertification.md`, `subcore_12.030_consequence_orders_dissolution.md` (2), `subcore_16.030_forum_continuity.md`, `subcore_16.040_forum_record_retention_custody.md`, `subcore_18.060_exceptional_powers_oversight.md`, `subcore_20.010_non_regression_determinations.md`, `z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md`, `z_corpus_forum/cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md`, `z_corpus_institutions/ci_04.275_adoption_transition_governance_institutional_evolution.md`, `z_corpus_institutions/ci_07.210_public_stewardship_office_templates_forms.md`, `z_corpus_institutions/ci_08.210_classification_linked_institutional_obligations.md`, `z_corpus_institutions/ci_19.205_appointment_competency_rotation_removal.md`, `z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md` (5), `z_corpus_joint_structure/cjs_03.120_participation_operations.md`, `z_corpus_joint_structure/cjs_03.125_accountability_operations.md`, `z_corpus_systems/cs_04.345_design_testing_verification_deployment.md` (2), `z_corpus_systems/cs_08.305_system_classification_machinery.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (2), and `z_subcore_offices/subcore_07.records_creation_and_invention.md`, reducing the score-12 unsigned pure-prose `very-long-sentence` backlog from 91 to 61); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and thirty-fifth move (Split 31 longest remaining score-12 unsigned pure-prose very-long-sentence readability candidates — readability top-candidates batch 40, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 31 score-12 unsigned pure-prose `very-long-sentence` candidates (39–40 words) across 26 files (`subcore_10.020_standing_assessment.md`, `subcore_12.020_protective_containment_and_stasis.md`, `subcore_12.030_consequence_orders_dissolution.md` (2), `subcore_16.020_stage_targets_outer_bounds.md`, `z_corpus_forum/cf_15.420_appeal_secondary_review_exhaustion_pathways.md`, `z_corpus_forum/cf_15.445_performance_backlog_publication_accessibility.md`, `z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md`, `z_corpus_institutions/ci_15.205_procedure_integrity_contestability_secondary_review.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md`, `z_corpus_joint_structure/cjs_03.125_accountability_operations.md` (2), `z_corpus_systems/cs_04.340_system_requirements.md`, `z_corpus_systems/cs_04.345_design_testing_verification_deployment.md`, `z_corpus_systems/cs_04.350_adoption_transition_constitution_migration_governance.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (3), `z_subcore_definitions/development_family_care.md`, `z_subcore_definitions/efficiency_capacity_dependency.md`, `z_subcore_definitions/force_and_coercion.md`, `z_subcore_definitions/forums_and_routing.md`, `z_subcore_definitions/labor_and_economic_floor.md`, `z_subcore_definitions/living_conditions_and_belonging.md`, `z_subcore_definitions/markets_incentives_innovation.md`, `z_subcore_definitions/privacy_and_information.md`, `z_subcore_definitions/safety_resilience_emergency.md`, `z_subcore_definitions/systems_institutions_charters.md`, `z_subcore_offices/subcore_07.finance_financial_supervision.md`, `z_subcore_offices/subcore_07.finance_tax.md`, and `z_subcore_offices/subcore_07.technical_research_evaluation.md`, reducing the score-12 unsigned pure-prose `very-long-sentence` backlog from 61 to 31); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and thirty-sixth move (Split final 31 score-12 unsigned pure-prose very-long-sentence readability candidates — readability top-candidates batch 41, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split the final 31 score-12 unsigned pure-prose `very-long-sentence` candidates (35–39 words) across 25 files (`subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md`, `subcore_10.010_standing_record_event_types_fields_custody.md`, `subcore_10.020_standing_assessment.md`, `subcore_12.020_protective_containment_and_stasis.md`, `subcore_12.030_consequence_orders_dissolution.md`, `subcore_19.060_binding_collective_choice.md`, `subcore_20.010_non_regression_determinations.md` (2), `z_corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md`, `z_corpus_forum/cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md`, `z_corpus_institutions/ci_04.250_community_life_voluntary_association_non_instrumental_time.md`, `z_corpus_institutions/ci_04.275_adoption_transition_governance_institutional_evolution.md` (2), `z_corpus_institutions/ci_08.210_classification_linked_institutional_obligations.md`, `z_corpus_institutions/ci_12.210_institutional_failure_dissolution.md`, `z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md` (2), `z_corpus_joint_structure/cjs_03.125_accountability_operations.md` (2), `z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md`, `z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md`, `z_corpus_systems/cs_04.345_design_testing_verification_deployment.md` (2), `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (2), `z_subcore_definitions/force_and_coercion.md`, `z_subcore_definitions/institutional_certification.md`, `z_subcore_offices/subcore_07.oversight_exceptional_powers_review.md`, `z_subcore_offices/subcore_07.records_disclosure.md`, and `z_subcore_offices/subcore_07.services_remedy_and_restoration.md`, driving the score-12 unsigned pure-prose `very-long-sentence` backlog from 31 to 0 outside the two shrink-only baselined lines in `subcore_09.060` and `cjs_14.105` and the custodian's active `subcore_19.040_sortition_integrity.md` file); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and thirty-seventh move (Give the technical staff of each drawing facility the same youth and backup seats as its auditors, custodian, asked in session, 2026-12-30; changes meaning).** For redundancy and transparency, the custodian asked that the technical staff in Subcore 19-D §9.5 also include a youth seat and a member from the Public Backup Office. The rule for both seats now covers the technical staff and the auditors alike, with at least three members in each group. The Public Backup Office file says the same.

**Three thousand one hundred and thirty-eighth move (Add youth seats to the drawers and observers of public draws, custodian, asked in session, 2026-12-30; changes meaning).** At the custodian's request, each of the four groups in a crew under Subcore 19-D §10.4 has at least one youth seat. To supply them, each pool keeps youth places, by default one tenth of the pool, which the new §10.2.2 fills by lot alone, since the young have had less time to earn contribution credit. Developing sentients may ask for a youth place but are still never called.

The later parts of §10.2 are renumbered, and §12.1 has the pool draw fill the youth places first.

**Three thousand one hundred and thirty-ninth move (Split top 24 score 13–26 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 42, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 24 unsigned non-table, non-metadata bullet and blockquote `very-long-sentence` lines (clearing all remaining score 15–26 lines plus the longest score-13 line) across 17 files (`subcore_08.020_system_alignment_certification_evaluation.md` (5), `subcore_10.040_standing_measurement.md`, `subcore_10.060_standing_integration.md` (2), `subcore_12.030_consequence_orders_dissolution.md`, `subcore_14.010_misconduct_pattern_applications.md`, `subcore_15.020_forum_case_seats_contest_routing.md`, `subcore_17.010_taxation.md`, `subcore_19.030_voting_entitlement.md`, `subcore_19.050_role_holders_interpretive_bodies.md`, `subcore_20.010_non_regression_determinations.md`, `z_corpus_forum/cf_00.405_registry_and_reading_rules.md`, `z_corpus_institutions/ci_04.215_resource_stewardship_incentive_integrity.md`, `z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md` (2), `z_corpus_joint_structure/cjs_14.105_application_vignettes.md`, `z_corpus_systems/cs_00.305_registry_and_reading_rules.md` (2), `z_corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md`, and `z_corpus_systems/cs_08.305_system_classification_machinery.md`, reducing unsigned non-table, non-metadata bullet/blockquote score >= 13 lines from 78 to 54); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fortieth move (Split 27 longest remaining score-13 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 43, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 27 unsigned non-table, non-metadata bullet and blockquote score-13 `very-long-sentence` lines (52–73 words) across 21 files (`subcore_08.020_system_alignment_certification_evaluation.md`, `subcore_09.010_institution_class_evaluation_items.md`, `subcore_09.050_new_material_authority_system_reopening.md` (3), `subcore_09.060_institutional_alignment_certification_records_recertification.md`, `subcore_10.010_standing_record_event_types_fields_custody.md`, `subcore_10.020_standing_assessment.md` (4), `subcore_11.010_recency_competency_clearance.md`, `subcore_12.010_special_locks.md`, `subcore_13.010_cross_adopter_checks_remedy_durability.md`, `subcore_19.010_governance_disclosure.md`, `z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md`, `z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md`, `z_corpus_systems/cs_00.305_registry_and_reading_rules.md`, `z_corpus_systems/cs_04.345_design_testing_verification_deployment.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md`, `z_subcore_definitions/efficiency_capacity_dependency.md`, `z_subcore_definitions/materiality_and_scrutiny.md`, `z_subcore_offices/subcore_07.living_housing.md`, `z_subcore_offices/subcore_07.planning_backup.md` (2), `z_subcore_offices/subcore_07.technical_root_cause_evaluation.md`, and `z_subcore_offices/subcore_07.technical_standards.md`, reducing unsigned non-table, non-metadata bullet/blockquote score >= 13 lines from 54 to 27); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and forty-first move (Define Competency Gate, Public Draw, and Sortition, and explain the draw terms before Subcore 19-D uses them, custodian decision, asked in session, 2026-12-30; adds definitions, changes no rule).** The custodian found §10.2 of Subcore 19-D pointing ahead to a pool draw that §12.1 explained later, and asked what definitions Chapter Three needs. The pool draw is now §10.3, right after Filling the Pools. New §9.1 Draw Terms explains the terms used only in that file. Section 12 is now The Draws at Each Sitting. The sections in between are renumbered, and links to them are repointed.

Three terms used across many files had no entry in Chapter Three: Def.A-S3.10 Competency Gate, Def.A-S3.11 Public Draw, and Def.A-S3.12 Sortition. They restate what the rules already say. Signed files gain only links, new section numbers, or, in the Chapter Three directory, the three names, so they keep their sign-off.

**Three thousand one hundred and forty-second move (Split final 27 score-13 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 44, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split the final 27 unsigned non-table, non-metadata bullet and blockquote score-13 `very-long-sentence` lines (44–52 words) across 21 files (`subcore_08.020_system_alignment_certification_evaluation.md`, `subcore_08.030_certification_seats_forum_roles_sequence.md`, `subcore_08.060_system_alignment_certification_records_recertification.md`, `subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md`, `subcore_10.010_standing_record_event_types_fields_custody.md`, `subcore_10.020_standing_assessment.md` (2), `subcore_11.010_recency_competency_clearance.md` (2), `subcore_12.010_special_locks.md` (2), `subcore_12.030_consequence_orders_dissolution.md` (2), `subcore_17.010_taxation.md`, `subcore_18.070_defense.md`, `subcore_20.010_non_regression_determinations.md`, `z_corpus_joint_structure/cjs_03.130_continuity_operations.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (2), `z_subcore_definitions/governance_architecture.md`, `z_subcore_offices/subcore_07.finance_monetary.md`, `z_subcore_offices/subcore_07.finance_tax.md`, `z_subcore_offices/subcore_07.markets_market_integrity.md`, `z_subcore_offices/subcore_07.oversight_audit.md` (2), `z_subcore_offices/subcore_07.records_data_protection.md`, and `z_subcore_offices/subcore_07.records_disclosure.md`, driving unsigned non-table, non-metadata bullet/blockquote score >= 13 lines from 27 to 0); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and forty-third move (Split 30 longest score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 45, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (49–57 words, clearing all 50+ word items) across 19 files (`subcore_08.020_system_alignment_certification_evaluation.md`, `subcore_08.040_system_alignment_certification_forum_process_outcomes.md`, `subcore_08.060_system_alignment_certification_records_recertification.md`, `subcore_09.020_institutional_alignment_certification_evaluation.md` (2), `subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md`, `subcore_09.050_new_material_authority_system_reopening.md` (5), `subcore_10.020_standing_assessment.md` (3), `subcore_11.010_recency_competency_clearance.md` (2), `subcore_12.010_special_locks.md`, `subcore_12.030_consequence_orders_dissolution.md` (3), `subcore_13.010_cross_adopter_checks_remedy_durability.md`, `subcore_18.070_defense.md`, `subcore_19.070_public_function_handover.md`, `z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md`, `z_corpus_forum/cf_15.435_independent_investigative_service_prosecution_interface.md`, `z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md` (2), `z_corpus_systems/cs_00.305_registry_and_reading_rules.md`, `z_subcore_definitions/standing.md`, and `z_subcore_definitions/stewardship_and_trust.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 517 to 487); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and forty-fourth move (Say that serving in a public draw neither earns nor spends contribution credit, custodian, asked in session, 2026-12-30; changes meaning).** At the custodian's request, Subcore 19-D §10.2.3 now says so. Chapter Eleven §4.6.1 lets paid work earn credit only for benefit beyond its pay, so the rule states that the pay covers serving in full. Chapter Eleven needs no change.

**Three thousand one hundred and forty-fifth move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 46, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (47–49 words, clearing all 48–49w items) across 24 files (`subcore_04.080_securing_essentials.md`, `subcore_08.020_system_alignment_certification_evaluation.md`, `subcore_10.020_standing_assessment.md` (4), `subcore_10.030_route_descriptor_constitutional_input_tables.md`, `subcore_10.040_standing_measurement.md` (2), `subcore_12.010_special_locks.md`, `subcore_12.030_consequence_orders_dissolution.md` (2), `subcore_17.010_taxation.md`, `subcore_18.070_defense.md`, `z_corpus_institutions/ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md`, `z_corpus_institutions/ci_18.205_institutional_accountability_sanctions.md`, `z_corpus_institutions/ci_18.210_remedy_systems_institutional_redress_capacity.md`, `z_corpus_systems/cs_00.305_registry_and_reading_rules.md`, `z_corpus_systems/cs_00.310_scope_purpose_identifier_rules.md`, `z_corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md`, `z_subcore_definitions/development_family_care.md`, `z_subcore_definitions/inter_adopter_relations.md`, `z_subcore_definitions/interpretation_and_compliance.md`, `z_subcore_definitions/standing.md`, `z_subcore_definitions/system_certification.md`, `z_subcore_offices/subcore_07.finance_monetary.md`, `z_subcore_offices/subcore_07.finance_reserve.md`, `z_subcore_offices/subcore_07.oversight_inspection.md`, and `z_subcore_offices/subcore_07.planning_backup.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 487 to 457); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and forty-sixth move (Number the steps of the pool draw and qualify when a developing sentient is not called, custodian, asked in session, 2026-12-30; clarification).** At the custodian's request, Subcore 19-D §10.3 The Pool Draw is split into §10.3.1 When and Where, §10.3.2 Who Runs It, §10.3.3 The Rounds, and §10.3.4 Long Lists, with the rounds as a numbered list and the rules unchanged. §10.2.4 said that a developing sentient is not called. It now says this of one who has not asked to serve, and points to the youth places for one who has.

**Three thousand one hundred and forty-seventh move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 47, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (46–47 words, clearing all 47w items) across 17 files (`subcore_08.020_system_alignment_certification_evaluation.md` (6), `subcore_08.030_certification_seats_forum_roles_sequence.md` (2), `subcore_08.040_system_alignment_certification_forum_process_outcomes.md`, `subcore_08.050_system_certification_record_contents.md`, `subcore_08.060_system_alignment_certification_records_recertification.md` (2), `subcore_09.010_institution_class_evaluation_items.md`, `subcore_09.020_institutional_alignment_certification_evaluation.md` (2), `subcore_09.030_institutional_certification_seats_sequence_readiness.md` (2), `subcore_09.050_new_material_authority_system_reopening.md` (3), `subcore_10.020_standing_assessment.md`, `subcore_12.010_special_locks.md`, `subcore_15.020_forum_case_seats_contest_routing.md` (2), `subcore_18.060_exceptional_powers_oversight.md`, `subcore_18.070_defense.md`, `z_corpus_joint_structure/cjs_03.130_continuity_operations.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md` (2), and `z_subcore_definitions/sentience_and_personhood.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 457 to 427); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and forty-eighth move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 48, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (45–46 words, clearing all 46w items and breaking below 400) across 24 files (`subcore_08.030_certification_seats_forum_roles_sequence.md`, `subcore_09.060_institutional_alignment_certification_records_recertification.md` (2), `subcore_10.020_standing_assessment.md` (2), `subcore_11.010_recency_competency_clearance.md` (2), `subcore_12.010_special_locks.md`, `subcore_12.030_consequence_orders_dissolution.md`, `subcore_15.010_forum_intake_default_venue.md`, `subcore_19.010_governance_disclosure.md` (2), `z_corpus_institutions/ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md`, `z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md`, `z_corpus_institutions/ci_12.210_institutional_failure_dissolution.md`, `z_corpus_joint_structure/cjs_03.130_continuity_operations.md`, `z_corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md`, `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md`, `z_subcore_definitions/governance_architecture.md`, `z_subcore_definitions/markets_incentives_innovation.md`, `z_subcore_definitions/materiality_and_scrutiny.md`, `z_subcore_definitions/sentience_and_personhood.md` (3), `z_subcore_definitions/systems_institutions_charters.md`, `z_subcore_definitions/truth_and_publication.md`, `z_subcore_offices/subcore_07.finance_reserve.md`, `z_subcore_offices/subcore_07.living_housing.md`, `z_subcore_offices/subcore_07.security_external_intelligence.md`, and `z_subcore_offices/subcore_07.services_remedy_and_restoration.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 427 to 397); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and forty-ninth move (Split 26 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 49, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 26 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (45 words) across 15 files (`subcore_08.030_certification_seats_forum_roles_sequence.md` (2), `subcore_09.030_institutional_certification_seats_sequence_readiness.md`, `subcore_09.050_new_material_authority_system_reopening.md`, `subcore_10.020_standing_assessment.md` (7), `subcore_12.030_consequence_orders_dissolution.md`, `subcore_15.010_forum_intake_default_venue.md`, `subcore_16.010_shared_technical_standards.md`, `subcore_16.020_stage_targets_outer_bounds.md`, `subcore_16.030_forum_continuity.md`, `subcore_16.040_forum_record_retention_custody.md`, `subcore_17.010_taxation.md` (3), `z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md` (2), `z_corpus_institutions/ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md`, `z_corpus_institutions/ci_04.275_adoption_transition_governance_institutional_evolution.md`, and `z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md` (2), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 397 to 369 outside `CH10-DUPLICATION-01` baselined lines in `subcore_09.060`); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fiftieth move (Hold the pool draw every month, custodian, asked in session, 2026-12-30; changes meaning).** The custodian asked for a monthly pool draw, since draws are already held monthly and new residents could then take part sooner. In Subcore 19-D §§10.2 and 10.3, a member now keeps a place for a pool term, by default twelve months, and each monthly draw fills only the places that open. The whole pool is not replaced each month, because that would mean about a thousand new members in every region every month. A request stays on the list until it is met or withdrawn.

A member who serves leaves the pool. At the custodian's request, the limit of one crew in a calendar year stays. Someone picked for two crews serves in the first. The first pool is sorted by lot into twelve groups, so that places open from the start (§12.5). The pool term is registered as a fixed period in `tools/time_reference_registry.json`. Sections 9.1.1, 9.2, 10.6, 11, 11.4, 12, and 13.2 follow. The Electoral Office file only names the draw as monthly, so it keeps its sign-off.

**Three thousand one hundred and fifty-first move (List the four groups in a crew, custodian, asked in session, 2026-12-30; clarification).** At the custodian's request, Subcore 19-D §10.5 Crews now lists the four groups in a crew one by one, says what each does, and explains with an example how the lot fills them after the youth seats. The section is split into §10.5.1 Making Up a Crew and §10.5.2 Which Draws a Crew Serves. The rules are the same.

**Three thousand one hundred and fifty-second move (Explain step by step how each crew is picked, custodian, asked in session, 2026-12-30; clarification).** At the custodian's request, Subcore 19-D §10.6 Picking the Next Crew now opens by saying that each draw at a sitting settles its own result and then draws a later crew. Three numbered subsections, §§10.6.1 to 10.6.3, set out why every facility has a standby group, who reports and who serves, and which draw picks which crew. It also says that a standby group must be large enough to supply every crew the sitting needs, which the published size had left unsaid. The other rules are the same.

**Three thousand one hundred and fifty-third move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 50, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (44–45 words, clearing all remaining 45w items) across 24 files (`subcore_08.020_system_alignment_certification_evaluation.md` (2), `subcore_09.020_institutional_alignment_certification_evaluation.md`, `subcore_09.060_institutional_alignment_certification_records_recertification.md`, `subcore_10.010_standing_record_event_types_fields_custody.md`, `subcore_10.020_standing_assessment.md` (2), `subcore_10.040_standing_measurement.md`, `subcore_10.050_integration_record_processing_order.md`, `subcore_10.060_standing_integration.md`, `subcore_12.010_special_locks.md` (2), `subcore_12.020_protective_containment_and_stasis.md`, `subcore_12.030_consequence_orders_dissolution.md`, `z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md`, `z_corpus_joint_structure/cjs_03.130_continuity_operations.md`, `z_corpus_systems/cs_00.305_registry_and_reading_rules.md`, `z_corpus_systems/cs_04.345_design_testing_verification_deployment.md`, `z_subcore_definitions/force_and_coercion.md`, `z_subcore_definitions/governance_architecture.md` (2), `z_subcore_definitions/sentience_and_personhood.md` (2), `z_subcore_definitions/standing.md`, `z_subcore_definitions/system_certification.md`, `z_subcore_definitions/systems_institutions_charters.md`, `z_subcore_definitions/truth_and_publication.md`, and `z_subcore_offices/subcore_07.planning_backup.md` (2), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 369 to 339); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fifty-fourth move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 51, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (44 words) across 25 files (`subcore_12.030_consequence_orders_dissolution.md` (2), `subcore_13.010_cross_adopter_checks_remedy_durability.md`, `subcore_15.010_forum_intake_default_venue.md`, `subcore_18.060_exceptional_powers_oversight.md`, `subcore_19.010_governance_disclosure.md`, `subcore_19.020_selection_funding.md`, `subcore_19.030_voting_entitlement.md` (2), `subcore_19.050_role_holders_interpretive_bodies.md`, `subcore_19.060_binding_collective_choice.md`, `subcore_19.070_public_function_handover.md` (2), `z_corpus_institutions/ci_07.210_public_stewardship_office_templates_forms.md`, `z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md`, `z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md` (2), `z_corpus_joint_structure/cjs_03.120_participation_operations.md`, `z_corpus_systems/cs_00.305_registry_and_reading_rules.md`, `z_subcore_definitions/development_family_care.md`, `z_subcore_definitions/efficiency_capacity_dependency.md`, `z_subcore_definitions/governance_architecture.md` (2), `z_subcore_definitions/inter_adopter_relations.md`, `z_subcore_definitions/labor_and_economic_floor.md`, `z_subcore_definitions/living_conditions_and_belonging.md`, `z_subcore_definitions/materiality_and_scrutiny.md`, `z_subcore_definitions/standing.md`, and `z_subcore_offices/subcore_07.finance_tax.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 339 to 309); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fifty-fifth move (Split 29 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 52, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 29 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (43–44 words, clearing all remaining 44w items and breaking below 300) across 22 files (`subcore_08.020_system_alignment_certification_evaluation.md` (3), `subcore_08.040_system_alignment_certification_forum_process_outcomes.md`, `subcore_08.060_system_alignment_certification_records_recertification.md`, `subcore_09.010_institution_class_evaluation_items.md`, `subcore_09.030_institutional_certification_seats_sequence_readiness.md`, `subcore_09.060_institutional_alignment_certification_records_recertification.md` (2), `subcore_13.010_cross_adopter_checks_remedy_durability.md`, `subcore_15.010_forum_intake_default_venue.md`, `subcore_15.020_forum_case_seats_contest_routing.md` (3), `subcore_17.010_taxation.md`, `subcore_18.060_exceptional_powers_oversight.md` (2), `subcore_18.070_defense.md`, `subcore_19.070_public_function_handover.md`, `subcore_20.010_non_regression_determinations.md`, `z_corpus_institutions/ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md`, `z_corpus_institutions/ci_15.210_cross_institution_coordination_escalation.md`, `z_subcore_offices/subcore_07.markets_labor.md`, `z_subcore_offices/subcore_07.markets_market_integrity.md`, `z_subcore_offices/subcore_07.oversight_exceptional_powers_review.md`, `z_subcore_offices/subcore_07.records_creation_and_invention.md`, `z_subcore_offices/subcore_07.records_data_protection.md`, and `z_subcore_offices/subcore_07.technical_root_cause_evaluation.md` (2), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 309 to 279 outside `CH10-DUPLICATION-01` baselined lines in `subcore_09.060`); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fifty-sixth move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 53, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (42–43 words, clearing all remaining 43w items and breaking below 250) across 21 files (`subcore_08.020_system_alignment_certification_evaluation.md`, `z_corpus_institutions/ci_18.205_institutional_accountability_sanctions.md`, `z_corpus_joint_structure/cjs_03.120_participation_operations.md`, `z_corpus_joint_structure/cjs_03.125_accountability_operations.md` (4), `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md`, `z_subcore_definitions/development_family_care.md` (3), `z_subcore_definitions/efficiency_capacity_dependency.md`, `z_subcore_definitions/forums_and_routing.md`, `z_subcore_definitions/governance_architecture.md`, `z_subcore_definitions/harm_and_proportionality.md`, `z_subcore_definitions/privacy_and_information.md`, `z_subcore_definitions/sentience_and_personhood.md` (2), `z_subcore_definitions/standing.md` (2), `z_subcore_definitions/system_certification.md`, `z_subcore_definitions/truth_and_publication.md` (3), `z_subcore_offices/subcore_07.finance_reserve.md`, `z_subcore_offices/subcore_07.living_housing.md`, `z_subcore_offices/subcore_07.records_archives.md`, `z_subcore_offices/subcore_07.records_creation_and_invention.md`, `z_subcore_offices/subcore_07.records_disclosure.md`, and `z_subcore_offices/subcore_07.technical_research_evaluation.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 279 to 249); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fifty-seventh move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 54, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (42 words) across 23 files (`subcore_09.010_institution_class_evaluation_items.md`, `subcore_09.020_institutional_alignment_certification_evaluation.md`, `subcore_09.050_new_material_authority_system_reopening.md` (4), `subcore_10.020_standing_assessment.md` (2), `subcore_10.040_standing_measurement.md`, `subcore_12.010_special_locks.md`, `subcore_12.020_protective_containment_and_stasis.md` (2), `subcore_12.030_consequence_orders_dissolution.md`, `subcore_18.060_exceptional_powers_oversight.md`, `subcore_18.070_defense.md` (2), `subcore_19.010_governance_disclosure.md`, `subcore_19.020_selection_funding.md`, `z_corpus_forum/cf_15.405_forum_formation_chamber_structure.md`, `z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md` (2), `z_corpus_institutions/ci_07.210_public_stewardship_office_templates_forms.md`, `z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md`, `z_corpus_joint_structure/cjs_03.115_audit_process.md`, `z_corpus_joint_structure/cjs_03.130_continuity_operations.md`, `z_corpus_systems/cs_08.305_system_classification_machinery.md`, `z_corpus_systems/cs_19.305_critical_system_stewardship.md`, `z_subcore_definitions/development_family_care.md`, and `z_subcore_definitions/forums_and_routing.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 249 to 219); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fifty-eighth move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 55, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (42 words, breaking below 200) across 24 files (`z_subcore_definitions/governance_architecture.md`, `z_subcore_definitions/inter_adopter_relations.md` (2), `z_subcore_definitions/interpretation_and_compliance.md`, `z_subcore_definitions/living_conditions_and_belonging.md`, `z_subcore_definitions/markets_incentives_innovation.md`, `z_subcore_definitions/materiality_and_scrutiny.md` (2), `z_subcore_definitions/sentience_and_personhood.md`, `z_subcore_definitions/standing.md`, `z_subcore_definitions/system_certification.md`, `z_subcore_definitions/systems_institutions_charters.md`, `z_subcore_definitions/timing_and_urgency.md`, `z_subcore_offices/subcore_07.finance_financial_supervision.md`, `z_subcore_offices/subcore_07.finance_monetary.md`, `z_subcore_offices/subcore_07.finance_reserve.md` (3), `z_subcore_offices/subcore_07.finance_tax.md`, `z_subcore_offices/subcore_07.living_education.md`, `z_subcore_offices/subcore_07.living_essentials_supply.md`, `z_subcore_offices/subcore_07.living_housing.md`, `z_subcore_offices/subcore_07.living_support_and_care.md` (2), `z_subcore_offices/subcore_07.markets_labor.md`, `z_subcore_offices/subcore_07.markets_market_integrity.md`, `z_subcore_offices/subcore_07.markets_registry_and_licensing.md`, `z_subcore_offices/subcore_07.oversight_audit.md` (2), and `z_subcore_offices/subcore_07.oversight_exceptional_powers_review.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 219 to 189); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and fifty-ninth move (Rewrite how each crew is picked, custodian, asked in session, 2026-12-30; clarification).** The custodian found the opening of Subcore 19-D §10.6 impossible to follow. It said that every draw at a sitting settles its own result and then picks a crew, which is not true of the randomizer draw, whose only task is to pick a crew. A table in §10.6.1 now shows which draw picks which crew, followed by an example of one sitting. Section 10.6.2 gives the steps, and §10.6.3 says when the names are opened.

Standby groups and the crews for the pool draws are now §§10.6.4 and 10.6.5. The one addition is that the Electoral Office calls in the members once their names are opened.

**Three thousand one hundred and sixtieth move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 56, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (37–42 words) across 12 files (`subcore_04.080_securing_essentials.md`, `subcore_08.020_system_alignment_certification_evaluation.md` (5), `subcore_08.040_system_alignment_certification_forum_process_outcomes.md` (3), `subcore_08.070_duties_by_system_class.md`, `subcore_09.010_institution_class_evaluation_items.md` (3), `subcore_09.020_institutional_alignment_certification_evaluation.md` (2), `subcore_09.030_institutional_certification_seats_sequence_readiness.md` (3), `subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md`, `subcore_09.050_new_material_authority_system_reopening.md`, `subcore_09.060_institutional_alignment_certification_records_recertification.md` (3), `subcore_10.010_standing_record_event_types_fields_custody.md` (2), and `subcore_10.020_standing_assessment.md` (5), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 189 to 159); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and sixty-first move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 57, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (34–41 words) across 15 files (`subcore_10.020_standing_assessment.md` (3), `subcore_10.040_standing_measurement.md`, `subcore_10.060_standing_integration.md`, `subcore_11.010_recency_competency_clearance.md` (3), `subcore_12.010_special_locks.md` (3), `subcore_12.020_protective_containment_and_stasis.md` (2), `subcore_12.030_consequence_orders_dissolution.md` (6), `subcore_14.010_misconduct_pattern_applications.md`, `subcore_15.020_forum_case_seats_contest_routing.md`, `subcore_16.030_forum_continuity.md`, `subcore_17.010_taxation.md`, `subcore_18.060_exceptional_powers_oversight.md` (3), `subcore_19.030_voting_entitlement.md`, `subcore_19.050_role_holders_interpretive_bodies.md`, `subcore_19.070_public_function_handover.md`, and `z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 159 to 129); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and sixty-second move (Split 30 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 58, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 30 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (35–43 words, breaking below 100) across 17 files (`z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md`, `z_corpus_forum/cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md`, `z_corpus_forum/cf_15.435_independent_investigative_service_prosecution_interface.md`, `z_corpus_forum/cf_15.445_performance_backlog_publication_accessibility.md`, `z_corpus_institutions/ci_04.215_resource_stewardship_incentive_integrity.md`, `z_corpus_institutions/ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md`, `z_corpus_institutions/ci_04.245_relational_coercive_control_intimate_power_anti_domination.md`, `z_corpus_institutions/ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md`, `z_corpus_institutions/ci_04.265_innovation_reward_disclosure_anti_enclosure.md`, `z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md`, `z_corpus_joint_structure/cjs_03.110_oversight_operations.md` (5), `z_corpus_joint_structure/cjs_03.120_participation_operations.md` (2), `z_corpus_joint_structure/cjs_03.125_accountability_operations.md` (6), `z_corpus_joint_structure/cjs_03.130_continuity_operations.md` (2), `z_corpus_joint_structure/cjs_14.105_application_vignettes.md` (3), `z_corpus_systems/cs_04.345_design_testing_verification_deployment.md`, and `z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md`, reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 129 to 99); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and sixty-third move (Split 34 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 59, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 34 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (35–44 words) across 15 files (`z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md`, `z_corpus_systems/cs_19.305_critical_system_stewardship.md` (2), `z_subcore_definitions/development_family_care.md`, `z_subcore_definitions/forums_and_routing.md` (7), `z_subcore_definitions/governance_architecture.md` (4), `z_subcore_definitions/harm_and_proportionality.md` (2), `z_subcore_definitions/inter_adopter_relations.md`, `z_subcore_definitions/labor_and_economic_floor.md`, `z_subcore_definitions/living_conditions_and_belonging.md`, `z_subcore_definitions/markets_incentives_innovation.md` (2), `z_subcore_definitions/materiality_and_scrutiny.md` (2), `z_subcore_definitions/privacy_and_information.md` (3), `z_subcore_definitions/reopening_and_review.md` (2), `z_subcore_definitions/safety_resilience_emergency.md` (3), and `z_subcore_definitions/sentience_and_personhood.md` (2), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 99 to 64 outside the `#no-bypass` worked example in `z_subcore_definitions/interpretation_and_compliance.md` mirrored verbatim in signed-off `core_03.000_definitions_home.md`); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and sixty-fourth move (Split 35 longest remaining score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 60, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split 35 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (36–44 words) across 19 files (`z_subcore_definitions/sentience_and_personhood.md` (3), `z_subcore_definitions/standing.md` (3), `z_subcore_definitions/stewardship_and_trust.md`, `z_subcore_definitions/system_certification.md` (3), `z_subcore_definitions/systems_institutions_charters.md` (2), `z_subcore_definitions/truth_and_publication.md` (2), `z_subcore_offices/subcore_07.finance_financial_supervision.md` (2), `z_subcore_offices/subcore_07.finance_monetary.md`, `z_subcore_offices/subcore_07.finance_reserve.md` (2), `z_subcore_offices/subcore_07.finance_tax.md` (3), `z_subcore_offices/subcore_07.living_support_and_care.md`, `z_subcore_offices/subcore_07.markets_market_integrity.md`, `z_subcore_offices/subcore_07.oversight_audit.md`, `z_subcore_offices/subcore_07.oversight_exceptional_powers_review.md` (2), `z_subcore_offices/subcore_07.oversight_inspection.md`, `z_subcore_offices/subcore_07.planning_backup.md` (3), `z_subcore_offices/subcore_07.records_archives.md`, `z_subcore_offices/subcore_07.records_creation_and_invention.md`, and `z_subcore_offices/subcore_07.records_data_protection.md` (2), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 64 to 29); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and sixty-fifth move (Split final 29 score-12 unsigned bullet and blockquote very-long-sentence readability candidates — readability top-candidates batch 61, antigravity, asked in session, 2026-12-30; readability only, zero meaning change).** Split the final 29 unsigned non-table, non-metadata bullet and blockquote score-12 `very-long-sentence` lines (36–43 words, completing the score-12 unsigned bullet/blockquote backlog from 517 to 0) across 12 files (`z_subcore_offices/subcore_07.records_data_protection.md` (2), `z_subcore_offices/subcore_07.records_disclosure.md` (5), `z_subcore_offices/subcore_07.resilience_emergency_management.md` (2), `z_subcore_offices/subcore_07.security_defense_readiness.md`, `z_subcore_offices/subcore_07.security_external_intelligence.md` (2), `z_subcore_offices/subcore_07.security_internal_intelligence.md` (2), `z_subcore_offices/subcore_07.services_advocate.md`, `z_subcore_offices/subcore_07.services_refuge_and_civil_registry.md` (2), `z_subcore_offices/subcore_07.services_remedy_and_restoration.md`, `z_subcore_offices/subcore_07.technical_research_evaluation.md`, `z_subcore_offices/subcore_07.technical_root_cause_evaluation.md` (2), and `z_subcore_offices/subcore_07.technical_standards.md` (8), reducing unsigned non-table, non-metadata bullet/blockquote score-12 lines from 29 to 0 outside custodian-signed-off files, `subcore_19.040_sortition_integrity.md`, and 6 shrink-only/signed-off-mirrored lines); refreshed AI indexes (`validate_ai_manifests.py --refresh`). Zero constitutional meaning changed and zero custodian-signed-off files touched.

**Three thousand one hundred and sixty-sixth move (Rebuild the public draws as five draws with one job each, custodian proposal, asked in session, 2026-12-30; changes meaning).** The custodian found the crew rules of Subcore 19-D too complex and proposed five draws, each named for what it picks: the pool draw, the location draw, the randomizer crew draw, the selection crew draw, and the candidate draw. The old randomizer draw is now the selection crew draw, and the old selection draw is now the candidate draw. No draw picks a crew for a later sitting any longer, and no location draw is needed in a month without a vacancy.

The pool draw, held before each month's sitting, now also picks each facility's standby group, and the first members at the last facility used are the location crew. At the custodian's request, the Electoral Office holds the pool draw. So that no office controls both halves of it, the Public Backup Office is the picking group, and members of the last standby group watch. Sections 9.1.1, 10.3, 10.5, 10.6, 11.4, 12, and 13.2 follow, and the later parts of §12 are renumbered.

The four-round blind draw is now the five-round blind draw in this file, in Chapter Seven §4, and in the Electoral Office file. Those two files only name what Subcore 19-D sets, so both keep their sign-off. The Public Draw definition and the Public Backup Office file follow.

**Three thousand one hundred and sixty-seventh move (Split the pool draw into three specific pool draws, custodian, asked in session, 2026-12-30; changes meaning).** One pool draw had filled the pool, picked one standby group for all purposes, and named the location crew. The custodian asked for three separate pool draws, each specific. In Subcore 19-D §10.3, the location pool draw now picks the location crew, the randomizer pool draw picks the standby randomizer group, and the selection pool draw picks the standby selection group. Filling the open places in a pool is now the membership draw, held every month. The pool draws are held only before a sitting.

Sections 9.1.1, 10.6, 11.4, 12, and 13.2 follow. The number of draws is no longer part of the name of the blind draw, in this file, in Chapter Seven §4, or in the Electoral Office file, so it cannot go out of date. Those two files only name what Subcore 19-D sets, so both keep their sign-off. The Public Draw definition and the files of the Public Archives Office and the Public Backup Office follow.

**Three thousand one hundred and sixty-eighth move (Give crews and pool draws their own section in Subcore 19-D, custodian, asked in session, 2026-12-30; reorganization, changes no rule).** Section 10 had become the longest in the file and covered two subjects. It is now Pools of Drawers and Observers: the pools, how they are filled, the membership draw, the oath and conflicts, and pay and protection. The new §11 Crews and Pool Draws opens with the draws in order, then sets out the crews, the three pool draws, the standby groups, how a crew is picked, and when the names are opened. Public Draws, The Draws at Each Sitting, and After the Draw are now §§12, 13, and 14.

Links in this file and in the other files that point to the renumbered sections are repointed. Signed files change only in those links, so they keep their sign-off.

**Three thousand one hundred and sixty-ninth move (Show every kind of seat in the candidate draw example, custodian, asked in session, 2026-12-30; clarification).** The example in Subcore 19-D §11.1 filled one unnamed seat. At the custodian's request, one sitting now fills a regional assembly seat, two national assembly seats, and an office seat, and the example says where the candidates for each come from. Sections 9.1.1 and 13.4 and the table in §11.1 name the same kinds of seat. No rule changes.

**Three thousand one hundred and seventieth move (Split crews and pool draws into two sections of Subcore 19-D, custodian, asked in session, 2026-12-30; reorganization, changes no rule).** The custodian found §11 easier to follow in two parts. Section 11 Pool Draws now covers what happens before a sitting: the draws held then, the three pool draws, and the standby groups. Section 12 Crews and Their Draws covers what happens at a sitting: the draws in order with the example, the crews, how a crew is picked, and when the names are opened. Public Draws, The Draws at Each Sitting, and After the Draw are now §§13, 14, and 15.

Links here and in other files are repointed. Signed files change only in those links, so they keep their sign-off.

**Three thousand one hundred and seventy-first move (Add Subcore 4-I Civil Calendar, antigravity, asked in session, 2026-12-30; adds new subcore).** Added `subcore_04.090_civil_calendar.md` (**Subcore 4-I: Civil Calendar**) attached to Chapter Four (*Foundational Rights*). It establishes a perennial 364-day civil year built from four identical 91-day quarters (`21 + 21 + 21 + 28`), a ten-day civil week with a `3 + 0.5 + 3` workday cadence and three-day weekend, twelve Monday pad days (extending even weekends to four-day Fri–Sat–Sun–Mon breaks), four eight-day secular seasonal holiday breaks (joining Fri–Sun for eleven consecutive days off, one spanning New Year's Day), seven-day Leap Weeks every five or six years to preserve solar and seven-day liturgical alignment, floating personal observance days, day-off elections on designated Monday pad days with four-day weekend voting windows, and a double-pay plus compensatory-rest floor across all substrates. Registered `SUB-04090` (`S4-I`) in `tools/architecture/chapter_numbers.json` (updating `expected_subcore_count` to 117), added `subcore_04.090_civil_calendar.md` to `tools/footer_audit.py` and `README.md`, registered Subcore 4-I fixed periods in `tools/time_reference_registry.json`, updated navigation footers in `subcore_04.080_securing_essentials.md` and `core_05.000_charters.md` (footer-only pointer change; `core_05.000_charters.md` keeps its sign-off), and refreshed AI indexes (`validate_ai_manifests.py --refresh`).

**Three thousand one hundred and seventy-second move (Draw alternates in each pool draw, custodian, asked in session, 2026-12-30; changes meaning).** The custodian asked for extra drawing so that a no-show does not stop a sitting. In Subcore 19-D, the new §11.4 Alternates has each pool draw pick alternates, by default half as many as the members it picked. They report with the others, are paid for reporting, and step in by the order drawn when the roll is called. The section also says what happens if they run out. The location is announced once the roll has been called at every facility, so a missing member no longer holds it up (§14.1). The word "spares" is now "alternates" throughout.

**Three thousand one hundred and seventy-third move (Keep every region in the location draw when too few would be left, custodian proposal, asked in session, 2026-12-30; changes meaning).** Subcore 19-D §14.1 leaves out the facility of a region that one of the seats serves. The custodian noted that a national draw fills seats in every region, which would leave no facility. At the custodian's proposal, if one facility or none would be left, all the regions are in the draw. The example in §12.1 is split into an ordinary month, with its seats listed, and a national sitting that uses this rule.

**Three thousand one hundred and seventy-fourth move (Add §4 Seven-Day Alignment and Annual Day-Off Totals to Subcore 4-I, antigravity, asked in session, 2026-12-30; reorganization and exact totals).** Added a new §4 (*Seven-Day Alignment and Annual Day-Off Totals*) between §3 and the former §4 in `subcore_04.090_civil_calendar.md`, moving the calendar-lock mechanics out of §2 (so §2 stays focused on justification and grounding) and adding exact annual Friday, Saturday, and Sunday day-off totals (`20 / 52` full days off together plus `16 / 52` Friday midweek half-days; `21 / 53` in Leap Years) and the `140`-day annual civil day-off total. Renumbered former §§4–8 to §§5–9, updated internal section references and `tools/time_reference_registry.json` owner section numbers, and refreshed AI indexes (`validate_ai_manifests.py --refresh`).

**Three thousand one hundred and seventy-fifth move (Say that codes are drawn blind, custodian, asked in session, 2026-12-30; clarification).** The summary of Subcore 19-D §13.3 said that no one picks a code by choice, although a drawer does pick a token by hand. It now says that every code is drawn blind, so no one can know or choose which one comes out, and the matching bullets say the same.

**Three thousand one hundred and seventy-sixth move (Add head-to-head calendar comparison table to Subcore 4-I §4.3, antigravity, asked in session, 2026-12-30; clarification).** Added a head-to-head comparison table at the start of `subcore_04.090_civil_calendar.md` §4.3 (*Overall Annual Civil Days Off*), ahead of the summary paragraph, comparing a typical legacy `365`-day seven-day calendar baseline against the `364`-day Subcore 4-I civil year across cadence, full days off (`~115` vs. `140`), midweek half-days (`0` vs. `32`), working-day and rest-day equivalents (`~250`/`~115` vs. `208`/`156`), multi-day breaks (`0` vs. `16`), weekly worship alignment, and elections; refreshed AI indexes (`validate_ai_manifests.py --refresh`).

**Three thousand one hundred and seventy-seventh move (Show where the assembly seat rules fit among the draws, custodian, asked in session, 2026-12-30; clarification).** The custodian could not tell how the sealed assignments of Subcore 19-D §14.5 line up with the four draws at a sitting. The section now opens by saying that all of it happens inside the last one, the candidate draw, in three stages. The two lists made before the draw and the two results the picking group seals are rewritten in plain words, with an example. The method is the same.

**Three thousand one hundred and seventy-eighth move (Use P for population in the seat formula, custodian, asked in session, 2026-12-30; wording only).** The steps for setting seat targets in Subcore 19-D §14.5 called the total resident population *T*. At the custodian's request, they now call it *P*. The formula is the same.

**Three thousand one hundred and seventy-ninth move (Migrate quarterly and Leap Year breakdown bullets from Subcore 4-I §4.2 into §5.2 and §5.3, antigravity, asked in session, 2026-12-30; readability and reorganization).** Replaced the three dense breakdown bullets under the §4.2 table in `subcore_04.090_civil_calendar.md` with one plain-language sentence pointing to §5.2 and §5.3. Moved the quarterly and complete-trio explanation into §5.2 (*Permanent Alignment with Seven-Day Liturgical Cycles*) right after the §5.1 block table, and moved the `371`-day Leap Year weekly totals (`21 / 53`) into §5.3 (*Solar Alignment and the Seven-Day Leap Week*); refreshed AI indexes (`validate_ai_manifests.py --refresh`).

**Three thousand one hundred and eightieth move (Add §4.4 Regular Working Hours default ceiling to Subcore 4-I, antigravity, asked in session, 2026-12-30; changes meaning).** Added §4.4 (*Regular Working Hours*) to `subcore_04.090_civil_calendar.md` establishing a default regular working hours ceiling of `9` hours per full workday, `4` hours on the midweek half-day, and `58` hours per ten-day civil week (`1,856` hours across the `32` regular civil weeks of a `364`-day civil year—`144` fewer hours, or `7.2%` less work than a `2,000`-hour legacy baseline), with a head-to-head comparison table first, permission for adopters to set lower ceilings, and overtime plus rest-floor protections for hours above the ceiling. Aligned §3.2 to reference §4.4, registered `regular working hours ceiling` in `tools/time_reference_registry.json`, and refreshed AI indexes (`validate_ai_manifests.py --refresh`).

**Three thousand one hundred and eighty-first move (Add §4.5 Productivity, Fatigue, and Empirical Review to Subcore 4-I, antigravity, asked in session, 2026-12-30; changes meaning).** Added §4.5 (*Productivity, Fatigue, and Empirical Review*) to `subcore_04.090_civil_calendar.md`, explaining how the `3 + 0.5 + 3` cadence and predictable recovery can sustain or raise overall productivity, assigning periodic empirical review of output, error rates, and wellbeing under the regular working hours ceiling to the Public Labor Office and Public Research Evaluation Office, and including a non-operative `<details>` empirical background block citing Pencavel (2015), the Iceland public-sector trials (2015–2019), the UK Four-Day Week Pilot (2022–2023), and WHO/ILO Joint Estimates (2021); refreshed AI indexes (`validate_ai_manifests.py --refresh`).

**Next file:** [README.md](README.md)
