# Chapter Three Group B reconciliation

The existing six locales (id, ja, ko, mr, pt, ru) contain additive staging
blocks alongside legacy bodies. Preserve both until the current-source
replacement has been checked. This review covers English routing only.

## Manual routes

| Pinned section | Current destination | Handling |
| --- | --- | --- |
| Subcore 3-A §4.2 Non-Compliance by Structural or Applied Weakening | [§4.2 Weakening Defeats a Definition](../../../../subcore_03.010_definition_structure.md#42-weakening-defeats-a-definition) | The three failure bullets are retained. Translate the new opening paragraph explaining the boundary with 3-B §§3–4. Replace the old heading and anchor in each staging copy. |
| Subcore 3-B §5 Non-Compliance Finding Profiles | [§5 Non-Compliance Findings, Violation Findings, and Standing](../../../../subcore_03.020_definition_integrity.md#5-non-compliance-findings-violation-findings-and-standing), [§5.5 Finding Profiles](../../../../subcore_03.020_definition_integrity.md#55-finding-profiles) | The old opening belongs with §5.5. Retain the existing §5.1–5.4 routes and compare each against current text. §5.6 is new and needs translation. The canonical profile is [3-K3](../../../../subcore_03.070_band_accountability_3.md#non-compliance-finding-profile); do not move the whole old section there. |
| Subcore 3-C §8 Relationship to System Alignment Certification | No current section | The removed section identifies itself as non-operative owner guidance. Preserve its draft as legacy material. Review against current opening guidance before reusing any language. Do not append it as a current §8. |

## Changed automatic routes

Use [section routes](sections.jsonl) for the exact pinned heading and proposed
current heading. A changed digest may reflect a link, layout, or substantive
change. Compare the complete section at the pinned revision with the current
English before carrying text forward. In particular:

- Definitions Home §6 includes directory links. Reconcile destinations against
  the current files and anchors, including the split accountability and
  continuity files. Preserve canonical example identity in §7.
- Subcore 3-A §§1–5 and 3-C §§1–7 retain their numbered section homes. Check
  source wording and links individually. The §4.2 heading in 3-A changed.
- Subcore 3-B §§5.1–5.4 retain their numbered homes; §5.5 and §5.6 require
  separate coverage checks. Review the standing and certification links
  against the current source before moving the legacy body.

For each locale, build a separate current-source draft under
`project/translation_drafts/`. Record the current source hash and keep the
staging input intact. Check heading order, unique anchors, links from the
intended destination, and section coverage. Independent fluent review remains
outstanding before synchronization.
