# Group B subcore staging extracts

These 18 files contain the staged Subcore 3-A, 3-B, and 3-C text for
Indonesian, Japanese, Korean, Marathi, Portuguese, and Russian. The extractor
keeps the source input and its SHA-256 in each file. The original mixed drafts
remain untouched.

The extracts use the November 27 source snapshot. They still require comparison
with current English, destination-link review, and independent fluent review.
The new sections and changed wording identified in
[the manual reconciliation](../ch03_remap/MANUAL_RECONCILIATION.md) remain open.
Definitions Home was excluded because its legacy text interleaves with staged
directory and example blocks.

To reproduce the extracts, run
`python3 -B tools/translation_stage_extract.py --output NEW_DRAFT_DIRECTORY`
for a dry run. Add `--write` to create a new directory under
`project/translation_drafts/`. Existing directories are never overwritten.
[SHA256SUMS](SHA256SUMS) records the extracted file hashes.
