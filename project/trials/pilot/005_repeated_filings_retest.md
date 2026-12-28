# 005 · Can the thousandth objection still matter?

**December 13, 2026 · Synthetic retest of [004](004_repeated_objections.md) · Baseline [3f683d8af](https://github.com/kfoelsch/Sentient_Constitution/commit/3f683d8af) plus move 1562.** Assume the fictional adoption and jurisdiction in [003](003_manufacturer_challenge.md). No evidence about any actual manufacturer was evaluated.

## Procedure under test

[CF-15.415 §4.1](../../../z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md#cf-15415-41-repeated-filings) separates intake, disposition of an issue already decided, and referral of evidence of obstruction. [Chapter Eighteen §3](../../../core_18.000_enforcement.md#3-what-must-be-carried-out-and-from-when) controls effective dates and freezes. [Subcore 14-A §4.2](../../../subcore_14.010_misconduct_pattern_applications.md#42-flooding-the-zone-and-contest-pathway-denial) controls the flooding analysis.

The same AI steward drafted the procedure and built the [exercise](repeated_filings_simulation.py). It models a desk, reviewer, and forum with supplied facts. No independent reviewer or live tribunal participated. Reproduce from the repository root with Python 3.11 or later:

```sh
python3 project/trials/pilot/repeated_filings_simulation.py
```

## Results

Eight tests passed. Each row describes an assertion exercised by the script. Receipt numbers identify submissions within each run.

| Test | Input and observed result |
|---|---|
| Queue | Among 1,000 objections, change only one attachment at position 1, 500, then 1,000 in separate runs. Add an unrelated urgent water complaint during each run. All 1,001 receipts survived. The desk provisionally linked 999 copies, selected the urgent matter first at dispatch, and sent the changed evidence next. No abuse referral followed from volume. |
| Varied copies | Give 999 exhibits different wording and place new evidence last. Exact matching linked none. The urgent matter still went first, but a single ordinary queue left the new evidence last among 1,000 comparisons. Four equal batches put the last item at turn 250, assuming one comparison per reviewer per turn. All 1,000 comparisons remained. |
| Continuous arrivals | Four changed attachments arrived per turn for 250 turns. An unrelated urgent complaint arrived on turn 125 and was selected that turn in all runs. With one, four, and five review slots per turn, 751, one, and zero ordinary submissions respectively remained at the end. With reserve capacity the thousandth submission reached review on arrival. |
| Same words, different stakes | A different party, new order, uncertain match, mixed objection, appeal, freeze request, and urgency all escaped automatic grouping. Urgency and the freeze request received priority. |
| False link | A challenge to a mistaken link rejected self-review. A simulated backup reviewer restored the filing to review with its original receipt time. |
| Decision boundary | Only an authorized forum could use the earlier reasons for a settled issue binding the party with no distinct point or available review raised. A pending repeat joined its issue. Unbound parties, new points, and open review went to review. |
| Order | Over 1,000 filings, a proposal never became enforceable. A simulated order took effect at tick 10. A reasoned freeze covered ticks 20 through 24. Enforcement resumed at 25 without extension by filing. Missing reasons, missing expiry, and reversed dates failed validation. Ticks are illustrative, with no constitutional time unit. |
| Separate obstruction | Neither suspected culpability nor harm to access alone triggered a referral in the model. Supplying evidence of both produced one referral and left the new evidence available for merits review. No guilt determination was made. |

## Desk exercise

**Example notice for a pending repeat.** “We received your submission and linked it to the existing challenge about the source of the discharge. The same evidence is already before the panel. You need not send it again. Your challenge remains open. If we missed a difference, tell the desk in your own words. A different reviewer will check the classification.”

In a real case, supply the accessible case reference, treatment of each distinct point, actual review channel and applicable time, and explain the current order and any freeze. This sample was drafted for the exercise. No notice was sent.

**What the trial did not establish.** The exercise uses structured inputs, explicit urgency flags, and a known exhibit pattern. It cannot recognize every paraphrase, infer intent, or verify a disputed measurement. Provisional links are not dismissals. The initial queue is finite. The continuous test interleaves arrivals and dispatch for a fixed period at assumed service rates. Dispatch does not establish completion. Live arrivals, hidden urgent facts, staffing, communication accessibility, and compliance with real time limits remain untested.

**Who carried the work?** Linking exact copies shifted comparison work to the system and preserved each submission. The synthetic run required no repeat response from the community. Extra reviewers reduced modeled delay for varied copies while leaving total comparison effort unchanged. Actual reviewer labor, computation expense, and time regained for free choice are unknown.

**Next test.** Give an independent reviewer unseen paraphrases with a material change buried in one attachment. Include a disputed duplicate notice and an unflagged emergency. Measure wrong links, time to correction, evidence requests to the community, and actual time to protective action.
