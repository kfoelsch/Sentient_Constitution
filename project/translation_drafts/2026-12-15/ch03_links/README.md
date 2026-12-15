# Chapter Three destination links

[Link inventory](links.jsonl) covers the 24 Group B files, including their
retained legacy bodies and staged additions. Each row identifies the draft
source, original URL, locale occurrence counts, and a proposed English target
where one could be found. The suggested destination href assumes a final
file directly inside `translations/<locale>/`.

The scan found 385 verified English paths or fragments, 48 registry-mapped
English paths or fragments, 185 existing paths with unverified fragments,
190 mapped paths with unverified fragments, and 347 unresolved URLs. Counts
are distinct source and URL pairs, not occurrences.

The scan checks file existence and explicit HTML IDs or simple heading slugs.
It uses the chapter registry for unique historical file mappings. It does not
verify the semantic fit of a fragment, resolve translation filenames, or
certify Markdown rendering. Review each proposed route before applying it.

Preserve the canonical English examples in Definitions Home §7 verbatim,
including their links. For other passages, choose a mapped locale destination
only after verifying the corresponding translated file and anchor exist.
Otherwise retain a verified English destination. Local fragment-only links
were excluded from this inventory and need checking after whole-file
integration. No draft or published translation was changed.

Rebuild the inventory from the repository root with

    python3 tools/translation_destination_links.py project/translation_drafts/2026-11-27/ch03_subcore_resync

The generator writes JSON Lines to standard output and leaves source files
unchanged. Run the focused tests with `python3 -m unittest discover -s tools -p test_translation_destination_links.py`.
