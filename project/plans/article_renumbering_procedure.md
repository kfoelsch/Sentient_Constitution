# Procedure: Renumbering or reordering Articles

**Status:** standing procedure, written 2026-12-06 after the evaluation of the Chapter Four Part D reorder (moves 1345 and 1346). Use it, with a dated plan, for any move that renumbers or reorders Articles. It is process support: it binds no one and cannot narrow a numbered `core_*` file. The rule it carries out is **ARTICLE-RENUMBER-CHECK-01** (`make article-renumber-check`); the chart rule is **VIS-CHART-SYNC-03**.

**Why it exists.** The Part D migration was correct in its core work: the Article blocks moved verbatim, the one-pass renumbering never renumbered a cite twice, and every audit passed. The defects were all at the edges, where no audit looked:

- Three plain-language companions were renamed by file name although none of them belonged to a Part D Article. They were stale copies under older numbers, so the renaming made them say the wrong thing.
- History links were retargeted by number, so a link that was already stale was pointed at a different wrong Article.
- A range rewrite dropped two unrelated Articles (`XXIII–XXIV`), and another range was widened to cover Articles it never covered.
- The plan's own sample wording carried a capital letter after a colon, and the model copied it.

The full audit gate passed with all of these in the tree. So a renumbering needs a check against its base commit, not only the standing audits.

## 1. The plan (one per move)

Write a dated plan under `project/plans/` with these sections. Reuse the Part D plan (`part_d_article_reorder_plan_2026-12-06.md`) as the worked example.

1. **The mapping.** One table: old number, new number, title, old anchor, new anchor. A reorder is a permutation, and the same numerals must appear on both sides. State it in the `--map` form too (`XX=XVIII,XXI=XIX,…`).
2. **Counts by file.** Measure them with the counter in `tools/article_renumber_check.py` (`numeral_counts`). Do not count with a loose search: the Part D plan's first figure was wrong by a factor of eight.
3. **Exact reader-facing wording.** Give the heading, ownership line, scope list, plain terms and Purpose. Write each one exactly as it will appear in the file, and run it past the house style before approval: a lowercase word after the colon of *In plain terms*, PURPOSE-ECHO-01, American spelling, no run-on sentences. The person carrying out the plan will copy the plan's wording as written.
4. **An inventory of the edges.** List every one of these before migrating, with its decision:
   - **Ranges** (`Articles XIV–XX`): give each its rewritten form, worked out as a set (see §3).
   - **Plain-language companions** named for a mapped number: open each and check that its link to the official text resolves to that Article's heading *at base*. A companion that fails this does not belong to the Article. It is not renamed or renumbered; it is reported as a separate problem.
   - **Placeholders** that look like numerals (`XX/XX`, `CI-XX`): add them to the skip list.
   - **Test fixtures:** a fixture that invents text keeps its numbers. A fixture that asserts a real Article title is renumbered.
   - **Dated rows inside live files** (status cells, changelog rows): follow the precedent of move 1319, which renumbered them, unless the custodian decides otherwise.
5. **Decisions for the custodian.** Order, new wording, any new standing audit, and timing.

## 2. Carrying it out

Work in a worktree cut from a fresh `origin/work`, in one sitting, as one move.

1. **Record the base.** `BASE=$(git rev-parse HEAD)`. Save the output of `make audit-report` and `make chapter-number-audit | sort`.
2. **Move the blocks** in the Rights file. Only the order may change in this step: the multiset of lines must stay the same.
3. **Renumber in one pass** over the live scope, using the single-regex lookup of move 1319. The Part D record is `tools/one_off/renumber_articles.py`. Read its notes before reusing it: its companion and history handling were wrong.
4. **Do not rename companions** unless the inventory in §1, item 4 says they belong to their Article.
5. **Leave dated history alone** (the move log, `project/MEMLOG.md`, `TODO.md`, `project/plans/`, `project/reviews/`, `project/analysis/`, `project/trials/`, `evaluation/results/`, `evaluation/external_audit*`). Then run `--remap-history` (§3). It retargets only the links that resolved at base, and it matches them by heading title, never by number.
6. **Rewrite the reader-facing text** exactly as the plan gives it, and rebuild the charts by hand (VIS-CHART-SYNC-03).
7. **Run `make article-renumber-check`** (§3) until it passes. Pass each file changed on purpose with `--allow`, and name it in the move log.
8. **Regenerate** the generated files, then run `make preflight`, `make audit-report` and `make corpus-markdown-audit`, and diff the chapter-number audit against the saved copy.
9. **Spot-check 25 changed cites** by hand, including bare cites with no title gloss. Read each one beside the heading it now names.
10. **Log, commit and push** as AGENTS.md describes. The move-log entry includes the translation handoff table and the list of `--allow` files.

## 3. The check (ARTICLE-RENUMBER-CHECK-01)

```bash
make article-renumber-check BASE=<base commit> MAP=XX=XVIII,XXI=XIX,XIX=XX,XVIII=XXI PART=core_04.020_rights_part_d.md ALLOW="--allow tools/test_reference_audit.py"
```

To retarget history links first, run the script directly: `python3 tools/article_renumber_check.py --base … --map … --part-file … --remap-history`.

It compares the working tree with the base commit and fails on any of these:

| Check | What it catches in the Part D migration |
| --- | --- |
| **Per-file permutation.** In each changed file, the count of each numeral after the move equals the count of the numeral that maps to it before the move. Ranges are expanded first; unmapped numerals must keep their count; citations and anchors are counted apart. | the dropped `XXIII–XXIV`; the widened `XI–XX`; renumbered companions |
| **Verbatim blocks.** Each moved Article block, mapped back, equals its source block. | (passed) |
| **Frozen paths.** Translations, translation drafts and the archive are unchanged. | (passed) |
| **History.** Dated history changes only inside link targets, and the move log only gains lines. | (passed after the history files were restored) |
| **Anchors.** Every Article anchor in a changed file resolves; a history link may stay broken only if it was broken at base. | history links retargeted by number; companion links |
| **Companions.** A companion named for a mapped Article is not changed or renamed unless, at base, it belonged to that Article. | the three misnamed companions |

The check needs a base commit, so it is not part of `make regression`. Its unit tests are (`make article-renumber-check-test`). It is a required step of this procedure, and the move-log entry records that it passed.

## 4. Handing the work to another session or model

Give the other session the plan, this procedure, and the base commit. Ask it to stop at step 7 if the check fails and it cannot see why, rather than to pass a file with `--allow`. Review its `--allow` list and the spot check before committing.
