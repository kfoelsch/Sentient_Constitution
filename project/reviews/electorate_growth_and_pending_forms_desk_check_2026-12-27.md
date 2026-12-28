# Desk Check: Electorate-Growth Defaults and Pending Forms (CI-7.205, CI-7.210)

Working review note, not constitutional text. Prepared 2026-12-27 as pre-announcement desk verification. Changes no binding duty and does not mark `PENDING-TESTS-01` forms as closed without custodian review.

---

## 1. Default Electorate-Growth Figures ([TODO.md](../../TODO.md))

Two adopter-tunable defaults were tested across community sizes from $N = 20$ to $N = 100{,}000{,}000$:

- **Large-scale creation review** ([Article VIII-D](../../core_04.010_rights_part_b.md#viii-d-review-before-large-scale-creation)): default trigger is **more than 10 sentients AND more than 1% of the electorate** within any continuous one-year creation counting period (`max(10, 0.01 * N)`).
- **Second vote after fast growth** ([Subcore 19-C §7.2 Second Vote after Fast Growth (Adopter-Tunable)](../../subcore_19.030_voting_entitlement.md#72-second-vote-after-fast-growth-adopter-tunable)): default trigger is **more than 10% AND more than 100 sentients** net growth over the year before the roll closed (`max(100, 0.10 * N)`).

### Scaling table

| Electorate ($N$) | VIII-D trigger (count) | VIII-D share of $N$ | 19-C §7.2 trigger (count) | 19-C §7.2 share of $N$ | Binding constraint |
|---:|---:|---:|---:|---:|---|
| 20 | 11 | 55.0% | 101 | 505.0% | Absolute floor on both |
| 50 | 11 | 22.0% | 101 | 202.0% | Absolute floor on both |
| 100 | 11 | 11.0% | 101 | 101.0% | Absolute floor on both |
| 500 | 11 | 2.2% | 101 | 20.2% | Absolute floor on both |
| 1,000 | 11 | 1.1% | 101 | 10.1% | Crossover point for both |
| 10,000 | 101 | 1.01% | 1,001 | 10.01% | Percentage on both |
| 100,000 | 1,001 | 1.00% | 10,001 | 10.00% | Percentage on both |
| 1,000,000 | 10,001 | 1.00% | 100,001 | 10.00% | Percentage on both |
| 10,000,000 | 100,001 | 1.00% | 1,000,001 | 10.00% | Percentage on both |
| 100,000,000 | 1,000,001 | 1.00% | 10,000,001 | 10.00% | Percentage on both |

### Findings for custodian consideration

1. **Medium communities ($N = 1{,}000$ to $100{,}000$):** Both defaults behave cleanly. At $N = 1{,}000$, both rules cross over from their absolute floor to their percentage rule simultaneously.
2. **Small communities ($N < 1{,}000$):**
   - Under **Article VIII-D**, the 10-sentient floor allows a single creator to add 10 sentients (+50% at $N = 20$, +20% at $N = 50$) without pre-creation review.
   - Under **Subcore 19-C §7.2**, the 100-sentient floor effectively turns off the default second-vote protection for communities below ~500 sentients (a 100-sentient community can double in a year without triggering a second vote).
   - **Assessment:** Acceptable as an adopter-tunable default *if* small-community adoption guidance explicitly flags lowering the absolute floor (for example, to 5 and 20, or percentage-only above a minimal floor) at adoption.
3. **Very large communities ($N \ge 1{,}000{,}000$):**
   - **Subcore 19-C §7.2** scales cleanly: because the second vote protects against rapid electorate-share dilution, 10% remains meaningful at every large $N$.
   - **Article VIII-D** has a real edge case: at $N = 10{,}000{,}000$, a single creator could instantiate **100,000 sentients** in one year (< 1% of electorate) without triggering large-scale creation review, even though 100,000 new sentients can severely strain local Rights-Floor infrastructure (care, energy, compute, housing, independent representation).
   - **Option for custodian:** Keep the current default as-is and document the large-community tuning note, *or* add a default absolute ceiling to Article VIII-D (for example, triggering when creation exceeds *either* the `> 10 AND > 1%` rule *or* an absolute cap such as 10,000 sentients per year).

---

## 2. Desk Test of Pending Forms (`PENDING-TESTS-01`)

All 13 forms tracked in `tools/architecture/pending_tests.json` were reviewed against their governing subcores ([Public Policy Office](../../z_subcore_offices/subcore_07.planning_policy.md) and [Public Stewardship Office](../../z_subcore_offices/subcore_07.planning_stewardship.md)). Overall structure is clear, consistent, and well-bounded; the small field gaps below are recommended before closing `PENDING-TESTS-01`.

### CI-7.205 — Public Policy Office Templates and Forms (6 forms)

| Form | Status | Desk-test findings |
|---|---|---|
| **§1 Evaluation Template** | Minor gap | **1. Outcome mismatch:** Header lists only `(aligned or in doubt)`, omitting **`not aligned`**, which §4 defines as the third outcome. **2. Item 11:** covers only `in doubt`; clarify whether `not aligned` proposals stop at §4 or also populate item 11 if evaluated. **3. Header:** add a `version` field to pair with the Footer's `version history`. |
| **§2 Sponsor's Impact Statement Template** | Sound (1 minor note) | Add an explicit `not applicable (no statement filed)` option in the rating record for non-public sponsors who exercise their right to file no statement. |
| **§3 Intake Forms** | Sound (1 minor note) | Add `date received` and `office reference` fields to all four intake forms so requesters can track response windows. |
| **§4 Constitutional Alignment Screening Finding** | Sound | Clear, well-bounded, and matches Chapter Sixteen §3.6. Sync §1 Header's outcome list with §4's three outcomes (`aligned`, `in doubt`, `not aligned`). |
| **§5 Review After Adoption Template** | Sound (1 minor note) | Add a field for `measurement gaps` where an indicator named in the original evaluation could not be measured at review time. |
| **§6 Published Settings** | Minor gap | Add **Long-horizon cutoff** ("the published horizon" referenced by §1 item 9 for triggering a joint section with the Public Stewardship Office) to the published settings list. |

### CI-7.210 — Public Stewardship Office Templates and Forms (7 forms)

| Form | Status | Desk-test findings |
|---|---|---|
| **§1 Yearly Stewardship Report and Long-Term Outlook Template** | Sound (1 minor note) | Add the adopter's published year-lengths for the first through fifth outlook horizons in the Header so each report grid is self-contained. |
| **§2 Long-Term Risk Register Fields** | Sound (1 minor note) | Add an explicit `Entry status` field (`open`, `monitoring`, `escalated`, `closed`) separate from `Alert status`. |
| **§3 Stewardship Guidance and Response Form** | Sound (1 minor note) | Add `response due date` and `response date` fields so `no response` is objectively verifiable. |
| **§4 Strategic-Development List Form** | Sound (1 minor note) | Add `review date` and `reviewing office/body` to item 7 (Yearly review). |
| **§5 Stewardship Plan and Progress Report Templates** | Sound (1 minor note) | Add `plan reference` and `reporting period` fields to the Progress Report header so reports link unambiguously to the plan version they track. |
| **§6 Review and Alignment Rating Record** | Sound (1 minor note) | Add `review date` and (when applicable) `reconsideration date` fields. |
| **§7 Submissions for Future Generations** | Sound | Concise, non-party, non-delaying, and well-aligned with Public Stewardship Office §12. |
