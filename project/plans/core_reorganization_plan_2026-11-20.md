<!--
DRAFT — not corpus. Working plan under project/plans/ (AGENTS.md: drafts and WIP under project/).
-->

# Core reorganization plan

**Date:** 2026-11-20, revised the same day after the custodian's second and third rounds.

**Asked for by:** the custodian. The first round said: "if you agree, please begin a plan … Please evaluate". The second round said:

> "We're going to be doing a massive renumbering anyway. Now is the time to split chapters. As far as the corpus not being binding, there are several relatively easy fixes for that. Two are: we make the corpus binding, or we come up with a new category of file, like 'sub-core' that is still binding like the core, but outside of the core files. We want the core files to be relatively accessible to sentients. … chunking it down will help readers process it."

The third round settled the open decisions:

> "E subcore is clearer to average readers than schedule … F Chapter one stays one chapter. My intent was to put a list of the independent institutions in the core in the new chapter on them, and then have each institution's file in the subcore so we don't drown readers in that detail. B I think we split the preamble after section 3. That way the rest becomes an overview and an ownership guide."

**Goal.** Make the core something a sentient can actually read, while every guarantee stays as binding and as hard to change as it is now.

**What this plan covers:**

- a new binding tier of files outside the core;
- one renumbering, done now, that also splits:
  - Chapter Eight §11 *Independent Bodies* into its own chapter;
  - the Preamble into two chapters;
  - the five public offices, listed in the Independent Bodies chapter, with each office's full text in the subcore;
- forum intake and the pipeline detail, moved out of the core;
- leaner office texts;
- the standard section 2 (*Why … Exists* with a *Grounded in:* list) in every chapter, brought in during the renumbering so section numbers shift only once.

**Status (2026-11-20, 823rd move).** Steps 1 to 4 are done: the subcore tier exists; the Preamble is split (Chapter One, *Constitutional Map*); Chapter Seven, *Independent Bodies*, exists; old Chapters Two to Four are Subcore 3-A to 3-C of Chapter Three; every chapter has its §2; and the core is renumbered from thirty-one chapters to thirty. Chapter numbers in this plan are the numbers before that move (old to new: 1 to 2; 2, 3 and 4 to Subcore 3-A, 3-B and 3-C; 5 to 8 down by two; 9 to 31 down by one; Map is 1; Independent Bodies is 7). Two departures from the plan: the office texts are not yet listed in Chapter Seven or put in the subcore, because they wait for the custodian's review; and old section anchors were not kept, under the pre-release rule NAV-PRE-RELEASE-FRAGMENT-01 (links inside the corpus were retargeted instead). Next: steps 4a and 5.

---

## 1. Where things stand

| Layer | Files | Words | Binding |
|---|---|---|---|
| Core | 53 `core_*` files | about 556,000 | binds every adopter. It changes only by amendment under Chapter Thirty. |
| Corpus | 85 files in four corpora | about 284,000 | binds only as adopted. Chapter Thirty-One makes each corpus file "binding **only as adopted** through a recorded adoption chain", pinned by edition. |

The core is far too long to read. The six band files of Chapter Five alone hold about 170,000 words, almost a third of the core, and the pipeline chapters (Nine to Twenty-Four) hold about 150,000 more.

## 2. The two fixes the custodian named

### Option 1: make the whole corpus binding

**For:**

- one change to Chapter Thirty-One and the Chapter Five *Corpus* entry;
- no new kind of file.

**Against:**

- **It freezes what should flex.** Much of the corpus is meant to vary between adopters by scale and setting: staffing patterns, forms, worked examples, record templates, sharing arrangements. Making it all binding everywhere would put every form field under the heightened amendment review of Chapter Thirty. A small adopter could not adapt any of it.
- **It turns illustrations into law.** The corpus mixes requirements with vignettes, worked examples, and reference methods, which were never written to bind.
- **It does not separate guarantees from procedure.** A reader still could not tell which corpus sentences protect them.

### Option 2: a new binding tier outside the core (adopted)

Add a tier with the same force as the core, kept in separate files, called the **subcore** (decision E: the custodian chose *subcore* over *Schedules* as clearer to most readers). Each subcore file sits at the repository root beside the core, named `subcore_<chapter>.<nnn>_<slug>.md`, so it sorts next to its chapter and the tooling can find it the way it finds `core_*` files.

