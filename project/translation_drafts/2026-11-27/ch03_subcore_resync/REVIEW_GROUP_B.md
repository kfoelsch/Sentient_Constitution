# Chapter Three / Subcores 3-A–3-C resync — Group B

**Status (2026-11-27):** Draft starters created for `id`, `ja`, `ko`, `mr`, `pt`, and `ru`. Each current source file has one draft per locale (24 total). These are carried-forward translation materials only; section/heading/body/link reconciliation is in progress and independent fluent review has not occurred. Do not copy into `translations/`.

## Source crosswalk and raw material

| Current source | Existing locale raw material | Mapping basis | Current source SHA-256 |
|---|---|---|---|
| `core_03.000_definitions_home.md` | `translations/<locale>/core_05__definitions_home.md` | Current Chapter Three definitions home; legacy Chapter Five definitions home | `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418` |
| `subcore_03.010_definition_structure.md` | `translations/<locale>/core_02_definition_structure.md` | Current Subcore 3-A; legacy Chapter Two definition structure | `6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0` |
| `subcore_03.020_definition_integrity.md` | `translations/<locale>/core_03_definition_integrity.md` | Current Subcore 3-B; legacy Chapter Three definition integrity | `16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3` |
| `subcore_03.030_burden_traceability_verification.md` | `translations/<locale>/core_04_burden_traceability_verification.md` | Current Subcore 3-C; legacy Chapter Four burden/traceability/verification | `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a` |

The Chapter Three/Subcore assignments follow `tools/architecture/chapter_numbers.json` and current source headings, not filename-number inference. Each draft records the current working-tree source hashes, base commit `da1576d8d`, edition `SC-Corpus-2026.11.25`, locale, AI-assisted carry-forward method, and unreviewed/in-progress status. Legacy headers, headings, IDs, and links are intentionally retained as raw material pending their source-by-source reconciliation.

## Initial structural delta census

Current source numbered heading sets differ substantially from the legacy translation structure:

- Definitions home: current `1, 2, 3, 3.1–3.1.5, 4, 4.1–4.2, 5–7, 7.1–7.2`; legacy translation begins with `1, 1.1, 2, 2.1, 2.2`.
- Subcore 3-A: current `1–5`, including `3.1–3.4` and `4.1–4.4`; legacy translation has `1, 1.1–1.4, 2, 2.1–2.4, 3`.
- Subcore 3-B: current `1–5`, with children under current `4.1`; legacy translation has `1, 2, 2.1–2.6, 3, 3.1–3.4`.
- Subcore 3-C: current `1–8`; legacy translation has `1–6`.

Current explicit HTML IDs / legacy explicit IDs per raw translation are: definitions home 25/20; Subcore 3-A 3/18; Subcore 3-B 1/15; Subcore 3-C 1/7. These differences require a passage/anchor crosswalk; the simple file mapping does not certify body coverage. No unsupported ID injection or global renumbering has been done in this starter pass.

## First action and limits

Created `id__`, `ja__`, `ko__`, `mr__`, `pt__`, and `ru__` drafts for all four current filenames by carrying forward the corresponding existing localized source text. Added provenance and a visible warning that the draft is not ready for synchronization. The draft bodies still contain legacy section ownership, headers, labels, anchors, and relative links; substantive reconciliation and destination-aware validation remain open. No files under `translations/` were modified.

## Subcore 3-A source comparison — assigned six locales

