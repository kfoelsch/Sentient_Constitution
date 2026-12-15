# Standing measurement recovery inventory

The requested `2026-11-11/ch12-standing-measurement/` backup was absent from
reachable Git history and the local transfer files checked. It has not been
restored. The custodian's backup is still needed to recover that exact set.

[Recovery inventory](standing_recovery.jsonl) identifies 19 existing partial
source-refresh drafts from 2026-11-09. Their source hashes were checked against
the pinned Git source. These are alternatives for recovering individual
passages, and their coverage and link routing still require review.

The chapter registry identifies
[Subcore 10-D](../../../../subcore_10.040_standing_measurement.md) as the
current home of standing measurement. [Section routes](standing_sections.jsonl)
compare the pinned historical English with the current corpus. Review changed,
unmapped, and ambiguous sections before transferring any passage. The original
drafts remain in their existing locations.

## Draft link routing

[draft_link_routes.jsonl](draft_link_routes.jsonl) records the self-fragment
links in each of the 19 partial drafts, including their line numbers and
proposed current destinations from the historical section crosswalk. It contains
114 locale/anchor routes. Every matched section has changed text, so these are
review pointers and must not be applied automatically. External links and
translated passage fidelity still need separate review. The original drafts
remain untouched.
