# Published source pin recovery

The 13 unresolved source groups represent 211 published translation files.
A scan of 4,339 unreachable Git blobs found no exact SHA-256 matches for
these pins. [Scan results](unreachable_scan.json) record the outcome.
[Scan script](scan_unreachable.py) runs a read-only Git object inspection from
the repository root. Counts can change as Git objects are added or pruned.

The local transfer patches were inspected for their file lists. They contain
partial edits, and do not establish complete source snapshots for the
unresolved pins. No source content or translation was reconstructed from
unverified fragments. The source snapshots or backups are still needed for
these hashes. The source groups and their expected hashes are listed in
[the published inventory](../published_inventory/source_groups.jsonl).
