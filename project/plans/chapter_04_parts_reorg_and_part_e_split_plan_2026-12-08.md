# Migration Plan: Chapter Four File Renumbering and Part E Split (Articles XXII–XXIII)

**Date:** 2026-12-08  
**Status:** Planned — ready for execution (do not alter normative meaning)  
**Scope:** Promote Chapter Four Part C from `04.015` to `04.020`, split **Articles XXII–XXIII** out of Part D into a new **Part E** (`core_04.040_rights_part_e.md`), and shift the remaining Chapter Four Parts and Subcores down on clean `.010` intervals (`04.000` through `04.080`).

---

## 1. Non-Negotiable Invariants

1. **No Article numerals change.** Every Article remains **Article I** through **Article XXXIII** (33 Articles total).
2. **No Subcore labels change.** `Subcore 4-A` (*Data Types*) and `Subcore 4-B` (*Integrity Triggers and Enforcement*) keep their Subcore IDs; only their file slots move (`04.050 → 04.070`, `04.060 → 04.080`).
3. **No normative meaning changes.** Duties, authorities, thresholds, clocks, and scopes stay identical.
4. **Do NOT touch excluded/frozen areas:** Never edit, stage, or commit `translations/`, `project/translation_drafts/`, `_local_backup/`, `_pages_site/`, or `evidence/`. Do not rewrite historical move-log entries in `doc_architecture.md`.
5. **Never grow a baseline.** When updating `tools/time_reference_baseline.json` or `tools/architecture/baselines/reference_density.json`, only remap moved filenames/keys; total entry counts must stay equal or shrink.

---

## 2. Target File & Part Map

| Current file | Current Part / Subcore | Target file | Target Part / Subcore | Action |
|---|---|---|---|---|
| `core_04.000_rights_part_a.md` | Part A (`Articles I–V`) | `core_04.000_rights_part_a.md` | Part A (`Articles I–V`) | Update Reader guidance (6 → 7 parts) |
| `core_04.010_rights_part_b.md` | Part B (`Articles VI–X`) | `core_04.010_rights_part_b.md` | Part B (`Articles VI–X`) | Update Role (6 → 7 parts) & Next link |
| `core_04.015_rights_part_c.md` | Part C (`Articles XI–XVI`) | `core_04.020_rights_part_c.md` | Part C (`Articles XI–XVI`) | `git mv`, update Role & Next link |
| `core_04.020_rights_part_d.md` *(Articles XVII–XXI)* | Part D (`Articles XVII–XXIII`) | `core_04.030_rights_part_d.md` | **Part D** (`Articles XVII–XXI`) | `git mv`, trim Articles XXII–XXIII, update header/chart/footer |
| `core_04.020_rights_part_d.md` *(Articles XXII–XXIII)* | *(split from Part D)* | `core_04.040_rights_part_e.md` | **Part E** (`Articles XXII–XXIII`) | Create new file with extracted Articles XXII–XXIII + Part E framing/chart/footer |
| `core_04.030_rights_part_e.md` | Part E (`Articles XXIV–XXX`) | `core_04.050_rights_part_f.md` | **Part F** (`Articles XXIV–XXX`) | `git mv`, re-letter Part E → Part F, update Role & Next link |
| `core_04.040_rights_part_f.md` | Part F (`Articles XXXI–XXXIII`) | `core_04.060_rights_part_g.md` | **Part G** (`Articles XXXI–XXXIII`) | `git mv`, re-letter Part F → Part G, update Role & Next link |
| `subcore_04.050_data_types.md` | Subcore 4-A | `subcore_04.070_data_types.md` | Subcore 4-A | `git mv`, update footer/links |
| `subcore_04.060_integrity_triggers_enforcement.md` | Subcore 4-B | `subcore_04.080_integrity_triggers_enforcement.md` | Subcore 4-B | `git mv`, update footer/links |

---

## 3. Step-by-Step Execution Procedure

### Step 1 — Rename files (highest number first to avoid collisions)

Run in this exact order:

