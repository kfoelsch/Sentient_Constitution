# Agent instructions (Sentient Constitution)

This file is a **pointer**. It is not the Constitution. It cannot narrow numbered `core_*` files. Each rule ID below has its full text in [doc_architecture.md](doc_architecture.md): search for the ID and read it before the work it covers.

- **Edition:** `SC-Corpus-2026.11.25` (effective 2026-11-25). **Pre-release.** Not adoption.
- **Public door:** [README.md](README.md). Adopters and operators: [START_HERE.md](START_HERE.md).
- **Indexes point. Source binds.** Do not open `ai_corpus/indexes/id_resolver.json` for meaning. Do not treat a locator, gloss, or steward card as a duty.

## Every move

1. **Start** in your own clone or worktree, never in the custodian's checkout: `git fetch origin`, then `git switch -C work origin/work` (`origin/main` if there is no `origin/work`) (**GIT-LOCAL-SYNC-01**).
2. **Edit** the file in the same reply when the custodian asks for a change, and show what changed. A question is answered without editing (**EDIT-LIVE-01**).
3. **Ask first** when a change would choose meaning: a duty, authority, threshold, clock, or scope. Fix formatting, lexical, and citation findings without asking, and never weaken an audit to pass (**AUDIT-AUTOFIX-01**).
4. **Check** with `make preflight` after each edit and `make audit-report` before you report done (**PREFLIGHT-01**). Run `make corpus-markdown-audit` before pushing.
5. **Regenerate** the generated files your change touched (`python3 tools/validate_ai_manifests.py --root . --refresh` for the AI indexes; `make audit-report` names any other stale file). Never resolve them by hand.
6. **Log** a numbered entry in the move log in `doc_architecture.md` without being asked (**MOVE-LOG-AUTO-01**), taking the next number from `origin/work` (**MOVE-NUMBER-01**).
7. **Commit and push** `work` right away. If refused, `git pull --rebase origin work`, keep both log entries, renumber yours, regenerate, recheck, and push again. Never force-push (**GIT-PUSH-CL-01**).
8. **Sync** the custodian's computer with `make sync-local`, the only git command that writes you may run there, and check that `git rev-parse --short HEAD` shows your commit. The custodian grants standing permission to run `make sync-local`, including its cleanup of Git lock files older than 10 minutes. No repeat deletion approval is needed unless the custodian revokes this permission. Do this right after every push, before you report. Never leave it to the background sync. If the shell there cannot reach GitHub, bring the commits across in a bundle. If the computer cannot be reached, ask to relink it, and say so in your reply (**GIT-LOCAL-SYNC-01** points 6, 10, and 13).
9. **Report** the move number, the branch, and whether it is pushed and synced.

**Merge into `main`** only when the custodian says "merge", and only when the `regression` check is green. The one exception is a custodian sign-off on a file, which is recorded and merged without a separate request, and then reported with the full status table from `make custodian-signoff-audit` (**SIGN-OFF-MERGE-01**). A later edit to a signed file, a change of meaning included, leaves it signed: never remove it from the ledger for that. `make signoff-changes` lists what changed since the custodian signed it (**SIGN-OFF-VERSION-01**). Steps: *Merge* in [project/MEMLOG.md](project/MEMLOG.md). Commands: [Pushing and merging from a Claude Code session](project/procedures/claude_code_git.md).

**Agents on the custodian's computer** (Codex and others) each work in their own worktree: `make agent-worktree AGENT=<name>` (**GIT-LOCAL-SYNC-01** point 12).

## Finding text

```bash
python3 tools/corpus_lookup.py resolve QUERY
python3 tools/corpus_lookup.py hydrate QUERY
python3 tools/corpus_lookup.py route "QUESTION OR FACT PATTERN"
python3 tools/corpus_lookup.py retrieve "QUESTION OR KEYWORDS"
```

All commands and lookup patterns: [ai_corpus/AI_NAVIGATION_GUIDE.md](ai_corpus/AI_NAVIGATION_GUIDE.md). Generated pointers, not duties: `doc_architecture/generated/spine_pack.md`.

## Before particular work

- **The custodian is about to edit a corpus file:** run the consistency check first and report gaps ranked (**CONSISTENCY-CHECK-01**).
- **Adding or changing an audit:** it covers the whole corpus, with no file lists (**AUDIT-SCOPE-01**). Categories: `python3 tools/audit_report.py --root . --list` (**AUDIT-REGISTRY-01**).
- **Changing something the front doors count or quote** (README, START_HERE, ANNOUNCEMENT, `llms.txt`, `docs/index.md`): update them in the same commit and run `make front-door-audit` (**FRONT-DOOR-01**). Move the edition only with `make edition-bump`, at a merge or release.
- **Renumbering Articles:** follow [the procedure](project/plans/article_renumbering_procedure.md) (**ARTICLE-RENUMBER-CHECK-01**, **VIS-CHART-SYNC-03**).
- **Renumbering chapters:** follow [the procedure](project/plans/chapter_renumbering_procedure.md); `tools/architecture/chapter_numbers.json` is the source; never split filename digits (**CHAPTER-NUMBER-01**).
- **Adding files:** drafts and working files go under `project/`, not the root (**ROOT-LAYOUT-01**), and none may exceed 1 MB (**FILE-SIZE-01**). Files ending in ` 2` are copy artifacts (**FILE-COPY-SUFFIX-01**).
- **Creating a branch other than `work`:** name it for its work (**GIT-BRANCH-NAME-01**).

## Always

- **Translations:** do not edit, sync, or commit `translations/` or `project/translation_drafts/` as part of English edits. When translation work is authorized, delegate it to lower-cost models wherever their translations are good enough. Status and rules: the *Translation* entries under Standing Decisions in [project/MEMLOG.md](project/MEMLOG.md).
- **Spelling:** American, in new and rewritten text (**SPELLING-US-01**).
- **Lanes:** the [CONTRIBUTING.md](CONTRIBUTING.md) lane gates do not block merging before the announcement (Standing Decisions).
- **Pull request bodies:** say what changed and which files; correct an auto-generated body that does not.
