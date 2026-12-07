# Plan: Reorder the Articles of Chapter Four Part D (2026-12-06)

**Status:** final, approved by the custodian on 2026-12-06 ("Yes to 1 through 3. Please finalize"). Nothing is migrated yet; the timing of the migration (§10, item 4) is still open. Requested by the custodian in session: "I like your first suggestion better. Please make a detailed plan for migration, using our previous tools, but don't migrate anything yet."

**Change in meaning:** none. This is a structural renumbering: every duty keeps its text, and only Article numbers, their anchors, their order in `core_04.020_rights_part_d.md`, and Part D's reader-facing intro change.

## 1. The new order and why

General rules come first, in the order a system lives through them (trusted, checked, changed, retired). The two high-stakes domains, information and force, follow. Innovation stays last as the room to try new things within those rules.

| New | Title | Was |
| --- | --- | --- |
| XVII | Right to Reliable and Trustworthy Systems | XVII (unchanged) |
| XVIII | Audit, Transparency, and Independent Verification | XX |
| XIX | System Lifecycle, Environments, and Reversibility | XXI |
| XX | Info-Sphere Integrity | XIX |
| XXI | Security, Intelligence, Force, and Autonomous Coercive Systems | XVIII |
| XXII | Innovation, Experimentation, and Creative Freedom | XXII (unchanged) |

## 2. Full mapping, with sub-Article letters and anchors

Sub-Article letters do not change; each sub-Article moves with its Article.

| Old | New | Title | Old anchor | New anchor |
| --- | --- | --- | --- | --- |
| XX | XVIII | Audit, Transparency, and Independent Verification | `#article-xx-audit-transparency-and-independent-verification` | `#article-xviii-audit-transparency-and-independent-verification` |
| XX-A | XVIII-A | Auditability and Observable Evidence | `#article-xx-a-…` | `#article-xviii-a-…` |
| XX-B | XVIII-B | Distributed Oversight and Anti-Monopoly Review | `#article-xx-b-…` | `#article-xviii-b-…` |
| XX-C | XVIII-C | Verification Accessibility | `#article-xx-c-…` | `#article-xviii-c-…` |
| XX-D | XVIII-D | Duties to Give Facts | `#article-xx-d-duties-to-give-facts` | `#article-xviii-d-duties-to-give-facts` |
| XXI | XIX | System Lifecycle, Environments, and Reversibility | `#article-xxi-system-lifecycle-…` | `#article-xix-system-lifecycle-…` |
| XXI-A | XIX-A | Lifecycle Governance and Environment Separation | `#article-xxi-a-…` | `#article-xix-a-…` |
| XXI-B | XIX-B | Progressive Deployment and Reversibility | `#article-xxi-b-…` | `#article-xix-b-…` |
| XXI-C | XIX-C | Misclassification and Evasion Consequences | `#article-xxi-c-…` | `#article-xix-c-…` |
| XIX | XX | Info-Sphere Integrity | `#article-xix-info-sphere-integrity` | `#article-xx-info-sphere-integrity` |
| XIX-A | XX-A | Info-Sphere Plurality and Anti-Monopoly | `#article-xix-a-…` | `#article-xx-a-…` |
| XIX-B | XX-B | Transparency, Auditability, and Contestability | `#article-xix-b-…` | `#article-xx-b-…` |
| XIX-C | XX-C | Validation, Reporting, and Epistemic Stewardship | `#article-xix-c-…` | `#article-xx-c-…` |
| XIX-D | XX-D | Scientific Publication, Review, and Replication Integrity | `#article-xix-d-…` | `#article-xx-d-…` |
| XVIII | XXI | Security, Intelligence, Force, and Autonomous Coercive Systems | `#article-xviii-security-…` | `#article-xxi-security-…` |
| XVIII-A | XXI-A | Security, Intelligence, and Covert-Power Limits | `#article-xviii-a-…` | `#article-xxi-a-…` |
| XVIII-B | XXI-B | Use of Force, Armed Conflict, and Military-Power Limits | `#article-xviii-b-…` | `#article-xxi-b-…` |
| XVIII-C | XXI-C | Autonomous Lethal Systems and Autonomous Coercion Tools | `#article-xviii-c-…` | `#article-xxi-c-…` |
| XVIII-D | XXI-D | Counter-Espionage Limits | `#article-xviii-d-…` | `#article-xxi-d-…` |
| XVII, XVII-A to XVII-F | unchanged | | | |
| XXII, XXII-A to XXII-F | unchanged | | | |

