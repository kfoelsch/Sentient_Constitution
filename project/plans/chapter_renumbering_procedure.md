# Procedure: Renumbering Chapters, Subcores, and Implementation Homes

**Status:** standing procedure, written 2026-12-26 after the verification of the Chapter Fifteen gap-closure migration (move 2660 and follow-up repair). Use it, with a dated plan, for any move that shifts or renumbers core chapters, subcore files, or implementation-corpus homes (`CF`, `CI`, `CS`, `CJS`). It is process support: it binds no one and cannot narrow a numbered `core_*` file. The standing registry rule is **CHAPTER-NUMBER-01** (`make chapter-number-audit`).

**Why it exists.** Move 2660 passed `make preflight` (109/109), `make chapter-number-audit`, `make local-markdown-fragment-audit`, `make corpus-markdown-audit`, and `make front-door-audit`, yet post-migration verification against its base commit found six defects that standing audits did not catch:

- **Double-shifted parenthetical subcore tags:** `(S19-A)`, `(S19-B)`, and `(S19-F §11)` were shifted by −2 into `(S17-A)`, `(S17-B)`, and `(S17-F §11)` because two passes touched the same token.
- **Stray backticks injected inside hyphenated historical chapter names:** a line-protection step wrapped `Chapter Twenty` inside `Chapter Twenty-Six` and `Chapter Twenty-Seven`, producing `` `Chapter Twenty`-Six `` and `` `Chapter Twenty`-Seven ``, while leaving current references on the same line (`Subcore 19-A`, `Chapter Sixteen`) unshifted.
- **Missed bare chapter-word links:** link labels that omitted the word `Chapter` (`[Seventeen](...)`, `[Twenty-Four](...)`) were skipped even though their target filenames shifted.
- **Missed live evaluation template reference:** `evaluation/results/_LIVE_FIRE_TEMPLATE.md` kept `CS-20.305 §10`.
- **Unmigrated translation drafts:** `project/translation_drafts/` was not updated, dropping tracked complete units from 16,967 to 7,429 and causing 22 `coverage.json` integrity errors (`unknown source`).
- **Process hygiene:** the commit message reused an earlier move number (`move 2658` instead of `move 2660`), and 20 dated files under `project/plans/` and `project/reviews/` were edited alongside live text.

Standing audits check internal consistency of the new tree; they do not compare counts against the base commit or check translation-draft hashes. This procedure closes those gaps.

## 1. Before migrating

1. **Confirm scope with the custodian:**
   - Core chapters, attached subcore files, and all implementation-corpus files (`CF`, `CI`, `CS`, `CJS`) whose `core_home` is in the shifted range (`chapter_number_audit.py` requires `machine_number[:2] == core_home`, matching filename prefixes, and matching `Core home:` headers).
   - Whether active translation drafts under `project/translation_drafts/` will be migrated in a separate translation worktree right after the English move, and confirm that published `translations/` remains frozen under the standing pause in `project/MEMLOG.md`.
2. **Cut a fresh agent worktree** from `origin/work` (`make agent-worktree AGENT=<name>`). Never edit in the custodian's checkout (**GIT-LOCAL-SYNC-01**).
3. **Record the base commit** (`BASE=$(git rev-parse HEAD)`) and save the outputs of `make chapter-number-audit | sort` and `make translation-status-report`.

## 2. Carrying out the English corpus migration

1. **Update `tools/architecture/chapter_numbers.json` first.** Preserve every shifted row's prior `machine_id`, `display_id`, and `destination_file` in a dated compatibility object (such as `pre_gap_<date>`), then update `core_home`, `machine_number`, `machine_id`, `display_id`, `title`, `ordinal_name`, and `destination_file` atomically.
2. **Rename files in non-colliding order (`git mv`).**
   - When shifting downward (`16 → 15`, …, `24 → 23`), rename in **strictly ascending order** (lowest number first).
   - When shifting upward, rename in **strictly descending order** (highest number first), or use temporary placeholder slots.