```bash
git mv subcore_04.060_integrity_triggers_enforcement.md subcore_04.080_integrity_triggers_enforcement.md
git mv subcore_04.050_data_types.md subcore_04.070_data_types.md
git mv core_04.040_rights_part_f.md core_04.060_rights_part_g.md
git mv core_04.030_rights_part_e.md core_04.050_rights_part_f.md
git mv core_04.020_rights_part_d.md core_04.030_rights_part_d.md
git mv core_04.015_rights_part_c.md core_04.020_rights_part_c.md
```

### Step 2 — Split `core_04.030_rights_part_d.md` into Part D (`04.030`) and Part E (`04.040`)

1. **Split point:** Everything from `### Article XXII: Use of Force, Military Power, and Autonomous Coercive Systems` through the end of **Article XXIII-F** (just before the `**Next file:**` footer) moves into the new file `core_04.040_rights_part_e.md`.
2. **Update `core_04.030_rights_part_d.md` (Part D: Articles XVII–XXI):**
   - Reader guidance: `**Part D** presents **Articles XVII–XXI** in that order.`
   - Part heading: `### Part D: Trustworthy Systems, Audit and Verification, Lifecycle, Information Integrity, and Sandboxed Innovation`
   - Lead line: `Chapter Four, Part D, is the constitutional owner of **Rights Floors for trustworthy systems, audit and verification, lifecycle, information integrity, and sandboxed innovation** (Articles XVII through XXI).`
   - `*In plain terms:*` Remove the sentence `Security and force have firm limits.`
   - `**Purpose:**` Update to cover trustworthy systems, lifecycle, info-sphere integrity, and sandboxed innovation (remove `and the use of force`).
   - `**Role:**` `Part D is the fourth of the seven parts of Chapter Four.`
   - `**Part scope:**` List only **Articles XVII–XXI** (remove XXII and XXIII from the bullet list).
   - **Mermaid chart:** Remove `C6` (Article XXII) and `C7` (Article XXIII), change `CH3["Articles XXI–XXIII"]` to `CH3["Article XXI"]`, change `CH3 ~~~ C5 & C6 & C7` to `CH3 ~~~ C5`, and add `• Open-licensing fees for functional works` inside `C5` (Article XXI) so it matches move 1395.
   - Line below chart: `**Articles XVII–XXI** below state these floors in full.`
   - Footer: `**Next file:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)`
3. **Create `core_04.040_rights_part_e.md` (Part E: Articles XXII–XXIII):**
   - Use the exact top-of-file structure of Parts B–G:
     - `# CHAPTER FOUR: FOUNDATIONAL RIGHTS`
     - `Corpus placement` `<details>` block: `It contains **Chapter Four, Part E**; article numbering and cross-references match the integrated text.`
     - `Reader guidance` `<details>` block: `**Part E** presents **Articles XXII–XXIII** in that order.`
     - `### Part E: Use of Force, Military Power, Security, Covert Power, and Counter-Espionage`
     - Lead line: `Chapter Four, Part E, is the constitutional owner of **Rights Floors for use of force, military power, autonomous coercive systems, security, intelligence, covert power, and counter-espionage** (Articles XXII and XXIII).`
     - `### 1. Purpose, Role, and Scope` with `*In plain terms:*`, `**Purpose:**`, `**Role:**` (`Part E is the fifth of the seven parts of Chapter Four.`), `**Part scope:**` listing **Article XXII** and **Article XXIII**, a `Reader guidance (non-operative): Part E article map` `<details>` block, and a 2-node Mermaid diagram (`C0` → `C1` Article XXII & `C2` Article XXIII, using the existing `#db2777` border stroke from Part D).
     - `**Articles XXII–XXIII** below state these floors in full.`
     - Extracted body of **Article XXII** (`XXII-A`–`XXII-D`) and **Article XXIII** (`XXIII-A`–`XXIII-F`).
     - Footer: `**Next file:** [core_04.050_rights_part_f.md](core_04.050_rights_part_f.md)`