Every Part D anchor is derived from its heading and carries the title slug (the file has only three explicit `id=` tags, none numbered). So a stale link to an old anchor fails loudly instead of landing on the wrong Article: `#article-xix-info-sphere-integrity` will not exist after the move, and no new anchor reuses an old one with a different meaning. The audits in §7 catch any leftover.

## 3. What has to change, measured on `work` at b0ce76e95

Counts are whole-token uppercase cites of XVIII, XIX, XX, and XXI (with or without a sub-Article letter), plus lowercase anchors. They exclude translations, translation drafts, the archive, and evidence. (My first answer to the custodian said "about 7,300 references". That figure was wrong: a careless search counted far too much. The real figures are below.)

**By Article:**

| Article (old) | Uppercase cites | Anchors |
| --- | --- | --- |
| XVIII | 186 | 72 |
| XIX | 154 | 85 |
| XX | 437 | 158 |
| XXI | 167 | 92 |
| **Total** | **944** | **407** |

**By kind of file:**

| Kind | Cites | Anchors | Files | Treatment |
| --- | --- | --- | --- | --- |
| Core files (`core_*`) | 206 | 79 | 18 | renumber (Part D also moves text) |
| Subcore files | 132 | 76 | 26 | renumber |
| Implementation corpus (CI, CS, CF, CJS) | 150 | 28 | 30 | renumber |
| `implementation/` (adoption, specs, schemas, eval scenarios, `steward_owner_clock_index.json`) | 33 | 5 | 8 | renumber |
| Front doors (README) | 1 | 0 | 1 | renumber; `make front-door-audit` |
| Guides (`guides/CONCEPTUAL_OVERVIEW.md`, including its Part D chart) | 8 | – | 1 | renumber, and rebuild the chart by hand |
| Plain-language companions (`project/plain_language/`) | 16 | 5 | 7 | renumber, and rename four files (§5.4) |
| Evaluation packets (current, not `results/`) | 10 | 2 | 8 | renumber |
| Registries (`implementation_map.json`, `regression_scenarios.json`) | 5 | 3 | 2 | renumber; scenario IDs stay |
| Tools that hold Article numbers (`best_practices_check.py` 7, `ch1_ch6_alignment_audit.py` 5, `lexical_vocabulary_audit.py` 3, `reference_audit.py` 1) | 16 | – | 4 | renumber and review by hand |
| Audit tests (`test_implementation_prose_audit.py` 9, `test_article_list_order_audit.py` 3, `test_reference_audit.py` 2, `test_reference_density_audit.py` 1) | 15 | – | 4 | review by hand: fixtures change only where they assert real Article titles |
| Audit baseline (`tools/architecture/baselines/reference_density.json`) | 24 | 1 | 1 | regenerate with `--write-baseline` (re-keyed lines only; count must stay at 514) |
| Generated indexes (`ai_corpus/indexes/*`, `doc_architecture/generated/*`) | 171 | 177 | 9 | regenerate, never edit by hand |
| History: move log, `project/plans/`, `project/reviews/`, `project/analysis/`, `evaluation/results/`, external audits | 113 | 27 | 19 | labels kept; link targets retargeted only |
| Translations and translation drafts | 8,650 | – | 609 | not touched (§6) |

**Mermaid charts that list these Articles:** `core_04.020_rights_part_d.md` (the Part D reader map, 8 tokens), `guides/CONCEPTUAL_OVERVIEW.md` (8), and the historical charts in `doc_architecture.md` (left as they are).

