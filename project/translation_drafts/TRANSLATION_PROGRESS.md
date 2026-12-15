# Translation progress

The numbered move log in [doc_architecture.md](../../doc_architecture.md)
records decisions and commits. This ledger records source-file passes, their
evidence and remaining work. Drafts retain source hashes and locale labels.

At most two English source files may be active across all agents. Release a
slot after recording the completed scope and gaps. AI-assisted drafts remain
unreviewed until independent fluent review is recorded through the established
process. All passes are paused as of 2026-12-15 at the custodian's request.

## Required evaluation for each source

Before updating a translation, compare the current English source with the
English revision pinned by each available translation. Record both revisions or
hashes, the locales and coverage, and the changed-text estimate. Separate
wording changes from moved passages and link-only changes. Check whether the
old translation actually covers the unchanged passages and whether its links
can be mapped reliably.

Estimate the work for reuse and for a fresh draft. Include reading the old
translation, checking alignment, repairing links, and reviewing the result.
Choose remapping, selective reuse with new drafting, or fresh translation for
each file. Record the choice and reason here before starting the pass. Use
measured input and output token usage when available and label estimates as
estimates. Missing source pins or uncertain alignment favor a fresh draft.
Reevaluate when the English source changes materially. The two-source limit
and the pause on drafting remain in effect.

## Checkpoint

The comparison snapshot was `1a14f0806`. Historical draft pins remain in each
artifact. Group B covers Indonesian, Japanese, Korean, Marathi, Portuguese,
and Russian.

| English source | Comparison SHA-256 | Evidence and coverage | Remaining |
| --- | --- | --- | --- |
| [subcore_03.010_definition_structure.md](../../subcore_03.010_definition_structure.md) | `82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89` | Six partial [integrated drafts](2026-12-15/structure_integration/README.md) update §1 role/scope, §3 component range and §3.4 failure layers, §§4.2–4.4 and §5 prose. [Coverage](2026-12-15/structure_integration/coverage.jsonl) records carried-forward text. | Compare §2, §§3.1–3.3, parts of §§3.4, 4.1 and 4.3, and §5 widgets. English Trace text and semantic link review remain. |
| [subcore_03.020_definition_integrity.md](../../subcore_03.020_definition_integrity.md) | `a4b820260669457dbaafa24f265bded64b18f6fc23c0edc44cad60be2131974f` | Six partial [integrated drafts](2026-12-15/integrity_integration/README.md) update §1 role/scope, §4 opening, §§4.3–4.5 and 5.1–5.6. | Compare §1 plain/purpose wording, §§2–3 and 4.1–4.2. Trace, placement and navigation need localization and review. |
| [subcore_03.030_burden_traceability_verification.md](../../subcore_03.030_burden_traceability_verification.md) | `045dae62b1a771cf9cbbd82535bc65a0fd7cb14e92d0d05ac60dae9f8b80e8e1` | Six-locale §3 and §§5–6 passages in [burden continuation](2026-12-15/burden_continuation/README.md). Only Indonesian and Japanese [integration assemblies](2026-12-15/burden_integration/README.md) were written before the pause. | Four assemblies remain. Compare §4, introductory §5, §7, Trace and navigation. |
| [core_03.000_definitions_home.md](../../core_03.000_definitions_home.md) | `2ee0278904ea3a3c6c8d0f2cd9af4e9f83ce2fb8f483606c2fc6761761516aed` | Six historical [extracts](2026-12-15/home_recovery/README.md) and §1, §2 Article references, §3.1 and §6 paragraph [updates](2026-12-15/home_continuation/README.md). | English changed at `c6b8b2bac` after the comparison pin. Recheck the source pin before resuming, then reconcile remaining prose, directory/table links and §7 examples. |
| [subcore_10.040_standing_measurement.md](../../subcore_10.040_standing_measurement.md) | `45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8` | Six §3.4 and selected §4.2.2 [drafts](2026-12-15/standing_continuation/README.md). [Historical crosswalk](2026-12-15/standing_passage_recovery/README.md) covers current headings. | Other sections and §4.2.2 rows need comparison. The November 11 backup remains missing. |

No source has completed independent fluent review. Published translations and
review attestations remain unchanged. Source and link checks alone do not
establish semantic fidelity.

## Token-use assessment

The comparison in `tools/translation_cost_estimate.py` uses the historical
English pins and current English at `c6b8b2bac`. It strips link destinations and
HTML tags, removes leading section numbers from headings, and compares
nonblank lines. A changed line is counted in full. This is a rough measure of
source text needing new drafting, not a measured model-token or billing count.

| English source | Normalized current characters | Changed-line characters | Share |
| --- | ---: | ---: | ---: |
| `core_03.000_definitions_home.md` | 44,963 | 7,519 | 17% |
| `subcore_03.010_definition_structure.md` | 24,964 | 8,301 | 33% |
| `subcore_03.020_definition_integrity.md` | 29,542 | 14,148 | 48% |
| `subcore_03.030_burden_traceability_verification.md` | 24,008 | 10,102 | 42% |
| `subcore_10.040_standing_measurement.md` | 63,432 | 41,160 | 65% |

Across these five files, changed lines account for 81,230 of 186,909
normalized characters, about 43%. For the two integrated subcores the share is
about 41%. At four English characters per token, the five-file comparison is
roughly 20,300 changed-text tokens versus 46,700 full-text tokens per locale in
English-equivalent units. Actual target-language token counts can differ
substantially. These estimates exclude prompts, tool calls, old translation
reads, link repair, review and repeated integration passes. The historical
standing drafts are partial, and old source lines may lack translations.

**Recommendation.** Pause blanket remapping. Reuse passages only where the
source and translation can be aligned cheaply, and draft the changed passages
from current English. For heavily restructured or incomplete sources such as
standing measurement, a fresh draft from current English may use fewer total
tokens. For the Definitions Home directory and stable prose, preserve verified
material and use deterministic link routing where possible. A small controlled
pilot with recorded input/output usage would establish actual savings.

The checkpoint choices below are provisional until the current source and
locale coverage are checked again.

| English source | Preferred approach | Reason |
| --- | --- | --- |
| `core_03.000_definitions_home.md` | Selective reuse and link repair | Low changed-line share at the comparison snapshot. The source changed again afterward. |
| `subcore_03.010_definition_structure.md` | Selective reuse and new drafting | Partial aligned drafts exist; check remaining sections and links. |
| `subcore_03.020_definition_integrity.md` | Selective reuse and new drafting | Substantial changes make passage-level checks important. |
| `subcore_03.030_burden_traceability_verification.md` | Selective reuse and new drafting | Passage drafts exist, with only two partial assemblies. |
| `subcore_10.040_standing_measurement.md` | Evaluate a fresh draft first | High changed-line share and incomplete historical coverage increase alignment cost. |

Reproduce the source-line comparison with
`python3 -B tools/translation_cost_estimate.py --current c6b8b2bac`.