**Status:** Structural comparison only; no locale body is certified as current-source complete. Checked against the pinned source SHA-256 `6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0` in all six carried-forward drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`).

Current source sections are `1 Purpose, Role, and Scope`; `2 Why Definitions Need a Fixed Structure`; `3 Definition Components and Joint Satisfaction` with `3.1`–`3.4`; `4 Definition Integrity Requirement` with `4.1`–`4.4`; and `5 Consistency across the Definition Stack`. Each legacy draft still has only three top-level sections: purpose/role with component subsections `1.1`–`1.4`; definition integrity with subsections `2.1`–`2.4`; and consistency as §3. The source-to-draft heading correspondence is: legacy component subsections 1.1–1.4 → current §§3.1–3.4; legacy integrity section 2 and subsections 2.1–2.4 → current §4 and §§4.1–4.4; legacy consistency §3 → current §5. Legacy section 1 only partially corresponds to current §1 and does not establish coverage of current scope details. Current §2 is a separate section with no corresponding legacy heading.

The drafts also retain old Chapter Two / standalone-chapter framing and cross-references. Do not renumber in place based on headings alone: the bodies must first be mapped and reconciled against the current source, including newly introduced scope, fixed-structure, and joint-satisfaction content.

**Additive draft update:** A standalone staging translation of current-source §2, “Why Definitions Need a Fixed Structure,” was initially added to each locale. After the complete pinned §§1–5 staging block was added, the redundant standalone §2 block was removed from all six drafts. Each locale now has one added §§1–5 block with source anchors and pinned SHA-256 recorded. Existing legacy bodies remain untouched. This does not reconcile or certify those bodies, establish final placement, or provide fluent review. All six files remain AI-assisted, unreviewed, in progress, and not ready for synchronization.

## Definitions-home source comparison — Group B

**Checked:** At the initial comparison, `core_03.000_definitions_home.md` was compared against the six Group-B drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`), using pinned source SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`. The check found a structure mismatch too broad for safe label-only reconciliation: the source has sections 1–7, while the carried-forward drafts retain legacy Chapter Five organization. The drafts' legacy directory, measurement crosswalk, anchors, and links do not match the current source map. Additive staging translations for §§1–7 have since been added as recorded below; the original legacy material remains unreconciled.

**Disposition:** no legacy translated body was marked reconciled, and no legacy headings, anchors, or links were changed on the basis of filename or number alone. All six drafts remain AI-assisted, unreviewed, and not ready for synchronization. The source-section coverage is now staged, but still requires whole-file reconciliation and destination-aware link checks. This finding is a coverage limit, not a fluent or fidelity review.

**Additive continuation:** a staging translation of pinned source §2, “Why Definitions Have One Home” (anchor `#2-why-definitions-have-one-home`), was added to all six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`) and was followed by full sections §§1–7. Each addition records the source SHA-256 above and leaves the legacy body untouched. The drafts are not reconciled with the legacy headings, directory, or links. All additions remain AI-assisted, unreviewed, and draft-only; independent fluent review and destination-aware reconciliation remain outstanding.

## Subcore 3-B source comparison — Group B

**Checked:** `subcore_03.020_definition_integrity.md` against the six Group-B drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). The pinned source was read from base commit `da1576d8d`; its SHA-256 `16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3` matches the pin recorded above. The working-tree source has since changed (SHA-256 `c0935f38ca4a0d3cb363b21f57a21ad878963d206960707e942eae6c0b94c9d4`) and was not used for this comparison.

The six drafts retain the legacy three-part organization. The pinned source-to-draft correspondence is only a content-level starting point:

| Pinned English source | Legacy draft material | Status |
|---|---|---|
| §1 Purpose, Role, and Scope | No equivalent section | Missing; requires translation and insertion |
| §2 Why Definition Integrity Exists | No equivalent section | Missing; requires translation and insertion |
| §3 Definition Integrity and Anti-Evasion Constraints | Legacy §1 | Related body exists, but heading, anchors, trace references, and internal destinations are stale |
| §4 Non-Compliance from Observable System Behavior | Legacy §2 | Related body exists; legacy §2.1 maps by topic to §4.1, and legacy §§2.3–2.6 map by topic to §§4.2–4.5; headings, IDs, and references remain unreconciled |
| §4.1 Common Evasion Patterns | Legacy §2.1 | Related body exists; anchors and references remain legacy-numbered |
| §4.1.1 Formal Label and Representation Gaming | Legacy §2.1.1 | Related body exists; anchors and references remain legacy-numbered |
| Reduction language within §4.1 | Legacy §2.2 Reductive Evasion | Related material exists but is not a separate section in the pinned source; its disposition and merging into §4.1 remain open |
| §5 Non-Compliance Finding Profiles | Legacy §3 | Related body exists; headings and references remain stale |
| §§5.1–5.4 | Legacy §§3.1–3.4 | Topics correspond; numbering, IDs, and references remain stale |

**Disposition:** this was a section-level coverage and structure check only. It did not reconcile prose line by line, resolve terminology, repair links or HTML IDs, or establish fidelity or fluency for any locale. No locale draft was changed in this pass. All six remain AI-assisted, unreviewed, and not ready for synchronization.


