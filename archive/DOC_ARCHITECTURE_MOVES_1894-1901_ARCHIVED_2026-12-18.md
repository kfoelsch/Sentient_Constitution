# Archived doc_architecture move history: moves 1894–1901

Archived on 2026-12-18 by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). Links are relative to this folder.

---

**One thousand eight hundred and ninety-fourth move (Tighten fraud-signal sharing threshold in Subcore 4-A §4.6.2; custodian decision; 2026-12-16; changes meaning; committed).** Decision (custodian, asked in session: Option A). **Effect on rules (stricter threshold):** replaced the bare `"confirmed"` standard in **Fraud-signal sharing** under [Subcore 4-A §4.6.2](../subcore_04.070_data_types.md#462-disclosure-consent-and-sharing) with a requirement that the fraud or abuse rest on a verified violation finding — or, where urgent action is needed to stop ongoing fraud or abuse, on documented, independently reviewable evidence of that specific conduct — and never on a suspicion, score, or profile.

**One thousand nine hundred and first move (Remove legacy anchor stub in accountability_and_redress.md and extend fossil-anchor-audit to catch legacy anchor stubs; custodian decision; 2026-12-16; committed).** At the custodian's request: (1) deleted the unused `<a id="capture-of-resolution-pathways"></a>` legacy-anchor redirect stub from [definitions/accountability_and_redress.md](../definitions/accountability_and_redress.md) (all live citations already point to `definitions/capture_and_resistance.md#capture-of-resolution-pathways`); and (2) added `legacy_anchor_stubs()` to `tools/fossil_anchor_audit.py` (`NAV-PRE-RELEASE-FRAGMENT-01`, with unit tests in `tools/test_fossil_anchor_audit.py`) to block any prose legacy-anchor redirect stubs anywhere in the binding corpus (`AUDIT-SCOPE-01`).
