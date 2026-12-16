# Archived doc_architecture move history: moves 1826–1834

Archived on 2026-12-16 by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). Links are relative to this folder.

---

**One thousand eight hundred and twenty-sixth move (Subcore 7-A §5 public auditable Type O ROM requirement; custodian decision; 2026-12-14; committed).** At the custodian's direction, specified in [Subcore 7-A §5](../subcore_07.010_electoral_office.md#5-running-and-counting-votes) (*Machines*) that the long-term ROM-only voting hardware's ROM image, source code, and hardware design must be public and fully auditable as **Type O** (*Open Public Oversight Baseline Disclosure Data*) under [Subcore 4-A §12 Data Classifications](../subcore_04.070_data_types.md#12-data-classifications), and refreshed AI corpus indexes.

**One thousand eight hundred and twenty-seventh move (Subcore 3 linked list layout, custodian asked to continue, 2026-12-14, uncommitted).** Separated packed lists of links in the apex, band definitions, and Trace sections into individual items. Retained the labels, groupings, link targets, and order. Refreshed the Chapter Three worked example from its canonical home in 3-M. The assessment and compliance requirements remain unchanged.

**One thousand eight hundred and twenty-eighth move (Subcore 7-A §5 numbered subsections 5.1–5.4; layout only; custodian decision; 2026-12-14; committed).** At the custodian's request, broke [Subcore 7-A §5](../subcore_07.010_electoral_office.md#5-running-and-counting-votes) (*Running and Counting Votes*) into four numbered subsections: §5.1 (*Before and During the Vote*), §5.2 (*Counting and Results*), §5.3 (*Checking the Result*), and §5.4 (*Emergencies*), and refreshed AI corpus indexes. Layout only; no change of meaning.

**One thousand eight hundred and twenty-ninth move (Subcore 3 accountability failure lists, custodian asked to continue, 2026-12-14, uncommitted).** Split nine packed failure statements in 3-K1, 3-K2, and 3-K3 into separate alternatives. Separated the two primary failure conditions in 3-L3 as well. The existing failure conditions remain unchanged.

**One thousand eight hundred and thirtieth move (Subcore 3 trace list layout, custodian asked to continue, 2026-12-14, uncommitted).** Separated references in packed principle traces and the examples of Commercial Compliance in 3-O1. Retained the source labels, references, and order. Refreshed the Chapter Three worked example and removed the resolved reference-density baseline entry. No duties or scope changed.

**One thousand eight hundred and thirty-first move (Subcore 3 definition rule labels, custodian asked to continue, 2026-12-14, uncommitted).** Added Rule lines to 14 definitions in 3-L2, 3-L3, and 3-N using their existing failure conditions and measurement requirements. Kept the existing conditions and scope limits.

**One thousand eight hundred and thirty-second move (Custodian sign-off on Subcore 7-A Electoral Office; custodian decision; 2026-12-14; committed).** Recorded custodian sign-off on [Subcore 7-A](../subcore_07.010_electoral_office.md#subcore-7-a-electoral-office) (*Electoral Office*) in `tools/architecture/custodian_signoff.json`.

**One thousand eight hundred and thirty-third move (Subcore 3 review status and Self-Healing wording, custodian asked to continue, 2026-12-14, uncommitted).** Clarified that the root-cause obligation stays open when recovery closes a defective condition, as the existing failure rule requires. Updated the review tracker with the cleanup status and the certification reopening question for custodian sign-off. No duties or scope changed.

**One thousand eight hundred and thirty-fourth move (Support Documents layer and inventory in custodian sign-off audit; custodian decision; 2026-12-14; committed).** At the custodian's direction, added a fourth **Support** layer (*Support Documents*) to `tools/custodian_signoff_audit.py` covering all reader-facing non-binding documents across six auto-discovered categories (Front Doors, Guides and Overviews, Adoption Kits, Easy-Entry Guides, Implementation Guides and References, and AI Corpus Guides), added `--inventory` and `--write-inventory` flags plus `make support-docs-inventory` in `Makefile`, and generated the clickable Support Documents inventory at `doc_architecture/generated/support_documents_inventory.md`.