4. **Fix intra-file vs. cross-file links between `04.030` and `04.040`:**
   - Inside `core_04.030_rights_part_d.md`: any bare fragment link `](#article-xxii...)` or `](#article-xxiii...)` must become `](core_04.040_rights_part_e.md#article-xxii...)` / `](core_04.040_rights_part_e.md#article-xxiii...)`.
   - Inside `core_04.040_rights_part_e.md`: any bare fragment link `](#article-xvii...)` through `](#article-xxi...)` (or `](#1-purpose-role-and-scope)` if pointing to Part D) must become `](core_04.030_rights_part_d.md#...)`.

### Step 3 — Update Parts A, B, C, F, G headers, roles, and footers

- **`core_04.000_rights_part_a.md`:**
  - Update Reader guidance bullet list to show **7 parts**:
    - Part D (`Articles XVII–XXI`): trustworthy systems, audit and verification, lifecycle, information integrity, and sandboxed innovation.
    - Part E (`Articles XXII–XXIII`): use of force, military power, autonomous coercive systems, security, intelligence, covert power, and counter-espionage.
    - Part F (`Articles XXIV–XXX`): standing, justice after verified violation, portability, movement and refuge, complexity, root-cause diagnostics, and interpretive review.
    - Part G (`Articles XXXI–XXXIII`): conflict resolution and review, constitutional evolution, Adoption Transition, and re-baselining.
  - Update any `six parts` → `seven parts`, and update `subcore_04.050_data_types.md` / `subcore_04.060_integrity_triggers_enforcement.md` links.
- **`core_04.010_rights_part_b.md`:** Update `six parts` → `seven parts`; footer `**Next file:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)`.
- **`core_04.020_rights_part_c.md`:** Update `six parts` → `seven parts`; footer `**Next file:** [core_04.030_rights_part_d.md](core_04.030_rights_part_d.md)`.
- **`core_04.050_rights_part_f.md`:** Re-letter all Part headers/metadata from **Part E** to **Part F** (`sixth of the seven parts of Chapter Four`); footer `**Next file:** [core_04.060_rights_part_g.md](core_04.060_rights_part_g.md)`.
- **`core_04.060_rights_part_g.md`:** Re-letter all Part headers/metadata from **Part F** to **Part G** (`seventh of the seven parts of Chapter Four`); footer `**Next file:** [subcore_04.070_data_types.md](subcore_04.070_data_types.md)` (verify exact next-file chain in `tools/footer_audit.py`).
- **`subcore_04.070_data_types.md` & `subcore_04.080_integrity_triggers_enforcement.md`:** Verify `**Next file:**` footers match `tools/footer_audit.py`.

### Step 4 — Corpus-wide link & filename rewrite (single-pass simultaneous replacement)

Run a single-pass Python regex script over all live `.md` files (excluding `doc_architecture.md`, `project/`, `translations/`, `doc_architecture/generated/`, `_local_backup/`, `_pages_site/`, `evidence/`), plus `Makefile`, `llms.txt`, and `tools/architecture/{regression_scenarios,implementation_map,rule_registry,audit_scope_registry}.json`:

1. **Fragment-aware rewrite for `core_04.020_rights_part_d.md`:**
   - `core_04.020_rights_part_d.md(#article-xxii[a-z0-9-]*|#article-xxiii[a-z0-9-]*)` → `core_04.040_rights_part_e.md\1`
   - Any remaining `core_04.020_rights_part_d.md` → `core_04.030_rights_part_d.md`
2. **Simultaneous filename swaps (must be simultaneous so `04.020` is not rewritten twice):**
   - `core_04.015_rights_part_c.md` → `core_04.020_rights_part_c.md`
   - `core_04.030_rights_part_e.md` → `core_04.050_rights_part_f.md`
   - `core_04.040_rights_part_f.md` → `core_04.060_rights_part_g.md`
   - `subcore_04.050_data_types.md` → `subcore_04.070_data_types.md`
   - `subcore_04.060_integrity_triggers_enforcement.md` → `subcore_04.080_integrity_triggers_enforcement.md`
