# Published translation source inventory

[Source groups](source_groups.jsonl) cover the 741 files listed in
`translations/review_status.json`. All 741 files are present. The manifest is
a locator and historical snapshot. It does not establish that a translation
matches the English or has received fluent review.

The scan verified the recorded source location for 435 files. It recovered
the exact source hash at another path in the recorded revision for 76 files,
and in reachable Git history for 19 files. The remaining 211 files have
unresolved source hashes. Of the 741 translation files, 711 differ from their
recorded translation hash. Those files need their own provenance check before
using the source pin to infer passage coverage.

The groups record proposed current English files and heading-local status
counts for verified source hashes. Routes can cross files and require manual
review. Matching headings alone cannot establish meaning or translation
fidelity. Unresolved hashes require a source snapshot or a manual comparison.

Regenerate the index from the repository root using
`python3 -B tools/translation_published_inventory.py --search-history --group-sources`.
Add `--section-routes` to include the individual section routes. Use
`--locale LOCALE` to limit the output or `--summary` to print counts.
History search examines reachable root core and subcore source blobs by
SHA-256. A matching blob establishes content identity, and its path is a
historical locator. The search may miss objects recorded under other paths.
No translation or review metadata is updated.
