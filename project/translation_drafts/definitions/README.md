# Chapter Three translation tracker

Open the [coverage table](progress.md) to find prior work. From the repository
root, run the first command before drafting and the second after recording work.

    python3 -B tools/translation_definitions.py > /tmp/ch3-coverage.csv
    python3 -B tools/translation_definitions.py --snapshot

The CSV is live at the time of the run. It lists the English line, current
SHA-256, comparison hash, draft path, migrated location and historical
candidates. The table is a saved snapshot. Run again after English edits.

| Mark | Meaning | Next action |
| --- | --- | --- |
| – | No automatic match | Search the ledger, older titles and unmarked extracts before drafting. |
| ? | Migrated ID or historical anchor | Check the candidate against the English and recover usable text. |
| Δ | English changed since the recorded comparison | Compare the changed passages before reusing text. |
| P | Partial draft | Check the recorded scope and draft only the remaining passages. |
| R | Full draft awaiting review | Arrange independent fluent review. |
| ✓ | Current | Retain the reviewed text. |
| ! | Draft absent or modified | Check the file and its recorded scope. |

The migration hashes in `migration.json` come from 7b122f948. They establish
when migrated entries changed in English. They do not establish fidelity.
The snapshot lists unmapped migrated IDs and retired migration pins separately
for manual reconciliation. Neither counts as coverage of a current English ID.
Retired IDs with recorded drafts still require explicit reconciliation.
Each hash covers the heading, its preceding anchors and text up to the next
definition. The first entry includes the file introduction. Formatting and
link edits can trigger a comparison. Historical searches use locale paths
or filename prefixes and explicit anchors in draft Markdown. Old unmarked
text, translated anchors and consolidated extracts may need manual lookup.
A reference or an English excerpt alone cannot establish translated coverage.

For each new pass add the ID and locale to [coverage.json](coverage.json)
using the Verifiability rows as examples. Keep the scope in the draft and
the decision in [the ledger](../TRANSLATION_PROGRESS.md). Use the current
English hash from the CSV and the UTF-8 draft SHA-256 from `shasum -a 256`.
Keep the draft path relative to this directory. Use `partial` until all
fields have been checked, then `awaiting review`. Record `current` only
after independent review with evidence in the ledger. Source changes
override these labels on each run. Keep earlier drafts when integrating
passages. Publication requires separate authorization.