**Article ranges that cross the moving Articles** are found only in the two Part D charts ("XVII–XVIII", "XIX–XX", "XXI–XXII" row labels). A mechanical pass would turn these into nonsense ("XVII–XXI"), so both charts are rebuilt by hand. Elsewhere, "Articles XVII through XXII" and "XVII–XXII" keep both endpoints and need no change.

**Registries checked and not affected:** `chapter_numbers.json` (it tracks chapters and files, not Articles), `chapter_crosswalk.json`, `lexical_guardrails.json`, `measurement_tier_seeds.json`, `time_reference_registry.json` and `time_reference_baseline.json`. None cites XVIII to XXI today. The renumber pass still runs over them, so a hit would be caught.

## 4. Tools to reuse

Move 1319 (Article XV split; XVI–XXXI shifted to XVII–XXXII) used a one-off script that was run from the session scratchpad and never committed. Its logic is the template here:

- **Uppercase cites:** `(?<![A-Za-z0-9_])(?<!RS-)(ROMAN)(?:-([A-Z]))?(?![A-Za-z0-9_])`, with the longest numerals first in the alternation. It skips scenario identifiers such as `RS-XIX-…`.
- **Anchors:** `(?<![a-z0-9])(article-|(?<=[#"]))(roman)(-([a-z]))?(?=-|"|\)|$|\s)`.
- **Companion file names:** `Article_(ROMAN)_plain_language`.
- **History files:** a link-only pass over `](…#anchor)` targets.
- **Counts:** a before-and-after token counter written to JSON.

**Step 0 of the migration** commits that logic as `tools/one_off/renumber_articles.py` (with a note in `tools/one_off/README.md`). It takes the mapping as a table, has `--dry-run` and `--counts before.json|after.json`, and owns the file scope. Two reasons: the 1319 script is gone with its scratchpad, and the next renumbering should not have to rebuild it.

Make targets and generators used along the way:

- `make article-cite-gloss-audit`: REF-ARTICLES-GLOSS. Every cite that carries a title gloss must match the heading it names, so it proves every glossed cite moved. `tools/apply_article_cite_gloss.py` fixes the gloss format afterward.
- `make article-list-order-audit`: ARTICLE-LIST-ORDER-01. Lists of Articles come out of ascending order after a permutation, and `python3 tools/article_list_order_audit.py --root . --fix` reorders them.
- `make chart-section-number-audit` and VIS-CHART-SYNC-03 (by hand): the charts match the headings.
- `make local-markdown-fragment-audit`, `make anchor-heading-drift-audit`, `make section-label-anchor-audit`, `make fossil-anchor-audit`: every link and anchor resolves, and no retired anchor survives.
- `make subarticle-gloss-audit`, `make reference-density-audit`, `make front-door-audit`, `make corpus-markdown-audit`.
- `python3 tools/validate_ai_manifests.py --root . --refresh`.
- `python3 tools/generate_plain_terms_edition.py --root . --write`, `python3 tools/generate_boundary_chunks.py --root . --write`, `python3 tools/generate_print_pack.py --root . --write`.
- `make reader-accessibility` (the rights floor sheet), `make pages-corpus-index`, `make -s architecture-index`.
- `make preflight`, `make audit-report`, `make audit-report-all` (compared with the run before the move), and `make chapter-number-audit` (diffed before and after).

## 5. Order of operations

All of this is one sitting on `work`, done in a worktree as usual. It is committed as one move (§9).

### 5.1 Before

1. `git fetch origin`, then cut a worktree from `origin/work`. Run `make audit-report` and `make audit-report-all`, and save both outputs.
2. Save `make chapter-number-audit | sort` to `before.txt`.
3. Run the counter over the scope, writing `before.json`.
4. Run the temporary audit of §7.2 with no baseline, to show it fires on today's text.
5. **Scan the contexts of bare tokens.** List every uppercase XVIII, XIX, XX, or XXI not preceded by "Article", "Articles", or a list comma, and review the list by hand. Bare "XX" is the risk: a placeholder such as "CI-XX" or "Class XX" would be renumbered by mistake. Add any such false hits to an explicit skip list in the script.

