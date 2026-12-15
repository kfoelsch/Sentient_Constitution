# Chapter Three remapping

This is a review aid for the existing Chapter Three staging drafts. The 24
Group B drafts retain their original text and remain unreviewed. No translation
has been synchronized or attested.

The source snapshot is `da1576d8d79dbbb2ecd317d22f2ee879e051e64b`.
Routes compare it with the English working tree at `3e1b0f20a`.
[Draft inventory](drafts.jsonl) records the draft hashes and verifies all 24
recorded source hashes. [Section routes](sections.jsonl) list proposed
destinations for the four source files.

Of 64 source headings, 12 have unchanged heading-local text, 49 have changed
text, and 3 have no automatic match. Changed sections require a fresh comparison
with the English. Matches by anchor or title are routing suggestions and need
review before any text is moved. A section's digest covers its heading and
content up to the next heading, excluding standalone HTML anchors.

The three unmatched sections need manual handling.

- Subcore 3-A old §4.2 appears to correspond to current §4.2, *Weakening Defeats a Definition*. Compare the text before transferring.
- Subcore 3-B old §5 includes finding profiles and standing effects. Compare current §5, its subsections, and the canonical profile in [Subcore 3-K3](../../../../subcore_03.070_band_accountability_3.md#non-compliance-finding-profile) before splitting.
- Subcore 3-C old §8 was a non-operative certification boundary note. No current heading match was found. Review whether any material belongs in reader guidance.

Regenerate the routes from the repository root with
`python3 tools/translation_remap.py --base da1576d8d` and repeat
`--source FILE` for the four files listed in the output inventory.
Use `--draft-dir project/translation_drafts/2026-11-27/ch03_subcore_resync`
to regenerate the draft inventory. Commands write JSON Lines to standard
output. They never edit draft or published translation files.
