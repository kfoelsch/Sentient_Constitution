# Definition structure integration

Six partial, unreviewed Group B drafts for `subcore_03.010_definition_structure.md` retain historical prose and current-source updates. The source hash and section status are recorded in [coverage](coverage.jsonl).

The pass updated component-entry scope statements, the failure-layer distinction, §2 references, §4.3 proxy constraints, and §5 consistency conditions and definition links. Section 5's Trace has been restored in English. Other English Trace and navigation text still needs localization. Check retained prose against the current source, especially §§2, 3.1–3.3, 4.1 and 4.3. [Link checks](link_checks.json) cover file targets and explicit local anchors only. Semantic link review and independent fluent review remain necessary before synchronization. Published translations are unchanged.

## Component scope pass

The six drafts now identify Subcores 3-D to 3-O explicitly in the §3.2 and
§3.3 measurement/assessment pairing paragraphs. Retained §2, §3.1, §4.1 and
widget wording still needs independent semantic and terminology review.

## Navigation and section 2 check

All six drafts retain the current §2, §3.3 and §4 link targets in the
English source. Clear navigation labels and selected linked titles were
localized in the widgets. English explanations, longer titles and Trace
annotations still require localization and semantic review. The §2 prose
requires independent fidelity and terminology review.

## Entry scope check

§3.4 now specifies each definition entry in Subcores 3-D to 3-O. §5 Foreseeability link labels were localized. These changes remain unreviewed.

## Trace and navigation routing

The six partial drafts now have provisional localized Trace headings and
previous/next labels. Their source targets are unchanged. Explanations and
some external titles remain English and require fluent review.

[English Trace routes](trace_routes_english.json) supplies the four canonical
Trace widgets and previous/next targets for all 19 locales. Targets are relative
to the repository root, including fragment identifiers. This is a routing
reference only. It does not supply translated prose or establish that a localized
widget has been integrated. Run `python3 build_trace_routes.py --check` from
this directory to verify the source hash and file targets.

## Trace detail pass

The six drafts now localize clear Trace link titles, direction labels and
annotations. Aim labels follow the corresponding published preamble wording
provisionally. All target paths and fragments are preserved. Terminology,
annotations and linked-title fidelity still need independent review.