### 5.2 Move the text within `core_04.020_rights_part_d.md`

Article blocks run from each `### Article …:` heading to the line before the next one. On today's file: XVII is lines 84–451, XVIII 452–879, XIX 880–1097, XX 1098–1352, XXI 1353–1546, and XXII from 1547 to the end.

1. Cut the four middle blocks and rejoin them in the order XVII, XX, XXI, XIX, XVIII, XXII. No line inside a block changes in this step.
2. Check that the file has the same number of lines and the same multiset of lines as before. Only the order may differ.

Doing the move before renumbering keeps the two steps verifiable separately.

### 5.3 Renumber in one pass

1. Run `renumber_articles.py` with the map XX→XVIII, XXI→XIX, XIX→XX, XVIII→XXI over the full scope. Each token is matched once by a single regex and replaced through a lookup function, so a number is never renumbered twice. A cycle such as XVIII→XXI while XXI→XIX cannot collide.
2. Uppercase cites and lowercase anchors use separate patterns that cannot match each other's text. Each file is read once and written once.
3. No placeholder tokens are needed for the text. The four companion files are a cycle of renames, so those do go through temporary names (§5.4).
4. Run the link-only pass over the history files: retarget `#article-…` targets and companion file names inside links, and keep the visible labels.
5. Run the counter again, writing `after.json`. It must show an exact permutation: `after[XVIII] == before[XX]`, `after[XIX] == before[XXI]`, `after[XX] == before[XIX]`, `after[XXI] == before[XVIII]`. The same holds for each sub-Article letter and for the anchors. XVII and XXII must be unchanged.

### 5.4 Rename the plain-language companions

The cycle is: XVIII→XXI, XIX→XX, XX→XVIII, XXI→XIX.

1. `git mv` each of the four files to a temporary name (`Article_XVIII_plain_language.md` becomes `Article_TMP_A_plain_language.md`, and so on).
2. `git mv` each temporary file to its final name.
3. Links to the files were already retargeted by the pass in §5.3.

### 5.5 Rewrite Part D's intro and charts (by hand)

- **Part D's `### Part D:` heading and the ownership line** become: "Trustworthy Systems, Audit and Verification, Lifecycle, Information Integrity, Security and Force Limits, and Sandboxed Innovation". The same order goes into the Chapter Four Part A part list, the README Chapter Four row (if it names the topics), and the conceptual overview.
- **Part scope list:** reordered to XVII, XVIII Audit, XIX Lifecycle, XX Info-Sphere, XXI Security, XXII Innovation, with each new title gloss.
- **Plain terms (move 1342 wording), reordered:** "The systems sentients depend on must work as promised and be open to independent checking. Systems can be changed, retired, or rolled back safely. The shared information environment is protected from manipulation. Security and force have firm limits. New ideas and creative work can be tried within bounds that protect others."
- **Purpose (approved):** the move 1341 text gains one clause on why the domains follow. The exact wording:

  > **Purpose:** Part D states the Rights Floors that keep systems, force, and information trustworthy, from a system's design and checking to its retirement, and then holds the information sphere and the use of force, the two domains where failure harms the most sentients, to those rules and to their own, while leaving room to try new things safely.

  It must still pass PURPOSE-ECHO-01.
- **Part D reader map (Mermaid):** rebuilt by hand in the new order, with rows XVII–XVIII, XIX–XX, and XXI–XXII, and each sub-Article node relabeled (VIS-CHART-SYNC-03).
- **Conceptual overview Part D chart and summary:** the same.
- **Each moved Article's own intro:** read its Article neighbors widget and Trace. Its cites have been renumbered, but a neighbor list in number order may need reordering, which `article-list-order-audit --fix` does. No relative wording ("next", "previous", "above", "below") exists in Part D today; the step checks that none appeared.