3. **Rewrite references in a single non-cascading pass.**
   - Use **one compiled regex with a dictionary callback** per token family (filenames, anchors, `S<N>-<L>` / `Subcore <N>-<L>` tags, `CF`/`CI`/`CS`/`CJS` IDs, prose `Chapter <Word/Num>` and plural ranges). Never run sequential per-chapter passes or chain a second pass over already-shifted `S<N>-<L>` parentheticals.
   - **Hyphenated chapter words:** match longest tokens first (`Twenty-Four`..`Twenty-One` before `Twenty`), with a negative lookahead `(?!-[A-Za-z])` so `Chapter Twenty` never matches the prefix of `Chapter Twenty-Six` or `Chapter Twenty-Seven`. Never wrap prose chapter names in backticks to shield them from rewrites.
   - **Historical clauses vs. current references on the same line:** when an opening provenance line contains `Until 2026-11-...`, preserve only the historical clause's old chapter name; still shift any current-home reference on the same line (e.g., `Chapter Fifteen, which replaced Chapter Twenty-One`).
   - **Bare chapter-word links:** also inspect every Markdown link whose target is a shifted `core_NN.000_*.md` file and verify that any chapter word inside `[label]` (even without the word `Chapter`, such as `[Seventeen]` or `[Twenty-Four]`) matches the target file's chapter number.
   - **Include live templates and configs:** update `tools/architecture/custodian_signoff.json`, `family_map.json`, `implementation_map.json`, `regression_scenarios.json`, `tools/architecture/baselines/*.json`, `tools/*.py`, front doors, `ai_corpus/visualization/dependency_map.mmd`, and live templates such as `evaluation/results/_LIVE_FIRE_TEMPLATE.md`.
   - **Leave frozen paths untouched:** do not edit `archive/`, `evidence/`, `translations/`, `project/translation_drafts/`, dated `project/plans/` or `project/reviews/` snapshots, or historical `doc_architecture.md` move-log entries in the English commit.
4. **Regenerate all derived files** (never resolve by hand):
   - `python3 tools/validate_ai_manifests.py --root . --refresh`
   - `make architecture-index`, `make hierarchy-map`, `make family-map-indexes`, `make pages-corpus-index`, `make router-bidirectional-sync`, and any other stale generated file named by `make audit-report`.

## 3. Required verification against `BASE` (before committing)

Run all of these before committing the English move:

1. **Permutation count check (`BASE` vs. working tree):** compare per-file and aggregate counts of `Chapter N`, `Subcore N-*` / `SN-*`, and affected `CF`/`CI`/`CS`/`CJS` IDs between `BASE` and the working tree. Every shifted number `k → k' ` must match `BASE[k] == HEAD[k']` (any delta must be inspected line by line; a delta of `−2` on `S<N>-*` immediately catches double-shifting).
2. **Link-label vs. link-target parity check:** scan every live `.md` file for links to `core_NN`, `subcore_NN`, or `cf`/`ci`/`cs`/`cjs_NN` where any chapter word (with or without `Chapter`) or `SN-L` tag in the label or immediate parenthetical disagrees with the target filename's chapter number.
3. **Zero stray formatting / stale-max-chapter check:** verify zero occurrences of `` `Chapter `` in live corpus files, zero unshifted references to the vacated highest chapter number, and zero changes to frozen paths.
4. **Standing audit gates:** `make chapter-number-audit`, `make chapter-number-audit-test`, `make front-door-audit`, `make local-markdown-fragment-audit`, `make preflight`, `make corpus-markdown-audit`, `make audit-report`, and `make custodian-signoff-audit`.
5. **Move-number parity:** verify the commit message's `(move N)` matches the exact move number added to `doc_architecture.md` (taken from `origin/work`, **MOVE-NUMBER-01**).

## 4. Translation draft migration (separate commit / worktree)

When the custodian authorizes migrating `project/translation_drafts/` alongside a chapter renumbering, run it as a **separate commit** after the English move lands on `origin/work` (never mixed into the English commit, per `AGENTS.md` and `project/MEMLOG.md`):

1. **Rename shifted draft folders** under `project/translation_drafts/<date>/` in non-colliding order (`ch16_*` → `ch15_*`, …, `ch21a_*` → `ch20a_*`).
2. **Single-pass rewrite of English filenames, anchors, structured IDs, and HTML provenance headers** (`source-title`, `source-anchor`) across all active drafts in `project/translation_drafts/`, plus `source_file`, `source_title`, and `source_anchor` in every affected `coverage.json` and folder `README.md`.
3. **Localized chapter-word and subcore-label pass across all 19 languages** (`ar`, `bn`, `es`, `fa`, `fr`, `hi`, `id`, `ja`, `ko`, `mr`, `pt`, `ru`, `ta`, `te`, `th`, `tr`, `ur`, `vi`, `zh`), scoped strictly to explicit localized Chapter/Subcore noun phrases so non-chapter numbers (days, articles, section numbers) are never altered.
4. **Recompute provenance hashes** (`source_file_sha256`, `source_section_sha256`, and `draft_sha256` in `coverage.json` and unit headers) against the finalized English commit, keeping every unit marked `drafted_unreviewed` / `AI-assisted, unreviewed`.
5. **Refresh and verify:** run `make translation-status-update`, confirm `make translation-status-report` reports **0 integrity findings** and restores tracked complete units to at least the pre-migration level, and leave published `translations/` frozen unless separately authorized.
