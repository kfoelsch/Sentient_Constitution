# Standing measurement assembly index

[index.jsonl](index.jsonl) maps 19 locales and 26 source headings in §§2–11
to existing draft excerpts. Each line is one locale and source heading.
Paths and source links are relative to this directory. The source is
[Subcore 10-D](../../../../subcore_10.040_standing_measurement.md).
The source pin is recorded in [build_index.py](build_index.py).

partial_unreviewed means candidate text exists, including mixed-language
headings, labels, tables or Trace. It does not establish completeness or
semantic fidelity. missing means no current-source excerpt was selected.
The review field records section-specific assembly and review work.
Historical recovery drafts are excluded because their source alignment has
not been established. §1, the file framing and full Trace remain outside this
checkpoint.

Some files span multiple headings. Read only the relevant portion for each
index row. Split shared files at the source boundaries, and preserve source
order when interleaving tables, prose and charts. Keep existing excerpt links
relative to their original files until rebasing them into a working draft.
Do not copy a shared file once per row. In §4.2.2, append the final rows to
the responsibility table and omit the duplicate reused-rows excerpt.

Regenerate with:
    python3 project/translation_drafts/2026-12-15/standing_assembly/build_index.py

Add --check to validate the pinned source, source anchors, excerpt paths
and generated index. Review the mapping before updating the source pin.
No published translations are changed or approved for synchronization.

## Indonesian pilot

[id__working.md](id__working.md) assembles the existing Indonesian excerpts in
source order. The provenance comments name each input, and explicit review
notes identify missing Trace, mixed headings and condensed fields. This is
a partial working draft, not a published translation. Source links have been
rebased to the assembly directory. Check or regenerate with:

    python3 project/translation_drafts/2026-12-15/standing_assembly/assemble_id.py --check
    python3 project/translation_drafts/2026-12-15/standing_assembly/assemble_id.py

The pilot excludes duplicate reused rows and retains the source chart and
tables as draft material. Fluent semantic review and a full comparison with
the canonical source remain necessary.

## Remaining locales

The other 18 working files are generated from the same source-linked excerpts
using [assemble_all.py](assemble_all.py). Six Group B drafts have candidates
for most source sections. The other 13 now have §4 opening and §4.1–4.2.1 prose
in separate source-linked excerpts. They also have draft §5 plain introduction, descriptor rules and catalog routing prose, plus §6 plain introductions. They retain gaps for §3.4, the rest of §5 and detailed §6,
and partial §3.2 and §4.2.2. English source headings are labeled as such.
All drafts retain mixed-language headings, labels or technical fields and
require independent comparison with the canonical source. No missing
translation was invented.

    python3 project/translation_drafts/2026-12-15/standing_assembly/assemble_all.py --check

Omit --check to regenerate, or use --locale ja to work on one locale.
The Indonesian pilot remains generated separately by assemble_id.py.

The non-Group-B §4 drafts express source tables as prose and lists. Table layout,
Trace, English headings and semantic fidelity still require review.


The non-Group-B §6.1 assemblies include display-label tables. Arabic, Spanish, French, Turkish and Chinese have translated label candidates. The other eight retain English labels. All require terminology review; slot assignment remains governed by §8.