### 5.6 Hand-review the tools and tests

- **`best_practices_check.py`, `ch1_ch6_alignment_audit.py`, `lexical_vocabulary_audit.py`, `reference_audit.py`:** confirm that each renumbered constant still names the Article it meant. For example, a check aimed at "Article XX (Audit)" must now say XVIII.
- **Tests:** a fixture that invents text keeps its numbers. A fixture that asserts a real Article title is renumbered.
- **`regression_scenarios.json`:** text and anchors renumbered, identifiers (`RS-…`) kept, then `python3 tools/emit_regression_scenarios.py`.
- **`reference_density.json`:** `python3 tools/reference_density_audit.py --root . --write-baseline` only after confirming that every changed entry is a re-keyed line (same finding, new hash), and that the count stays at 514.

### 5.7 Regenerate, verify, log, commit

1. Regenerate everything listed in §4.
2. Run every audit in §7.
3. Write the move-log entry, including the mapping table of §2 for translation work.
4. Update the AGENTS.md or README counts if any changed. They should not: Part D still holds XVII–XXII, and Chapter Four still has 32 Articles.
5. Commit, push `work`, and run `make sync-local`.

## 6. What must not change

- **Dated history:** the move log, `project/MEMLOG.md`, `TODO.md`, `project/plans/`, `project/reviews/`, `project/analysis/`, `project/trials/`, `evaluation/results/`, and `evaluation/external_audit*` keep their Article labels as written. Only their link targets are retargeted, so they still resolve. The history charts in `doc_architecture.md` stay as they are.
- **Archive and evidence:** `archive/`, `evidence/`, `_local_backup/`, `tools/core_reorganization_2026_11_20/`, and `tools/one_off/` (other than the new script) are not touched.
- **Translations:** `translations/` and `project/translation_drafts/` are not edited, as in move 1319 and under the translation standing decision. They keep the old numbering (8,650 cites of these four Articles in 609 files). The mapping table of §2 is written into the move log, so translation work can apply it when it resumes. Because this is a permutation, not a shift, the remap must also be single-pass. The script of §4 can run on translations later, with the same table.
- **Identifiers:** regression scenario IDs, underscore schema keys, and test names keep their labels.
- **Meaning:** no duty, authority, threshold, clock, or scope changes. The Purpose clause of §5.5 is the only new wording, and it is framing.

## 7. Verifying completeness

### 7.1 Existing audits

- **REF-ARTICLES-GLOSS** (`make article-cite-gloss-audit`) is the main proof. Every "Article N (*Title*)" pair must match the heading N now carries, so a cite that was missed, or renumbered twice, fails with a title mismatch.
- **ARTICLE-LIST-ORDER-01** reorders lists that a permutation leaves unsorted.
- **Links:** local-markdown-fragment, anchor-heading-drift, section-label-anchor, and fossil-anchor all resolve every link.
- **Charts:** chart-section-number, VIS-CHART-SYNC-03 by hand, and subarticle-gloss.
- **Others:** front-door, reference-density, corpus-markdown, and the generated-file `-check` targets.
- **PART-D-TOPIC-01** (`make article-topic-cite-audit`): the new standing audit of §7.2.
- **Counter invariant:** an exact permutation of the before-and-after counts (§5.3).
- **Spot check:** 25 random changed cites, each read beside the heading it now names. The check deliberately includes bare cites with no gloss.

### 7.2 New standing audit: an Article number beside another Article's topic (PART-D-TOPIC-01)

This works like CHAPTER-TOPIC-01, which catches a stale chapter number beside a topic it no longer owns.

**What it flags:** a bare cite ("Article XX", or "XX-B" after a cite) whose sentence names the topic words of a different Part D Article and does not name its own. Each Article gets a row in a TOPICS table:

