# Folder migration plan: move the constitutional folders to the end of the list

**Status:** carried out in moves 2854 to 2862 (tools first, folders in move 2861, translations in move 2862) and checked in move 2863. The text below is the plan as written on 2026-12-27, before any folder moved. The custodian authorized the translation step in section 6 for link paths and fingerprints only. This is process support: it binds no one and changes no rule.

**Procedure used:** [Structural Migrations](../procedures/structural_migration_procedure.md), with the base-commit comparisons and separate translation commit from [Renumbering Chapters](chapter_renumbering_procedure.md) §§3 and 4. Neither procedure covers folder renames, so the additions are marked **added** below.

## 1. What changes

| Now | After | Files |
|---|---|---:|
| `corpus_forum/` | `z_corpus_forum/` | 17 |
| `corpus_institutions/` | `z_corpus_institutions/` | 30 |
| `corpus_joint_structure/` | `z_corpus_joint_structure/` | 15 |
| `corpus_systems/` | `z_corpus_systems/` | 16 |
| `definitions/` | `z_subcore_definitions/` | 39 |
| `subcore_07.*.md` in the root | `z_subcore_offices/` | 39 |

These become the last six folders in the list, in the order shown, after `translations/`.

**What stays the same:**

- **File names and IDs:** every file name, Subcore number, `CF`/`CI`/`CS`/`CJS` ID, definition ID, and heading anchor.
- **Root files:** the four overview files (`corpus_forum.md`, `corpus_institutions.md`, `corpus_joint_structure.md`, and `corpus_systems.md`), the core chapters, and the other 62 subcore files.
- **Similar names elsewhere:** `ai_corpus/definitions/` and each language's own `translations/<language>/definitions/`.

## 2. What a trial run showed

The renames were tried on a scratch copy of `work` at move 2849 and then discarded.

- **Wording:** 245 of the 257 binding files change, but only in folder paths. No other wording differed. Some paths are visible to readers, including a label in the Chapter One chart.
- **Size:** about 400 live files, with about 27,500 links and 4,200 other path mentions.
- **Main risk: audits that pass while checking less.** With links rewritten but the tools not fully updated, several audits still passed after dropping from 257 files to 101. The adopted-implementation anatomy audit passed on 0 files, down from 78. A green result alone does not prove this migration worked.
- **Baselines:** several shrink-only baselines identify findings by file path or by a hash of text that includes links. They need re-keying, with no increase in entry counts.
- **Signed-off files:** 74 of the 76 signed-off files change, in paths only.

The trial did not finish the tool updates, regenerate the derived files, or run the unit tests.

## 3. Steps

### Step 0: Prepare

1. Choose a quiet window. Other sessions, including translation work, push all their work and pause until Step 2 is synced.
2. Start from a fresh `origin/work` and record the base commit.
3. Save each gate audit's result and the number of files it reports checking (**added**). Also save the translation status report.

### Step 1: Make the tools ready, with no folder moved (its own move)

1. Define the six folder names once, in `tools/corpus_paths.py`, and have the other tools read them from there (**added**).
2. Replace the three patterns that would silently skip files:
   - quoted folder names and fixed path lists;
   - searches of the root for `subcore_*.md`, or of `corpus_*/` for implementation files; and
   - tests that a path starts with `corpus_` or `subcore_`, or that its folder is named `definitions`.
3. Add a check that fails when a corpus folder is missing or empty, or when an audit's file count falls below the registry's count (**added**).
4. Confirm that every audit gives the same result and file count as in Step 0.

### Step 2: Move the folders (one move, one commit)

All six go together. Most of the same files and tools change whether one folder moves or six, and one commit is simpler to undo.

1. Update the paths in `tools/architecture/chapter_numbers.json` first, then `implementation_map.json`, `family_map.json`, `custodian_signoff.json`, `audit_scope_registry.json`, and `pending_tests.json`.
2. Move the files with `git mv`. No names collide, so order does not matter.
3. Rewrite links in one pass by working out where each link points and recalculating its path (**added**). Plain search and replace is not enough, because links into and out of the 39 office files change depth. Leave links between two offices alone.
4. Rewrite the remaining path mentions in text, charts, JSON, tools, and the `Makefile`. Match `corpus_forum/`, not `corpus_forum`, so the four overview files are untouched.
5. Update **TIER-PLACE-01** in `doc_architecture.md`, which says subcore files sit at the repository root, to name the two subcore folders.
6. Update the front doors: `README.md`, `START_HERE.md`, `docs/index.md`, `docs/corpus_index.md`, `llms.txt`, and `guides/CONCEPTUAL_OVERVIEW.md`. In the same pass, correct the README line that says the chapters are "numbered 1 through 24 (there is no Chapter 15)"; they run 1 through 23.
7. Re-key the baselines, then regenerate the derived files and AI indexes as the procedure lists.

**Frozen text:** `archive/`, `evidence/`, `evaluation/results/`, and past move-log wording keep the old names as history. About 550 links in `archive/` will stop resolving. In dated plans and reviews, and in the live move log, update link targets only, because the link audit reads some of those files.

### Step 3: Verify before committing Step 2

1. **Files:** the same number of files as the base, each paired with its old path.
2. **Wording:** with link targets removed and folder names normalized, all 257 binding files match the base exactly (**added**).
3. **Coverage:** every audit checks at least as many files as in Step 0 (**added**).
4. **Links:** no live link points to an old path, and the link audit is clean.
5. **Baselines:** no entry count has grown.
6. **Gates:** the full list in Step 5 of the structural procedure, plus the unit tests, `make local-markdown-fragment-audit`, `make pages-site-check`, and `make custodian-signoff-audit`. The sign-off total must still be 76 files.

Then log the move, commit, push `work`, sync the custodian's checkout, and check the folder list there.

### Step 4: Translations (separate commit, only if authorized)

No translated wording changes, but the links and the English fingerprints do.

| | Affected |
|---|---:|
| Links in published translations that would break | about 56,700 in 815 files |
| Links in translation drafts that would break as stored | about 11,400 in 784 files |
| Current chapter draft units marked out of date | 6,916 of 15,637 |
| Current definition draft units marked out of date | 171 of 570 |

1. Rewrite link targets only. Leave each language's own `definitions/` folder as it is.
2. Re-match a draft to the new English only where the English differs from the base in link paths alone. Drafts that were already out of date stay so.
3. Update recorded source paths and fingerprints, and keep every unit marked unreviewed.
4. Confirm that the status report shows at least as many current units as before Step 2.

Many published translations already had broken links before this migration. This step fixes only the ones it would cause.

## 4. If something goes wrong

Before Step 2 is pushed, discard the working copy. After it is pushed, revert that one commit and regenerate the derived files; Step 1 can stay. Revert Step 4 first if it has landed.

## 5. Timing

Do this before the public announcement. GitHub does not redirect links to files that have moved, so any link shared earlier would break. Step 4 should follow Step 2 directly, because published translations have broken links in between.

## 6. Decision for the custodian

**May Step 4 update the published translations and the drafts?** Publishing and synchronizing translations is paused, and English moves may not touch them, so this needs separate permission. Recommended: yes, for link paths and fingerprints only. Without it, the links counted above stay broken and the drafts show as out of date.
