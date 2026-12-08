# Plan: Split Article XXI into Force (Article XXI) and Covert Power & Counter-Espionage (Article XXII), and Shift Articles XXII–XXXII to XXIII–XXXIII

**Date:** 2026-12-08  
**Base commit:** `3bbfc6c24` (branch `work`)  
**Standing procedure:** [article_renumbering_procedure.md](article_renumbering_procedure.md) (**ARTICLE-RENUMBER-CHECK-01**, **VIS-CHART-SYNC-03**).

## 1. The mapping

### Top-level Articles (+1 shift from XXII upward, plus new Article XXII)

| Old | New | Title | Old anchor | New anchor |
| --- | --- | --- | --- | --- |
| `XXI` *(split)* | `XXI` | Use of Force, Military Power, and Autonomous Coercive Systems | `#article-xxi-security-intelligence-force-and-autonomous-coercive-systems` | `#article-xxi-use-of-force-military-power-and-autonomous-coercive-systems` |
| *(split from XXI)* | `XXII` | Security, Intelligence, Covert Power, and Counter-Espionage | *(new)* | `#article-xxii-security-intelligence-covert-power-and-counter-espionage` |
| `XXII` | `XXIII` | Innovation, Experimentation, and Creative Freedom | `#article-xxii-innovation-experimentation-and-creative-freedom` | `#article-xxiii-innovation-experimentation-and-creative-freedom` |
| `XXIII` | `XXIV` | Standing and Participation Status | `#article-xxiii-standing-and-participation-status` | `#article-xxiv-standing-and-participation-status` |
| `XXIV` | `XXV` | Justice After Verified Violation | `#article-xxiv-justice-after-verified-violation` | `#article-xxv-justice-after-verified-violation` |
| `XXV` | `XXVI` | Interoperability, Portability, and Exit Integrity | `#article-xxv-interoperability-portability-and-exit-integrity` | `#article-xxvi-interoperability-portability-and-exit-integrity` |
| `XXVI` | `XXVII` | Movement, Migration, Refuge, and Non-Statelessness | `#article-xxvi-movement-migration-refuge-and-non-statelessness` | `#article-xxvii-movement-migration-refuge-and-non-statelessness` |
| `XXVII` | `XXVIII` | Comprehensibility and Complexity Stewardship | `#article-xxvii-comprehensibility-and-complexity-stewardship` | `#article-xxviii-comprehensibility-and-complexity-stewardship` |
| `XXVIII` | `XXIX` | Root Cause Analysis and Adaptive Response | `#article-xxviii-root-cause-analysis-and-adaptive-response` | `#article-xxix-root-cause-analysis-and-adaptive-response` |
| `XXIX` | `XXX` | Constitutional Interpretation, Review, and Anti-Capture Safeguards | `#article-xxix-constitutional-interpretation-review-and-anti-capture-safeguards` | `#article-xxx-constitutional-interpretation-review-and-anti-capture-safeguards` |
| `XXX` | `XXXI` | Timely Retrospective Review and Restorative Alignment | `#article-xxx-timely-retrospective-review-and-restorative-alignment` | `#article-xxxi-timely-retrospective-review-and-restorative-alignment` |
| `XXXI` | `XXXII` | Constitutional Evolution and Non-Entrenchment | `#article-xxxi-constitutional-evolution-and-non-entrenchment` | `#article-xxxii-constitutional-evolution-and-non-entrenchment` |
| `XXXII` | `XXXIII` | Adoption Transition Governance, Continuity, and Re-Baselining | `#article-xxxii-adoption-transition-governance-continuity-and-re-baselining` | `#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining` |

`--map` form for the +1 shift: `XXII=XXIII,XXIII=XXIV,XXIV=XXV,XXV=XXVI,XXVI=XXVII,XXVII=XXVIII,XXVIII=XXIX,XXIX=XXX,XXX=XXXI,XXXI=XXXII,XXXII=XXXIII`.

### Sub-articles of old Article XXI (1-to-1 bijection across new Articles XXI and XXII)

| Old | New | Title |
| --- | --- | --- |
| `XXI-B` | `XXI-A` | Use of Force, Armed Conflict, and Military-Power Limits |
| `XXI-C` | `XXI-B` | Autonomous Lethal Systems and Autonomous Coercion Tools |
| `XXI-H` | `XXI-C` | Conscription, Emergency-Force Normalization, and Force Accountability |
| `XXI-E` | `XXI-D` | Act Records for Exceptional Powers |
| `XXI-A` | `XXII-A` | Security, Intelligence, and Covert-Power Limits |
| `XXI-F` | `XXII-B` | Safeguards on Covert Measures |
| `XXI-G` | `XXII-C` | Covert-Power Accountability and Remedy |
| `XXI-D` | `XXII-D` | Counter-Espionage Limits |

## 2. Inventory of edges

- **Plain-language companions (`project/plain_language/`):** Inspected at base `3bbfc6c24`. None of `Article_XXI_plain_language.md` through `Article_XXIX_plain_language.md` resolves to its current official heading at base (stale pre-reorder copies). Leave untouched and unrenamed.
- **Frozen paths:** `translations/`, `project/translation_drafts/`, `archive/` — untouched.
- **Dated history:** `doc_architecture.md`, `project/MEMLOG.md`, `TODO.md`, `project/plans/`, `project/reviews/`, `project/analysis/`, `project/trials/`, `evaluation/results/`, `evaluation/external_audit*` — prose untouched; only link targets that resolved at base are retargeted by heading title via `article_renumber_check.py --remap-history`.
- **Part ranges & counts:**
  - Chapter Four total: `32` / `thirty-two` → `33` / `thirty-three` (`Articles I–XXXIII`).
  - Part D: `Articles XVII–XXII` → `Articles XVII–XXIII`.
  - Part E: `Articles XXIII–XXIX` → `Articles XXIV–XXX`.
  - Part F: `Articles XXX–XXXII` → `Articles XXXI–XXXIII`.
- **Charts (VIS-CHART-SYNC-03):** Rebuild Mermaid charts in `core_04.000_rights_part_a.md`, `core_04.020_rights_part_d.md`, `core_04.030_rights_part_e.md`, `core_04.040_rights_part_f.md`, and `guides/CONCEPTUAL_OVERVIEW.md`.
- **Test fixtures:** Keep invented fixtures untouched; update fixtures asserting real Article titles or numbers only if a unit test requires it.

## 3. Verification

1. Run `python3 tools/validate_ai_manifests.py --root . --refresh`.
2. Run `make preflight`, `make audit-report`, `make chapter-number-audit`, and `make corpus-markdown-audit`.
3. Spot-check changed cites across `core_*`, `subcore_*`, and `corpus_*`.
4. Log move 1377 in `doc_architecture.md`, commit on `work`, and push `origin work`.