### Additive translation of pinned Subcore 3-B §§1–2 — Group B

Added separate staging translations of pinned source §§1–2 to the six Group-B drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each records source commit `da1576d8d`, SHA-256 `16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3`, and source anchors `purpose-role-and-scope` and `why-definition-integrity-exists`. Additions sit before the legacy §1 marker; the legacy body is preserved unchanged. Labels state the addition is not integrated, does not renumber the body, and does not establish whole-file fidelity. The remainder of each draft remains unreconciled, including legacy numbering, IDs, cross-references, link destinations, and body coverage. All additions are AI-assisted, unreviewed, and draft-only. `make preflight` was run after each locale-file edit.


### Additive translation of pinned Subcore 3-B §§3–5 — Group B

Added staging translations of pinned `subcore_03.020_definition_integrity.md` §§3–5, including all child sections, to the six Group-B drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records source commit `da1576d8d`, SHA-256 `16668b35e47635750f5f97dd8049a1a54d1af59511dfe45509f8c0e4495d83cd3`, and source anchors `#3-definition-integrity-and-anti-evasion-constraints`, `#4-non-compliance-from-observable-system-behavior`, and `#5-non-compliance-finding-profiles`. The existing §§1–2 additions and legacy bodies remain unchanged. Each locale's §§3–5 block preserves the pinned source's 65 Markdown link destinations. The full file still needs whole-file reconciliation, link routing for its intended locale destination, and independent fluent review. Additions remain AI-assisted, partial, unintegrated, unreviewed staging text, not ready for synchronization or release; preflight passed after each locale edit.


### Additive translation of pinned Subcore 3-C §§1–2 — Group B

Added separate staging translations of pinned source §§1–2 to the six Group-B Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each block records source commit `da1576d8d`, SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`, and source anchors `purpose-role-and-scope` and `why-the-burden-of-proof-exists`. Additions precede the legacy §1 marker; all legacy text remains unchanged. The remainder of each draft is unreconciled, and all new text remains AI-assisted, unreviewed, and draft-only. Preflight passed after the `id`, `ja`, `ko`, `mr`, and `pt` locale edits. The individual `ru`-specific preflight was interrupted because it was unusually slow; the final preflight over the complete set passed (92/92).


### Additive translation of pinned Subcore 3-C §3 — Group B

Added a staging translation of pinned source §3, “Exclusive Enforcement and Burden Allocation,” to the six Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records the source anchor `#3-exclusive-enforcement-and-burden-allocation`, base commit `da1576d8d`, and source SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`. The new passage preserves the five-step burden/evidence pipeline and remains a separately labeled staging block; existing legacy text, headings, and links are unchanged. The additions are AI-assisted, unreviewed, and not synchronization-ready. Forward references to current-source §§4–7 and full-file reconciliation remain outstanding.


### Additive translation of pinned Subcore 3-C §4 — Group B

Added a staging translation of pinned source §4, “Definition Traceability Requirement,” to the six Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records the source anchor `#4-definition-traceability-requirement`, base commit `da1576d8d`, and source SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`. The new text covers the source traceability rule and its O/M/A/C path while preserving the existing legacy body and links. These are separate staging blocks, not integrated replacements; they remain AI-assisted, unreviewed, and not synchronization-ready. Current §§5–8 and destination-aware link reconciliation remain outstanding.


### Additive translation of pinned Subcore 3-C §5 — Group B

Added a staging translation of pinned source §5, “Observability of Traceability Requirement,” to the six Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each block records the source anchor `#5-observability-of-traceability-requirement`, base commit `da1576d8d`, and source SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`. The additions cover observability and access requirements and preserve the existing legacy text. They are unintegrated staging blocks, AI-assisted, unreviewed, and not synchronization-ready. Current §§6–8 and destination-aware link reconciliation remain outstanding.


### Additive translation of pinned Subcore 3-C §6 — Group B