3. **Prose Part-letter check:** Grep all live `.md` files for `Part [DEF]` (especially `Chapter Four, Part [DEF]`, `Part E`, `Part F`):
   - Shift prose references to **Part E** (Articles XXIV–XXX) → **Part F**.
   - Shift prose references to **Part F** (Articles XXXI–XXXIII) → **Part G**.
   - Update prose references to **Part D** that specifically describe Articles XXII–XXIII → **Part E** (or **Parts D–E**).
   - Update any count of `six parts` of Chapter Four → `seven parts`.

### Step 5 — Update registries, front doors, tools, and baselines

1. **`tools/architecture/chapter_numbers.json`:**
   - Update `04015` (`4.015`) → `04020` (`4.020`, `core_04.020_rights_part_c.md`).
   - Update `04020` (`4.020`) → `04030` (`4.030`, `core_04.030_rights_part_d.md`).
   - Insert new entry `04040` (`4.040`, `core_04.040_rights_part_e.md`, `layer: "CORE"`, `core_home: "04"`, `status: "active"`).
   - Shift `04030` → `04050` (`4.050`, `core_04.050_rights_part_f.md`), `04040` → `04060` (`4.060`, `core_04.060_rights_part_g.md`).
   - Shift `subcore_04.050_data_types.md` (`04050` → `04070`) and `subcore_04.060_integrity_triggers_enforcement.md` (`04060` → `04080`) if present in `chapter_numbers.json`.
2. **Tools with explicit Chapter Four file lists (add `core_04.040_rights_part_e.md` and rename the shifted files):**
   - `tools/corpus_paths.py`
   - `tools/footer_audit.py`
   - `tools/corpus_markdown_audit.py`
   - `tools/ch1_ch6_alignment_audit.py`
   - `tools/ch5_dac_widget_audit.py`
   - `tools/ch5_nested_list_candidate_audit.py`
   - `tools/generate_print_pack.py` (add `[part E](../../core_04.040_rights_part_e.md)` and shift F, G)
   - `tools/generate_reader_accessibility.py`
   - `tools/reference_audit.py`
   - `tools/architecture/audit_scope_registry.json`
3. **Front doors & conceptual overview (per `FRONT-DOOR-01` and `VIS-CHART-SYNC-03`):**
   - `README.md`, `START_HERE.md`, `ANNOUNCEMENT.md`, `llms.txt`, `docs/index.md`, `guides/CONCEPTUAL_OVERVIEW.md` (update Part lists, file links, and any Mermaid charts showing Chapter Four Parts).
4. **Baselines (remap keys ONLY — never grow entry counts):**
   - `tools/time_reference_baseline.json`: remap old filenames in `key` fields (split `core_04.020_rights_part_d.md` keys between `04.030` and `04.040` based on snippet location), then verify `make time-reference-audit` passes with ≤ 77 entries.
   - `tools/architecture/baselines/reference_density.json`: remap old filenames in keys, then verify `make reference-density-audit` passes with ≤ 512 entries.
5. **Unit tests (`tools/test_*.py`):** Only update test fixtures that fail because they assert against the old filename list (e.g., `test_ch5_nested_list_candidate_audit.py` or `test_footer_audit.py`). Leave synthetic string fixtures alone unless a test fails.

### Step 6 — Regenerate generated files & log the move

1. Regenerate all derived docs and AI indexes:
   ```bash
   python3 tools/generate_reader_accessibility.py --root . --write
   python3 tools/generate_plain_terms_edition.py --root . --write
   python3 tools/generate_print_pack.py --root . --write
   python3 tools/validate_ai_manifests.py --root . --refresh
   ```
2. Add the next numbered move entry to `doc_architecture.md` (**MOVE-LOG-AUTO-01**), noting `structural reorganization, no change in meaning; uncommitted`.

---

## 4. Verification Gate (all must pass before reporting done)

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

**Done condition:** `make audit-report` reports **PASS (168/168)** (or higher if a new check is added), `git status` shows no stray files or edits under `translations/`, `project/translation_drafts/`, `_local_backup/`, `_pages_site/`, or `evidence/`, and the move number is reported to the custodian.
