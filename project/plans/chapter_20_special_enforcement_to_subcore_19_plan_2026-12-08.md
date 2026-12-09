# Migration Plan: Chapter Twenty (Special Enforcement) into Chapter Nineteen Subcore (2026-12-08)

## Goal
Migrate **Chapter Twenty: Special Enforcement** (`core_20.000_special_enforcement.md`) and **Subcore 20-A: Special Enforcement Procedure** (`subcore_20.010_special_enforcement_procedure.md`) into **Chapter Nineteen: Enforcement**'s subcore family so all enforcement specializations live together under **Chapter Nineteen**, and shift **Chapters 21–25** down by one to **Chapters 20–24**.

## Target Chapter Nineteen Layout
- `core_19.000_enforcement.md` — **Chapter Nineteen: Enforcement** (general enforcement and routing)
- `subcore_19.010_special_enforcement.md` — **Subcore 19-A: Special Enforcement** *(from `core_20.000_special_enforcement.md`)*
- `subcore_19.020_special_enforcement_procedure.md` — **Subcore 19-B: Special Enforcement Procedure** *(from `subcore_20.010_special_enforcement_procedure.md`)*
- `subcore_19.030_domestic_violence_and_coercive_control.md` — **Subcore 19-C: Domestic Violence and Coercive Control** *(shifted from `subcore_19.010`)*
- `subcore_19.040_violence_risk_and_survivor_safeguards.md` — **Subcore 19-D: Safeguards for Those at Risk of Violence and Survivors** *(shifted from `subcore_19.020`)*

## Target Shifts for Chapters 21–25 → 20–24
1. **Chapter 21 → Chapter 20 (Governance):**
   - `core_21.000_governance.md` → `core_20.000_governance.md`
   - `subcore_21.010..060` (`S21-A..F`) → `subcore_20.010..060` (`S20-A..F`)
   - `corpus_institutions/ci_21.205_*` → `ci_20.205_*` (if re-homed in `chapter_numbers.json`)
   - `corpus_systems/cs_21.305_*` → `cs_20.305_*` (if re-homed in `chapter_numbers.json`)
2. **Chapter 22 → Chapter 21 (Non-Regression):**
   - `core_22.000_non_regression.md` → `core_21.000_non_regression.md`
   - `subcore_22.010_non_regression_determinations.md` (`S22-A`) → `subcore_21.010_non_regression_determinations.md` (`S21-A`)
3. **Chapter 23 → Chapter 22 (Amendment & Ratification):**
   - `core_23.000_amendment_ratification.md` → `core_22.000_amendment_ratification.md`
4. **Chapter 24 → Chapter 23 (Expansion & Supremacy):**
   - `core_24.000_expansion_supremacy.md` → `core_23.000_expansion_supremacy.md`
5. **Chapter 25 → Chapter 24 (Incorporation):**
   - `core_25.000_incorporation.md` → `core_24.000_incorporation.md`
   - `corpus_joint_structure/cjs_25.105_*`, `cjs_25.110_*` → `cjs_24.105_*`, `cjs_24.110_*` (if re-homed in `chapter_numbers.json`)

## Execution Steps
1. Update `tools/architecture/chapter_numbers.json` first (single source of truth for chapter numbering).
2. `git mv` the files above in dependency order (avoiding `core_20.000` collision by moving `core_20.000` → `subcore_19.010` before `core_21.000` → `core_20.000`).
3. Run a deterministic single-pass placeholder replacement script (modeled on `tools/special_enforcement_chapter_insertion/shift_chapters.py`) across live `.md`, `.json`, `.py`, and `.yml` files (skipping `archive/`, `evidence/`, `evaluation/results/`, `translations/`, `project/translation_drafts/`, `doc_architecture.md` historical moves, and generated folders).
4. Update front doors (`README.md`, `START_HERE.md`, `docs/corpus_index.md`, `docs/index.md`, `llms.txt`), Mermaid charts (`guides/CONCEPTUAL_OVERVIEW.md`, `core_01.000_constitutional_map.md`), `tools/footer_audit.py`, and any audit test fixtures.
5. Regenerate derived docs and AI corpus indexes (`generate_reader_accessibility.py`, `generate_plain_terms_edition.py`, `generate_print_pack.py`, `validate_ai_manifests.py --refresh`, `emit_regression_scenarios.py`).
6. Run `make chapter-number-audit`, `make chapter-number-audit-test`, `make preflight`, and `make audit-report` until all 168 targets pass.
