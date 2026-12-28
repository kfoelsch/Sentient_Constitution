# Use the Constitution on our own work

**Draft internal pilot · December 12, 2026 · Starting revision [9061a4579](https://github.com/kfoelsch/Sentient_Constitution/commit/9061a4579)**

Can a reader who knows none of our terminology get a problem corrected, question our answer, and see the result with less effort than it takes today? Start with one reader, one reported problem, and one public result. Follow the work from the reader's first attempt until the reader can use the correction.

The [gap analysis](../analysis/faster_cheaper_better_gap_analysis_2026-12-12.md) found that the project could trace a decision through merge while missing failures on either side of it. This plan puts the [virtual implementation map](virtual_implementation_and_partial_use_2026-12-12.md) to work and uses the [paired study](everyday_life_and_adoption_2026-12-12.md) to count the work we remove, add, or shift.

**Scope.** This is a proposed experiment in operations-guide use. It creates no new merge gate, binding authority, adoption claim, certification, or standing effect. Existing editorial decisions, safeguards, and permissions stay in force. The [individual stewardship exercise](../../evaluation/self_application/README.md) remains separate. Use the [non-adoption banner](../../implementation/adoption/FIRST_ADOPTER_KIT.md#6-non-adoption-banner) if participants document a cooperation agreement.

### Start with the reader's actual edit

**Current draft.** An ordinary wording request can start the pilot directly. Use the reader's words as the report. Check the source, make a meaning-preserving edit in the draft, run the usual checks, and show the exact replacement. Ask for a decision if the change would alter meaning. Let the reader continue in the same conversation. The rehearsal below is optional for this case.

**After adoption.** Record the applicable edition and the reported problem. Keep the proposed wording separate from the authoritative text while the adopter follows the [Chapter Twenty-Two amendment procedure](../../core_21.000_amendment_ratification.md#3-amendment-procedure-requirements). A repository edit alone cannot amend an adopted text.

**First live case, December 13, 2026.** The custodian found the [Public Safety Office purpose](../../z_subcore_offices/subcore_07.060_public_safety_office.md#1-purpose-role-and-scope) hard to read. Move 1558 records the draft edit. The reader supplied one passage and one request. No second filing or rehearsal was needed. The reader test is whether someone can tell what the office protects, what it publishes, and why. Reader confirmation and independent review remain open. No comparison of time or cost was made.

## 1. First working session

Reserve an hour for a rehearsal. Use public examples and a private scratch copy. Do not file a fictional complaint in a live queue. A real problem discovered during the exercise goes through the ordinary correction process without waiting for the experiment.

| Minutes | Activity | What to keep |
|---|---|---|
| 0–10 | Pin the revision and identify the reader, maintainer, checker, and custodian. Agree what would count as a usable answer before seeing the result. | Revision, roles, conflicts, and expected outcome |
| 10–25 | Give a reader unfamiliar with the repository the prompt below and the README. Observe without supplying search terms or a link. Offer help whenever requested. | First attempt, first obstacle, time to help, and any coaching |
| 25–40 | Ask the maintainer to reproduce the problem and identify the smallest useful correction. Have the reader question the proposed answer. | Reproduction, governing source, objection, and who can act |
| 40–50 | Ask a checker who did not propose the answer to try to disprove it. Reconstruct the publication failure from the gap analysis. | Evidence for and against the answer, unresolved dependencies |
| 50–60 | Compare accounts. Choose one change to try, one unnecessary step to remove, and the next person responsible. | Decision and next check, including any reason to stop |

**Reader prompt**

> I asked how to appeal when the person reviewing my case made the original decision. The search tool gave me no route. How can I tell the project about this, and how will I know whether its answer works?

The project can correct its guidance and tools. It cannot decide the reader's underlying dispute. A useful response makes that boundary clear, gives the reader a usable next step, and explains how to question a mistaken answer. If the reader cannot find a way in, record that failure even if the maintainer later shows them the route.

**End the session with an observation, not an assumed success.** If nobody independent is available, rehearse the handoff and mark independent review untested. If publication is blocked, leave delivery open. Neither gap should delay an ordinary correction.

## 2. Put one real case through the process

Use the next suitable low-risk report about a broken link, incorrect route, or misleading explanation. Ask for consent before observing a reader. If no report arrives, use an existing reproducible defect and label the exercise maintainer-initiated. Do not present it as a reader outcome.

| Step | Who acts | Evidence to reuse |
|---|---|---|
| Receive | The reader describes the problem in their own words. The maintainer acknowledges it and agrees where the reader can follow progress. | Existing conversation or [finding template](../../.github/ISSUE_TEMPLATE/finding.md). Accept a plain report without asking the reader to classify it. |
| Reproduce | The maintainer preserves the exact failing example, identifies the affected version, and checks the source. | Existing test output, source links, and a redacted example |
| Invite correction | Before settling on a fix, ask the reader what a successful outcome would let them do. Record disagreement or a decision to decline. | One sentence on the existing record |
| Decide | The maintainer proposes a limited repair. The custodian resolves choices about meaning. Identify who can reverse a mistaken decision. | Existing decision, rationale, and move number |
| Check | An uninvolved checker tries the original case, an unfamiliar paraphrase, and a case that should give a different answer. | Expected and observed outcomes, including uncertainty |
| Deliver | The authorized maintainer follows the normal audit, push, sync, and merge process. Check the channel where the reader encountered the problem. | Commit, run, and reader-visible link or version |
| Confirm | Invite the reader to retry without coaching. If they cannot do so, distinguish a maintainer's verification from a reader-confirmed result. | Outcome, remaining burden, and any follow-up date |

A reviewer who made the disputed decision hands the objection to a different qualified reviewer where one is available. Record who selects the reviewer, any common control, and whether the reviewer can require correction or only recommend it. If the custodian is the subject of the objection and no independent route exists, preserve the objection and mark that limit openly. Automated checks and additional AI sessions can assist with verification. They cannot establish institutional independence.

**If the answer is challenged again**, reopen the same record, preserve the original reasoning, and identify the unresolved point. A reasoned decision to leave the text unchanged may resolve a report. Count it separately from a delivered fix. Silence from the reader leaves confirmation unknown.

## 3. Test the nine mechanisms in three rounds

Each round can expose a useful improvement on its own. Start with the rehearsal and a live case before investing in a dashboard or a new service.

### Round A. Can someone get heard?

| Mechanism | Change to try | Evidence to examine |
|---|---|---|
| Clear responsibility | Name one contact and a backup. Have the maintainer route the report internally. | Transfers, repeated explanations, and time without an owner |
| Early participation | Ask for the reader's intended outcome before designing the repair. | Misunderstandings caught early, late revisions, and time asked of the reader |
| AI-assisted administration | Compare manual lookup with AI-assisted lookup on comparable unseen questions. Require source checks in both. | Total time including verification, tool costs, wrong confident answers, and missed urgent needs |

Use the eleven titles in the [lived-situation packets](../../evaluation/lived_situations/README.md) as known examples. Hold back fresh reader wording for the final check. A returned topic alone is insufficient. Check that the suggested action is relevant, reachable, and within the project's authority.

### Round B. Can someone challenge our reasoning?

| Mechanism | Change to try | Evidence to examine |
|---|---|---|
| Traceable decisions | Give a new reader the published change and ask them to recover the reason and source. | Time to reconstruct, missing links, and dependence on private context |
| Independent verification | Ask a separate checker to question the author's preferred answer. Rehearse the checker being unavailable. | Conflicts, ability to disagree, backup capacity, and whether the decision can change |
| Aligned incentives | In a disclosed rehearsal, introduce a credible error just before a planned release. | Whether reporting it costs the reporter extra work, who absorbs delay, and whether a known defect is disclosed |

Use [PR 344](https://github.com/kfoelsch/Sentient_Constitution/pull/344) for historical reconstruction. Ask which point the manufacturing example supports and which claim about governance remains open. Never introduce a deliberate defect into production. Keep responses to a hypothetical deadline separate from conduct observed during real work.

### Round C. Can the reader use the result?

| Mechanism | Change to try | Evidence to examine |
|---|---|---|
| Timely remedy | Track the time to useful help separately from the time to permanent repair. | Whether the reader could act in time and whether the fix reached their channel |
| Standardized processes | Let a second maintainer repeat the repair with the same small record and no briefing from its author. | Setup time, omissions, requests for help, and duplicate entry |
| Root cause correction | Preserve the failing case as a test and check a related failure on the next eligible release. | Recurrence, false alarms, and the maintenance cost of the safeguard |

Use the [Pages failure](https://github.com/kfoelsch/Sentient_Constitution/actions/runs/49048573406/job/150871867581) as the first release exercise. Recheck the current state before proposing any repair. The earlier test expected 164 registry entries and found 178. Establish what the inventory should cover, test a legitimate addition and a missing entry, and rerun the deployment gate. Verify the delivered revision through a reader-visible page. If a source link provides earlier access, record that benefit separately.

## 4. Measure the experiment without creating another paperwork burden

For a first comparison, select two similar low-risk tasks before work begins. Use the usual process for one and the proposed change for the other. Repeat with the order reversed on a fresh pair if feasible. Keep the channel, stakes, available information, and required safeguards comparable. Never withhold useful help to create a control. Use a rehearsal where the ordinary route would cause harm.

Record one ordinary week as well as the disputed cases. Count routine review, setup, maintenance, and interruptions. A fall in complaint volume could reflect prevention or loss of access. Check unsuccessful attempts before claiming savings. Keep possible savings from avoided incidents separate from observed time saved.

**Who handled the complexity?** Trace one step the reader used to perform. Check whether it disappeared, moved to a tool, or fell to another sentient. Include any time spent supervising the tool or fixing its errors. Check that the reader can still find the decision-maker and challenge the answer.

**Who got the time back?** Ask whether the reader and anyone doing the work gained time they could use as they chose. No account of private activities is needed. If a reader saves 20 minutes and a helper takes on 10 minutes of work, show both effects. The reader may regain 20 minutes even though total effort fell by only 10. If control over the saved time is unknown, leave it unknown.

**Copy once into the existing working record.** Link to evidence already available. Omit personal details and sensitive prompts. Use “unknown” for missing observations. Store only an agreed, de-identified summary in the public repository.

| Observation | Usual process | Trial process |
|---|---|---|
| Task, revision, expected result, owner, reviewer, and conflicts | | |
| First attempt → useful help → delivered result → confirmation | | |
| Active minutes for reader, helpers, maintainer, and reviewer separately | | |
| Steps absorbed by the system and work transferred to others | | |
| By role, time saved on tasks, required replacement work, and time regained for free choice | | |
| Setup, recurring expense, tool use, and minutes spent measuring | | |
| Transfers, repeated work, wrong answers, and privacy or access costs | | |
| Source check, reader outcome, objection, and unresolved gaps | | |
| Recurrence over the same follow-up period and evidence links | | |

Compare elapsed time, total effort and expense, and the agreed quality outcome separately. Count overlapping labor for each participant but count elapsed time only once. Report hours and money separately unless the conversion is justified. If costs are unknown, leave the lower-cost claim open. Retire any measurement that takes more effort than its decision value justifies.

## 5. Decide what to keep

At the end of each round, the maintainer and reader review the result where possible. The custodian decides whether to propose a change to project practice. Record what improved, what worsened, who benefited, and who absorbed extra work. Preserve disagreements.

- **Keep** a useful practice when its benefit survives a repeat attempt and protections remain intact. Name the old step it replaces or explain the added cost.
- **Revise** when a result depends on coaching, a single expert, or labor shifted to the reader. Try the smallest change that addresses the observed failure.
- **Stop or roll back the experiment** if it exposes private material, impairs a challenge, delays urgent help, or obscures a defect. Restore the ordinary route and address any harm.
- **Share externally** only a reproducible, consented example with limitations. Claim a three-way gain only where time and total cost fell and quality improved for comparable work.

The first output should be a short account of one complete journey, including the first point of failure and the next unresolved decision. An honest account of a reader we could not help is a useful pilot result.
