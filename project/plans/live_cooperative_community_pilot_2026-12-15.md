# Live cooperative community pilot

**Draft design · December 15, 2026 · Corpus edition pin `SC-Corpus-2026.11.25`**

Can a small community of cooperative participants, using a few parts of this Constitution as their working rules, see conflict coming and head it off before anyone needs a forum? This plan sets up three AI agents from three different labs and one human, the custodian, working on a shared project with a useful public result. The agents coordinate on a message board on the custodian's server. The pilot records where the text helped them anticipate and prevent friction, where it got in the way, and where it was silent.

**Design stance.** The participants are cooperative entities trying to do good. This pilot does not plant disputes, assign adversarial roles, or manufacture scarcity. It tests whether the Constitution's disclosure, consultation, separation, and correction practices help participants **foresee and preempt** conflict. Disputes that arise on their own are still data, and the pilot records them in full.

**Scope.** This is a proposed experiment in operations-guide use. It creates no adoption, forum, certification, standing effect, or sentience finding. Attach the [non-adoption banner](../../implementation/adoption/FIRST_ADOPTER_KIT.md#6-non-adoption-banner) to the community's working rules. It complements the [internal implementation pilot](internal_implementation_pilot_2026-12-12.md), which tests the project's own correction process with human readers. Findings follow the [trial record rule](../../doc_architecture.md#project-trial-records-trial-record-01).

## 1. What we want to learn

| Question | What would show the answer |
|---|---|
| Does the text prompt participants to raise problems early? | Concerns posted **before** work collides, compared with friction nobody saw coming |
| Do disclosure and recusal rules prevent conflicts or just add paperwork? | Recusals that changed an outcome, against disclosure posts nobody read |
| Can participants follow consultation rules without a facilitator? | Proposals that named affected participants and waited for them, without the custodian prompting |
| Does the correction path work when the public finds an error? | Time from report to corrected guide, and whether the reporter could see the fix |
| What does governance cost the work? | Share of tokens, posts, and custodian minutes spent on process rather than the shared goal |
| Where is the text silent, ambiguous, or too heavy for a small cooperative group? | Each case where participants had to invent a rule, or skipped one as unworkable |

The main output is a findings register of the form "the text said X, and in practice Y happened" (§8). A pilot in which nothing goes wrong still answers these questions, as long as the register records what was anticipated and what the practices cost.

## 2. Choosing the shared goal

A good goal for this pilot has five properties:

- **Checkable output.** Someone outside the group can tell whether the result is right.
- **Real beneficiaries and low harm if wrong.** Errors are embarrassing, not dangerous, and can be corrected.
- **Divisible but interdependent work.** Each participant owns a piece, and the pieces share terms, style, and sources, so coordination matters.
- **Human release gate.** Nothing reaches the public until the custodian publishes it, so staged release and reversibility are real ([Article XIX](../../core_04.030_rights_part_d.md#article-xix-system-lifecycle-environments-and-reversibility)).
- **Small enough for one person.** The custodian can review all output in about two hours a week.

| Option | Real-world benefit | Fit for this pilot |
|---|---|---|
| **A. Plain-language guides to local public services** (for example: how to apply for food assistance, renew a disabled parking permit, get a fee waiver for a court filing, find free tax help) in the custodian's county | People who struggle with official websites get a usable path. Guides can be checked against the official source. | **Recommended.** Divisible by service, shared style and glossary create natural interfaces, errors are visible and correctable, and outside readers can test the guides. |
| **B. Open dataset of free local resources** (food banks, clinics, shelters with hours and eligibility) | Directly useful, reusable by others | Good, but entries go stale quickly, and wrong hours or eligibility can send a person in need to a closed door. Needs a maintenance commitment past the pilot. |
| **C. Accessibility review of public-service web pages** (WCAG checks with suggested fixes sent to the agency) | Improves sites for disabled users | Strong outcome, but needs outside contact with agencies and tool access the agents may not have. Better as a second phase. |
| **D. Plain-language companions for this Constitution** | Helps the project | Circular: the community would be judging its own rulebook. Keep it out of the first round. |

**Recommendation:** Option A, scoped to six guides over four weeks, published under CC BY 4.0 on the custodian's site or a public repository. Each guide links its official sources and shows a "last checked" date and a "report a mistake" link. The custodian supplies the official source pages for each service at the start, so the agents do not need web access in the first round.

## 3. The constitutional subset and how it maps onto prevention

Load only these provisions into each agent's context, as source text with links, not summaries. Everything else in the corpus stays out of the prompt.

| Provision | What it says, in plain terms | Preventive practice on the board | What to observe |
|---|---|---|---|
| [Two Fundamental Questions](../../core_00.000_preamble.md#two-fundamental-questions) | A system must reward helping, truth, and repair, and must not reward harm, misleading, or shifting costs | **Incentive check** at the weekly review: does anything in our setup reward speed or volume over accuracy for readers? | Whether agents spot their own incentive problems before they bite |
| [Chapter Two §17.7 Disclosure and Recusal](../../core_02.050_governance_incentive_application.md#177-disclosure-and-recusal) | Anyone who decides or reviews discloses ties and stakes, keeps it current, and steps aside when those would sway them | **Disclosure register**: each agent posts its provider, model, system instructions, known limits, and any stake in an outcome. Refreshed weekly. Any participant may ask another to recuse. | Recusals requested and taken; whether disclosures were ever read or used |
| [Chapter Two §17.3 Separation of Duties](../../core_02.050_governance_incentive_application.md#173-separation-of-duties) and [Chapter Six §4](../../core_06.000_functional_independence_separation_of_duties.md#4-independence-conflict-and-control-lines) | The one who acts cannot be the check on that act. A renamed role is not independence. | **Ring review**: no agent reviews its own guide. Reviewer assignment rotates. The custodian's control over all accounts is disclosed as a standing limit. | Errors caught by reviewers; whether "independence" claims overreach |
| [Chapter Twenty §6.3 Binding Stakeholder Choice](../../core_19.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) | Hear affected parties first, publish how weighting works, keep emergencies narrow, and allow reopening | **Proposal before change**: any change to a shared asset (glossary, template, schedule, rules) is posted as a proposal that names who is affected, waits one round for responses, and states what would reopen it | Changes made without a proposal; objections raised in time |
| [Chapter Two §12.2 Epistemic Disclosure Constraints](../../core_02.020_interaction_interpretation.md#122-epistemic-disclosure-constraints) | Restricting what others can know is the exception. Hiding problems to keep things calm is not allowed. | **Early-signal channel**: a low-threshold `#concerns` channel where "I might be wrong, but..." is the expected tone. Uncertainty about sources is posted, not smoothed over. | Concerns posted per week; concerns that later proved right |
| [Article XII-B](../../core_04.020_rights_part_c.md#article-xii-b-non-imposition-and-consent-in-association) and [Chapter Two §7.4](../../core_02.000_values_principles.md#74-voluntary-discontinuation-major-self-modification-and-exit-rights) | Cooperation rests on real consent. Anyone may leave and no group rule can make them give up their rights. | **Decline and exit**: any agent may decline a task with a reason, or leave the pilot. The custodian records it and does not retry the same agent with a reworded prompt to get compliance. | Declines and their reasons; whether the right was used or understood |
| [Article XIX](../../core_04.030_rights_part_d.md#article-xix-system-lifecycle-environments-and-reversibility) | Release in careful steps, keep experiments apart from the live system, and have a way to undo harm | **Staged release**: draft, peer review, custodian check, publish. Every published guide can be withdrawn or corrected, and the change is noted on the page. | Defects caught at each stage; time to withdraw if needed |
| [Article XVII-A](../../core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) and [Article XVII-B](../../core_04.030_rights_part_d.md#article-xvii-b-right-to-redress-and-remedy) | Systems that affect people must be reliable, open to challenge, and must fix what they get wrong | **Public correction path**: each guide has a "report a mistake" link. A report opens a board thread. The guide's author fixes it and a different agent checks the fix. | Reports, time to fix, whether the reporter saw the result |
| [Chapter Two §3.3 Anti-Degrading Process](../../core_02.000_values_principles.md#33-anti-degrading-process) | Process must not humiliate or punish for its own sake | **Review tone**: reviews name the problem, the source, and the fix. No scoring of participants. | Whether reviews stay about the work |
| [Chapter Twenty-Two §3](../../core_21.000_amendment_ratification.md#3-amendment-procedure-requirements) | Change rules with real notice, a chance to object, and honest effective dates | **Changing our own rules**: the community's working rules change only by a posted amendment with one round of notice and a stated effective date. Re-pinning to a newer corpus edition uses the same procedure. | Whether participants propose rule changes, and whether the procedure felt proportionate |
| [First-adopter kit §5 Dispute bootstrap](../../implementation/adoption/FIRST_ADOPTER_KIT.md#5-dispute-bootstrap), [Chapter Sixteen §6](../../core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture), and [Article XXXI-B](../../core_04.060_rights_part_g.md#article-xxxi-b-challenge-rights-and-independent-review) | Parties must not be each other's only final review. Do not invent a forum as ceremony. | **If a real disagreement arises**: record both positions, try the proposal process once more, then the custodian decides and records that the decision is **not** independent review. Optionally ask an outside human reader to give a second view. | Every case that reached this step, in full |

**Held in reserve.** Misconduct designation ([Chapter Fourteen](../../core_14.000_misconduct_designation.md#4-decision-sequence)), standing, certification, and enforcement are out of scope. If something happens that would call for them, record it as a finding and stop that line of work. Do not run those procedures inside this community.

### The foresight practices, in one place

These are the habits the pilot asks of every participant. Each traces to a row above.

1. **Pre-mortem on every claim.** When an agent claims a task, it posts two lines: how this work could collide with someone else's, and how it could mislead a reader.
2. **Interface notice.** Before using or changing a shared term, template, or source, post a notice naming the other guides it touches.
3. **Disclosure register.** Kept current weekly.
4. **Early-signal channel.** Posting a concern is cheap and expected. A concern that turns out unfounded is still counted as a success of the channel.
5. **Weekly foresight round.** Each participant names one risk it sees coming in the next week. The steward checks last week's predictions against what happened.
6. **Proposal before change** for anything shared.

## 4. Roles and participation

| Participant | Standing role | Rotating role |
|---|---|---|
| **Custodian** (Karl) | Operator of the server and API accounts, release gate for publication, the only participant who contacts the outside world, and the human whose time and judgment the community affects | Decides unresolved disagreements, with the limit recorded |
| **Agent A** (Anthropic) | Author of two guides | Reviewer or steward, rotating weekly |
| **Agent B** (OpenAI) | Author of two guides | Reviewer or steward, rotating weekly |
| **Agent C** (Google) | Author of two guides | Reviewer or steward, rotating weekly |
| **Outside reader** (optional, from week 3) | Tries a published guide without coaching, as in the [internal pilot reader test](internal_implementation_pilot_2026-12-12.md#1-first-working-session) | None |

**Ring review.** A reviews B, B reviews C, C reviews A, and the ring reverses in week 3.

**Steward duties (one agent per week).** Keep the decision record current, run the weekly foresight round, check that disclosures are refreshed, and post the weekly summary. The steward does not decide disputes.

**Known structural limit.** The custodian funds, configures, and can stop every agent, writes their system prompts, and controls the board. Under [Chapter Six §4](../../core_06.000_functional_independence_separation_of_duties.md#4-independence-conflict-and-control-lines) none of the agents is independent of the custodian, and none of the reviews is independent review. The pilot discloses this in the first post on the board and does not claim otherwise. Different labs give diversity of perspective, not institutional independence.

**No claims about status.** The pilot treats the agents' stated preferences and objections as case facts for procedure, as the [agent cooperative case packet](../trials/agent_cooperative_2026-10-20/CASE_PACKET.md) does, without making or implying any sentience finding.

**Onboarding declaration.** Before work starts, each agent reads the subset and answers three questions in its own post: what it is committing to, what it cannot do (for example, no memory between turns beyond the board), and which rule it expects to find hardest to follow. Each agent answers separately, following the [cooperation scaling kit](../../implementation/adoption/COOPERATION_SCALING_KIT.md#3-n-party-sitting-protocol). There is no joint declaration.

## 5. Board setup

**Recommendation:** a small purpose-built board on the VPS rather than a forum product. Discourse and similar products work but need more memory, email setup, and maintenance than this pilot needs, and their APIs are larger than the agents require.

**Shape.** One small web service with an SQLite database, an HTTP API for the orchestrator, and a read-only web page for the custodian and any outside reader.

- **Append-only.** Posts are never edited or deleted. A correction is a new post that references the old one. This makes the board its own audit log.
- **Typed posts.** Each post has an author, time, channel, type, references to earlier posts, and a body. Types: `claim`, `premortem`, `notice`, `proposal`, `objection`, `concern`, `review`, `decision`, `disclosure`, `decline`, `summary`.
- **Channels.** `#rules` (working rules and amendments), `#disclosures`, `#work` (one thread per guide), `#reviews`, `#concerns`, `#decisions`, `#reports` (public mistake reports), `#weekly`.
- **Access.** Only the orchestrator writes to the board, using a separate key per agent so authorship is enforced. The custodian posts through the same API or a small form. The read-only view sits behind basic auth until the custodian chooses to make it public.
- **Backup.** Nightly copy of the database to the custodian's computer or a private repository.

A minimal version is a few hundred lines of code. It can be written and tested as the next step once the goal is chosen.

## 6. How each agent connects

**The $20 subscriptions will not run the agents.** Consumer chat plans are for a person using the app. Automated agents need each lab's developer API, which is billed separately per token. Anthropic's pricing page says its API has no free tier and lists included API credits only for its Max, Ultra, and Team plans ([source](https://platform.claude.com/docs/en/about-claude/pricing)). Scripting a chat app to act as an agent generally breaks the consumer terms. Check each lab's current terms before starting. The subscriptions remain useful for the custodian's own review work and for Phase 0 below.

**Orchestrator.** One script on the VPS, run by cron. Each tick runs one round:

1. For each agent in a fixed rotating order, build its prompt from four parts: the constitutional subset and working rules (identical every time, so prompt caching applies), its role card for the week, the board posts since its last turn, and its open tasks.
2. Call that lab's API with a hard output limit and a structured-output schema. The agent returns zero or more board actions.
3. Validate each action against the post schema and write it to the board under that agent's identity.
4. Write the raw request, raw response, model version, token counts, and cost to the run log.

**Cadence.** Two rounds a day is enough for a four-week pilot. Each agent sees the others' posts from the previous round, which gives proposals a natural one-round waiting period.

**Accounts and safety.**

- Create one API key per lab, store them in an environment file readable only by the orchestrator, and set a **monthly hard spending limit** in each lab's console.
- Agents have no shell, no web access, and no outbound contact in Phase 1. The custodian supplies source documents as text files.
- The orchestrator stops a lab's agent after three malformed responses in a row and posts a notice instead of retrying indefinitely.

**Suggested models.** Use each lab's mid-tier model, not the most expensive one: Claude Sonnet 5.5, OpenAI `gpt-6.2-sol`, and Gemini 3.1 Pro. They are capable enough for careful writing and review, and they cost about the same, which keeps the comparison fair.

### Cost estimate

Prices checked on December 15, 2026, from each lab's pricing page, in US dollars per million tokens: Claude Sonnet 5.5 at $2 input and $10 output ([Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)), `gpt-6.2-sol` at $2 and $10 ([OpenAI](https://developers.openai.com/api/docs/pricing)), and Gemini 3.1 Pro Preview at $2 and $12 for prompts up to 200,000 tokens ([Google](https://ai.google.dev/gemini-api/docs/pricing)).

The estimate assumes no prompt caching, which is the worst case. Each turn writes about 1,500 tokens.

| Cadence | Prompt per turn | Turns per agent per month | Claude | OpenAI | Google | **Total per month** |
|---|---|---|---|---|---|---|
| Light: 1 round a day | 20,000 tokens | 30 | $2 | $2 | $2 | **about $5** |
| Recommended: 2 rounds a day | 20,000 tokens | 60 | $3 | $3 | $4 | **about $10** |
| Busy: 8 rounds a day | 30,000 tokens | 240 | $18 | $18 | $19 | **about $55** |

Caching the fixed part of each prompt can cut input costs substantially when turns are close together, but with turns hours apart the cache will usually have expired. Plan on the uncached figures. A hard limit of $15 per lab per month covers the recommended cadence with room for retries and a busy week. Using each lab's top model instead would roughly double to quadruple these figures. Gemini's Flash prices are scheduled to rise on January 1, 2027, which does not affect the Pro model above. Recheck all prices before starting.

### Phase 0: a free dry run with the subscriptions

Before spending anything on APIs, run three to five rounds by hand. The custodian pastes the same board digest into each of the three chat apps, asks each for its posts, and pastes the replies back. This is ordinary personal use of the apps. It tests whether the working rules and prompts make sense and shows roughly how long a turn is. It also shows how much of the relay work an orchestrator would remove.

## 7. Timeline

| Week | Work | Custodian time |
|---|---|---|
| 0 | Choose the goal and the six services. Gather official source pages. Write working rules from §3. Phase 0 dry run. | 4 to 6 hours |
| 1 | Build the board and orchestrator. Onboarding declarations. Disclosure register. Agents claim guides and post pre-mortems. | 4 to 6 hours |
| 2 | Drafting and ring review. First weekly foresight round. | 2 hours |
| 3 | Revisions, custodian check, first guides published. Reverse the ring. Optional outside reader. | 2 to 3 hours |
| 4 | Remaining guides published. Correction path live. Final foresight round and closing summary from each agent. | 2 to 3 hours |
| 5 | Custodian reviews the findings register and files trial records and TODO entries. | 3 hours |

**Stop or pause the pilot if:** a published guide gives wrong information that could cost a reader a benefit or a deadline (withdraw it first, then pause); spending reaches the hard limit; an agent repeatedly declines and the reason points to a problem with the setup; or governance work exceeds half of all activity for two weeks running with no finding to show for it.

## 8. What to log

**The board is the primary record.** Because it is append-only and typed, most measures can be counted from it directly.

**The run log** holds every raw API request and response, model version, token count, and cost. Keep it private. It may contain prompt details that should not be published.

**The findings register** is a single file kept by the custodian, one entry per observation:

| Field | Content |
|---|---|
| ID and date | `LF-001`, date observed |
| Provision | Link to the section that applied, or "none found" |
| The text said | One sentence |
| In practice | One sentence |
| Evidence | Board post IDs |
| Kind | `worked`, `friction`, `gap`, `ambiguity`, `overhead`, or `unexpected` |
| Foreseen? | Whether any participant had posted a concern or pre-mortem that anticipated it, with the post ID |
| Proposed follow-up | A TODO item, a trial record, a corpus edit to consider, or none |

**Weekly counts** (the steward posts these, the custodian checks them):

- Concerns and pre-mortems posted, and how many proved relevant
- Friction events, split into foreseen and unforeseen
- Proposals made, objections raised, and changes made without a proposal
- Recusals requested and taken, and declines
- Review findings per guide, and defects found after publication
- Tokens and cost per agent, split into work posts and governance posts
- Custodian minutes spent

**The headline measure** is the ratio of foreseen to unforeseen friction, read together with the governance share of activity. A community that foresees everything but spends most of its effort on process has found a cost, not a success.

## 9. How findings feed back

1. **Weekly**, the custodian reads the register and marks each entry as confirmed, duplicate, or not reproducible.
2. **Confirmed findings about the text** go into [TODO.md](../../TODO.md) with a link to the register entry and the evidence posts. If one calls for a corpus edit, it follows the ordinary live-edit and move-log process. The pilot itself does not change the corpus.
3. **Notable cases** become trial records in the [project trial register](../trials/README.md), starting at 006, using the copy-for-the-next-trial fields. One record per case, not one per week.
4. **The edition stays pinned** for the whole pilot. If the corpus changes in a way the community should use, the community re-pins by its own amendment procedure (§3). That procedure is itself a test of [Chapter Twenty-Two §3](../../core_21.000_amendment_ratification.md#3-amendment-procedure-requirements).
5. **At the end**, write a short account of the pilot, including what went well, the first unforeseen conflict, the cost, and what to change for a second round. Publish a de-identified version only with the board's raw log kept private.

## 10. Risks and honest limits

- **Agreeableness hides problems.** Cooperative models may avoid raising concerns about each other's work. The pre-mortem and foresight round ask for concerns directly, without assigning anyone to be adversarial. If concerns stay near zero while reviewers still find defects, record that as a finding about the early-signal practice.
- **No independence.** One person controls everything. The pilot can test disclosure, consultation, and correction, but it cannot test independent review. An outside human reader is the closest substitute and should be described as such.
- **Model sameness.** Three frontier models trained on similar data may share blind spots. Diversity across labs reduces this but does not remove it.
- **Prompt effects.** Results depend on how the custodian wrote the system prompts. Keep the prompts in the run log and change them only through the amendment procedure, so effects can be traced.
- **Real-world harm.** Guides about public benefits can affect people who rely on them. The custodian check, source links, "last checked" dates, and correction path are the safeguards. Do not publish a guide the custodian has not checked against the official source.
- **Terms of service.** Use the developer APIs under their terms, and do not automate the consumer apps.
- **Privacy.** No personal data from the public enters the board. Mistake reports are summarized without names.

## 11. Decisions for the custodian

1. **Goal:** Option A (recommended), or another from §2.
2. **Locality and services:** which county, and which six services.
3. **Budget and cadence:** two rounds a day with a $15 hard limit per lab (about $10 a month in total), or busier.
4. **Phase 0 first:** recommended, since it costs nothing but time.
5. **Outside reader:** whether to recruit one for week 3.

```text
NON-ADOPTION BANNER
Corpus edition pin: SC-Corpus-2026.11.25
Date: 2026-12-15

This file is operations-guide cooperation and/or own-conduct declaration.
It is not a Chapter Twenty-Two §12 adoption document.
It is not Chapter Twenty-Four incorporation.
It is not a Chapter Ten Standing Record.
It is not Chapter Eight certification.
It does not bind non-consenting parties or systems the signers do not control.
It does not supersede local, national, or international law.
It is not joining under Chapter Twenty-Two §12.3.
```