| Article (new) | Topic words |
| --- | --- |
| XVIII | audit, verification, auditability, duties to give facts |
| XIX | lifecycle, deployment, rollback, reversib, environment separation, misclassification |
| XX | info-sphere, epistemic, scientific publication, replication, plurality |
| XXI | security, intelligence, force, armed, military, lethal, espionage, coercion |

**Evidence that it works:**
- Run on today's text with the new-number table, it should fire widely, because every current cite reads as "wrong". That proves it detects.
- After the migration it should report zero, or only lines reviewed as legitimate. Legitimate cases, such as a sentence that rightly cites two Articles, are recorded in a legit-words pattern, as CHAPTER-TOPIC-01 does.

**Where it lives (approved as a standing audit):** `tools/article_topic_cite_audit.py`, rule **PART-D-TOPIC-01**, make target `make article-topic-cite-audit`, with tests in `tools/test_article_topic_cite_audit.py` (`make article-topic-cite-audit-test`). Both targets join `make regression`, and they are registered in `tools/architecture/audit_registry.json` (category `links`), `tools/architecture/audit_scope_registry.json` (scope `corpus`), and `tools/architecture/rule_registry.json` (blocking). It runs over the whole binding corpus (AUDIT-SCOPE-01), with no file list and no baseline: after the migration it must report zero. The TOPICS table holds the four moved Articles and can take rows for other Articles later. It is built in Move A, run first with `--advisory` on the pre-migration text (expected to fire widely), and then gated after the renumbering.

## 8. Risks and rollback

**Risks:**

| Risk | Guard |
| --- | --- |
| Bare "XX" placeholders renumbered by mistake | the context scan of §5.1, step 5, and a skip list |
| A cite renumbered twice in a cycle | a single regex pass with a lookup function; the counter permutation check |
| A glossless cite now pointing to the wrong Article in meaning (for example "the audit duty in Article XX") | the topic check of §7.2; the random spot check |
| Charts turned into nonsense ranges | both rebuilt by hand; VIS-CHART-SYNC-03 |
| History files changed in wording | link-only pass; `git diff --stat` reviewed for history paths before commit |
| Translations out of step | expected and recorded, as in move 1319 |
| A collision with work in flight on `work` | start from a fresh `origin/work`; the move takes one sitting; if a push is refused, rerun the whole script on the rebased tree rather than resolve conflicts by hand |

**Rollback:** the move is one commit on `work`. Before merging, `git revert <commit>` undoes it in full, including the generated files, because they are part of the commit. After merging, the same revert goes through a pull request. Nothing outside the repository changes.

## 9. Size and whether to split

**Size:**
- 944 uppercase cites and 407 anchors in about 140 files.
- Of those, about 95 files are hand-written; the rest are generated or history.
- About 1,095 lines of Part D (the four middle Articles) change position.
- Four companion files are renamed.
- Two charts and the Part D intro are rewritten by hand.

The 1319 renumbering touched about 700 files, so this move is much smaller.

**Recommended split into two moves:**

1. **Move A: reorder and renumber.** The text move (§5.2), the renumbering (§5.3), the companions (§5.4), the scope list, the two charts, tools and tests, regeneration, and audits. It must be one commit: a half-done permutation fails REF-ARTICLES-GLOSS everywhere. Includes step 0 (committing `tools/one_off/renumber_articles.py`).
2. **Move B: presentation.** The Part D heading wording, plain terms, Purpose clause, and the same order in Part A's list, README, and the conceptual overview summary text. It is separate so the custodian can review the new reader-facing wording by itself. Move B goes right after Move A in the same sitting.

**Estimated effort:** one sitting of about one to two hours, most of it verification.

## 10. Decisions

Recorded 2026-12-06 (custodian: "Yes to 1 through 3. Please finalize"):

1. **Order:** confirmed as in §1; Innovation stays last, as XXII.
2. **Purpose clause:** approved, with the exact wording in §5.5.
3. **Topic check:** approved as a standing audit, PART-D-TOPIC-01, as §7.2 describes.
4. **Timing:** open. The custodian has not yet said when to migrate. Nothing is migrated until they do.
