# Definitions Home assembly index

[The index](assembly_index.json) maps each of the 19 locales and source sections
1–7 to existing draft inputs. Paths are relative to the repository root.
Candidate scope describes where to look, not verified sentence-level coverage.
The source and every indexed input have a recorded SHA-256. The English
directory-routing and example references are fallbacks only.

Run `python3 project/translation_drafts/2026-12-15/home_assembly/build_index.py --check`
to check the index against its inputs. Run the same command without
`--check` to regenerate it after intentional draft changes.

## Remaining work

All 19 locales have unreviewed opening and §1 candidates. The six Group B
locales also have staged prose, compass tables, directory labels and partial
examples. The other 13 locales have selected material for §§2–7, including
localized §5 proof text and selected §7 fields. Their working drafts retain
substantial English scaffolding. Localized compass tables and most complete
example fields remain open. The §7 candidates translate selected labels and
passages only. Trace text and links, terminology, and semantic fidelity need
review in every locale.

The index does not assemble files or verify translation fidelity. All candidates
remain unreviewed. Check source order, links, terminology, provenance and
canonical example fields before considering synchronization.

## Working assemblies

Run `python3 project/translation_drafts/2026-12-15/home_assembly/build_all.py --check`
to verify all 19 working drafts and [coverage](working_coverage.json).
Run without `--check` to regenerate them from the indexed staged inputs.
The Indonesian pilot also has a standalone `build_pilot.py`.

These files are working drafts for review. Group B uses staged §§2–5 and 7,
available directory labels and table candidates. Every locale has an opening
and §1 candidate, listed in the coverage manifest. The other locales retain
the canonical English scaffold with selected mapped passages and directory
labels. Other English headings, labels, paragraphs and example fields remain
throughout. Section comments identify fallback or candidate status. The
manifest records candidate input paths and known gaps, not verified coverage.

The builder checks the ordered Markdown link destinations against the
canonical source. That check does not establish translation fidelity, completeness
or fluent review. Compare every passage and embedded example with its canonical
home before any separately authorized synchronization. These drafts must not
be treated as published translations.

The opening and §1 candidates are stored as `<locale>__opening_section_1_candidate.md`
with links relative to this directory. The builder checks their ordered targets
against the source before inclusion. Their wording remains unreviewed.

The §7 field candidate JSON files contain unreviewed label and passage
replacements for selected example fields. The builder retains the source link
targets and checks their order.
