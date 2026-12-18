# Chapter Four subcore renumbering plan (2026-12-18)

**Status:** carried out on 2026-12-18 in move 1951 (evidence: `evidence/2026-12-18/ch4_subcore_relabel_reference_audit.md`). Legacy anchors were not kept (Decision 2), because the old title anchors would name the wrong subcore once letters B and C were reused. Scheme chosen by the custodian on 2026-12-18: **each Subcore 4-A part becomes its own lettered subcore**. Two follow-up decisions are open (§4).

## 1. The problem

Every other chapter numbers its subcore files so that the slot matches the letter: Subcore *N*-A is `subcore_NN.010_…`, *N*-B is `.020`, and so on (Chapters 3, 6–14, 16–21; checked against `tools/architecture/chapter_numbers.json`). Chapter Four is the only outlier: its subcores sit at `.070`–`.090`, and Subcore 4-A is one subcore spread over five files (`.070`–`.078`).

**How it drifted:** the subcore slots were pushed past the core Parts each time Chapter Four's core was split (move 1330 renamed 4-B to `.060`; moves 1397–1399 pushed everything to `.070`–`.090`; move 1896 split 4-A into `.070`–`.078`). That push was never required: `chapter_number_audit.py` checks cross-layer number uniqueness only for core and corpus rows (the subcore branch `continue`s before the `seen_numbers` check), and `core_04.010_…` and `subcore_04.010_…` are different files.

## 2. Target map

| New Subcore | New file | Old file | Old label | Old sections |
|---|---|---|---|---|
| 4-A | `subcore_04.010_data_types.md` | `subcore_04.070_data_types.md` | 4-A (Part 1) | §§1–6 |
| 4-B | `subcore_04.020_data_governance_and_control.md` | `subcore_04.072_…` | 4-A (Part 2) | §§7–11 |
| 4-C | `subcore_04.030_data_types_open_and_audit.md` | `subcore_04.074_…` | 4-A (Part 3) | §12 intro, §§12.1–12.3 (E, G, O) |
| 4-D | `subcore_04.040_data_types_restricted_and_non_accessible.md` | `subcore_04.076_…` | 4-A (Part 4) | §§12.4–12.9 (F, H, I, K, N, S) |
| 4-E | `subcore_04.050_data_types_creative_works_and_grants.md` | `subcore_04.078_…` | 4-A (Part 5) | §§12.10–12.15 (Y, W, Shared, U, T, Grants) |
| 4-F | `subcore_04.060_integrity_triggers_enforcement.md` | `subcore_04.080_…` | 4-B | unchanged |
| 4-G | `subcore_04.070_adoption_transition_architecture.md` | `subcore_04.090_…` | 4-C | unchanged |

Registry: `SUB-04070/72/74/76/78/80/90` → `SUB-04010/20/30/40/50/60/70`; `display_id` `S4-A…S4-G`. The subcore count stays at 55 rows. Keep old numbers and labels in a dated field (`pre_ch4_relabel_2026_12_18`), as the registry already does for earlier moves.

**Collision hazards** (both labels and one filename get reused):
- The label "Subcore 4-B" moves from the integrity file to the governance file, and "4-C" from the adoption file to the open-data file. Old 4-B/4-C cites must be rewritten **before** the parts take those letters. Use the placeholder mode of `tools/renumber_corpus_chapters.py` (`--placeholder` then `--finalize`) or an explicit two-pass rewrite through unique tokens.
- `subcore_04.070_` is both an old name (data types) and a new name (adoption). Rename data types to `.010` first, then adoption to `.070`. Rewrite by full basename only, never by number prefix.

## 3. Reference inventory (tracked files outside `archive/` and `evidence/`, `git grep`, 2026-12-18)

**Filenames** (all seven change): 4-A Part 1 115 files / 398 hits; Part 2 34 / 115; Part 3 36 / 84; Part 4 25 / 84; Part 5 19 / 33; old 4-B 36 / 99; old 4-C 26 / 56.

**Labels:**
- "Subcore 4-A": 127 files, about 570 mentions. 332 of them are links: 189 point at Part 1 (stay 4-A), 115 point at Parts 2–5 (retarget by link target), 28 point at the long-gone `subcore_04.050_data_types.md` (only in dated translation drafts and an old plan). 239 are unlinked and must be classified by their § (map in §4) or by hand.
- "Subcore 4-A §12" with no subsection: 21 cites. §12 now spans three subcores, so each needs a human call (usually "Subcores 4-C to 4-E" or the specific type).
- "Subcore 4-B": 28 files / 94 hits → 4-F. "Subcore 4-C": 11 files / 28 hits → 4-G. Mechanical, but only after the placeholder pass.
- `S4-A/B/C` registry and baseline keys: 3 files.

**Anchors:** title anchors change for every file except 4-A (`#subcore-4-b-integrity-triggers-and-enforcement` → `#subcore-4-f-…`, `#subcore-4-a-part-2-…` → `#subcore-4-b-…`, etc.): `subcore-4-a` 164 hits, `subcore-4-b` 10, `subcore-4-c` 8. Fragment links into Parts 2–5: 257 links over 40 distinct anchors; these also change if sections are renumbered (§4, Decision 1).

