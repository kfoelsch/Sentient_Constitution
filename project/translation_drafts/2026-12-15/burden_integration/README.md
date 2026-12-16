# Subcore 3-C integration

Six partial, unreviewed Group B assemblies are present for
`subcore_03.030_burden_traceability_verification.md`. The source SHA-256 is
`045dae62b1a771cf9cbbd82535bc65a0fd7cb14e92d0d05ac60dae9f8b80e8e1`.
The historical baseline is `da1576d8d`. The changed-line estimate is 42%.

Indonesian and Japanese retain their earlier partial assemblies. Korean,
Marathi, Portuguese, and Russian now have assemblies using historical
text and the current §5 charter and requirements passages from
[burden continuation](../burden_continuation/README.md). The original historical
extracts and current passage drafts remain available separately.

## Remaining checks

The latest bounded pass updates §4's scope, §§5–7 references and §6's
restriction conditions across the six assemblies. It also corrects selected
§6 reference targets. These are draft changes. Review the full wording and
the still largely English Trace and navigation widgets before use.

All six assemblies contain numbered headings 1–7 and have unique explicit
anchors. Heading presence does not establish full source coverage. The
structural check found no missing local file paths or internal explicit anchor
targets. These checks do not establish semantic fidelity.

- Compare §§1–3 and 7 passage by passage with current English. Historical
  wording can omit current requirements.
- Review the partial §4 and §6 updates for meaning and reconcile the Trace,
  definition, and implementation widgets against current English.
- The four newer assemblies replace §5 with charter and requirements passages.
  Its plain-language introduction, explanatory paragraph, Trace and definition
  widgets need reconciliation. Check every locale's charter links.
- Localize English placement, reader guidance and Trace material in the
  assemblies. Some reference labels retain historical wording. Check links,
  anchors, and all section references after assembly.
- Independently review meaning and terminology with fluent reviewers before
  any separately authorized synchronization. These drafts have no review
  attestation.

## Reference correction pass

The six assemblies correct the Article XVIII auditability reference and the
Contestability link target, and identify Foreseeability as Subcore 3-N.
The source's §2 grounding and §4–6 Trace widgets still retain substantial
English. Sections 1–3 and 7 require full passage-level comparison. The §5
introductory and definition widgets still need reconciliation. All six
assemblies remain unreviewed.

## Current Trace source check

The §5 and §7 Trace widgets now use the current English source targets,
rebased to the draft directory, with common navigation labels localized.
English annotations and long linked titles remain for localization. §§1–3
and §7 prose and evidence conditions still require independent semantic
and fluent review. These updates are unreviewed.

## Current source navigation pass

All six §5 and §7 Trace widgets now use current source targets with paths
rebased for the draft location. Common navigation labels and selected linked
titles are localized. Longer annotations and titles remain English pending
localization. §§1–3 and §7 prose still require independent semantic review.

## Role and scope review

Updated Korean, Portuguese and Russian §1 scope summaries to use §§3–7 and
identify both system and institutional certification routes, Chapter Three and
10-B. These new summaries need fluent and full semantic review. Other §1 role
and scope passages and the §§2–3 grounding, §5 charter widgets and §7 Trace
still require localization and comparison with current English. All six
assemblies remain partial. File and fragment targets were checked structurally.

## Final bounded scope pass

Updated Indonesian, Japanese and Marathi §1 scope summaries to cover §§3–7
and both certification routes. Added the current §3 plain-language qualification
that an active certification does not lift the burden in all six drafts.
§2 grounding and the §5 charter widgets still contain English. §7 retains
English Trace annotations. The structural check covers seven section headings
and local file/fragment targets in all six assemblies. It does not establish
semantic accuracy or fluent review.

## Charter introduction pass

The six §5 introductions now include the charter starting point, the limit
on narrowing by drafting, and the absence of an exemption for opacity,
external dependencies or black boxes. The Korean §7 failure condition
now distinguishes the system from a required definition or its parts.
These drafts remain unreviewed, and Trace annotations need localization.

## Charter, evidence and navigation detail

The six assemblies now group §5 access and failure conditions under the
source's four headings. Trace headings, direction labels, selected internal
section titles, Foreseeability and previous/next labels have provisional
localized wording. External titles and longer Trace annotations remain partly
English. The [English Trace reference](trace_routes_english.json) preserves
the four current source widgets and root-relative targets for all 19 locales.
Run `python3 build_trace_routes.py --check` here to verify the source hash and
file targets. The reference supplies no translated prose. All drafts remain
unreviewed.