Added a staging translation of pinned source §6, “Security-Constrained Observability and Verification Rule,” to the six Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records the source anchor `#6-security-constrained-observability-and-verification-rule`, base commit `da1576d8d`, and source SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`. The additions preserve the legacy body and source link destinations; they remain separately labeled staging blocks, AI-assisted, unreviewed, and not synchronization-ready. Current §§7–8 and destination-aware link reconciliation remain outstanding.


### Additive translation of pinned Subcore 3-C §7 — Group B

Added a staging translation of pinned source §7, “Compliance Evidence Standard,” to the six Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records source anchor `#7-compliance-evidence-standard`, base commit `da1576d8d`, and SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`. The additions retain the source evidence rules and links while leaving legacy content untouched. They remain unintegrated staging text, AI-assisted, unreviewed, and not synchronization-ready. Current §8 and destination-aware link reconciliation remain outstanding.


### Additive translation of pinned Subcore 3-C §8 — Group B

Added a staging translation of pinned source §8, “Relationship to System Alignment Certification,” to the six Subcore 3-C drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records source anchor `#8-relationship-to-system-alignment-certification`, base commit `da1576d8d`, and SHA-256 `32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a`. The additions preserve legacy content and are separately labeled as AI-assisted, unintegrated, unreviewed staging text, not ready for synchronization. This completes additive draft coverage of current source §§1–8 for this six-locale pair only; it does not reconcile the legacy body, headings, links, or directory, and it is not a fidelity or fluent review.


### Additive translation of pinned Chapter Three definitions-home §1 — Group B

Added a staging translation of pinned `core_03.000_definitions_home.md` §1, “Purpose, Role, and Scope,” to the six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records source anchor `#1-purpose-role-and-scope`, base commit `da1576d8d`, and SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`. The additions precede the existing §2 staging block and preserve the legacy body. They remain AI-assisted, unreviewed, partial staging text, not ready for synchronization; current §§3–7, the legacy body, headings, links, and destination-aware reconciliation remain outstanding.


### Additive translation of pinned Chapter Three definitions-home §3 — Group B

A staging translation of pinned `core_03.000_definitions_home.md` §3, “Independent Definitions,” including §3.1 and its children, is now present in all six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records anchor `#3-independent-definitions`, base commit `da1576d8d`, and SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`. Legacy content remains unchanged. The source passage's “six parts” wording is retained as written although it lists five bullets. These additions are partial staging text, AI-assisted, unreviewed, and not ready for synchronization; current §§4–7 and whole-file reconciliation remain outstanding.


### Additive translation of pinned Chapter Three definitions-home §4 — Group B

Added a staging translation of pinned `core_03.000_definitions_home.md` §4, “Dependent-Cluster Rules,” to all six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records anchor `#4-dependent-cluster-rules`, base commit `da1576d8d`, and SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`; the §4.1 and §4.2 child anchors are included. Legacy text remains untouched. These are partial, AI-assisted, unreviewed staging blocks and not synchronization-ready; current §§5–7, the legacy body, headings, and links remain unreconciled.


### Additive translation of pinned Chapter Three definitions-home §5 — Group B

Added a staging translation of pinned `core_03.000_definitions_home.md` §5, “How Definitions and Proof Work,” to all six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records anchor `#5-how-definitions-and-proof-work`, base commit `da1576d8d`, and SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`. Legacy text remains untouched. These are partial, AI-assisted, unreviewed staging blocks, not ready for synchronization; current §§6–7, the legacy body, headings, and links remain unreconciled.


### Additive translation of pinned Chapter Three definitions-home §6 — Group B

Added a staging translation of pinned `core_03.000_definitions_home.md` §6, “Compass and Definition Map,” including both complete A–Z directory subsections, to all six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records anchor `#6-compass-and-definition-map`, base commit `da1576d8d`, and SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`. The directory's source order and destination links are retained; locale wording varies in how labels and technical names are localized. Legacy bodies remain untouched. These are AI-assisted, partial, unintegrated, unreviewed staging blocks, not ready for synchronization or release. Whole-file reconciliation and destination-specific link routing remain outstanding; see the §7 review note below.


### Additive translation of pinned Chapter Three definitions-home §7 — Group B

Added staging translations of pinned `core_03.000_definitions_home.md` §7, “Two Complete Definitions,” to all six locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each records source anchor `#7-two-complete-definitions`, base commit `da1576d8d`, and SHA-256 `c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418`. The framing and section headings are translated; the two embedded canonical examples, No-Bypass and Def.P2 Binding Stakeholder Choice, remain verbatim in English to preserve their required identity with their canonical homes. Both example blocks were checked byte-for-byte against the pinned source in all six drafts. The additions are AI-assisted, partial, unintegrated, unreviewed staging text and are not ready for synchronization or release. Whole-file reconciliation remains outstanding.