**Hard-coded tooling:**
- `tools/data_type_description_audit.py:139` globs `subcore_04.07*_data_*.md`. The new names no longer share a pattern (4-B is `data_governance_…`); replace the glob with an explicit list of the five files.
- `tools/footer_audit.py:74–80` reading chain: same order, new names.
- `tools/subcore_cite_label_audit.py`, the owner-line audit's registered continuation parts, and tests with fixtures (`test_subcore_cite_label_audit.py`, `test_implementation_prose_audit.py`, `test_data_type_description_audit.py`, `test_chapter_s2_why_audit.py`, `test_reference_density_audit.py`).
- Baselines keyed on filenames or labels: `chapter_cite_name.json`, `regression_scenarios.json`, `reference_density.json`, `chapter_trace.json`, `subcore_cite_title.json`, `chapter_s1_purpose.json`, `owner_parity.json`, `gate_qualified.json`, `structure_density.json`, `time_reference_baseline.json`, `implementation_map.json`, `rule_registry.json`, `custodian_signoff.json`.
- Generated: `ai_corpus/indexes/section_manifest.json`, `section_crossref.json`, `crossref_matrix.json`; `doc_architecture/generated/*`.
- No published translations cite these subcores (`translations/` has 0 hits).

## 4. Open decisions

**Decision 1 — section numbers in the new subcores (recommended: restart each at §1).**
Once Parts 2–5 are subcores in their own right, house layout (`doc_architecture.md`: subcore files follow the core layout with §1 *Purpose, Role, and Scope* and a §2 *Why* section; gates OWNER-OPENING-01/02, `chapter-s1-purpose`, `chapter-s2-why`) expects each to open with an owner line, §1 and §2. Today they pass only as registered continuation parts. Recommended section map:

| New | New §1–§2 | Body |
|---|---|---|
| 4-A | unchanged | §§1–6 unchanged |
| 4-B | new §1 Purpose, §2 Why | old §7→§3, §8→§4, §9→§5, §10→§6, §11→§7 |
| 4-C | new §1, §2 | old §12.1 Type E→§3, §12.2 Type G→§4, §12.3 Type O→§5 |
| 4-D | new §1, §2 | old §12.4 F→§3, 12.5 H→§4, 12.6 I→§5, 12.7 K→§6, 12.8 N→§7, 12.9 S→§8 |
| 4-E | new §1, §2 | old §12.10 Y→§3, 12.11 W→§4, 12.12 Shared→§5, 12.13 U→§6, 12.14 T→§7, 12.15 Grants→§8 |
| 4-F, 4-G | unchanged | unchanged |

The old §12 introduction (*Data Classifications*, now at the top of Part 3) applies to all three type subcores; recommended home is 4-A §4 (*Access-posture bands*) or a short §1 note repeated in 4-C to 4-E. The alternative, keeping §7–§12.15 numbering across 4-B to 4-E, is less work but leaves four subcores that start at §7 or §12 and fails the layout gates without new exemptions.

Writing four new §1/§2 sections and four owner lines is new constitutional text, so it needs custodian sign-off under CONSISTENCY-CHECK-01. I can draft them for review.

**Decision 2 — legacy anchors (recommended: keep old ids for one edition).** Add the old title and section ids as extra `<a id>` anchors (4-B already does this for its earlier title), so outside links and the Pages site keep landing; drop them at the next edition.

## 5. Migration steps

0. **Clean base.** The `work` branch has uncommitted changes (deleted 2026-12-15 evidence, translation-draft progress, new definition drafts). Commit or stash them first. Cut a branch per GIT-BRANCH-NAME-01.
1. **Commit 1: files and registry.** `git mv` in the safe order (data types `.070`→`.010` first, then `.072`→`.020` … `.078`→`.050`, `.080`→`.060`, `.090`→`.070`). Rewrite full basenames across tracked text (skip `archive/`, `evidence/`, `_local_backup/`, `_pages_site/`). Update the seven registry rows and the dated field. Fix the two hard-coded tools.
2. **Commit 2: labels.** Placeholder pass: old 4-C → token, old 4-B → token, then token → 4-G / 4-F. Then retarget "Subcore 4-A" cites: by link target for linked cites, by the §→subcore map for unlinked cites with a §, and a review list (written to `evidence/2026-12-18/`) for the bare §12 cites and the unlinked cites with no §. Update titles (`# SUBCORE 4-B: DATA GOVERNANCE…`), placement blocks ("It is **Subcore 4-B**"; drop "Part N of 5"; keep a dated "split from Subcore 4-A on 2026-12-16; own subcore since 2026-12-18" note), owner lines, Upstream/Downstream lines, previous/next footers, and Chapter Four core's list of its subcores.
3. **Commit 3: sections (after Decision 1 sign-off).** Insert the new §1/§2 text, renumber headings, and rewrite `§` cites and fragments through the section manifest (the renumber tool already does fragment rewrites from real anchors). Add legacy anchors per Decision 2.
4. **Commit 4: regenerate and record.** Regenerate `ai_corpus/indexes/*` and `doc_architecture/generated/*`; refresh baselines with their normal targets and confirm only names/labels changed; write `evidence/2026-12-18/ch4_subcore_relabel_reference_audit.md` (before/after counts from §3 plus the review list outcome); log the numbered move in `doc_architecture.md` and the edition/custody note in README (rename readiness gate).
5. **Verify.** `make chapter-number-audit`, owner-line, `chapter-s1-purpose`, `chapter-s2-why`, footer, subcore-cite-label, local link/fragment audits, then `make regression`. Final checks: `git grep -E 'subcore_04\.0(72|74|76|78|80|90)_'` and `git grep -E 'Subcore 4-A \(Part'` return only `archive/`, `evidence/` and the registry's dated field.
6. **Pages site.** Rebuild `_pages_site/` after merge.

## 6. Risk and rollback

Medium. Commits 1, 2 and 4 are mechanical apart from the review list (roughly 21 bare §12 cites plus the unlinked "Subcore 4-A" mentions that carry no §). Commit 3 adds new text and needs sign-off. Each commit can be reverted on its own in reverse order. The main risks are label collisions between old and new 4-B/4-C (handled by the placeholder pass) and generic "Subcore 4-A" cites that really mean "the data-type subcores" (handled by the review list, where the usual fix is "Subcores 4-A to 4-E").