The rules for the tier:

- **Same force.** A subcore file is part of the Constitution. It binds every adopter, as the core does, without separate incorporation.
- **Same amendment route.** A subcore file changes only by amendment under Chapter Thirty, with the same heightened review for rights-affecting changes.
- **Attached to a chapter.** Each subcore file belongs to one core chapter and is named for it (for example, *Subcore 10-E: Measurement Procedure*). The chapter lists its subcore files.
- **Core states, subcore details.** The core states every guarantee in plain words, at least in one line. The subcore gives the full rule and procedure. A subcore file may not narrow its chapter. Where the two seem to differ, the reading more protective of the affected sentient controls, and the gap is a drafting defect to fix.
- **The corpus stays as it is.** It remains adopter-shaped implementation that binds as adopted, for what may properly vary between adopters.

That gives three tiers, and a three-way placement test for every sentence:

| Tier | What goes there |
|---|---|
| **Core** | Purpose, plain-terms explanation, and one line for every guarantee: rights, who decides and who can contest, floors and bounds, bars, and consequences. It is written to be read. |
| **Subcore** | The full text of guarantees and procedure that must be the same for every adopter: detailed tests, sequences, seat placements, record contents, and tables the core cites. It is written to be relied on. |
| **Corpus** | Implementation that may properly differ between adopters: staffing, forms, templates, sharing arrangements, worked examples, and reference methods. It is written to be adopted. |

**What the tier needs before any content moves:**

