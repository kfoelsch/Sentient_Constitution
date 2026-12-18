# Chapter Four subcore relabel: reference audit (2026-12-18, move 1951)

Rename readiness gate record (`doc_architecture.md` §Rename readiness gate) for the Chapter Four subcore renumbering. Plan: [chapter_04_subcore_renumbering_plan_2026-12-18.md](../../project/plans/chapter_04_subcore_renumbering_plan_2026-12-18.md).

## Map

| New | File | Was |
|---|---|---|
| Subcore 4-A | `subcore_04.010_data_types.md` | Subcore 4-A (Part 1), `subcore_04.070_data_types.md`, §§1–6, plus the old §12 overview as new §7 |
| Subcore 4-B | `subcore_04.020_data_governance_and_control.md` | Subcore 4-A (Part 2), `subcore_04.072_…`, old §§7–11 → §§3–7 |
| Subcore 4-C | `subcore_04.030_data_types_open_and_audit.md` | Subcore 4-A (Part 3), `subcore_04.074_…`, old §§12.1–12.3 → §§3–5 |
| Subcore 4-D | `subcore_04.040_data_types_restricted_and_non_accessible.md` | Subcore 4-A (Part 4), `subcore_04.076_…`, old §§12.4–12.9 → §§3–8 |
| Subcore 4-E | `subcore_04.050_data_types_creative_works_and_grants.md` | Subcore 4-A (Part 5), `subcore_04.078_…`, old §§12.10–12.15 → §§3–8 |
| Subcore 4-F | `subcore_04.060_integrity_triggers_enforcement.md` | Subcore 4-B, `subcore_04.080_…`, sections unchanged |
| Subcore 4-G | `subcore_04.070_adoption_transition_architecture.md` | Subcore 4-C, `subcore_04.090_…`, sections unchanged |

Subsections follow their section (old §12.6.1 → 4-D §5.1; old §8.2 → 4-B §4.2).

## Reference counts (tracked files outside `archive/`, `evidence/`, `translations/`, `project/translation_drafts/`, `project/plans/`)

Before (old filenames): Part 1 115 files / 398 hits; Part 2 34 / 115; Part 3 36 / 84; Part 4 25 / 84; Part 5 19 / 33; old 4-B 36 / 99; old 4-C 26 / 56 (counts include dated plans and translation drafts).

After (new filenames): 4-A 82 files / 314 hits; 4-B 29 / 116; 4-C 24 / 41; 4-D 29 / 94; 4-E 21 / 40; 4-F 33 / 88; 4-G 22 / 51. Old filenames left: none outside the excluded folders and the registry's dated `pre_ch4_relabel_2026_12_18` field and the placement-block history notes.

Labels after: "Subcore 4-A" 465, 4-B 111, 4-C 30, 4-D 62, 4-E 28, 4-F 83, 4-G 26.

## Method

1. `git mv` in collision-safe order (data types `.070` → `.010` before adoption `.090` → `.070`).
2. Links into the seven files were rewritten by target: file, fragment (through an old-to-new anchor map built from the old and new headings), and link-text label and § numbers. Unlinked "Subcore 4-B" and "Subcore 4-C" passed through placeholder tokens to 4-F and 4-G before any "Subcore 4-A (Part N)" became 4-B to 4-E, so no label was converted twice.
3. Unlinked "Subcore 4-A" with no § was kept as 4-A (the entry point that lists every type) unless the line linked only to one of 4-B to 4-E. 95 such mentions were kept; the specific Type N and Type S ones were moved to 4-D by hand.
4. Dated plans (`project/plans/`) had link targets updated only. Translations, translation drafts, `archive/` and `evidence/` were not edited. The move log keeps its historical labels; only its link targets were updated.

## Compatibility

No redirect stubs and no legacy anchors (the old title anchors would now name the wrong subcore, because letters B and C were reused). Old numbers and labels resolve through `pre_ch4_relabel_2026_12_18` in `tools/architecture/chapter_numbers.json`.
