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

The six Group B locales have staged prose, compass tables, directory labels
and partial examples. Arabic, Bengali, Spanish and Persian also have new opening and §1 candidates.
Hindi and Tamil also have opening and §1 candidates.
Thai and Telugu also have opening and §1 candidates.
Turkish and Urdu also have opening and §1 candidates.
French, Vietnamese and Chinese also have opening and §1 candidates.
No locales remain without an opening and §1 candidate.
limited §§2–4 passages, §5 proof text, §6 directory and compass prose, and
selected §7 fields. They lack localized compass tables and most example
fields. Spanish has only the historical §7.2 plain-language line.

The index does not assemble files or verify translation fidelity. All candidates
remain unreviewed. Check source order, links, terminology, provenance and
canonical example fields before assembling or considering synchronization.

## Working assemblies

Run `python3 project/translation_drafts/2026-12-15/home_assembly/build_all.py --check`
to verify all 19 working drafts and [coverage](working_coverage.json).
Run without `--check` to regenerate them from the indexed staged inputs.
The Indonesian pilot also has a standalone `build_pilot.py`.

These files are working drafts for review. Group B uses staged §§2–5 and 7,
available directory labels and table candidates. The remaining locales retain
the canonical English scaffold with selected mapped passages and directory
labels. Opening and §1 candidates are listed in the coverage manifest. Locales without
a candidate retain English opening and §1 fallback. Other English
headings, labels, paragraphs and example fields remain throughout. Section
comments identify the fallback or candidate status. The coverage manifest
records candidate input paths and known gaps, not verified translation coverage.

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