- the [Chapter Five *Corpus*](../../definitions/corpus_and_authority.md#defi13-corpus) entry and the *Corpus and Authority Stack* definitions;
- [Preamble §9](../../core_01.000_constitutional_map.md#11-adopted-implementation-corpus), the owner register, and the [Chapter Twenty-Four §4.1](../../core_23.000_expansion_supremacy.md#51-internal-hierarchy-for-adopters) hierarchy;
- Chapter Thirty (amendment covers the subcore);
- Chapter Thirty-One (the subcore needs no separate incorporation);
- `README.md`;
- the audit tooling: every audit that scans "binding text" must scan `subcore_*` files too, and the chapter-number tooling must know them.

## 3. Renumbering now: agree

One renumbering is cheaper than two. We can do it now, splitting what needs splitting, and placing the five office chapters in the same pass. The renumbering is mechanical but large:

- every chapter cite and anchor;
- `tools/architecture/chapter_numbers.json`, which already records an `old_id` for earlier renumberings;
- file names, owner registers, and the AI corpus indexes.

The translations are paused, so they will be re-synced later rather than edited now.

**New outline (decisions F and B; numbers illustrative until the renumbering pass):**

| New | Content | From |
|---|---|---|
| Preamble | What the Constitution is for: *What Systems Reward*, *The Model*, *Measurements Overview*, *Governance and Stewardship* (about 2,850 words) | Preamble opening and §1–§3 |
| 1 | **Constitutional Map**: an overview and ownership guide: principles, definitions and rights; charters and separation of duties; the pipelines; process ownership and the owner register; change and incorporation; the three tiers (about 4,500 words) | Preamble §4–§9 |
| 2 | Values and principles (Chapter One stays one chapter, in its five files) | Chapter One |
| 3 | **Definitions**, with a short core section *How Definitions and Proof Work*; the full text of Chapters Two to Four becomes three subcore files attached to this chapter | Chapters Two to Five |
| … | Rights, charters | Chapters Six and Seven |
| … | Functional independence and separation of duties | Chapter Eight §1–§10 |
| … | **Independent Bodies**: the general rules for every body, and a list of the bodies the Constitution creates, with each one's purpose and a one-line statement of each guarantee it gives sentients | Chapter Eight §11, and the office drafts |
| … | Pipeline chapters, each shortened, with subcore files | Chapters Nine to Twenty-Five |
| … | Enforcement, special enforcement, governance | Chapters Twenty-Six to Twenty-Eight |
| … | Non-regression, amendment, supremacy, incorporation | Chapters Twenty-Nine to Thirty-One |

**How the offices are placed (decision F).** The five office drafts (Finance, Information, Monetary, Debt, Bank Supervision; about 21,000 words together) do not become core chapters. Each becomes one subcore file attached to the Independent Bodies chapter, for example *Subcore IB-M: Public Monetary Office*. The chapter's list gives each office a short entry (purpose, who it answers to, and one line for each guarantee that protects sentients directly), so a reader learns what each office promises without reading its operating rules. Examples of such one-line guarantees:

- Monetary: no direct financing of government; cash stays available; a digital currency keeps payments private.
- Debt: every public obligation is published, including guarantees; debt already lawfully issued is paid first; a procedural limit never causes a missed payment.
- Bank Supervision: protected deposits are paid within a set time; owners and creditors bear losses before public money does.
- Information: published findings carry a stated confidence rung.
- Finance: funding floors, and how shortfalls are shared.

The list also says how a body is added: a body the Constitution requires of every adopter is added by amendment, with its file in the subcore; a body an adopter creates on its own follows the chapter's general rules and lives in the corpus.

The general rules now in Chapter Eight §11 are about 2,770 words. They stay whole in the new chapter, since every body relies on them and they are short enough to read.

**How the Preamble splits (decision B).** The Preamble keeps its opening and §1–§3; §4–§9 become the *Constitutional Map*. One adjustment I recommend: move §3.2 *Key Governance Processes* into the Map beside §6 *Key Practical Process Pipelines*, because it lists the same pipelines; §3.1 (measurements in governance) and §3.3 (governance layers) stay in the Preamble. About 7,700 links point into the Preamble; the renumbering pass rewrites the ones whose sections move.

**Chapters Two to Four into the subcore (custodian, 2026-11-20: "I'm not sure the average reader is going to care about chapters 2, 3, or 4, so I think they're strong candidates for the subcore").** Agreed. They are about 9,500 words of method: how a definition is built, when a definition is failed or evaded, and how compliance is proved. Readers rely on them without needing to read them. Because a subcore file belongs to one chapter, they attach to the Definitions chapter, which they already serve, as *Subcore 3-A: Definition Structure*, *Subcore 3-B: Definition Integrity*, and *Subcore 3-C: Burden of Proof, Traceability, and Verification* (letters final at the renumbering). The Definitions chapter gains a short core section, *How Definitions and Proof Work*, with one line for each guarantee they carry:

- every definition says what a term is, how it is measured and assessed, and what must hold, and all four must be met for the system as it really runs;
- meeting a definition's words while defeating its purpose, by narrowing it where it applies or splitting a harm into pieces, is failing it;
- whoever claims compliance must prove it, and the proof must be traceable and checkable by others, even where security limits how or when it is shown.

The burden-of-proof line is the one most readers need, so the *Constitutional Map* repeats it in its overview. This removes three chapters from the reading path and shortens the renumbering, since the chapter count drops by three. The §2 drafts for Chapters Two to Four in [SECTION_2_DRAFTS_2026-11-20_APPLIED_2026-11-23.md](../../archive/SECTION_2_DRAFTS_2026-11-20_APPLIED_2026-11-23.md) become the opening of that core section instead.

## 4. What moves into subcore files (after the renumbering)

These are listed in order of reading benefit:

1. **Chapter Five definitions bands (about 170,000 words).** This is the biggest win. The core keeps no short entries for definitions (custodian, 2026-11-20: one-line summaries set "a precedent for dumbing down definitions, which rules lawyers would try to exploit"). Terms are listed by name in the alphabetical directory, and Chapter Three closes with two complete definitions as examples (§7), kept identical to their canonical homes by `make ch3-worked-examples-check`. The full entry, with its Trace, tests, and distinctions, moves to a definitions subcore file. Most links point at the short entry's anchor and keep working.
2. **Pipeline chapters (Nine to Twenty-Four).** Each chapter keeps its purpose, plain terms, a one-line statement of each guarantee, the seats, the outcomes, contest routes, and time bounds, plus a list of its subcore files. Detailed tests and sequences go to the chapter's subcore files; procedure that may vary goes to the corpus. One chapter per move, smallest first (Chapter Eighteen). Standing and violations (Chapters Fifteen, Sixteen, and Nineteen) come last.
3. **Forum intake.** Chapter Twenty-Three keeps the right to file, the primary-stakes test, good-faith characterization, the time bounds, and the routing asymmetry. The triage desk's steps, the routing sequence, the default venue table, and the special routing rules move to a Chapter Twenty-Three subcore file. They become subcore text, not corpus text, because the venue table decides who hears a case and must not vary between adopters.
4. **Independent Bodies.** The general rules stay whole; the office texts go to the subcore when the chapter is created (step 3).
5. **Corpus content promoted to the subcore** (sweep of all 77 corpus files, custodian's choice 2026-11-20: "Items 1-4"). These are constitutional taxonomies that the core relies on but that live only in the corpus. Each move leaves the procedures in the corpus.
   - **System classes → Subcore 8-A.** [CS-8.310](../../subcore_08.010_system_classification.md) §§8–13 (Class A/B/C/L/P) and [CS-8.305](../../corpus_systems/cs_08.305_system_classification_machinery.md) §§2–6 (dimensions, criticality factors, Dep-A–P dependency types, boundaries, domain taxonomy). About 115 links from 18 core files. CS-8.305 §7 (classification governance and challenge) stays in the corpus.
   - **Stewardship criticality levels → Subcore 8-A.** [CS-21.305](../../corpus_systems/cs_20.305_critical_system_stewardship.md) §§2–3 (classification as steward; CSS-A/B/C). The steward obligations in §§4–20 stay in the corpus.
   - **Data types → Subcore 4-A.** [CS-4.310](../../subcore_04.070_data_types.md) §9 (Types E, G, O, H, I, N, S, Y, W, U, T; shared works; commercial grants) and [CS-4.305](../../corpus_systems/cs_04.305_information_types_and_handling.md) §§1–7 (determination, anti-circumvention, access-posture bands, separation and attribution, Type O baseline). About 160 links from 20 core files. CS-4.305 §8 (System Data Types Record governance) stays in the corpus.
   - **Functional separation lanes → a Chapter Six subcore file.** The lane categories in [CJS-3.125](../../corpus_joint_structure/cjs_03.125_accountability_operations.md) §11, which Chapter Six relies on.
   - **Not promoted:** the oDef library (CJS-3.105–3.140) stays in the CJS as the operational layer. Illustrations and vignettes (CS-8.320, CJS-14.105), forum operations, lifecycle, funding, adoption transition, and the domain institution files stay in the corpus. The CI-21.205 §§2 and 6 role criteria and Seat Catalog go with the office texts (step 5).

**Guarantee check for every move.** Before and after each move, list each guarantee sentence and confirm that it is either still in the core or stated there in one line, with the full text in a subcore file. Record the list in the move log.

## 5. Office texts

Each office's subcore file shrinks to:

- a short *Designation* section with only what is special to that office; and
- the office's own substance.

Do it as each office text moves into the subcore, so it points at the Independent Bodies chapter's anchors.

## 6. Section 2 in every chapter

Added at the custodian's request (2026-11-20: "the section 2 TODO … should be part of our plan"). It closes the two `TODO.md` items on section 2 (the 499th-move standard and the 2026-11-18 structured section 2) and CHAPTER-S2-WHY-01.

**The standard.** §1 *Purpose, Role, and Scope*; §2 *Why [subject] Exists*, which explains the problem the chapter answers and ends with a bulleted **Grounded in:** list (Chapter One principles, then Chapter Six Articles, one link per line, taken from the upstream part of the Trace widget); the chapter's work starts at §3.

**Where the core stands (chapter lead files).**

- **Have a *why* §2, need only the Grounded in list:** Chapters Five, Six, Eight, Nine, Twelve, Twenty-Six, and Twenty-Seven (seven chapters).
- **Need a new §2:** the other twenty-four chapters, now twenty, since Chapter One is exempt and Chapters Two to Four move to the subcore. In most of them today's §2 is working text, so a new §2 pushes every later section down by one.

**Why it belongs in the renumbering.** Inserting a new §2 renumbers every later section of the chapter, and every cite to those sections across the corpus. Doing it inside the renumbering pass means each cite is rewritten once. Doing it afterward would mean a second large cite rewrite.

**How it runs.**

1. **Draft first (step 3a; drafted 2026-11-20 in [SECTION_2_DRAFTS_2026-11-20_APPLIED_2026-11-23.md](../../archive/SECTION_2_DRAFTS_2026-11-20_APPLIED_2026-11-23.md), which proposes exempting Chapter One, leaving twenty-three).** Draft the twenty-four new §2 sections and the seven Grounded in lists in one working file under `project/plans/`, for the custodian's review before anything is inserted. Each §2 is short, written to be read, and draws its *why* from the chapter's existing §1, plain-terms lines, and Trace widget.
2. **New chapters are born with it.** The *Constitutional Map* and *Independent Bodies* chapters get their §2 in step 3. The Preamble is not a chapter and keeps its own shape.
3. **Insert in the renumbering pass (step 4)**, with the old section anchors kept so links outside the corpus still land.
4. **Audit after the pass.** Add the CHAPTER-S2-WHY audit (the *why* heading and the bulleted Grounded in list in every core chapter lead file) once every chapter passes, so later moves cannot regress.
5. **Subcore files** each carry a §2 *why* of their own (custodian, 2026-11-20: "All subcore files."), drafted for review in [SUBCORE_SECTION_2_DRAFTS_2026-11-20_APPLIED_2026-11-23.md](../../archive/SUBCORE_SECTION_2_DRAFTS_2026-11-20_APPLIED_2026-11-23.md) and inserted in the same renumbering pass. **Corpus files** continue the section 2 pass already under way on the Mac (26 of 85 corpus files have a Grounded in list), with the audit extended to them when that pass finishes.

## Proposed order

| Step | Work | Size | Depends on |
|---|---|---|---|
| 1 | Write the three-tier placement test into `doc_architecture.md` | small | none |
| 2 | Create the subcore tier: amend Chapters Five, Thirty, Thirty-One, Thirty-One, the Preamble, and the README, and extend the tooling | medium | step 1 |
| 3 | Split the chapters (the Preamble and Constitutional Map, and Independent Bodies) and put the office texts in the subcore | medium | step 2 |
| 3a | Draft every chapter's new §2 and Grounded in list for review | medium | none (runs beside steps 1–3) |
| 4 | One renumbering pass, inserting the reviewed §2 sections | large | steps 3 and 3a |
| 4a | Section 2 audit (CHAPTER-S2-WHY; done 2026-11-20, 833rd move: chapter lead files and subcore files) | small | step 4 |
| 5 | Lean office texts | small | step 4 |
| 6 | Forum intake to a Chapter Twenty-Three subcore file (pilot; done 2026-11-20, 834th move: Subcore 16-A, attached to Chapter Twenty-Two after the renumbering) | medium | steps 2 and 4 |
| 7 | Definitions bands to a definitions subcore (done 2026-11-20, 824th and 827th moves: Subcores 3-D to 3-O, files 03.040 to 03.095) | large | step 6 reviewed |
| 8 | Pipeline chapters, one at a time | large | step 6 reviewed |
| 9 | Corpus content promoted to the subcore (section 4, item 5; done 2026-11-20: Subcores 8-A, 4-A, and 6-A, 828th to 830th moves) | large | step 7 pilot reviewed |

Each step is its own move, with preflight and the full audit, and an archive and merge at the custodian's call. Steps 3 and 4 run back to back in one session, with `work` held, because a half-renumbered tree breaks every cite.

## Decisions

All settled by the custodian on 2026-11-20:

- **A and C** (second round): split into new chapters now; shorten each chapter, with the detail in the subcore.
- **E**: Option 2, named *subcore*.
- **F**: Chapter One stays one chapter. The public offices are listed in the Independent Bodies chapter, each with its full text in the subcore.
- **B**: the Preamble splits after §3; the rest becomes the *Constitutional Map*, and §3.2 moves into the Map beside §6 (custodian, 2026-11-20: "Everything you just said is good").
- **Section 2**: part of this plan (section 6 above).
- **Chapters Two to Four**: subcore files of the Definitions chapter, with a short core section stating their guarantees (section 3 above).
