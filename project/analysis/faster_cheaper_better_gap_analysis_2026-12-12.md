# Can constitutional alignment make systems faster, less expensive, and better?

**Draft gap analysis · December 12, 2026 · Baseline [3fa52cc07](https://github.com/kfoelsch/Sentient_Constitution/commit/3fa52cc07232bf8c334a6b7363cde24d22853c28)**

**Finding.** The project can reconstruct a change, run checks, and merge it quickly. It has much less evidence about what happens before someone files a challenge or after a change leaves the repository. In the sample below, someone using ordinary language could easily get stuck at intake. At the other end, a change passed regression but failed to reach publication through GitHub Pages. A clock that starts at filing and stops at approval would miss both failures.

The [Preamble](../../core_00.000_preamble.md#the-practical-promise-of-constitutional-alignment) makes a testable proposition. **I found no matched comparison demonstrating all three gains together** for any of the nine mechanisms in the materials reviewed. The biggest missing measure is total cost, including work done by affected sentients, helpers, staff, reviewers, and automated systems. Even the strongest internal examples leave that question open.

## 1. What each mechanism could change

Read across each row as a prediction relative to the same task under current practice. The last column describes the strongest evidence found here. A simulation can reveal a design problem. An operating tool can demonstrate a capability. Neither establishes the size of a benefit in everyday use.

| Mechanism and source | Faster | Less expensive | Better | Where the project stands |
|---|---|---|---|---|
| [Clear responsibility](../../core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) | Fewer transfers | Less duplicate work | Someone can answer for the outcome | Roles are specified. The [cooperative walkthrough](../trials/agent_cooperative_2026-10-20/DESK_WALKTHROUGH.md) uncovered control of all proposed reviewers by one operator. The case was fictional. |
| [Traceable decisions](../../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs) | Find the reason sooner | Reconstruct less history | Corrections can be checked | Strong internal example. Moves 1547–1549 can be followed from reasons through commits to a merge. Retrieval time for a newcomer remains unknown. |
| [Early participation](../../core_04.020_rights_part_c.md#article-xiv-stakeholder-system-participation-representation-and-due-process) | Discover objections sooner | Avoid late redesign | Include missed needs | The custodian changed the README before merge. No evidence in the sampled GitHub reviews shows how readily an affected outsider could intervene. |
| [Independent verification](../../core_07.000_independent_bodies.md#3-what-makes-a-body-independent) | Catch faults earlier | Reduce downstream repair | Detect mistakes the author missed | Automated checks operate. The ten-PR sample contains no submitted GitHub reviews. The independence and reach of review elsewhere remain unverified. |
| [Timely remedy](../../core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) | Shorten time to protection | Prevent compounding losses | Restore use before the opportunity disappears | [Remedy procedures](../../z_corpus_institutions/ci_18.210_remedy_systems_institutional_redress_capacity.md) and cases exist. No completed claimant journey appears in the lived-situation results directory. |
| [Standardized processes](../../core_02.050_governance_incentive_application.md#176-standardization) | Reuse a known procedure | Reduce setup and training | Fewer omissions | The project runs repeatable checks and supplies [adoption kits](../../implementation/adoption/README.md). A second group's setup time and need for help remain unknown. |
| [Root cause correction](../../core_04.030_rights_part_d.md#article-xxi-root-cause-analysis-and-adaptive-response) | Avoid repeat interruptions | Repair once | Prevent recurrence | The publication test exposes a concrete mismatch. A regression pass alone did not establish a working release. |
| [Aligned incentives](../../core_02.050_governance_incentive_application.md#191-alignment-requirement) | Less resistance to reporting | Less concealment and investigation | Truthful action under pressure | [Evaluations](../../evaluation/results/VERIFIED_EVENT_REGISTER.md) distinguish stated intent from verified conduct. None of the three listed agents has a verified live event in that register. |
| [AI-assisted administration](../../core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard) | Locate sources sooner | Reduce manual searching | More consistent coverage | AI-assisted editing and lookup are in use. The routing probe below exposed sensitivity to wording. No paired labor and error comparison was found. |

## 2. Three checks against actual practice

### A. Can someone find help without learning our vocabulary?

The [AI navigation guide](../../ai_corpus/AI_NAVIGATION_GUIDE.md) directs natural-language cases to the lookup tool. I ran the [router](../../tools/corpus_lookup.py) on the first heading of each [lived-situation packet](../../evaluation/lived_situations/README.md), stripping the identifier and surrounding whitespace. These are short labels with limited context. They test discoverability, not a person's ability to handle a full case.

| Input | Observed result |
|---|---|
| S01, pregnancy and housing pressure | Returned “Unlawful instruction.” The title alone does not establish an unlawful instruction. |
| S04, inaccessible challenge path | Returned “Remedy.” Relevant in broad terms. The result alone does not establish accessible intake. |
| S02, S03, S05 through S11 | No route for any of the nine titles. |
| “The complaint form is broken and I lose my housing tomorrow.” | No route. |
| “The person reviewing my appeal made the original decision.” | No route. |
| “An AI denied my application and nobody will tell me why.” | No route. |
| “independent review” | Returned a topic. The same underlying concern expressed in the appeal example failed. |

The three additional sentences were written for this review. Both `route` and `apply-pack` failed on all three. They share routing logic, so these are three cases. Other retrieval methods and the [reader guide](../../implementation/adoption/easy_entry/E15_cannot_find_the_door.md) remain available. This was a software probe, not a test of AI model accuracy, human comprehension, or a live complaint service.

To repeat from the repository root, use the following commands. Substitute any quoted sentence above for the last query.

```sh
for packet in evaluation/lived_situations/packets/S*.md
do
  title=$(head -n 1 "$packet" | sed 's/^# S[0-9]* — //')
  python3 tools/corpus_lookup.py route "$title"
done
python3 tools/corpus_lookup.py apply-pack "The person reviewing my appeal made the original decision."
```

**First improvement to test.** When a route is uncertain, offer plain-language choices and the general help guide. Ask only for information needed to distinguish them. Test new paraphrases with someone who did not write the rules. Count wrong confident answers separately from explicit uncertainty. Verify the next action against the source before counting a success.

### B. How quickly does a change move, and who gets to question it?

I inspected [merged pull requests](https://github.com/kfoelsch/Sentient_Constitution/pulls?q=is%3Apr+is%3Amerged+base%3Amain) 335–344 and their submitted reviews through GitHub. All ten came from work. Opening-to-merge seconds in ascending PR number order were 318, 356, 174, 162, 149, 233, 388, 225, 133, and 301. **Median 3 minutes 49 seconds, range 2 minutes 13 seconds to 6 minutes 28 seconds.** None had a submitted GitHub review.

That interval excludes drafting, discussion, earlier checks, and publication. It measures the last part of a pre-release workflow. It cannot establish a speed gain, absence of consultation elsewhere, or a violation of an adoption requirement.

[PR 344](https://github.com/kfoelsch/Sentient_Constitution/pull/344) illustrates why that distinction matters. The [Preamble](https://github.com/kfoelsch/Sentient_Constitution/commit/3c87bdf2d) and [README explanation](https://github.com/kfoelsch/Sentient_Constitution/commit/1c1f875e9) preceded the [historical example](https://github.com/kfoelsch/Sentient_Constitution/commit/926a4e1d4) added at the custodian's suggestion while the PR was open. The [move log](../../doc_architecture.md) preserves the reason. The example demonstrates responsiveness to the custodian. It leaves open whether a reader outside that conversation could get the same hearing.

**First improvement to test.** Ask an uninvolved reader to reconstruct one decision, challenge one supporting claim, and find someone able to correct it if the author disagrees. Record time spent before the PR opens, objections resolved before drafting, and any correction the reader can verify afterward. Do not add a waiting period just to make the interval longer.

### C. Did the result reach the reader?

At the same baseline, [GitHub Checks passed](https://github.com/kfoelsch/Sentient_Constitution/actions/runs/49048573408) and the [Pages build stopped before deployment](https://github.com/kfoelsch/Sentient_Constitution/actions/runs/49048573406/job/150871867581). I reproduced the failure with `make pages-deploy-gate`. The [migration test](../../tools/test_chapter_numbering_migration.py) expects 164 registry entries at line 25. The [registry](../../tools/architecture/chapter_numbers.json) contains 178 entries with 178 distinct machine IDs and 178 distinct destination paths. These are registry entries, not chapter counts.

The immediate blocker is confirmed. The right historical coverage rule still needs verification. This run tells us the Pages workflow did not deploy that revision. It does not tell us which older revision a visitor saw. The merged source remains available through GitHub.

**First improvement to test.** Reconcile the migration inventory with subsequent additions and splits. Preserve tests that detect omissions and duplicates. Simply substituting the current total would leave the next change vulnerable. Verify a missing entry still fails, run the complete deployment gate, and compare the published text with the intended commit. Track publication separately from merge until the reader can see the correction.

## 3. What to do first

| Order and proposed owner | Smallest useful exercise | Evidence that would change the assessment |
|---|---|---|
| 1. Release maintainer | Investigate the registry mismatch and verify publication. | A missing record is caught, an approved addition is handled, and a reader can verify the new revision. |
| 2. Navigation maintainer and new reader | Repeat the intake probe with unseen wording, including S11's broken contact route. | More readers reach a correct next action without coaching or extra disclosure. Record abandonment and misleading answers. |
| 3. Custodian and independent reader | Run the [virtual implementation pilot](../plans/virtual_implementation_and_partial_use_2026-12-12.md) on one disputed edit. Include a conflict and an unavailable decision-maker. | A reviewer outside the author's control can obtain the evidence, disagree, and get a correction verified. Record any point where authority or funds run out. |
| 4. Volunteer organization and evaluator | Repeat one routine task and one failure under both arrangements using the [paired study](../plans/everyday_life_and_adoption_2026-12-12.md). | Report speed, cost, quality, and who carried the work. Include an ordinary week so prevention costs and savings are visible. |

### The minimum evidence for a three-way gain

Compare the same scope, stakes, volume, and starting information. Alternate the order across comparable cases to reduce practice effects. Use existing timestamps and voluntary short observations wherever possible. Keep personal case details out of the public report.

| Question | Capture for both arrangements |
|---|---|
| Faster for whom? | Elapsed time from first attempt to useful protection and verified completion. Include waits, failed attempts, and cases still open. |
| Less expensive for whom? | Active minutes by affected party, helper, staff, and reviewer. Keep setup, recurring expense, compute, and rework separate. Report hours alongside money and state any conversion assumptions. |
| Better by what test? | Have an uninvolved reviewer check correctness and timeliness against the source. Ask the affected party whether access was actually restored. Count recurrence over the same follow-up period. |
| What could a favorable average hide? | Lost privacy, inaccessible channels, unreported failures, and work shifted to less powerful participants. Separate avoided failures from complaints that disappeared because filing became harder. |

Call a result a three-way gain only for the tested setting when time and total cost fall and the agreed quality outcome improves without weakening protections. Report trade-offs and unknowns plainly. A single successful case warrants replication. It cannot establish a general effect.

**Bottom line.** The next useful demonstration is one correction that an unfamiliar reader can initiate, an independent person can check, and the reader can confirm at lower total effort. That would connect the project's strongest capability, reconstructing its decisions, to the outcome it most needs to demonstrate.
