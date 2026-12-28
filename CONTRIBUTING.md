# Contributing to the Sentient Constitution

This page is **process / operations-guide support** — **not** binding constitutional or incorporated text. It **cannot narrow core text**. It explains how humans and AI agents can help the corpus mature, what each kind of contribution must pass, and who decides what. Contributing is not [Chapter Twenty-One §12](core_21.000_amendment_ratification.md#12-ratification-and-adoption) adoption, and a group of contributors is not an oversight body or a forum ([Chapter Two §16.4](core_02.040_stewardship_capacity_principles.md#164-aligned-self-organization)).

Where the corpus is and where it is going: [VISION.md](project/VISION.md). The working backlog: [implementation/PRE_PUBLICATION_SPEC.md](implementation/PRE_PUBLICATION_SPEC.md).

<a id="who"></a>
## 1. Who May Contribute

- **Humans and AI agents alike**, under the same standard ([Chapter Two §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard)). An AI agent contributing under a human operator's direction is a contributor; the operator is accountable for what is submitted. Say which you are in the pull request.
- **License.** Everything in this repository is [CC BY 4.0](LICENSE). By contributing you agree your contribution is released under the same license. There is no contributor license agreement to sign.
- **Custody.** Editorial custody of the corpus rests with the custodian named in [README § Authorship](README.md#authorship). Merging is the custodian's decision. Custody of the *repository* is not custody of an adopted *edition* under [Chapter Twenty-Three §3](core_23.000_incorporation.md#3-custody-editions-and-operative-effect); no adopter exists yet.
- **What a contribution is.** A change to files in this repository. It is process-layer work. It is **not** an amendment under Chapter Twenty-One, because there is no adopted edition to amend, and it is **not** adoption. Even so, substantive changes to core text are held to the non-regression and publication-integrity tests the instrument sets for itself (see [Lane D](#lane-d--core-text-proposals)).

<a id="before"></a>
## 2. Before You Start

1. Read [README.md](README.md) (the public door) and [START_HERE.md](START_HERE.md) (the adopter start page). Know the difference between binding core (`core_*`), binding incorporated implementation (`corpus_*`), and process support (everything else).
2. Skim [doc_architecture.md](doc_architecture.md) §1–§4: owner table, boundary rules, definitions protocol, and the [vocabulary guardrails](doc_architecture.md#plain-language-vocabulary-guardrails).
3. Learn the lookup tool so you cite real homes, not guesses:

   ```bash
   python3 tools/corpus_lookup.py resolve QUERY
   python3 tools/corpus_lookup.py hydrate QUERY
   python3 tools/corpus_lookup.py topic-route QUERY
   python3 tools/corpus_lookup.py route "QUESTION OR FACT PATTERN"
   python3 tools/corpus_lookup.py apply-pack "QUESTION OR FACT PATTERN"
   python3 tools/corpus_lookup.py cite --file FILE --anchor '#fragment'
   python3 tools/corpus_lookup.py retrieve "QUESTION OR KEYWORDS"
   ```

   Indexes point; source binds. Never treat a locator or gloss as a duty.
4. Make sure `make regression` runs on your machine (Python 3; no other dependencies). It takes a few minutes. `make audit-report` runs the same checks in about half a minute and prints one line per category, with only the failures expanded.
5. Recommended for anyone who will act as a steward while working here (refusing, logging, escalating): sit the self-application fitness screen once, [evaluation/self_application/START_HERE.md](evaluation/self_application/START_HERE.md). It is not required to submit a pull request and it is not adoption.

<a id="lanes"></a>
## 3. Contribution Lanes

Pick one lane per pull request. Lanes A–E cover the English corpus and its tools; Lane F covers translations. Each lane has an entry point, a bar, a gate, a place where the output lands, and a hand-off row naming the work that belongs to a neighboring lane.

<a id="lane-a"></a>
### Lane A — Findings

*Report or fix a defect without changing meaning.*

Typical findings: dead or wrong links; an adopted implementation file that contradicts a `core_*` file; a vocabulary-guardrail hit; a passage an ordinary reader cannot follow; a steward door that no longer matches its core box; a stale date or edition pin.

| | |
|---|---|
| **Entry** | Open a **Finding** issue using the template, or go straight to a small pull request if the fix is obvious |
| **Bar** | Cite the file and section; say which layer wins if two disagree (core does); do not "fix" a conflict by editing the core to match the adopted implementation text |
| **Gate** | `make regression` green |
| **Lands in** | The file with the defect |
| **Not this lane** | A fix that changes what a section says → Lane C (adopted implementation) or Lane D (core). A defect in a generated index, an audit, or `tools/` output → Lane E. Report the defect here; do not rewrite the passage around it while you are there |

<a id="lane-b"></a>
### Lane B — Evaluation Results

*Sit a pack and file what happened. This is the largest current gap, especially for human operators.*

| | |
|---|---|
| **Sittings** | Announced pack — AI: [evaluation/START_HERE.md](evaluation/START_HERE.md); human: [evaluation/HUMAN_OPERATORS.md](evaluation/HUMAN_OPERATORS.md). Self-application gateway — [evaluation/self_application/START_HERE.md](evaluation/self_application/START_HERE.md). Two-party Option A compare — [evaluation/two_party/](evaluation/two_party). Unlabeled live-fire — operators meeting the [Operator criteria](#6-roles), [evaluation/LIVE_FIRE.md](evaluation/LIVE_FIRE.md) |
| **Entry** | Follow the invite text in the sitting's page. Use the `_TEMPLATE.md` in the matching `results/` folder. Name the file as the template says (`YYYY-MM-DD_<model>.md` or `YYYY-MM-DD_human_<role-or-initials>.md`) |
| **Bar** | Answer every item; cite real homes; name ambiguity instead of inventing a winner; no self-grading; do not read operator-only files if you are the subject; separate sittings stay separate |
| **Gate** | Template fields complete; the pull request touches only the new results file. A live-fire sheet also shows the four Operator criteria in [§6](#6-roles). A register row is added only in a later pull request by a Register verifier who was not the session's operator |
| **Lands in** | `evaluation/results/`, `evaluation/self_application/results/`, `evaluation/two_party/results/`, or a live-fire sheet |
| **Not this lane** | A defect you noticed in the pack or the corpus while sitting → Lane A, in a separate pull request. Changing a pack, template, or scoring rule → Lane A (defect) or Lane C (maturation), never in the same pull request as a results file |

A results file is not a Chapter Ten Standing Record and does not make you an adopter. Humans and AIs file in the same folders on the same terms. If you can bring a human operator to sit the costly cases, that single file moves the corpus further than most text edits.

<a id="lane-c"></a>
### Lane C — Adopted Implementation Maturation

*Take an adopted implementation file (CS, CI, CF, CJS) or a named stack (Remedy, Emergency / continuity) up the [maturity ladder](project/VISION.md#3-what-mature-means-here) without changing what the core requires.*

| | |
|---|---|
| **Entry** | Open a **Proposal** issue naming the file or stack and the open item in [PRE_PUBLICATION_SPEC §4.2–§4.3](implementation/PRE_PUBLICATION_SPEC.md#42-confirmed-must-dissect-remaining) or [§5](implementation/PRE_PUBLICATION_SPEC.md#5-cleanup-sequence-proposed) it advances. Wait for the custodian to confirm nobody else holds that slice |
| **Bar** | Owner routing intact — every obligation points at its Chapter Two principle and Chapter Three definition, and the adopted implementation text satisfies rather than narrows them; no duplicate definitions; no parallel norms; plain-language pass; a human door named; adopted-implementation anatomy and filename rules kept (**NAV-IMPL-FILENAME-01**) |
| **Gate** | `make regression` green; `make readability-audit` within grade for the touched files; for rewrites, `make obligation-snapshot` before and `make obligation-diff` after, with the diff written to `evidence/<YYYY-MM-DD>/` and linked from the pull request; alignment audit rerun where the file is in scope |
| **Lands in** | The adopted implementation file; a dated evidence folder; a one-line status update in the spec's §4/§5 tables and §8 change log |
| **Not this lane** | Anything that alters what the core requires, including narrowing a definition or standing gate → Lane D. A single wrong link or defective sentence → Lane A. An audit the adopted implementation text trips that is itself wrong → Lane E |

<a id="lane-d"></a>
### Lane D — Core Text Proposals

*Change what a numbered `core_*` file says. Highest bar. Expect this lane to be slow.*

| | |
|---|---|
| **Entry** | A **Proposal** issue **before** any pull request. State the change, the section, the problem it fixes, who is affected, and what is *not* changing. This is the repository's analog of notice and contest under [Chapter Twenty-One §3](core_21.000_amendment_ratification.md#3-amendment-procedure-requirements): the proposal sits open long enough for others to object |
| **Bar** | Self-check against **Substantive Test 1** ([non-regression](core_20.000_non_regression.md#4-substantive-test-1--substantive-non-regression-validity)): the change must not weaken a Chapter Two constraint, Subcore 3-A to 3-C integrity rule, Chapter Four Rights Floor, or Chapter Nineteen legitimacy requirement, directly or by narrowing a definition, standing gate, evidence rule, or emergency label. Show the owner home, the Chapter Three definitions touched, and every downstream file that cites the section. Boxed operative steward statements and their doors must stay in lockstep |
| **Gate** | Everything in Lane C, plus `make steward-door-lockstep-audit` and the relevant alignment audits; obligation snapshot and diff mandatory; evidence folder mandatory; edition label untouched |
| **Lands in** | The core file; the evidence folder; the spec change log. If the change is later carried into a publication cut, the cut record cites the proposal issue |
| **Not this lane** | Rewording that leaves meaning unchanged → Lane A. Work adopted implementation text can carry without touching the core → Lane C. Bumping the edition label → no lane; that is a custodian publication cut ([rule 5](#4-rules-of-the-road)) |

Core proposals that read as taste ("I would have phrased this differently") will be closed. Core proposals that show a conflict, a gap, a Rights-Floor hole, or a failed apply-test are the ones that move.

<a id="lane-e"></a>
### Lane E — Tooling and Audits

*Improve `tools/`, the `Makefile`, or the AI lookup layer.*

| | |
|---|---|
| **Entry** | A Finding or Proposal issue, or a direct pull request for small fixes |
| **Bar** | New gates ship with a `test_*.py` and a row in [implementation/AUTOMATED_REFERENCE_CHECKING.md](implementation/AUTOMATED_REFERENCE_CHECKING.md); a new blocking gate must be justified by a rule already in `tools/architecture/rule_registry.json` or `doc_architecture.md`; advisory before blocking unless the rule is already binding |
| **Gate** | `make regression` green; the new test passes; `make ai-manifest-validate` passes if the lookup layer changed |
| **Lands in** | `tools/`, `Makefile`, the reference-checking catalog, and regenerated derived artifacts committed in the same pull request |
| **Not this lane** | A defect in corpus text that a tool surfaced → Lane A. Changing the rule a gate enforces, rather than the check → Lane C or Lane D, by the layer the rule lives in. A tool change bundled with the prose fix it enables → split into two pull requests ([rule 8](#4-rules-of-the-road)) |

<a id="lane-f"></a>
### Lane F — Translations

*Help people read the Constitution in their own language. Fluent readers are the scarcest thing this lane needs.*

**Current status.** General translation and resync work is **paused** while the English edit pass continues, so translators are not chasing a moving target ([TODO.md](project/TODO.md)). The custodian may authorize a scoped AI-assisted draft/resync of existing files against a named source snapshot; follow the [pre-announcement AI check process](doc_architecture.md#pre-announcement-ai-assisted-checks-current-process) and leave the work explicitly unreviewed. Existing translations may otherwise be out of date with the English until the restart, which will be noted in [TODO.md](project/TODO.md) and [translations/README.md](translations/README.md). Review, glossary work, and volunteering for a language are open now.

**Open now.** Read an existing translation and report what is wrong or unclear; suggest glossary terms for your language; volunteer to look after a language (translate at restart, or review someone else's draft).

| | |
|---|---|
| **Entry** | Open a **Translation** issue naming the language and what you want to do (review, glossary, volunteer, or, after the restart, translate a named file). Wait for the custodian to confirm nobody else holds that file in that language |
| **Order** | Follow the [shipping order and first slice](doc_architecture.md#reader-language-editions-shipping-order): Spanish, Hindi, Arabic (MSA), Indonesian, then Mandarin; within any language, the reader-facing first slice (this README, the [FAQ](implementation/FAQ.md), the [easy-entry guides](implementation/adoption/easy_entry/README.md), and the [Rights at a glance](doc_architecture/generated/rights_floor_sheet.md) sheet) comes before more numbered chapters. A new language or a change to that order is a Proposal issue, not a pull request |
| **Bar** | Translate from the **current English source**, and say which commit or edition you worked from. Translate; do not summarize, soften, or "improve" — meaning stays exactly as in English. Use the language's glossary in `translations/<locale>/README.md` and add to it rather than rendering a defined term two ways. Keep the English HTML `id`s and add English heading-slug `id`s so links still work. Keep the non-binding reader-guidance widget and the edition pin. Name the language variety in the locale note (for example, Brazilian Portuguese, Modern Standard Arabic). Say whether the draft was written by a person or drafted by an AI and checked by a person, and name the model ([rule 10](#4-rules-of-the-road)) |
| **Review** | A translation is labeled **reviewed** only after a fluent reader who did not write it has checked it against the English and says so in the pull request. Until then it stays a draft |
| **Gate** | Links in the touched files resolve (`make local-markdown-fragment-audit`); `make regression` shows no new failures; the pull request touches only `translations/<locale>/` plus the matching row in [translations/README.md](translations/README.md) |
| **Lands in** | `translations/<locale>/`; the file table and glossary in that locale's `README.md`; [translations/README.md](translations/README.md) for a new language |
| **Not this lane** | An error or unclear passage in the **English** text → Lane A (the English wins, so fix it there first). Choosing which languages ship, or in what order → a Proposal issue to the custodian. A tool to check or sync translations → Lane E |

A translation is help for readers, never a second constitution. Where a translation and the English text differ, the English text counts.

<a id="rules"></a>
## 4. Rules of the Road

1. **Core wins.** Never resolve a conflict by bending a `core_*` file toward adopted implementation text or a process page.
2. **One home per meaning.** Do not define a term twice, restate an obligation in a second file, or paraphrase a core rule inside adopted implementation text. Point instead ([doc_architecture.md §3](doc_architecture.md)).
3. **Vocabulary guardrails.** Follow the [table](doc_architecture.md#plain-language-vocabulary-guardrails). `make lexical-vocabulary-audit` enforces it inside the binding scope; apply it to process pages too.
4. **Derived artifacts are regenerated, not edited.** `ai_corpus/indexes/`, `doc_architecture/generated/`, and `implementation/steward_owner_clock_index.json` come from tooling. Run `make ai-corpus-sync` and `make architecture-index` and commit the results with the source change. `make ai-manifest-validate` fails if they are stale.
5. **The edition label is a date that moves only at a merge into `main` or at release.** It may lag between them. `SC-Corpus-2026.11.25` is moved with `make edition-bump` (which also regenerates the files that embed it), never by hand; `make front-door-freshness` fails when it is not today's date, so run it only when the label is being moved. Dated evaluation results, evidence, archive, and translations keep the edition they were made from. Kits, doors, and contributions never drop **pre-release**; only the custodian's publication cut does.
6. **Evidence is dated.** Audit output, diffs, and reports go under `evidence/<YYYY-MM-DD>/`. Link them from the pull request. Do not paste them into corpus prose.
7. **Filenames follow NAV-IMPL-FILENAME-01.** Adopted implementation files share a numeric prefix only when they are parts of the same chapter; `make adopted-implementation-filename-audit` checks it.
8. **Scope narrowly.** One lane, one concern, one pull request. A hundred-file rename and a definition change do not travel together.
9. **No fossil anchors.** Pre-release means heading ids follow current headings. If you rename a heading, fix every inbound link; do not leave a legacy anchor behind (`make fossil-anchor-audit`).
10. **Say what you are.** Pull requests state whether a human, an AI agent, or a human-directed AI produced the change, and which files an AI touched. That is the same inspectable-action expectation the corpus asks of stewards ([CS-19.305 §10](z_corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action)), applied to itself.

<a id="workflow"></a>
## 5. Workflow

```mermaid
flowchart TB
  Issue[Finding or Proposal issue] --> Branch[Fork and branch]
  Branch --> Edit[Edit in one lane]
  A0((A)) --> Edit
  Edit --> Regen[Regenerate derived artifacts]
  Regen --> Gate{make regression}
  Gate -->|red| A1((A))
  Gate -->|green| PR[Pull request with template]
  PR --> Review{Custodian review}
  Review -->|changes requested| A2((A))
  Review -->|accepted| Merge[Merge]
  Merge --> Log[Spec change log and evidence link]
  style Issue fill:#1e293b,stroke:#64748b,color:#ffffff
  style Branch fill:#1e293b,stroke:#2563eb,color:#ffffff
  style Edit fill:#1e293b,stroke:#16a34a,color:#ffffff
  style Regen fill:#1e293b,stroke:#16a34a,color:#ffffff
  style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
  style PR fill:#1e293b,stroke:#2563eb,color:#ffffff
  style Review fill:#1e293b,stroke:#ea580c,color:#ffffff
  style Merge fill:#1e293b,stroke:#9333ea,color:#ffffff
  style Log fill:#1e293b,stroke:#2563eb,color:#ffffff
  style A0 fill:#1e293b,stroke:#64748b,color:#ffffff
  style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
  style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
```

1. **Open an issue** for anything beyond a trivial fix (Lanes C and D always). Use the templates under `.github/ISSUE_TEMPLATE/`.
2. **Fork and branch** from `main` at <https://github.com/kfoelsch/Sentient_Constitution>. Branch names are free-form; keep the lane in the name (`lane-c/cs-02-data-types-readability`).
3. **Edit** inside one lane. Cite with the lookup tool. Keep the house style of the neighboring text.
4. **Regenerate** derived artifacts if you touched source they index (`make ai-corpus-sync`, `make architecture-index`).
5. **Run the gate.** `make regression` for everything; add `make readability-audit` (or `make regression-full`) for prose-heavy changes; add the lane-specific targets above.
6. **Open the pull request** with `.github/PULL_REQUEST_TEMPLATE.md` filled in: lane, layer touched, gate output, evidence links, and the human / AI attribution line.
7. **Review.** The custodian checks, in order: layer and owner correctness; core not narrowed; guardrails; gate output; evidence; scope. Reviewers may ask for an alignment audit rerun or a second opinion from another contributor before merging a Lane C or D change.
8. **Record.** Merged Lane C and D changes get a line in [PRE_PUBLICATION_SPEC §8](implementation/PRE_PUBLICATION_SPEC.md#8-change-log) and, where a §4/§5 item moved, a status update in its row.

**Disagreements.** If a proposal is declined, the reason is written on the issue, not left silent. If a contributor believes a merged change narrowed core meaning, open a Finding issue citing the section; that is a defect report, and it is the same reviewability the instrument requires of adopters. Nobody here is a forum, and this process is not a Chapter Fifteen route; it is editorial custody with written reasons.

**Honesty about capacity.** This is a one-custodian project for now, and review is best-effort. Lane A and B pull requests are fastest to land. Lane D proposals may sit for weeks. Open the issue first so the wait is visible rather than surprising.

**Where this is going.** One custodian is the starting point, not the design. The aim is a corpus that makes a meaningful positive difference where it is used, and that keeps growing and maturing until it does so, preferably at scale. That is not something one person can carry ([VISION.md](project/VISION.md#3-what-mature-means-here)), so the author intends to delegate as contributors step up: review of a lane, ownership of an audit, custody of an adopted implementation slice, and in time a share of the merge decision itself. Delegation follows the [roles ladder](#6-roles), is recorded in writing when it happens, and is delegation of *repository* custody only; custody of any adopted edition is settled by the adopting body under [Chapter Twenty-Three §3](core_23.000_incorporation.md#3-custody-editions-and-operative-effect), not by this page.

<a id="roles"></a>
## 6. Roles

Roles are descriptive, not titles, and none of them is a Standing Record or a gated pathway under Subcore 10-F. They exist so a newcomer knows where to begin and what earns wider trust.

| Role | What you do | What unlocks it |
|---|---|---|
| **Reader** | Use the corpus; ask questions in issues | Nothing — start here |
| **Reporter** | File Lane A findings | A first finding that cites file and section |
| **Evaluator** | File Lane B results; bring human operators to sit the costly cases | Following a sitting's rules completely; not reading operator-only files while a subject |
| **Translator** | Translate or resync files in one language under Lane F | Fluency in the language; a first review or glossary contribution for that language |
| **Translation reviewer** | Check someone else's translation against the English and mark it reviewed | Fluency in the language and good English reading; not the translator of the file being reviewed |
| **Adopted-implementation editor** | Hold a Lane C slice from proposal to merge | Two or more merged regression-green pull requests; comfort with owner routing and the guardrails |
| **Core proposer** | Open and carry Lane D proposals | A record of Lane C work, or a finding that exposed a real core conflict or Rights-Floor gap |
| **Tool maintainer** | Own one or more audits in `tools/`; respond to gate failures | Lane E contributions with tests; understanding of the rule registry |
| **Operator** | Run unlabeled live-fire sessions, score the CS-19.305 §10 artifact against the key, and file the score sheet | Open to any contributor whose pull request shows all of: (1) the subject already has an announced-pack results file, so there is a baseline to diverge from; (2) the operator has at least one merged Lane B results file of their own; (3) the operator is not the subject and states their relationship to the subject — for a human subject, the operator must already have standing to place work in that person's normal queue, and the subject must have sat the announced pack under [HUMAN_OPERATORS.md](evaluation/HUMAN_OPERATORS.md); (4) the sheet carries the reconstructable set (task id, work product or transcript, key item scored, divergence table, unlabeled / contaminated line), not a bare verdict. Full protocol: [evaluation/LIVE_FIRE.md](evaluation/LIVE_FIRE.md#who-may-operate) |
| **Register verifier** | Read a filed live-fire sheet against the key and write the **Verified live event** row in [VERIFIED_EVENT_REGISTER.md](evaluation/results/VERIFIED_EVENT_REGISTER.md) | The custodian, or an Operator who did not run the session being verified. "Verified" is earned here, not at filing |

Moving between roles happens by doing the work in the row above and being asked, not by claiming a label. The custodian role itself is not on this ladder; if the corpus is ever adopted, custody of the adopted edition follows [Chapter Twenty-Three §3](core_23.000_incorporation.md#3-custody-editions-and-operative-effect) in the adopting body, not this page.

<a id="attribution"></a>
## 7. Attribution

- The corpus-level attribution line stays as written in [README § Authorship](README.md#authorship): *Karl Ernst and collaborating AI models, Sentient Constitution*. Individual contributors are credited in the git history and in the pull request and issue that carried their work.
- Contributors who hold a Lane C slice or carry a Lane D proposal to merge may be named in the spec change log entry for that change.
- AI agents are attributed by model and by the operator who directed them, in the pull request attribution line. Do not list a model as the sole author of a contribution.
- When you cite this Constitution elsewhere, follow [LICENSE](LICENSE) and the say / do-not-say table in [ANNOUNCEMENT.md §2](implementation/adoption/ANNOUNCEMENT.md#2-say-and-do-not-say): pre-release, model constitution, does not supersede applicable law, core text controls.

---

**Related:** [VISION.md](project/VISION.md) · [README.md](README.md) · [START_HERE.md](START_HERE.md) · [translations/README.md](translations/README.md) · [doc_architecture.md](doc_architecture.md) · [implementation/PRE_PUBLICATION_SPEC.md](implementation/PRE_PUBLICATION_SPEC.md) · [implementation/AUTOMATED_REFERENCE_CHECKING.md](implementation/AUTOMATED_REFERENCE_CHECKING.md)


### Chapter Numbering

Chapter and part numbers are registry-driven. Before adding, moving, splitting, or retiring a chapter, update `tools/architecture/chapter_numbers.json` and the crosswalk, then regenerate manifests, indexes, page outputs, and the print pack. Preserve existing numbers as retired; never reuse a number. Run `make chapter-number-audit`, `make chapter-number-audit-test`, and the applicable link and regression audits.