**Destination-link review:** A read-only pass resolved the additions from their intended locale destinations, `translations/<locale>/core_05__definitions_home.md`. Many paths currently reflect the nested staging location, point to translated filenames whose mapping has not been reconciled, or target new anchors not yet present in the carried-forward locale file. The §7 example blocks also retain their canonical source-relative links because §7 requires each copied example to remain identical to its canonical home. Do not treat the current drafts as destination-ready; settle link routing during whole-file integration while preserving the source identity requirement for the examples.


### Additive translation of pinned Subcore 3-A §§1–5 — Group B

Added a full staging translation of pinned `subcore_03.010_definition_structure.md` §§1–5, including child sections 3.1–3.4 and 4.1–4.4, to the six Group B locale drafts (`id`, `ja`, `ko`, `mr`, `pt`, `ru`). Each addition records source anchor `#subcore-3-a-definition-structure-and-component-requirements`, base commit `da1576d8d`, and SHA-256 `6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0`. The previous Chapter Two legacy bodies remain unchanged. Superseded standalone §2 staging copies were removed so each source section appears once in the additions. Destination-specific link reconciliation remains outstanding. The pinned source's §3.3 label “Chapter Three Independent Definitions” points to `#3-interdependent-definitions`; the translations retain that source label and target. These additions are AI-assisted, partial, unintegrated, unreviewed staging text and are not ready for synchronization or release.


## Structural reconciliation review — Group B

A read-only pass across all six locale pairs confirmed that the additive blocks cover every pinned current-source section: Definitions Home §§1–7, Subcore 3-A §§1–5, Subcore 3-B §§1–5, and Subcore 3-C §§1–8. No source section is missing or duplicated within those additions. The legacy bodies remain beside the staging blocks and overlap them topically under different headings and numbering, so whole-file integration still requires the crosswalk and destination-aware review; no fluency review was performed.

The Definitions Home §6 additions originally duplicated seven explicit IDs in the retained legacy directory: `independent-definitions-a-z`, `semi-independent-definitions-a-z`, `dependent-clusters-a-z`, `definitions-a-z-unified`, `all-definitions-and-clusters-a-z`, `definitions-a-z`, and `clusters-a-z`. A repo-wide inbound-link scan found no existing translation link to those legacy IDs; the opening contents link to `#clusters-a-z` is intended for staged §6. In all six drafts, only the second (legacy) occurrence now has a `legacy-` prefix. The staged IDs remain exactly as pinned, the legacy prose and links are unchanged, and each ID is now unique within its draft.

**Collision impact check:** Each locale draft has one internal `#clusters-a-z` Markdown link in the opening contents, before the staged §6 occurrence; the other six IDs had no internal Markdown links. This link still targets the canonical staged ID. The prefixed legacy IDs preserve distinct targets for any future legacy-specific references while removing duplicate-ID ambiguity in the draft.

The Subcore 3-C staging blocks now appear in source order (§§7 then 8) in Portuguese and Russian. All six drafts expose the canonical §7 anchor `#7-compliance-evidence-standard`; Indonesian, Japanese, Korean, and Marathi retain their temporary staging anchors as additional IDs. The Subcore 3-A §3.3 label/target mismatch and Definitions Home §3 “six parts”/five-bullet mismatch are source oddities retained in the drafts. All additions remain AI-assisted, unintegrated, unreviewed, and not ready for synchronization or release.

**Subcore destination-link review:** Read-only checks from the intended locale paths for Subcores 3-A, 3-B, and 3-C found unresolved target routing and anchor availability. Some links name current English source files while the locale crosswalk uses legacy translated filenames; other links point to root source files or anchors that do not yet exist in the carried-forward locale file. The route reports used different block boundaries and occurrence counts, so this note records the categories, not a consolidated count. No target choice or link rewrite was made: resolve whether each link should lead to canonical English or a mapped translated file during whole-file integration, after comparing the mapped file and anchor.
