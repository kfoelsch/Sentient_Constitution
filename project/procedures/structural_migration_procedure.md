# Procedure: Structural Migrations (Chapters, Parts, and Subcores)

**Status:** standing procedure, consolidated on 2026-12-25 from the completed November–December 2026 migration plans (Chapter Four Part splits, Chapter Four subcore renumbering, Chapter Nineteen demotion to Subcore 18-A/B, and Certification/Standing consolidation). It is process support: it binds no one and cannot narrow a numbered `core_*` file.

For **Article** renumbering or reordering inside Chapter Four, use [article_renumbering_procedure.md](../plans/article_renumbering_procedure.md) (**ARTICLE-RENUMBER-CHECK-01**).

---

## 1. Non-Negotiable Invariants

1. **No change in normative meaning.** Duties, authorities, thresholds, clocks, and scopes stay identical unless the custodian explicitly approves a separate substantive change.
2. **Respect frozen and excluded areas.** Never edit, stage, or commit `translations/`, `project/translation_drafts/`, `_local_backup/`, `_pages_site/`, or `evidence/` during a structural migration. Do not rewrite historical move-log entries in `doc_architecture.md` or files in `archive/`.
3. **Never grow a baseline.** When remapping filenames or keys in `tools/time_reference_baseline.json` or `tools/architecture/baselines/reference_density.json`, total entry counts must stay equal or shrink.
4. **Single source of truth for chapter numbers.** Update `tools/architecture/chapter_numbers.json` first (**CHAPTER-NUMBER-01**). Never split filename digits.

---

## 2. Step-by-Step Execution Procedure

Work in an agent worktree cut from a fresh `origin/work`, in one sitting.

### Step 1 — Update registries and rename files without collisions

1. Update `tools/architecture/chapter_numbers.json` (and `chapter_crosswalk.json`, `implementation_map.json`, `family_map.json`, `custodian_signoff.json` if affected).
2. Run `git mv` in collision-free order:
   - **Shifting upward** (e.g., `04.040 → 04.060`): rename **highest number first**.
   - **Shifting downward** (e.g., `21 → 20`): move or demote the vacated slot first, then rename **lowest number first**.
   - **Swapping or overlapping labels** (e.g., Subcore `4-B ↔ 4-C`): use a two-phase placeholder pass (`__SUBCORE_4B_TMP__`) so no label is rewritten twice.

### Step 2 — Split or re-letter files and fix intra-file links

When splitting a file into two Parts or Subcores:

1. Preserve the standard top-of-file structure (`# CHAPTER ...`, `Corpus placement` and `Reader guidance` `<details>` blocks, `### 1. Purpose, Role, and Scope`, Mermaid overview chart, and `**Next file:**` footer).
2. Fix **intra-file vs. cross-file fragments** between the source and new file:
   - Bare fragment links `](#anchor)` in the original file that now point into the new file must become `](new_file.md#anchor)`.
   - Bare fragment links in the new file that still point into the original file must become `](old_file.md#anchor)`.
3. Update sibling Parts' headers, `**Role:**` counts (e.g., "fourth of the seven parts"), `**Next file:**` footers, and any Mermaid charts (**VIS-CHART-SYNC-03**).

### Step 3 — Corpus-wide link, filename, and label rewrite

1. Run a **single-pass simultaneous replacement** (single compiled regex or placeholder pass) over live `.md`, `.json`, `.py`, and `.yml` files, skipping `archive/`, `evidence/`, `evaluation/results/`, `translations/`, `project/translation_drafts/`, `doc_architecture/generated/`, and historical entries in `doc_architecture.md`.
2. Rewrite **fragment-specific links before file-level links** when a file was split (e.g., route `old_file.md#article-xxii*` to `new_file.md#article-xxii*` before rewriting remaining `old_file.md` links).
3. Check prose references separately (e.g., `Part E` → `Part F`, `six parts` → `seven parts`, or generic `Subcore 4-A` cites that now refer to a group of subcores) and review ambiguous hits by hand.

### Step 4 — Update tools, front doors, baselines, and tests

1. Check tools with explicit file lists or maps (`tools/corpus_paths.py`, `tools/footer_audit.py`, `tools/corpus_markdown_audit.py`, `tools/generate_print_pack.py`, `tools/generate_reader_accessibility.py`, `tools/reference_audit.py`, `tools/architecture/audit_scope_registry.json`).
2. Update front doors and maps in the same commit (**FRONT-DOOR-01**): `README.md`, `START_HERE.md`, `docs/index.md`, `docs/corpus_index.md`, `llms.txt`, `guides/CONCEPTUAL_OVERVIEW.md`, and `core_01.000_constitutional_map.md`.
3. Remap keys in `tools/time_reference_baseline.json` and `tools/architecture/baselines/reference_density.json` without increasing entry counts.
4. Update only unit tests (`tools/test_*.py`) that assert against the live filename/chapter list; leave synthetic string fixtures untouched unless a test fails.

### Step 5 — Regenerate derived outputs and verify

1. Regenerate derived documents and AI indexes:
   ```bash
   python3 tools/generate_reader_accessibility.py --root . --write
   python3 tools/generate_plain_terms_edition.py --root . --write
   python3 tools/generate_print_pack.py --root . --write
   python3 tools/emit_regression_scenarios.py --root . --write
   python3 tools/validate_ai_manifests.py --root . --refresh
   ```
2. Run the verification gate until clean:
   ```bash
   make chapter-number-audit
   make chapter-number-audit-test
   make footer-audit
   make front-door-audit
   make section-label-anchor-audit
   make corpus-markdown-audit
   make preflight
   make audit-report
   ```
3. Log the move in `doc_architecture.md` (**MOVE-LOG-AUTO-01**), commit, push `work`, and sync the custodian's checkout (`make sync-local`).
