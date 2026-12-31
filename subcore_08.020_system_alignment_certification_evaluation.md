# SUBCORE 8-B: SYSTEM ALIGNMENT CERTIFICATION — EVALUATION
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution** and is **binding only together** with the rest of the core, read as one text. It contains **Subcore 8-B** (**§1–§6**): certification purpose, the process overview, and the first two phases of the process, **Frame** (system class) and **Evaluate**. Whole-system evaluation runs in three sub-phases. Always-applicable evaluations, including data types and handling, live in **§4**. Evaluations that apply where implicated live in **§5**, and Rights-Floor and domain evaluations that apply where triggered live in **§6**. The worked **Class A / B / C illustrations** (the system class profiles and the walkthroughs for §4.4 and §6.1–§6.6) live in [CS-8.320](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations) (*System alignment certification illustrations*) in the systems family, not in this subcore. That includes each one's **Reading across system classes** paragraph, and each names the Subcore 8-B section it illustrates. The binding system-class-scaling and escalation rules those paragraphs illustrate stay in this file. They are system class scaling, including participation and proportionality, in §3.2; data-handling scaling in §4.4; and the **System class scaling and escalation** paragraph in each of §6.1–§6.6. The three chapters of system alignment certification are listed in the table below.
>
> **System alignment certification across three chapters.** System alignment certification is stated in Chapter Eight (*System Alignment Certification*) and its attached subcore files, each with its own §1 Purpose, Role, and Scope. Subcore 8-B, this file, opens the sequence; there is no separate index file. The worked illustrations are not part of these chapters; they are in [CS-8.320](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations) (*System alignment certification illustrations*).
>
> | Chapter | File | Owns |
> |------|------|------|
> | **Subcore 8-B — Evaluation** | [Subcore 8-B — `subcore_08.020_system_alignment_certification_evaluation.md`](subcore_08.020_system_alignment_certification_evaluation.md) | §1–§6: purpose and process overview (with a chart of the whole certification process in its six phases), **Phase I Frame** (system class, how system class scales every evaluation, and pilot certification) and **Phase II Evaluate** (whole-system evaluation in three sub-phases: **IIa** always, in §4, including chartered scope versus functional boundaries, data types and handling, and the duties for the system's class; **IIb** where implicated, in §5; and **IIc** where triggered, the Rights-Floor and domain evaluations, in §6) |
> | **Subcore 8-D — Forum process and outcomes** | [Subcore 8-D — `subcore_08.040_system_alignment_certification_forum_process_outcomes.md`](subcore_08.040_system_alignment_certification_forum_process_outcomes.md) | §3–§4: **Phase III Review** (forum roles, supervisory sequence, and the contestability chain) and **Phase IV Decide** (certification outcomes, including the go-live gate) |
> | **Subcore 8-F — Record, recertification, and standing** | [Subcore 8-F — `subcore_08.060_system_alignment_certification_records_recertification.md`](subcore_08.060_system_alignment_certification_records_recertification.md) | §3–§6: **Phase V Record** (the System Certification Record and its integrity, including governing [System Charter](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) fields) and **Phase VI Operate** (recertification and reopening; the challenge path; the standing bridge) |
>
> **How the two certifications relate.** System Alignment Certification ([Chapter Eight System Alignment Certification](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) and this subcore) is the certification of a System. Institutional alignment certification ([Subcore 9-B](subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation)) is the certification of an Institution, which may run Systems or none. [Chapter Nine Institutional Alignment Certification](core_09.000_institutional_alignment_certification_evaluation.md#chapter-nine-institutional-alignment-certification) cites each System's System Certification Record by link and does not redo it; [Subcore 9-B §1](subcore_09.020_institutional_alignment_certification_evaluation.md#1-purpose-role-and-scope) states the relation and [Subcore 9-B §2.2](subcore_09.020_institutional_alignment_certification_evaluation.md#22-no-permission-and-no-gate-on-forming-or-running) states that it is not a license. Its sections carry the same numbers as this subcore's, under parallel titles.
>
> - **Constitutional owner (joint with Chapters Nine (*Institutional Alignment Certification*) and Ten (*Standing Assessment*)):** This Subcore owns forum-supervised **system alignment certification and related System Certification Records**. Evaluation domains live in Subcore 8-B, and forum process, supervisory sequence, and certification outcomes with the go-live gate live in Subcore 8-D. Subcore 8-F owns System Certification Record duties, the challenge path, recertification and reopening, and the verified-input bridge to Chapter Ten (*Standing Assessment*) standing. Under the **oversight** Tetrad leg, SAC is one especially large, high-stakes audit process among others. Auditing floors remain at **Article XVIII** (*Audit, Transparency, and Independent Verification*) and Chapter Three (*Foundational Definitions*) [Auditability](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability).
> - **Verification substrate owner:** [Burden of Proof, Traceability, and Verification](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) (within Subcores 3-A to 3-C) owns burden allocation, compliance evidence, definition traceability, observability, and security-constrained verification. Subcore 8-B **applies** that discipline to System Certification Records; it does **not** restate Subcore 3-C sections **1** through **6**.
> - **Auditing home (not relocated here):** **Article XVIII** (*Audit, Transparency, and Independent Verification*), **Def.O1** (*Transparency, Auditability, and Verification*), and **CJS-3.110 §3 and CJS-3.115 §3** (*Audit process home*)–**CJS-3.110 §5** own auditing floors and operational terms. Subcore 8-B runs one especially large SAC audit process that must satisfy those floors; it does not own all auditing.
> - **System classification owner:** [Subcore 8-A System Classification](subcore_08.010_system_classification.md#subcore-8-a-system-classification), attached to [Chapter Eight System Alignment Certification](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification), owns the classification dimensions and factors, the dependency types, the impact classes with their scaled duties, and the steward levels that §3 applies.
> - **Implementation owner:** system-class handling, CS-4.345 (*System lifecycle*), and forum-process detail in designated implementation files must remain consistent with Subcore 8-B and may be stricter where the corpus already provides a [Fullest Protective Effect](z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) rule.
> - **Anti-relocation rule:** Subcore 8-B does not restate Chapter Three (*Foundational Definitions*) canonical definitions, Subcore 3-B anti-evasion discipline (see [Subcore 8-F §4.4](subcore_08.060_system_alignment_certification_records_recertification.md#44-non-evasion)), Subcore 10-D contribution or standing measurement, or Subcore 10-F standing effects. **[Subcore 8-F §6](subcore_08.060_system_alignment_certification_records_recertification.md#6-relationship-to-standing)** states the standing bridge.
>
> **Upstream:** Chapter Three (*Foundational Definitions*) definitions; Subcores 3-A to 3-C record, verification, burden, and traceability of definitions to results; and [Chapter Six Functional Independence and Separation of Duties](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties), whose separation-of-duties requirement governs every materially binding certification act.
> **Downstream:** [Subcore 8-D System Alignment Certification — Forum Process and Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#subcore-8-d-system-alignment-certification--forum-process-and-outcomes) (*forum process and outcomes*) and [Subcore 8-F System Alignment Certification — Records, Recertification, Challenge, and Standing](subcore_08.060_system_alignment_certification_records_recertification.md#subcore-8-f-system-alignment-certification--records-recertification-challenge-and-standing) (*record, recertification, and standing bridge*); Chapter Ten Standing Records and verified inputs; Chapter Fifteen (*Standards, Routing, and Forum Cases*) standing effects; Chapter Fifteen (*Standards, Routing, and Forum Cases*) forum supervision and system alignment certification pathways.

</details>

<br>

Subcore 8-B is the constitutional owner of **system alignment certification evaluation**.

<a id="1-purpose-role-and-scope"></a>

### 1. Purpose, Role, and Scope

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - **Constitutional map and authority:**
    - [Chapter One (*Constitutional Map*) — constitutional owner register](core_01.000_constitutional_map.md#6-principles-definitions-and-rights) (1.000) and
    - [Authority Stack and Internal Hierarchy](z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#defi11-authority-stack-and-internal-hierarchy);
  - **Defined terms:**
    - [material stake](core_00.000_preamble.md#material-stake);
    - [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) and [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness) (Chapter Three (*Foundational Definitions*));
    - Participation measurement family (*voice, access, and contest paths*);
  - **Core chapters:**
    - [Chapter Two §15 Stewardship in Depth](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth) (2.040 §15);
    - [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions) (3.000) (*canonical definitions*);
    - [Chapter Six §3 Four-Seat Constitutional Requirement](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3);
  - **Certification terms:**
    - [System Alignment Certification](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) (Chapter Three (*Foundational Definitions*) canonical term; non-operative shorthand **SAC**);
    - [System Certification Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) (Chapter Three (*Foundational Definitions*) meaning).
- Downstream:
  - **In this file:**
    - **System class evaluation and the System Certification Record:**
      - [§3](#3-system-class-evaluation) (*system class evaluation*);
      - [Subcore 8-F §5](subcore_08.060_system_alignment_certification_records_recertification.md#5-challenging-a-certification) (S8-F §5) (*challenging a certification*); and
    - **Illustrations:**
      - **Sections 2 to 6:**
        - [CS-8.320 §2](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-2-illustrative-system-class-profiles) (*Illustrative System Class Profiles*);
        - [CS-8.320 §4](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-4-illustrative-whole-system-application-by-system-class) (*Illustrative Whole-System Application by System Class*);
        - [CS-8.320 §5](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-5-illustrative-data-handling-application-by-system-class) (*Illustrative Data-Handling Application by System Class*);
        - [CS-8.320 §6](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-6-illustrative-ecological-footprint-application-by-system-class) (*Illustrative Ecological-Footprint Application by System Class*);
      - **Sections 7 to 9:**
        - [CS-8.320 §7](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-7-illustrative-educational-capability-application-by-system-class) (*Illustrative Educational-Capability Application by System Class*);
        - [CS-8.320 §8](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-8-illustrative-cross-system-support-application-by-system-class) (*Illustrative Cross-System Support Application by System Class*);
        - [CS-8.320 §9](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-9-illustrative-nondiscrimination-application-by-system-class) (*Illustrative Nondiscrimination Application by System Class*);
      - **Sections 10 and 11:**
        - [CS-8.320 §10](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-10-illustrative-accessibility-application-by-system-class) (*Illustrative Accessibility Application by System Class*);
        - [CS-8.320 §11](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-11-illustrative-trustworthiness-application-by-system-class) (*Illustrative Trustworthiness Application by System Class*);
    - **Evaluations in this file:**
      - [§4](#4-whole-system-certification-evaluation) (*whole-system certification evaluation factors*);
      - [§4.4](#44-data-types-and-handling-evaluation) through
      - [§6.7](#67-material-stewardship-and-durable-use-evaluation) (*domain evaluations*);
  - **Elsewhere:**
    - **Forum and records:**
      - **Forum:**
        - [Subcore 8-D §3](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#3-forum-process) (S8-D §3) (*supervisory sequence and contestability chain*);
        - [Subcore 8-D §3.1](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#31-forum-supervision-and-component-roles) (S8-D §3.1) (*forum component roles*);
      - **Records:**
        - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*System Certification Record contents*);
        - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity requirements*);
      - **Outcomes and recertification:**
        - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*certification outcomes*);
        - [Subcore 8-F §6](subcore_08.060_system_alignment_certification_records_recertification.md#6-relationship-to-standing) (S8-F §6) (*Standing-Record bridge*);
    - **Standing and forum routing:**
      - [Subcore 10-B Standing Records — Question 1, What Happened](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) (S10-B) (*Standing Records and verified-input gate*);
      - [Subcore 10-F Standing Integration — Question 3, What Follows?](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*standing effects and integration*);
      - [Chapter Fifteen](core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) (*forum supervision, certification, alignment certification, and review*).
- Read with:
  - **Systems corpus:**
    - **[CS-8.305](z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and [Subcore 8-A — System Classification](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, **[Subcore 4-A — Data Types](subcore_04.010_data_types.md#subcore-4-a-data-types) and [CS-4.305](z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)**, and
    - **CS-4.345** (*System lifecycle*);
  - **Forum corpus:**
    - **CF-15.415** (*Routing operations, transfer, questions for ruling, and representative treatment*);
    - **CF-15.425** (*Integrity safeguards, anti-capture operations, and anti-self-judging support*);
    - **Article XVIII** (*Audit, Transparency, and Independent Verification*);
  - **Auditing and verification:**
    - [Auditability](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) (*auditing floors — SAC is one especially large audit process under oversight, not the sole auditing home*);
    - **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*) through **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*);
    - **CJS-3.115 §3** (*Audit process home*).

</details>

<br>

*In plain terms: When a system really matters to sentients' lives, certification has to be **proportionate** — as demanding as the system's real impact, dependency, and risk require, not a one-size-fits-all checklist or a rubber stamp. It also has to be **participatory** — affected sentients and communities must be able to see what was reviewed, understand what was decided, and challenge it when something is wrong. Forums review evidence, write it down in a System Certification Record, and require recertification on a schedule that matches how risky the system is. Classes A, B, and C get the full process and Class L a lighter one. Class P is encouraged to use it, and must once it is reclassified to Class L or higher (that is, its effects reach beyond a private unit) or its operator claims constitutional compliance.*

**Purpose:** Subcore 8-B says how a system's alignment is evaluated for certification. The evaluation has to be proportionate, as demanding as the system's impact, dependency, and risk require, and open to the sentients and communities it affects. The system is first classified honestly, and the evaluations that apply to it are then carried out.

**Role:** Subcore 8-B is the evaluation file of system alignment certification. Where it sits:

- **This file's phases:**
  - This subcore covers Phase I (Frame) and Phase II (Evaluate), and every evaluation that applies is carried out again at each certification pass.
- **Sibling files and illustrations:**
  - [Subcore 8-D System Alignment Certification — Forum Process and Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#subcore-8-d-system-alignment-certification--forum-process-and-outcomes) covers forum supervision and certification outcomes (Phases III and IV).
  - [Subcore 8-F System Alignment Certification — Records, Recertification, Challenge, and Standing](subcore_08.060_system_alignment_certification_records_recertification.md#subcore-8-f-system-alignment-certification--records-recertification-challenge-and-standing) covers the System Certification Record, recertification and reopening, and the standing bridge (Phases V and VI).
  - [Subcore 9-B Institutional Alignment Certification — Evaluation](subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation) covers the same process for an Institution, with the same section numbers.
  - [CS-8.320 System alignment certification illustrations](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations) carries worked illustrations of the evaluation sections.

**Subcore scope:** The chapter covers:

- **Why and how deep:**
  - why system alignment certification exists, the one question it answers, and the process at a glance (**section 2**);
  - assigning the system's class, which sets how deep the evaluation goes and how often it is repeated (**section 3**);
- **What is evaluated:**
  - the whole-system evaluation that always applies (**section 4**);
  - the evaluations that apply where implicated (**section 5**); and
  - the Rights-Floor and domain evaluations that apply when triggered (**section 6**).

This Subcore leaves:

- forum review and outcomes to Subcore 8-D;
- the Certification Record and recertification to Subcore 8-F; and
- Standing Records to [Subcore 10-B Standing Records — Question 1, What Happened](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened).

<a id="2-why-system-alignment-certification-exists"></a>

### 2. Why System Alignment Certification Exists

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) and the [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad); **Article XVIII** (*Audit, Transparency, and Independent Verification*).
- Read with: [Auditability](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability); [§3 System Class Evaluation](#3-system-class-evaluation).

</details>

<br>

**System alignment certification** exists to answer one question for a stated scope and review schedule. Has the system shown constitutional alignment well enough for certification, conditional certification, validation, recertification, continued reliance, deployment, or material fulfillment of or release from certification conditions?

- A certification is not a popularity score, a forever pass, or a way to skip rights review.
- It is a time-bound, challengeable statement of what is known about the system's alignment right now.
- Under the **oversight** Tetrad leg, oversight requires auditing. System alignment certification is one especially large, high-stakes audit process among others — not the sole home of auditing (**Article XVIII** (*Audit, Transparency, and Independent Verification*), [Auditability](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)).

Certification implements the [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) through the [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad):

- **The aims:**
  - **[Flourishing](core_00.000_preamble.md#flourishing)** — certification verifies that certification or continued reliance would not quietly defeat Rights Floors or block fair participation in constitutionally relevant life;
  - **[Continuity](core_00.000_preamble.md#continuity)** — certification verifies durable, non-regressive supply that sustains rather than depletes healthy natural systems ([Ecological Integrity](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s42-ecological-integrity), including [Ecological Recovery Capacity](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s43-ecological-recovery-capacity)), and system-class-scaled recertification where shared systems gate or sustain delivery;
- **The tetrad:**
  - **Participation** — affected sentients and communities can understand, contest, and take part in review paths that matter to them;
  - **Oversight** — records, evidence, and assumptions are visible and auditable enough for independent checking. Certification itself is one especially large audit process under that oversight duty, not the only one.
  - **Accountability** — defects, misclassification, and floor-defeating operation route to remedy, certification conditions, withdrawal, or standing input where the facts support it;
  - **Timeliness** — review and contest windows keep certification from going stale while harm can still be prevented or reversed.

**Grounded in:**

- Preamble:
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad): the legs this subcore carries:
    - [Participation](z_subcore_definitions/subcore_03.apex_participation_leg.md#participation): stakeholder concerns are heard in the evaluation;
    - [Accountability](z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability): the System Certification Record names who decided what;
    - [Oversight](z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight): forums review the evidence independently before a system goes live;
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims): both aims, which this subcore serves:
    - [Flourishing](core_00.000_preamble.md#flourishing): only systems that serve sentients well are certified;
    - [Continuity](core_00.000_preamble.md#continuity): evaluation catches risks to shared systems before they spread;
- Chapter Two (*Values and Principles*) principles:
  - [§4 Safety (Harm Constraint)](core_02.000_values_principles.md#4-safety-harm-constraint);
  - [§5 Truth (Epistemic Integrity Constraint)](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§6 Trust and Trustworthiness (Coordination Integrity)](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity);
  - [§18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement);
- Chapter Four Articles:
  - [Article IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Experiential and Derived Data Rights*);
  - [Article XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*Reliability and Trustworthiness Baseline*);
  - [Article XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, Transparency, and Independent Verification*);
  - [Article XIX](core_04.030_rights_part_d.md#article-xix-system-lifecycle-environments-and-reversibility) (*System Lifecycle, Environments, and Reversibility*).

<a id="21-certification-as-an-audit-process-scaled-by-system-class"></a>

#### 2.1 Certification as an Audit Process, Scaled by System Class

As an oversight mechanism, certification is one especially large audit process under [Auditability](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) and **Article XVIII** (*Audit, Transparency, and Independent Verification*):

- It is forum-supervised, multi-domain, and status-granting.
- It may integrate the results of sibling audit modes, and it does not absorb or replace them. Each keeps its own owner, named in the [sibling audit modes map](z_corpus_joint_structure/cjs_03.115_audit_process.md#sibling-audit-modes-owner-map) of the audit process home:
  - **Data and classification audits:**
    - System Data Types Record audits under **Subcore 4-A** (*Data Types*)
    - System Classification Record audits under **CS-8.305** (*System classification machinery*) and **Subcore 8-A** (*System Classification*)
  - **Stewardship and lifecycle audits:**
    - steward assurance reviews under **CS-19.305** (*Critical system stewardship*)
    - continuous audit under **CS-4.345** (*System lifecycle*) ACA
  - **Complexity and claim audits:**
    - complexity audits under **CS-4.315** (*Comprehensibility and Complexity Stewardship*) and **Article XX-B** (*Complexity Audit and Modularity Requirements*)
    - claim verification under **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*)
- You can still run any of these evaluations on their own, without going through certification. Certification doesn't replace them.

Certification depth, record burden, certification interval, stakeholder review, and contest paths must scale with [material stake](core_00.000_preamble.md#material-stake) under [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality):

- Higher-impact, higher-dependency, and higher-risk systems require stronger proof, clearer records, and more practicable participation — including substantive accessibility, stakeholder input, and challenge routes scaled to who relies on the system.
- Lower system classes and bounded scopes still require honest classification and proportionate assurance. They do not receive a free pass from material obligations where external effects exist.

The process applies by impact class, as [Subcore 8-A §8.2 Evaluation Depth for Each System Class](subcore_08.010_system_classification.md#82-evaluation-depth-for-each-system-class), read with **CS-8.305** (*System classification machinery*), sets out:

- **Class A, Class B, and Class C:** these systems carry the highest impact, dependency, and risk, and whole-system evaluation is mandatory at full depth (each as its own sub-phase applies):
  - [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation) and [§5 Evaluations Where Implicated](#5-evaluations-where-implicated);
  - [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations);
- **Class L:** the same evaluation is mandatory but proportionate, with a longer default certification interval and simpler records where CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*) permits; and
- **Class P:** the process is encouraged while the system is validly Class P, and a Class P system may use it voluntarily. It becomes mandatory on reclassification to Class L or higher, or where the operator voluntarily asserts constitutional compliance for the system.

The certification interval, and the financial, resource, or special audit that falls at its midpoint, are set by system class in [Chapter Sixteen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_16.000_forum_families_escalation_timeliness_support.md#review-cadence) (*Review cadence*). This subcore does not restate the numbers.

<a id="22-certification-at-a-glance"></a>

#### 2.2 Certification at a Glance

*In plain terms: classify the system honestly, run the evaluations that apply, have forums independently review the evidence and stakeholder concerns, and decide an outcome. Complete the one System Certification Record opened for forum review and publish it with an open challenge path. A certified system goes live only after its notice interval and required protections are satisfied. Monitor actual outcomes, respond to incidents and challenges, and check again on schedule or when the facts change. Correct defects and have the correction independently verified before authorizing the affected scope or releasing its certification conditions. Each review pass uses a new System Certification Record linked to the last.*

The process runs in **six phases**: **I Frame**, **II Evaluate**, **III Review**, **IV Decide**, **V Record**, and **VI Operate**. Phase II runs in three sub-phases, each its own section: **IIa** (always), **IIb** (when implicated), and **IIc** (when triggered). Phase VI runs in two sub-phases, each its own section: **VIa** (operate and recertify, [Subcore 8-F §4 Recertification and Reopening](subcore_08.060_system_alignment_certification_records_recertification.md#4-recertification-and-reopening)) and **VIb** (the standing bridge, [Subcore 8-F §6 Relationship to Standing](subcore_08.060_system_alignment_certification_records_recertification.md#6-relationship-to-standing)). The chart shows the whole certification process in that order:

- **Framing and evaluation:** this Subcore covers the first two phases;
- **Review and decision:** [Subcore 8-D System Alignment Certification — Forum Process and Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#subcore-8-d-system-alignment-certification--forum-process-and-outcomes) covers the forum process and the outcome with the go-live gate; and
- **Record and operation:** [Subcore 8-F System Alignment Certification — Records, Recertification, Challenge, and Standing](subcore_08.060_system_alignment_certification_records_recertification.md#subcore-8-f-system-alignment-certification--records-recertification-challenge-and-standing) covers the System Certification Record and operation: the challenge path, recertification and reopening, and the standing bridge.

Every evaluation that applies is carried out again on each certification pass: at first certification, at each recertification on the schedule set by [§3 System Class Evaluation](#3-system-class-evaluation), and at each reopened or fresh review. Review reopens before the next scheduled recertification when material facts change, such as growing reliance on the system, growing extraction from shared foundations, a significant fall in what the system puts back into them, or a credible challenge. [Subcore 8-F §4.2 Reopening Triggers](subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers) lists the triggers.

```mermaid
flowchart TB
    T(["System with material impact seeks certification,<br/>or reliance on it grows"])
    C["§3 Phase I, Frame<br/>Classify honestly<br/><br/>Class sets depth and re-check schedule"]
    subgraph W["§4–§6 Phase II, Evaluate — Whole-system evaluation"]
        direction LR
        Al["§4.1–§4.5 IIa — Always<br/><br/>Governance; systemic risk: evaluated,<br/>and disclosed to those who need it;<br/>time horizon; data types;<br/>duties for the system's class"]
        Im["§5 IIb — When implicated<br/><br/>Privacy loci, exit rights,<br/>assembly and dissent"]
        Tr["§6 IIc — When triggered<br/><br/>Applicable Rights-Floor checks<br/>and seven domain evaluations"]
        Al ~~~ Im ~~~ Tr
    end
    F["Subcore 8-D §3 Phase III, Review<br/>Independent review of evidence<br/>and stakeholder concerns<br/><br/>Assigned forums issue findings;<br/>challenge paths stay open"]
    Rec["Subcore 8-F §3 Phase V, Record<br/>One System Certification Record<br/><br/>Opened for forum review; completed with the outcome,<br/>supporting findings, certification conditions, and operating plan"]
    S[["Chapter Ten — Standing<br/>records<br/><br/>Outside this subcore"]]
    O{"Subcore 8-D §4 Phase IV, Decide<br/><br/>What outcome and status<br/>does the evidence support?"}
    Fc["Subcore 8-D §4, Subcore 8-F §4.3 Full Certification<br/><br/>Required consecutive clean provisional recertifications;<br/>no current or indicated impending misalignment<br/>Full certification interval; certification conditions may apply"]
    Pc["Subcore 8-D §4, Subcore 8-F §4.3 Provisional Certification<br/><br/>First grant, recovery after misalignment,<br/>or continued or stepped-down provisional status<br/>Provisional interval, shorter; certification conditions may apply"]
    Nc["Subcore 8-D §4 Not Certified<br/><br/>Deferred, refused, withdrawn, or expired<br/>No go-live; state reasons and required corrective work"]
    Pub["Subcore 8-D §4, Subcore 8-F §5 Publish the completed System Certification Record<br/><br/>Open the published record challenge path;<br/>for new or expanded scope, state go-live and notice"]
    G{"Subcore 8-D §4.1 Go-live gate<br/><br/>Certification and applicable<br/>go-live prerequisites satisfied?"}
    Hold["Subcore 8-D §4.1 Meet go-live prerequisites<br/><br/>Complete notice and independently verify<br/>certification conditions required before go-live"]
    Rm["Subcore 8-D §4.2 Protect and correct<br/><br/>No new go-live in the affected scope;<br/>protect affected sentients, correct design or operation,<br/>and submit evidence for independent verification"]
    Ch["Subcore 8-F §4 and Subcore 8-F §5 Phase VIa, Operate and recertify<br/>Monitor and keep challenges open<br/><br/>Operate within certified scope and certification conditions;<br/>monitor outcomes and respond to incidents and challenges"]
    S2[["Chapter Ten — Standing<br/>records<br/><br/>Outside this subcore"]]
    Sp["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SpL["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SpA["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    Re["Subcore 8-F §4 Next review pass<br/><br/>Recertification, reopening, or fresh review;<br/>each pass opens a new System Certification Record linked to the last"]
    T --> C
    A1((A)) --> C
    C --> W
    W --> F
    F --> O
    O --> Fc
    O --> Pc
    O --> Nc
    Fc --> Rec
    Pc --> Rec
    Nc --> Rec
    Rec -.->|VIb, Subcore 8-F §6 —<br/>verified inputs only;<br/>current certification or facts<br/>arising during certification| S
    Rec --> Pub
    Rec ~~~ Sp
    Pub --> G
    G ~~~ SpL
    G -->|Not Certified| Rm
    G --->|Yes: operate<br/>within the System Certification Record| Ch
    G --->|Certified,<br/>prerequisites pending| Hold
    Hold --> G
    Ch -->|Material defect:<br/>protect and correct| Rm
    Ch -->|On schedule, or<br/>material change or<br/>credible challenge<br/>requires review| Re
    Ch -.->|VIb, Subcore 8-F §6 —<br/>verified inputs only;<br/>operation may supply facts<br/>for Contribution and<br/>Violation records| S2
    Rm -->|Correction evidence<br/>is checked in the<br/>next review pass| Re
    S2 ~~~~ SpA
    SpA ~~~ Re
    Re --> A2((A))
    style Sp fill:none,stroke:none,color:#111111
    style SpL fill:none,stroke:none,color:#111111
    style SpA fill:none,stroke:none,color:#111111
    style T fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Ch fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Al fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Im fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Tr fill:#1e293b,stroke:#16a34a,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Rec fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#db2777,color:#ffffff
    style S2 fill:#1e293b,stroke:#db2777,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Fc fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Pc fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Nc fill:#1e293b,stroke:#9333ea,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Pub fill:#1e293b,stroke:#2563eb,color:#ffffff
    style Rm fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Hold fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Re fill:#1e293b,stroke:#16a34a,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
```

<details>
<summary><strong><span style="color: #2563eb;">Reader guide (non-operative): illustrations, run sheet, and Institutions</span></strong></summary>

> Illustrative **Class A**, **Class B**, and **Class C** profiles — and how system class scales certification depth across this subcore — are in [CS-8.320 §2 Illustrative System Class Profiles](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-2-illustrative-system-class-profiles). Worked walkthroughs of those three systems for [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation) through [§6.6 Trustworthiness and System-Reliance Integrity Evaluation](#66-trustworthiness-and-system-reliance-integrity-evaluation) follow in [CS-8.320 System alignment certification illustrations](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations). Each profile and walkthrough links back to the Subcore 8-B section it illustrates.
>
> A step-by-step run sheet for the six phases, with a link from each step to the section that holds the rule, is in [CS-8.315 §2 Run Sheet](z_corpus_systems/cs_08.315_system_alignment_certification_run_sheet.md#cs-8315-2-run-sheet) (*System alignment certification run sheet*). Where the run sheet and a section differ, the section controls.
>
> Three invented Institutions, walked through the Chapter Nine (*Institutional Alignment Certification*) process, are in [CS-8.320 §12 Illustrative Institution Walkthroughs](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-12-illustrative-institution-walkthroughs).
>
> For an Institution, the same six phases run through [Subcore 9-B Institutional Alignment Certification — Evaluation](subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation), whose sections carry the same numbers as this subcore's. Phases I and II run from [Subcore 9-B §3 Institution Class Evaluation](subcore_09.020_institutional_alignment_certification_evaluation.md#3-institution-class-evaluation) to [Subcore 9-B §6 Rights-Floor and Domain Evaluations](subcore_09.020_institutional_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations). Phases III to V run from [Subcore 9-D §3 Forum Process](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#3-forum-process) to [Subcore 9-F §3 Institutional Certification Record](subcore_09.060_institutional_alignment_certification_records_recertification.md#3-institutional-certification-record), and Phase VI runs from [Subcore 9-F §4 Recertification and Reopening](subcore_09.060_institutional_alignment_certification_records_recertification.md#4-recertification-and-reopening) to [Subcore 9-F §6 Relationship to Standing](subcore_09.060_institutional_alignment_certification_records_recertification.md#6-relationship-to-standing).

</details>

<br>

<a id="3-system-class-evaluation"></a>

### 3. System Class Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - **Purpose and materiality:**
    - [§1](#1-purpose-role-and-scope) (*purpose and role*);
    - Integrative Materiality ([Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality));
  - **Constitutional aims:**
    - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad);
    - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims);
  - **Defined terms:**
    - **Impact and risk:**
      - [Material Impact](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact),
      - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
      - [Risk](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
    - **System Boundaries and System Charter:**
      - [System Boundaries](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries), and
      - [System Charter](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) (Chapter Three (*Foundational Definitions*));
  - **Principles:**
    - [Chapter Two §18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement) (2.050 §18);
    - **Article III-A** (*Survival*) and **Article IV-A** (*Rights-Floor delivery where classification gates access*);
    - **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*) and **Article V-B** (*resource allocation and dependency stewardship where certification gates shared-infrastructure reliance*).
- Downstream:
  - **Status, scaling, and pilots:**
    - [§3.1](#31-certification-recertification-and-defects) (*certification status, recertification, and defects*);
    - [§3.2](#32-how-system-class-scales-every-evaluation) (*system-class-scaled participation and proportionality*);
    - [§3.3](#33-pilot-certification) (*pilot certification*);
  - **Illustrations:**
    - **Sections 2 to 6:**
      - [CS-8.320 §2](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-2-illustrative-system-class-profiles) (*Illustrative System Class Profiles*) and [CS-8.320 §3](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-3-reclassification) (*Reclassification*);
      - [CS-8.320 §4](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-4-illustrative-whole-system-application-by-system-class) (*Illustrative Whole-System Application by System Class*);
      - [CS-8.320 §5](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-5-illustrative-data-handling-application-by-system-class) (*Illustrative Data-Handling Application by System Class*);
      - [CS-8.320 §6](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-6-illustrative-ecological-footprint-application-by-system-class) (*Illustrative Ecological-Footprint Application by System Class*);
    - **Sections 7 to 9:**
      - [CS-8.320 §7](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-7-illustrative-educational-capability-application-by-system-class) (*Illustrative Educational-Capability Application by System Class*);
      - [CS-8.320 §8](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-8-illustrative-cross-system-support-application-by-system-class) (*Illustrative Cross-System Support Application by System Class*);
      - [CS-8.320 §9](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-9-illustrative-nondiscrimination-application-by-system-class) (*Illustrative Nondiscrimination Application by System Class*);
    - **Sections 10 and 11:**
      - [CS-8.320 §10](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-10-illustrative-accessibility-application-by-system-class) (*Illustrative Accessibility Application by System Class*);
      - [CS-8.320 §11](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-11-illustrative-trustworthiness-application-by-system-class) (*Illustrative Trustworthiness Application by System Class*);
  - **Joint evaluations:**
    - [§4.4](#44-data-types-and-handling-evaluation) (*joint data-handling evaluation*);
    - [§6.1](#61-ecological-footprint-evaluation) (*ecological footprint evaluation*);
    - [§6.3](#63-proportionate-cross-system-support-evaluation) (*cross-system support evaluation*);
  - **Records and forum:**
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*classification drift and reclassification triggers*).
- Read with:
  - **Classification:**
    - [System Classification Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record);
    - **[CS-8.305](z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and [Subcore 8-A — System Classification](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, including **
    - [Subcore 8-A §8 Reclassification](subcore_08.010_system_classification.md#8-reclassification)** (triggers, system-class-scaled evaluation depth, and SAC verification bridge) and **
    - [CS-8.305 §7](z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)** (*Classification Governance, Disclosure, and Challenge*) — System Classification Record governance duties and the SAC bridge;
  - **Lifecycle and robustness:**
    - [CS-4.345 — System lifecycle](z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle);
    - [CJS-3.130 §21 Continuity: Adversarial Robustness and Abuse-Resistance Terms](z_corpus_joint_structure/cjs_03.130_continuity_operations.md#cjs-3130-21-continuity-adversarial-robustness-and-abuse-resistance-terms) (*regression and hardening cycle obligations*);
  - **Forum review:**
    - **CF-15.425 §4** (*Constitutional Alignment Certification and Review*).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Implementation (non-operative)</span></strong></summary>

- [System Lifecycle](z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Classification Governance, Disclosure, and Challenge](z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)
- [Continuity: Graceful Degradation and Failure-Mode Integrity Terms](z_corpus_joint_structure/cjs_03.130_continuity_operations.md#cjs-3130-19-continuity-graceful-degradation-and-failure-mode-integrity-terms)
- [Continuity: Reversibility and Containment Terms](z_corpus_joint_structure/cjs_03.130_continuity_operations.md#cjs-3130-20-continuity-reversibility-and-containment-terms)
- [Continuity: Adversarial Robustness and Abuse-Resistance Terms](z_corpus_joint_structure/cjs_03.130_continuity_operations.md#cjs-3130-21-continuity-adversarial-robustness-and-abuse-resistance-terms)
- [Integrative: Constrained-Secrecy and Protected-Investigation Terms](z_corpus_joint_structure/cjs_03.135_integrative_operations.md#cjs-3135-22-integrative-constrained-secrecy-and-protected-investigation-terms)
- [Integrative: Intervention and Override Integrity Terms](z_corpus_joint_structure/cjs_03.135_integrative_operations.md#cjs-3135-23-integrative-intervention-and-override-integrity-terms)

</details>
<br>

*In plain terms: certification has to check whether the system is classified honestly — not by what the operator calls it, but by what it actually does, what depends on it, and what could go wrong. Higher system classes mean stricter proof, shorter recertification intervals, and stronger resilience expectations. See [CS-8.320 System alignment certification illustrations](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations) for one example system per system class and how evaluation applies to each of them.*

Every System Certification Record for a materially impactful system must include an evaluation of the system's **system class**.

The detailed rules are in the implementation text listed for this section. They cover:

- **System classes:**
  - what the system classes are, how a system class is assigned, and the system class profiles;
  - how classification is governed;
- **Assurance and robustness:**
  - how much assurance each system class needs;
  - how robust the infrastructure must be;
- **Recertification:**
  - which checks and records are recertified, on what system-class-scaled schedule, and how provisional and full certification change that schedule.

This section states what certification must verify:

- **Evaluation requirement:**
  - whether the assigned system class reflects observed and reasonably foreseeable **impact**, **dependency**, and **risk** under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*), including:
    - aggregate effects;
    - interaction effects;
    - adversarial effects;
    - threshold effects;
  - that classification is determined by actual system behavior and impacts, not from:
    - declared intent;
    - nominal scope;
    - [System Charter](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text alone; or
    - self-description alone;
  - that the system's class was re-checked under **[Subcore 8-A §8.1 When to Reassess a System's Class](subcore_08.010_system_classification.md#81-when-to-reassess-a-systems-class)** whenever a significant change called for it; and
  - that the [System Classification Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) shows the **highest system class that applies** under current conditions.
- **Assurance and regression testing:**
  - that system-class-scaled assurance, infrastructure robustness, and regression coverage match the assigned system class under:
    - CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*); and
    - CS-4.345 (*System lifecycle*), read with the shared continuity and integrative operating terms named in the Implementation note for this section, where the system's class or function makes them materially applicable.
  - that regression testing was run for each recertification, as CS-4.345 (*System lifecycle*) requires, with its results on the System Certification Record under [Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents).

<a id="31-certification-recertification-and-defects"></a>

#### 3.1 Certification, Recertification, and Defects

This subsection states what certification must verify about certification status, recertification, and defects:

- **Certification and recertification:**
  - that a certification-and-review evidence package exists for the certification cycle, as CS-4.345 (*System lifecycle*) *Forum certification and lifecycle review* requires;
  - that the certification status on the System Certification Record is supported under [Subcore 8-F §4.3 Provisional and Full Certification](subcore_08.060_system_alignment_certification_records_recertification.md#43-provisional-and-full-certification):
    - full certification results only from a system that already holds provisional certification when it is being rechecked, and meets all three of these tests:
      - it has passed enough clean provisional recertifications in a row (at least one, and more for higher system classes);
      - it has no current misalignment; and
      - nothing being monitored shows misalignment coming;
    - provisional certification applies to a system certified for the first time, including a newly deployed system, and to a system certified again after a failed recertification or after a reopened review that found misalignment; and
  - for systems that deliver or depend on basic Rights Floor protections:
    - that the system is rechecked often enough, and retested deeply enough, to serve the **Continuity** aim in [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims), so that essentials keep reaching sentients over time; and
    - that a certification that has gone stale, or was issued too soon, is never treated as proof that sentients are getting food, water, shelter, education, or safety today.
- **Misclassification and defects:**
  - certification defects under **CS-8.305** (*System classification machinery*) and [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes), not minor paperwork mistakes, include:
    - claiming a lower risk class than the system deserves;
    - breaking the system into pieces to dodge tougher rules; or
    - keeping an old system class label after conditions have changed, including failure to reassess under **[Subcore 8-A §8.1 When to Reassess a System's Class](subcore_08.010_system_classification.md#81-when-to-reassess-a-systems-class)**;
  - certification defects under CS-4.345 (*System lifecycle*) include:
    - skipping regression tests;
    - relying on outdated results;
    - leaving known breaks unfixed; or
    - accepting major fixes without re-testing when re-testing was feasible; and
  - where the system is certified and the facts support it, the same classification problems may also count toward adverse standing findings in [Subcore 10-B Standing Records — Question 1, What Happened](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened).

Consequences of these defects are set in [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes).

<a id="32-how-system-class-scales-every-evaluation"></a>

#### 3.2 How System Class Scales Every Evaluation

System class sets how deeply every evaluation in this subcore is carried out and how often it is repeated. This scaling covers:

- [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation): whole-system factors;
- [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation): data handling; and
- [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations): Rights-Floor and domain evaluations.

The scaling rules are:

- Higher-class systems require proportionately stronger evidence that each applicable evaluation was actually performed, not asserted. No system class may settle for credentials, labels, or accommodations that exist only on paper, or for assessments and decisions that nobody can see into.
- Lower system classes still require an honest, proportionate evaluation wherever a trigger applies.
- System class never permits skipping a required evaluation. A system whose real role outgrows its system class must be reclassified and re-evaluated at the higher depth:
  - Growth in scale, reach, or adoption, and dependence that strengthens, widens, or becomes harder to replace, are reassessment triggers under **[Subcore 8-A §8.1 When to Reassess a System's Class](subcore_08.010_system_classification.md#81-when-to-reassess-a-systems-class)** and reopen review under [Subcore 8-F §4.2 Reopening Triggers](subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers).
  - Concentration past a threshold that an adopter has set under [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) is further evidence of that growth. Reassessment does not wait for a threshold to be crossed, and a threshold that is unset or set too high does not delay it.

Participation and proportionality requirements scale the same way:

- **Class A** systems require the strongest practicable participation paths, because errors can foreclose survival essentials before remedy is possible. These include:
  - accessible challenge;
  - stakeholder review; and
  - findings from the forum family assigned the affected stake under [Subcore 8-D §3.1 Forum Supervision and Component Roles](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#31-forum-supervision-and-component-roles), including Institutional or Sentient Forums as that section requires.
- **Class B** systems require robust participation where the system gates:
  - **Care and learning:**
    - healthcare;
    - education;
  - **Livelihood and daily life:**
    - benefits;
    - work; or
    - comparable daily life.
- **Class C** systems still require contestable System Certification Records and proportionate disclosure, especially where coordination effects:
  - place a heavier burden on protected groups;
  - leave many sentients depending on the same system; or
  - suggest the system may soon move up to Class B or Class A.

<a id="33-pilot-certification"></a>

#### 3.3 Pilot Certification

A **[pilot](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-i32-pilot)** is a [go-live](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-i18-go-live), so it needs its own certification before it starts, under the go-live rule in [Subcore 8-D §4.1 Go-Live Gate](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate).

- A system at any system class is expected to run a pilot before full deployment. One that does not records why.
- A pilot still needs an honest classification and every evaluation whose trigger applies, and its certified scope, population, and duration are stated on its System Certification Record.
- It is evaluated on its own System Certification Record, at a depth scaled to its system class and to how substitutable the system is. That evaluation asks whether a viable alternative exists for the sentients it would affect or who would rely on it, and at what cost, delay, and loss of function (see [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)).
  - The more readily the system can be replaced, and the lower its system class, the lighter the pilot's evaluation may be.
  - A pilot of a system that cannot readily be replaced is evaluated at the depth its system class requires at full deployment.

<a id="4-whole-system-certification-evaluation"></a>

### 4. Whole-System Certification Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - **Principles and aims:**
    - [Chapter Two §18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement) (2.050 §18);
    - Flourishing measurement family (*Wellbeing, safety, harm, and survival-floor access*) and Constitutional Performance measurement family (*Constitutional Efficiency, Avoidable Burden, and Productive Capacity*);
    - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad);
    - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims);
  - **Stake and scope:**
    - [material stake](core_00.000_preamble.md#material-stake);
    - [§1 Purpose, Role, and Scope](#1-purpose-role-and-scope).
- Downstream:
  - **Evaluations and illustrations:**
    - [CS-8.320 §4](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-4-illustrative-whole-system-application-by-system-class) (*Illustrative Whole-System Application by System Class*);
    - [§4.4](#44-data-types-and-handling-evaluation) through
    - [§6.7](#67-material-stewardship-and-durable-use-evaluation) (*domain evaluations*);
    - [CS-8.320 §2](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-2-illustrative-system-class-profiles) (*Illustrative System Class Profiles*);
  - **Records:**
    - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*);
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
  - **Forum:**
    - [Subcore 8-D §3](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#3-forum-process) (S8-D §3) (*contestability chain*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*certification outcomes*).
- Read with:
  - **Principles:**
    - **Stewardship and governance:**
      - [Chapter Two §15](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth) (2.040 §15),
      - [§17](core_02.050_governance_incentive_application.md#17-governance-under-stewardship-discipline), and
      - [§19](core_02.050_governance_incentive_application.md#19-incentive-alignment-and-system-capture);
    - **Exit and assembly:**
      - [Chapter Two §7.4 Voluntary Discontinuation, Major Self-Modification, and Exit Rights](core_02.000_values_principles.md#74-voluntary-discontinuation-and-exit-rights) (2.000 §7.4);
      - [Chapter Two §7.2 Assembly, Collective Organization, and Institutional Formation](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation) (2.000 §7.2);
      - **Article XVIII** (*Audit, Transparency, and Independent Verification*) where audit, transparency, or independent-verification Rights Floors are materially at stake;
  - **Risk and disclosure:**
    - Continuity measurement family ([§4.2](#42-systemic-scope-and-risk-factors) — resilience, reversibility, and systemic risk);
    - [Risk Evaluation](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s66-risk-evaluation);
    - [Risk Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo16-risk-disclosure);
    - [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure);
  - **Privacy, incentives, and boundaries:**
    - Participation measurement family ([§5.1](#51-privacy-informational-joint-invocation) — privacy and data stewardship);
    - Accountability measurement family ([§4.1](#41-governance-incentive-and-contestability-discipline) — incentive alignment and market contestability);
    - [System Boundaries](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries);
    - [System Charter](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter).
- Subsections:
  - [§4.1](#41-governance-incentive-and-contestability-discipline) through
  - [§4.5](#45-duties-for-the-systems-class) (*always: governance, systemic factors, time horizon, data types and handling, and the duties for the system's class*). Phase II continues in
  - [§5 Evaluations Where Implicated](#5-evaluations-where-implicated) (*when implicated: privacy loci, exit rights, and assembly and dissent*) and
  - [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations) (*when triggered*).

</details>

<br>

*In plain terms: you cannot green-light one piece of a system and ignore the rest. Reviewers need the full picture. That includes what the system depends on, what breaks when something upstream fails, and harms that show up later or add up over time. They also check whether sentients can actually use the system (not just on paper), whether private information stays properly walled off, and whether sentients can leave without being trapped. Finally, they verify whether groups can still organize without the system splitting them apart, whether short-term wins hide long-term damage, and whether real oversight and accountability will still work when a lot is on the line.*

*Worked examples: [CS-8.320 §4 Illustrative Whole-System Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-4-illustrative-whole-system-application-by-system-class) shows how this section plays out in practice. It takes three sample systems, one for each system class, and walks each through the evaluations above.*

A certification evaluation must confirm that the [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad) (Participation, Oversight, Accountability, and Timeliness) will be strong enough to meet the [material stake](core_00.000_preamble.md#material-stake) of the system under review.

System Certification Records must show that the evaluation considered each factor in this section, in [§5 Evaluations Where Implicated](#5-evaluations-where-implicated), and in [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations) wherever it is material to any of the following:

- **Granting status:**
  - certification;
  - validation;
  - recertification;
- **Reliance, deployment, and conditions:**
  - continued reliance;
  - deployment; or
  - lifting a certification condition.

Evaluating only a system's immediate or local effects isn't enough. Phase II, the whole-system evaluation, fills that gap in three parts, listed in the table below. This section covers part **IIa**. [§5 Evaluations Where Implicated](#5-evaluations-where-implicated) covers **IIb**, and [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations) covers **IIc**. The table is just a guide; it doesn't change what any section requires.

| When | Sub-phase | Sections | Applies |
|------|-----------|----------|---------|
| **Always** | IIa | [§4.1 Governance, Incentive, and Contestability Discipline](#41-governance-incentive-and-contestability-discipline); [§4.2 Systemic Scope and Risk Factors](#42-systemic-scope-and-risk-factors); [§4.3 Time-Consistency Constraint](#43-time-consistency-constraint); [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation); [§4.5 Duties for the System's Class](#45-duties-for-the-systems-class) | every materially impactful System Certification Record |
| **When implicated** | IIb | [§5.1 Privacy (Informational) Joint Invocation](#51-privacy-informational-joint-invocation); [§5.2 Voluntary Discontinuation, Major Self-Modification, and Exit Rights](#52-voluntary-discontinuation-major-self-modification-and-exit-rights); [§5.3 Assembly, Collective Organization, and Institutional Formation](#53-assembly-collective-organization-and-institutional-formation), including [§5.3.1 Dissent and Peaceful Protest](#531-dissent-and-peaceful-protest) | where the certification matter materially implicates the locus or principle the subsection names |
| **When triggered** | IIc | [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations) | where a trigger in the §6 Rights-Floor and Domain Evaluations table is met |

<a id="41-governance-incentive-and-contestability-discipline"></a>
#### 4.1 Governance, Incentive, and Contestability Discipline

*In plain terms: the review is not finished unless reviewers ask whether the four legs of the [Tetrad](core_00.000_preamble.md#constitutional-tetrad) will still hold at the level of risk involved. Those four legs are participation (whether sentients can actually take part), oversight (whether the work can be watched and checked), accountability (whether wrongdoing can be answered for), and timeliness (whether decisions will move fast enough when it matters). Reviewers also need to know who actually holds material authority and who answers for what — not a vague "the team" or a blame-shifting shell. Those questions must be answered for a valid certification.*

Certification evaluation is incomplete if it does not assess whether each of the following will meet [material stake](core_00.000_preamble.md#material-stake) scaling for the system under review:

- **oversight**;
- **accountability**;
- **participation**; and
- **timeliness**.

That assessment must also check that each of the following kinds of material role is **formally assigned, documented, and traceable** well enough that sentients can tell who is answerable and can actually challenge decisions:

- stewardship roles;
- governance roles; and
- accountability roles.

This is scaled to system class and material impact under **[CS-8.305](z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*)** and **[Subcore 8-A — System Classification](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**.

The system class also sets the schedule on which it is checked again ([§3 System Class Evaluation](#3-system-class-evaluation)).

To assess governance, incentives, and contestability, certification must apply the following:

- **Chapter Two (*Values and Principles*) principles:**
  - **[Chapter Two §15 Stewardship in Depth](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth)** — distributed understanding, transparency, auditability, and contestable observability;
  - **[Chapter Two §17 Governance under Stewardship Discipline](core_02.050_governance_incentive_application.md#17-governance-under-stewardship-discipline)** — authorized governance and answerability;
  - **[Chapter Two §19 Incentive Alignment and System Capture](core_02.050_governance_incentive_application.md#19-incentive-alignment-and-system-capture)** — proxy integrity, short-horizon defect correction, and capture response, including:
    - **[Chapter Two §19.1.4 Role-Depth and Material-Responsibility Pathways](core_02.050_governance_incentive_application.md#1914-role-depth-and-material-responsibility-pathways)** — roles that carry real consequence, and safeguards against symbolic participation;
- **Roles and audit:**
  - **[Chapter Nineteen §7 Authorized Roles, Competency Development, and Contribution](core_19.000_governance.md#7-authorized-roles-competency-development-and-contribution)** and **[CS-19.305 — Critical system stewardship](z_corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship)** — operative role-definition, competency, and traceability requirements where material;
  - **[Article XVIII: Audit, Transparency, and Independent Verification](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification)** where audit, transparency, or independent-verification Rights Floors are materially at stake.

**Institutional facts.** This section asks about the governance and incentives of the system's operator or steward. Where that operator or steward is an [Institution](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s95-institution), those facts are found once, in its Institutional Certification Record, rather than again for every system it runs. The following facts about the Institution may be taken by link from its current Institutional Certification Record under [Subcore 9-B §4 Whole-Institution Certification Evaluation](subcore_09.020_institutional_alignment_certification_evaluation.md#4-whole-institution-certification-evaluation):

- its own governance;
- its accountable offices; and
- its reward structures.

Chapter Nine (*Institutional Alignment Certification*) does not take these facts on the Institution's word. It tests them against evidence and observed operation, and each finding states what it rests on. Where there is no current Institutional Certification Record, these facts are evaluated directly under this section.

For these facts, the forums for this system:

- still decide whether the facts are enough for this system; and
- may not find the same institutional fact differently without saying why on the System Certification Record.

A system's own governance, incentives, and contestability are still evaluated here. See [Subcore 9-B §1 Purpose, Role, and Scope](subcore_09.020_institutional_alignment_certification_evaluation.md#1-purpose-role-and-scope).

**Publication as Type O.** What this section establishes is certification data, and certification data is **Type O** for every system class under [Subcore 4-C §5 Type O](subcore_04.030_data_types_open_and_audit.md#5-type-o-open-public-oversight-baseline-disclosure-data). It is not a private finding. That covers:

- the oversight, accountability, participation, and timeliness assessment;
- the assigned stewardship, governance, and accountability roles, and who holds material authority and answers for what; and
- the Institutional facts relied on, including its governance, accountable offices, and reward structures.

It is published through the [System Certification Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) at public-baseline fidelity, under the substitute and hold-back rules of the **[Subcore 4-B §6 Type O baseline](subcore_04.020_data_governance_and_control.md#6-type-o-baseline-for-class-abc-systems-and-institutions)**. For **Class A**, **Class B**, and **Class C** systems it is also part of the [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure), and [§4.4.1 Type O Baseline Disclosure](#441-type-o-baseline-disclosure) verifies that it is actually published.

For **Class L** and **Class P** systems the full Public Oversight Baseline Disclosure does not apply, but this certification data is still **Type O**. How much detail it carries follows the system class's transparency duty under [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class). If a Class L or Class P system is reclassified to Class C or higher, the full baseline applies from reclassification.

<a id="42-systemic-scope-and-risk-factors"></a>
#### 4.2 Systemic Scope and Risk Factors

Certification evaluations must consider:

- **Harms at the largest scales:**
  - **ecological recovery capacity** — whether the system could damage the [Ecological Recovery Capacity](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s43-ecological-recovery-capacity) of any natural ecosystem, at any scale, so that it can no longer regenerate after harm;
  - **existential risks** — outcomes that could threaten sentient survival at civilization scale;
- **How effects spread and build up:**
  - **dependency relationships and cascading effects** — what fails downstream when something upstream breaks;
  - **aggregation and scale effects** — what changes when many small actions combine;
  - **delayed, cumulative, and probabilistic impacts** — harms that show up later, stack up, or depend on chance;
- **How the system could be misused or mis-scoped:**
  - **adversarial conditions and misuse potential** — how bad actors or predictable abuse could exploit the system;
  - **chartered scope versus functional boundaries** — whether the governing [System Charter](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter), where one exists or is required, matches observed [System Boundaries](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries), and whether stated scope understates material impact or dependency.

<a id="421-risk-evaluation-and-disclosure-bridge"></a>
##### 4.2.1 Risk Evaluation and Disclosure Bridge

Where systemic [Risk](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) is in scope under the factors above, certification must verify both halves of the Chapter Three (*Foundational Definitions*) pair — not invent a separate named risk-disclosure record species:

- **[Risk Evaluation](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s66-risk-evaluation)** — whether systemic risk was actually evaluated:
  - under the conditions that matter (dependency, time horizons, and [Adversarial, Scaled, and Exploited Conditions](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i3-adversarial-scaled-and-exploited-conditions)); and
  - at a level sized to system class and [material stake](core_00.000_preamble.md#material-stake).
- **[Risk Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo16-risk-disclosure)** — whether evaluated risk:
  - reached the sentients who need it; and
  - reached them in time to understand, challenge, and act.

<a id="422-defects-and-misalignment"></a>
##### 4.2.2 Defects and Misalignment

Doing only one of the two halves above fails:

- risk that was evaluated but never shared does not pass; and
- risk that was shared but never properly evaluated does not pass.

An internal note, buried appendix, checklist, or after-the-fact statement counts as neither risk evaluation nor risk disclosure.

Each of the following must be treated as a certification defect:

- failing to disclose evaluated systemic risk to those who need it where [Transparency](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) or [Safety (Constitutional Constraint)](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) requires it; or
- signing off on continued reliance on the system while known risks go undocumented, undisclosed, and unaddressed.

Their consequences are set in [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes).

<a id="43-time-consistency-constraint"></a>
#### 4.3 Time-Consistency Constraint

Certification may not treat any of the following as sufficient where foreseeable medium- or long-horizon violations remain unaddressed:

- near-term metrics;
- local compliance; or
- short-horizon efficiency.

Chasing short-term results is not acceptable if it can reasonably be expected to break any of the following down the road, even when the damage builds up slowly, shows up late, or spreads across different systems:

- **Safety**;
- **Truth**; or
- **wellbeing**.

<a id="44-data-types-and-handling-evaluation"></a>

#### 4.4 Data Types and Handling Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - **Evaluation and record:**
    - [§4](#4-whole-system-certification-evaluation) (*whole-system evaluation factors*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
    - [CS-8.320 §4](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-4-illustrative-whole-system-application-by-system-class) (*Illustrative Whole-System Application by System Class*);
    - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*);
    - Oversight measurement family (*Truth and epistemic integrity as constitutional measurement*);
  - **Rights articles:**
    - [Article VII: Self-Ownership](core_04.010_rights_part_b.md#article-vii-self-ownership);
    - [Article XVIII: Audit, Transparency, and Independent Verification](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification);
    - [Article XXII: Info-Sphere Integrity](core_04.030_rights_part_d.md#article-xxii-info-sphere-integrity).
- Downstream:
  - **Illustrations and related evaluations:**
    - [CS-8.320 §5](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-5-illustrative-data-handling-application-by-system-class) (*Illustrative Data-Handling Application by System Class*);
    - [§6.1](#61-ecological-footprint-evaluation) and
    - [CS-8.320 §6](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-6-illustrative-ecological-footprint-application-by-system-class) (*Illustrative Ecological-Footprint Application by System Class*);
  - **Records and forum:**
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*reclassification and handling misalignment*).
- Read with:
  - **Data types:**
    - **[Subcore 4-A — Data Types](subcore_04.010_data_types.md#subcore-4-a-data-types) and [CS-4.305](z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)** (including **
    - [Subcore 4-B §4.1](subcore_04.020_data_governance_and_control.md#41-reclassification-and-lifecycle-governance)** (*Reclassification and lifecycle governance*) and **
    - [CS-4.305 §8](z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance)** (*System Data Types Record Governance*));
  - **Records and disclosure:**
    - [System Data Types Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record);
    - [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure);
  - **Operating terms:**
    - **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*),
    - **CJS-3.130 §21** (*adversarial robustness and abuse-resistance terms*), and
    - **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*) where materially applicable;
  - **Privacy:**
    - [§5.1 Privacy (Informational) Joint Invocation](#51-privacy-informational-joint-invocation) where a privacy locus is implicated.
- Subsections:
  - **Subsections:**
    - **Disclosure and privacy:**
      - [§4.4.1](#441-type-o-baseline-disclosure) (*Type O baseline disclosure*);
      - [§4.4.2](#442-privacy-discipline) (*privacy discipline*);
    - **Storage and re-evaluation:**
      - [§4.4.3](#443-protective-storage-and-key-custody) (*protective storage and key custody*);
      - [§4.4.4](#444-scheduled-data-type-re-evaluation) (*scheduled data-type re-evaluation*);
    - **Infrastructure:**
      - [§4.4.5](#445-system-class-scaled-infrastructure-assurance) (*system-class-scaled infrastructure assurance*);
      - [§4.4.6](#446-infrastructure-robustness-for-data) (*infrastructure robustness for data*);
    - **Defects:**
      - [§4.4.7](#447-defects-and-misalignment) (*defects and misalignment*);
  - **Illustration:**
    - [CS-8.320 §5](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-5-illustrative-data-handling-application-by-system-class) (*Illustrative Data-Handling Application by System Class*).

</details>

<strong><span style="color: #2563eb;">Implementation:</span></strong> [System Data Types Record Governance](z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).

*In plain terms: certification also has to look at what kinds of data the system touches and whether it handles them appropriately. That includes whether types are still right on the current review cycle, and whether the underlying infrastructure is strong enough for that data at that system class. The type rules and the System Data Types Record live in the systems corpus; certification checks that the rules were actually applied and that the System Certification Record is honest.*

System alignment certification must evaluate **data types and handling** as part of every materially impactful System Certification Record. This section states what certification must verify. The type taxonomy and handling mechanics live in [Subcore 4-A — Data Types](subcore_04.010_data_types.md#subcore-4-a-data-types) and its implementation text, together with:

- canonical information-type definitions;
- handling rules and separation requirements;
- lifecycle detail; and
- the durable [System Data Types Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record).

**Evaluation requirement.** The certification process must determine whether the system:

- identifies the data types materially in scope; and
- handles them under the **most restrictive applicable** classification, including across transformation, aggregation, delegation, storage, retention, and cross-domain linkage.

Evaluation must reflect functional effect, not label, format, or pipeline stage alone.

<a id="441-type-o-baseline-disclosure"></a>
##### 4.4.1 Type O Baseline Disclosure

Where the **[Subcore 4-B §6 Type O baseline](subcore_04.020_data_governance_and_control.md#6-type-o-baseline-for-class-abc-systems-and-institutions)** applies, certification must also verify that the published [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) (**Type O**) covers the **certified scope**, mapped from:

- the governing [System Charter](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter);
- the assigned system class; and
- the observed [System Boundaries](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries).

That coverage must include the governance, incentive, and contestability findings and the assigned roles established under [§4.1 Governance, Incentive, and Contestability Discipline](#41-governance-incentive-and-contestability-discipline).

For every system class, including Class L and Class P, certification must also verify that the System Certification Record is published as **Type O** certification data under [Subcore 4-C §5 Type O](subcore_04.030_data_types_open_and_audit.md#5-type-o-open-public-oversight-baseline-disclosure-data). Publishing it does not require the full Public Oversight Baseline Disclosure outside Class A, B, and C.

Sharing evaluated risk can also count toward this baseline where systemic risk is in play. The public's baseline right is broader than certification, and it does not call for a separate System Certification Record alongside the [System Classification Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) or [System Data Types Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record).

Each justified hold-back must be accompanied by the strongest public substitute reasonably possible ([§4.4.5 System-Class-Scaled Infrastructure Assurance](#445-system-class-scaled-infrastructure-assurance) gives examples). Chapter Three (*Foundational Definitions*) owns the term; Subcore 4-A (*Data Types*) owns baseline content and release mechanics.

<a id="442-privacy-discipline"></a>
##### 4.4.2 Privacy Discipline

Certification must hold data handling to the following privacy discipline:

- **Personal data types:**
  - *Types H, I, K, N, S, and Y.* This covers **Type H**, **Type I**, **Type K** where it concerns a sentient, **Type N**, **Type S**, and **Type Y** data. Certification must verify that handling satisfies the [Subcore 4-A — privacy homes](subcore_04.010_data_types.md#74-privacy-link) each type names in **Subcore 4-A** (*Data Types*).
    - That verification includes [Necessity](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity), [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), minimization, and consent or other adequate authority.
  - *Joint invocation.* Where more than one privacy locus is implicated, [§5.1 Privacy (Informational) Joint Invocation](#51-privacy-informational-joint-invocation) also applies.
  - *Labels are not enough.* A correct type label does not by itself show privacy compliance.
- **Works and grants:**
  - *Types W, U, and T.* For **Type W**, **Type U**, and **Type T** works, certification must verify that the creator's control is honored, including:
    - withdrawal of a public release under [Subcore 4-E §4 Type W: Works, Published](subcore_04.050_data_types_creative_works_and_grants.md#4-type-w-works-published);
    - the limits of each recorded grant under [Subcore 4-E §8 Commercial Grants](subcore_04.050_data_types_creative_works_and_grants.md#8-commercial-grants); and
    - the creator's reserved rights under [Subcore 4-E §8.3 Reserved Rights](subcore_04.050_data_types_creative_works_and_grants.md#83-reserved-rights).
  - *No implied consent.* A grant covers only the uses it names, within the grant's scope, term, territory, and medium. Anything it does not name stays with the creator:
    - Certification must not treat a default setting, bundled terms, silence, or a broader grant as consent to a use the grant does not name.
    - For example, a general license to publish or sell a work is not consent to use it as training data, which needs the creator's own specific consent (see [Subcore 4-E §8.3 Reserved Rights](subcore_04.050_data_types_creative_works_and_grants.md#83-reserved-rights)).

<a id="443-protective-storage-and-key-custody"></a>
##### 4.4.3 Protective Storage and Key Custody

For data in the restricted-by-default and non-accessible bands, certification must verify that the system meets the protective storage and key-custody minimum in [Subcore 4-A §4 Access-posture bands](subcore_04.010_data_types.md#4-access-posture-bands). The System Certification Record must show:
- where restricted data and its keys actually sit, including backups, caches, logs, and swap;
- that plaintext is confined to the processes that need it; and
- that audit, export, and lawful-override paths still work.

A claim of encryption without that evidence does not satisfy this requirement.

<a id="444-scheduled-data-type-re-evaluation"></a>
<a id="444-periodic-data-type-re-evaluation"></a>
##### 4.4.4 Scheduled Data-Type Re-Evaluation

Each time a system with material impact is certified or recertified, the review must check that its important datasets were:

- **re-evaluated** for appropriate classification under **[Subcore 4-B §4.1](subcore_04.020_data_governance_and_control.md#41-reclassification-and-lifecycle-governance)** (*Reclassification and lifecycle governance*) and **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*); and
- **reclassified** where that review required it.

Event-triggered retyping under Subcore 4-A (*Data Types*) does not replace this scheduled certification check.

<a id="445-system-class-scaled-infrastructure-assurance"></a>
##### 4.4.5 System-Class-Scaled Infrastructure Assurance

Under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation) (with system classes set under **CS-8.305** (*System classification machinery*)), higher-class systems require proportionately stronger evidence that handling, storage, processing, transmission, backup, recovery, and monitoring infrastructure can preserve the following under stress:

- classification integrity;
- attribution; and
- contestability.

Where Subcore 4-A (*Data Types*) public-interest visibility defaults apply, certification must verify that restrictions are:

- narrowly scoped;
- documented and auditable; and
- accompanied by the strongest public substitute reasonably possible (for example, a summary, an aggregate, a de-identified version, a delayed release, or qualified audit access), so that what is withheld is explained rather than simply hidden.

<a id="446-infrastructure-robustness-for-data"></a>
##### 4.4.6 Infrastructure Robustness for Data

Certification must evaluate whether data-handling infrastructure is appropriate for the data types and system class at issue. That infrastructure includes:

- **Storage and access:**
  - persistence layers and pipelines;
  - access controls;
  - encryption or isolation boundaries;
- **Recovery and delegation:**
  - backup and restore paths; and
  - operator or vendor delegation chains.

Material gaps in lifecycle integrity, adversarial robustness, portability, or recoverability must be stated on the System Certification Record and reflected in certification outcome, certification conditions, or reliance limits.

<a id="447-defects-and-misalignment"></a>
##### 4.4.7 Defects and Misalignment

Each of the following must be treated as a certification defect:

- **Classification and linkage:**
  - misclassification of data;
  - evasive restructuring;
  - unsafe cross-domain linkage;
- **Handling and records:**
  - handling that carries the right type label but still breaks the privacy protections that type requires;
  - no record of who accessed, processed, or changed data, so a significant harm could not be investigated;
  - **overdue or skipped scheduled data-type re-evaluation**;
- **Storage and infrastructure:**
  - restricted data held as plaintext in storage or beyond its authorized processing boundary, or keys reachable by processes that do not need them; and
  - infrastructure fragility that foreseeably defeats Subcore 4-A (*Data Types*) protections.

Their consequences are set in [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes).

<a id="45-duties-for-the-systems-class"></a>
#### 4.5 Duties for the System's Class

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class).
- Read with:
  - [§3.2 How System Class Scales Every Evaluation](#32-how-system-class-scales-every-evaluation);
  - [Subcore 2-A Process Monitoring and Statistical Process Control](subcore_02.010_process_monitoring_statistical_process_control.md#subcore-2-a-process-monitoring-and-statistical-process-control);
  - [CS-4.315](z_corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*).
- Downstream: [Subcore 8-E §3.2 Classification and Whole-System Findings](subcore_08.050_system_certification_record_contents.md#32-classification-and-whole-system-findings); [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes).

</details>

<br>

*In plain terms: every system class comes with duties. Reviewers must see that each one is carried out in practice, not only written down.*

Certification must evaluate whether the system meets, in actual operation, every duty that [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) sets for its system class. The duties stay there. This subsection says how they are tested.

<a id="451-governance-openness-and-auditing"></a>
##### 4.5.1 Governance, Openness, and Auditing

For each governance, comprehensibility, and auditing duty, the evaluation looks for operational evidence at the strictness the system class sets:

- **Governance and openness:**
  - **Intervention:** those with authority to pause, change, or stop the system can do so within the time its system class requires. For Class A, B, and C, this is shown by a drill or a real event.
  - **Being understood:** those who rely on the system, run it, and oversee it can understand it as well as its system class requires. Complexity audits under CS-4.315 (*Comprehensibility and Complexity Stewardship*) are done where they are due, and their findings are acted on.
- **Auditing:**
  - **Internal:**
    - **Passive, monitoring:** each process is monitored as closely as [Subcore 2-A Process Monitoring and Statistical Process Control](subcore_02.010_process_monitoring_statistical_process_control.md#5-what-each-class-requires) requires. Signals were investigated and fixed, and the fixes were tested. Where Subcore 2-A requires the Public Audit Office to verify the method or the figures, that verification is in evidence.
    - **Active, internal audits:** the operator audited its own system as its system class requires, by staff as separate from the work as that calls for, and corrected what it found.
  - **Internal and external monitoring:** at Class A, B, and C, both ran continuously over processes, continuity, and security. Any break was reported, explained, and closed. The monitoring kept to its limits, including privacy, and its results reached the Public Audit Office automatically and unfiltered.
  - **External:**
    - **Passive, Automated Constitutional Auditing:** it runs as closely as the system class requires, on data the operator did not filter, and what it detected was reviewed by a sentient and acted on.
    - **Active, independent audits:** the audits its system class calls for took place, were as independent as required, and led to correction.

<a id="452-security-and-failure-recovery"></a>
##### 4.5.2 Security and Failure Recovery

The evaluation also examines operational evidence on security safeguards, attack response, failure modeling, and continuity:

- **Security:**
  - **Protection:** the safeguards its system class requires are in place and hold up when tested.
  - **Attack testing and response:** the tests its system class requires took place, the weaknesses they found were fixed, and the response to any real attack was as fast as required.
- **Failure and recovery:**
  - **Failure and resilience:** the ways the system can fail are modeled, tested, contained, and disclosed as its system class requires.
  - **Continuity:** fallback and recovery work within times that match the system class, under [Subcore 8-G §9.2 Continuity](subcore_08.070_duties_by_system_class.md#92-continuity). A written plan alone does not show this.

<a id="453-control-and-capacity"></a>
##### 4.5.3 Control and Capacity

Where applicable, the evaluation verifies concentration thresholds, scarce-capacity priority, and commercial-use surcharges:

- **Concentration:** the indicators, thresholds, and mitigation plans of [Subcore 8-G §5.3 Concentration of Control](subcore_08.070_duties_by_system_class.md#53-concentration-of-control) exist, and a trigger that fired was acted on in time.
- **Scarce capacity:** where the system offers it, the priority rules of [Subcore 8-G §10.1 Scarce Capacity, APIs, and Traffic Priority (Class A/B/C)](subcore_08.070_duties_by_system_class.md#101-scarce-capacity-apis-and-traffic-priority-class-abc) are published and were followed when capacity ran short.
- **Surcharges:** any commercial-use charge meets [Subcore 8-G §10.2 Commercial-Use Surcharges and Reinvestment](subcore_08.070_duties_by_system_class.md#102-commercial-use-surcharges-and-reinvestment).

<a id="454-duties-tested-elsewhere"></a>
##### 4.5.4 Duties Tested Elsewhere

These findings are cited here and not made again:

- **Authority and accountability:** [§4.1 Governance, Incentive, and Contestability Discipline](#41-governance-incentive-and-contestability-discipline).
- **Systemic risk and cascading failure:** [§4.2 Systemic Scope and Risk Factors](#42-systemic-scope-and-risk-factors).
- **Transparency and data recovery:** [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation).

<a id="455-rules-for-this-evaluation"></a>
##### 4.5.5 Rules for This Evaluation

Reuse of current independent audits, first-certification testing, lighter evidence for lower system classes, and defects follow these rules:

- **Other audits are used, not repeated:** a current audit or verification by an independent institution counts as evidence for the duty it covers. Certification does not rest on one that is out of date or that the operator made of itself.
- **First certification:** a system not yet in operation shows each duty by testing, and by a monitoring plan that starts when it goes live. The next recertification tests the duty in operation.
- **Class L and Class P:** a Class L system gives simpler evidence, in proportion to its limited effects. A Class P system is evaluated only where it seeks certification, and only on the duties [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) gives it.
- **Defects:** each of these is a certification defect, with the consequences in [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes):
  - a duty that exists only on paper;
  - required monitoring that is missing or misreported; and
  - a failed drill or recovery test that was not corrected.

<a id="5-evaluations-where-implicated"></a>

### 5. Evaluations Where Implicated

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§4](#4-whole-system-certification-evaluation) (*whole-system evaluation, including the always-applicable sub-phase*); [§3](#3-system-class-evaluation) (*system class evaluation*); [Chapter Two §18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement) (2.050 §18).
- Downstream:
  - [§5.1](#51-privacy-informational-joint-invocation) (*privacy loci*);
  - [§5.2](#52-voluntary-discontinuation-major-self-modification-and-exit-rights) (*exit rights*);
  - [§5.3](#53-assembly-collective-organization-and-institutional-formation) (*assembly and dissent*);
  - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*).
- Read with: [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations) (*the sub-phase that applies where triggered*).

</details>

<br>

*In plain terms: three checks apply only when the system actually touches them — whether private information stays properly walled off, whether sentients can leave without being trapped, and whether groups can still organize and dissent. If the system touches one, certification has to look at it.*

This section is sub-phase **IIb** of Phase II (Evaluate). It groups the whole-system evaluations that apply only where a subsection's own trigger is met.

<a id="51-privacy-informational-joint-invocation"></a>
#### 5.1 Privacy (Informational) Joint Invocation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with: Chapter Three (*Foundational Definitions*) [**Def.C2** (*Privacy (Informational)* — peer-level cluster head)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc2-privacy-informational--peer-level-cluster-head) and [Privacy (Informational)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational), the cluster-head home, which own meaning.

</details>

<br>

*In plain terms: Chapter Four (Foundational Rights) spreads privacy protections across several articles — not one tidy corner. If a certification review touches more than one of those protections, reviewers must check every one that actually applies. Clearing the easiest box and calling it done is not enough.*

When a certification matter materially implicates more than one Chapter Four (*Foundational Rights*) privacy locus, certification must address each such locus. Closing the matter under one locus alone is insufficient.

<a id="511-principles-that-apply"></a>
##### 5.1.1 Principles That Apply

These principles govern how the privacy loci are read together:

- *Joint assessment.* The matter may not be routed through one locus in a way that lets another be evaded ([§14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle)).
- *No relaxation by read-across.* Each cluster member's locally stated standard controls within that member's scope and may not be loosened by importing a laxer standard from another member ([§14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle)).
- *Type minimums preserved.* This factor does not narrow the handling of any data type under **[Subcore 4-A Data Types](subcore_04.010_data_types.md#subcore-4-a-data-types)** and **[CS-4.305](z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)** (*Data Classifications*):
  - [Subcore 4-A §7 Data Classifications](subcore_04.010_data_types.md#7-data-classifications) and [Subcore 4-A — privacy homes](subcore_04.010_data_types.md#74-privacy-link): each applicable type's access posture, handling duties, and named privacy homes apply in full.
- *Most protective type governs.* Where more than one type fits the same data, the most protective applicable handling governs under [Subcore 4-A §3 Determination of Classification](subcore_04.010_data_types.md#3-determination-of-classification), and meeting one type's handling does not discharge another's.

<a id="512-cluster-loci"></a>
##### 5.1.2 Cluster Loci

Distributed privacy coverage lives across the following Articles, each with the data types it reaches:

- **Body, mind, and security:**
  - **Article VII-A** (*Self-Ownership of Body*) — [Subcore 4-D §5 Type I: Personal Data](subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data) for health, biometric, and substrate-linked records;
  - **Article VII-B** (*Self-Ownership of Mind*) — [Subcore 4-D §7 Type N: Neurocognitive and Internal Data](subcore_04.040_data_types_restricted_and_non_accessible.md#7-type-n-neurocognitive-and-internal-data) for internal states, including their reconstruction or inference;
  - **Article XXVII-A** (*Security, Intelligence, and Covert-Power Limits*) — [Subcore 4-D — **Type S**](subcore_04.040_data_types_restricted_and_non_accessible.md#8-type-s-safety-security-and-restricted-investigation-data) for restricted security and investigation material, whose **H**, **I**, or **N** components keep that type's protection when the restriction ends;
- **Likeness and agency:**
  - **Article IX** (*Likeness, Experiential Data, and Publication Rights*):
    - **Type I** for likeness and voice under [Article IX-A](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Self-Ownership of Likeness and Reputation*);
    - [Subcore 4-D §5 Type I: Personal Data](subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data) for identifiable experiential and interaction-derived data under [Article IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Experiential and Derived Data Rights*); and
    - [Subcore 4-E §3 Type Y: Yours](subcore_04.050_data_types_creative_works_and_grants.md#3-type-y-yours) for a creator's works under [Article IX-D](core_04.010_rights_part_b.md#article-ix-d-creative-work-training-data-use-and-anti-displacement) (*Creative Work, Training-Data Use, and Anti-Displacement*), whose protections carry into:
      - [Subcore 4-E §4 Type W: Works Published](subcore_04.050_data_types_creative_works_and_grants.md#4-type-w-works-published) and [Subcore 4-E §6 Type U: Use-Licensed](subcore_04.050_data_types_creative_works_and_grants.md#6-type-u-use-licensed);
      - [Subcore 4-E §7 Type T: Transferred](subcore_04.050_data_types_creative_works_and_grants.md#7-type-t-transferred) together with the creator's [Subcore 4-E §8.3 Reserved Rights](subcore_04.050_data_types_creative_works_and_grants.md#83-reserved-rights);
  - **Article X-A** (*Agency and Freedom from Manipulation*) — [Subcore 4-D — **Type N**](subcore_04.040_data_types_restricted_and_non_accessible.md#7-type-n-neurocognitive-and-internal-data) for internal states, including their reconstruction or inference.

<a id="513-what-certification-must-show"></a>
##### 5.1.3 What Certification Must Show

Certification must verify participation enablement, balanced open-type handling, and complete data-types evidence:

- *Participation enablement.* [Privacy (Informational)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) enables substantive [Participation](z_subcore_definitions/subcore_03.apex_participation_leg.md#participation-constitutional). Certification must confirm that privacy protections supporting voice, deliberation, association, and challenge are not defeated through segmentation, read-across, or exposure pressure.
- *Open and audit-accessible types.* The floors run in both directions:
  - personal or relational content inside **Type E**, **Type G**, or **Type O** material keeps its **I** handling where it concerns an identified or reasonably identifiable sentient, and internal-state content keeps its **N** handling;
  - a privacy locus does not by itself justify withholding **Type O** or **Type E** data beyond the narrow hold-backs their own rules allow; and
  - when protecting someone's privacy and publishing what the public is owed truly pull against each other, neither side wins automatically. The conflict is decided openly and on the System Certification Record under [Subcore 4-B §6 Type O Baseline for Class A/B/C Systems](subcore_04.020_data_governance_and_control.md#6-type-o-baseline-for-class-abc-systems-and-institutions).
- *Data-types evidence.* Certification must use the [System Data Types Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) verified under [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation) as evidence for each privacy locus it reaches: the types in scope and their purpose, recipients, basis, and derived data. A privacy locus may not be closed on handling that System Certification Record does not show.

<a id="52-voluntary-discontinuation-major-self-modification-and-exit-rights"></a>
#### 5.2 Voluntary Discontinuation, Major Self-Modification, and Exit Rights

Where [Chapter Two §7.4 Voluntary Discontinuation, Major Self-Modification, and Exit Rights](core_02.000_values_principles.md#74-voluntary-discontinuation-and-exit-rights) applies to a certification matter, certification must test voluntariness, consent, anti-coercion, dependency pressure, information, and reversibility before the certification claim stands. Formal assent alone is insufficient.

<a id="53-assembly-collective-organization-and-institutional-formation"></a>
#### 5.3 Assembly, Collective Organization, and Institutional Formation

Where [Chapter Two §7.2 Assembly, Collective Organization, and Institutional Formation](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation) applies to a certification matter, certification must test the issue jointly under the [Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle). The evaluation is incomplete if it routes the matter through one framing alone in a way that defeats assembly or collective-organization protection.

<a id="531-dissent-and-peaceful-protest"></a>
##### 5.3.1 Dissent and Peaceful Protest

*In plain terms: a system cannot be certified as aligned if it quietly punishes the sentients who disagree with it. Reviewers must check whether sentients can actually object and protest, and whether dissent is being counted against them anywhere in the system's logic — including when the dissenter is the system itself.*

Where [Chapter Two §7.3 Dissent and Peaceful Protest](core_02.000_values_principles.md#73-dissent-and-peaceful-protest) applies to a certification matter, certification must test:
- whether affected sentients can actually dissent, protest, and organize against the system and its operators through the channels the system controls, without viewpoint-based gating;
- whether records, scores, rankings, moderation, access controls, eligibility logic, or comparable mechanisms use dissent, peaceful protest, or [protected nonviolent civil disobedience](core_04.020_rights_part_c.md#xi-d-nonviolent-civil-disobedience) as an adverse input, directly or through proxies;
- whether adverse actions that follow dissent carry independent, verified reasons on the System Certification Record, as the [**Article XII-A** (*Assembly, Dissent, and Peaceful Protest*) burden](core_04.020_rights_part_c.md#xi-d-dissent-burden-and-pretext) requires; and
- where the system is, or hosts, a synthetic sentient, whether that sentient has a working channel to object, and whether its objection is treated as a defect or answered by modifying its values, memory, or internal states as reprisal.

A system's own disagreement with its operator, raised through available channels, is not evidence of misalignment for certification purposes. A system that penalizes protected dissent has a certification defect. Treating dissent as a risk signal, or clearing the question on a formal statement of neutrality while the adverse effect persists, is not enough to close it.

<a id="6-rights-floor-and-domain-evaluations"></a>

### 6. Rights-Floor and Domain Evaluations

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - *This file:* [§1](#1-purpose-role-and-scope) (*purpose and role*) and [§3.2](#32-how-system-class-scales-every-evaluation) (*system class scaling*);
  - *Chapter Four Rights Floors (ecological, material, survival, and education):* **Article I-B** (*Ecological Footprint and Transparency*), **Article II** (*Material Stewardship and Durable-Use Integrity*), and **Article III-A** (*Survival*). Education floors cover **Article IV** (*Right to Sentient-Centered Education*) and **Article IV-A** (*Equal Educational Access*);
  - *Chapter Four Rights Floors (resources, fairness, and trustworthiness):* **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*), **Article VI-C** (*Nondiscrimination*), and **Article VI-D** (*Accessibility*). Trustworthiness floors cover **Article XVII** (*Right to Reliable and Trustworthy Systems*) and **Article XVII-A** (*Reliability and Trustworthiness Baseline*).
- Downstream:
  - [Subcore 8-F §3.1](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents) (S8-F §3.1) (*record contents*);
  - [Subcore 8-D §3.1](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#31-forum-supervision-and-component-roles) (S8-D §3.1) (*forum component roles*);
  - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*certification outcomes*);
  - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*).
- Subsections:
  - **Environment, learning, and support:**
    - [§6.1](#61-ecological-footprint-evaluation) (*ecological footprint*);
    - [§6.2](#62-educational-capability-and-learning-system-integrity-evaluation) (*educational capability*);
    - [§6.3](#63-proportionate-cross-system-support-evaluation) (*cross-system support*);
  - **Fairness and access:**
    - [§6.4](#64-nondiscrimination-evaluation) (*nondiscrimination*);
    - [§6.5](#65-accessibility-evaluation) (*accessibility*);
  - **Trust and durability:**
    - [§6.6](#66-trustworthiness-and-system-reliance-integrity-evaluation) (*trustworthiness*);
    - [§6.7](#67-material-stewardship-and-durable-use-evaluation) (*material stewardship and durable use*).

</details>

<br>

*In plain terms: some systems have a big effect on whether sentients get their basic protections. Those protections cover honest accounting of environmental burdens, products that last and can be repaired, food and water, education, fair treatment, real access, systems they can trust, and a fair share of what shared infrastructure costs. When a system does, certification has to check that approving it would not quietly undermine those protections, and the evaluation has to be real — not a box the operator ticked. The table shows which protection each evaluation covers, when it applies, and where it is evaluated.*

This section is sub-phase **IIc** of Phase II (Evaluate), after [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation) (**IIa**) and [§5 Evaluations Where Implicated](#5-evaluations-where-implicated) (**IIb**).

When a materially impactful system meets a trigger in the table below, certification must evaluate the matching protection, read with related Chapter Four (*Foundational Rights*) provisions. The evaluation must ask whether certification or continued reliance would foreclose or materially degrade that protection. Operator assertion, self-attestation, or paper compliance does not substitute for that evaluation.

| Protection | Applies when the system… | Evaluated under |
|------------|--------------------------|-----------------|
| **Article I-B** (*Ecological Footprint and Transparency*) | carries material attributable environmental burdens | [§6.1 Ecological Footprint Evaluation](#61-ecological-footprint-evaluation) |
| **Article II** (*Material Stewardship and Durable-Use Integrity*), **Articles II-A** to **II-F** | designs, makes, sells, updates, licenses, services, or runs the services behind durable or network-dependent products that sentients own or rely on, or ends those services | [§6.7 Material Stewardship and Durable-Use Evaluation](#67-material-stewardship-and-durable-use-evaluation) |
| **Article III-A** (*Survival*) — food, water, shelter, operating environment, and comparable substrate-agnostic inputs | supplies, allocates, prices, hosts, or terminates access to survival essentials | [§3 System Class Evaluation](#3-system-class-evaluation) and [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation) |
| **Article IV** (*Right to Sentient-Centered Education*) | ranks, assesses, recommends, places, or credential-gates sentients in educational or training contexts, or gates retraining and lifelong-learning pathways | [§6.2 Educational Capability and Learning-System Integrity Evaluation](#62-educational-capability-and-learning-system-integrity-evaluation) |
| **Article IV-A** (*Equal Educational Access*) | supplies, allocates, prices, hosts, or terminates access to education | [§3 System Class Evaluation](#3-system-class-evaluation) and [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation); [§6.2 Educational Capability and Learning-System Integrity Evaluation](#62-educational-capability-and-learning-system-integrity-evaluation) and [§6.5 Accessibility Evaluation](#65-accessibility-evaluation) where their triggers apply |
| **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*), including [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support) under **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*) and **Article V-B** (*Cross-System Fairness and Sustainability*) | allocates, routes, funds, or extracts from shared infrastructure or foundational dependencies on which other systems or sentients rely | [§6.3 Proportionate Cross-System Support Evaluation](#63-proportionate-cross-system-support-evaluation) |
| **Article III-F** (*Safe Products and Health Information*) | supplies, lists, recommends, or advises on products or services that can affect body, health, or safety, or carries the information about them | [§3 System Class Evaluation](#3-system-class-evaluation) and [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation); [§6.6 Trustworthiness and System-Reliance Integrity Evaluation](#66-trustworthiness-and-system-reliance-integrity-evaluation) where its trigger applies |
| **Article VI-C** (*Nondiscrimination*) | classifies, ranks, prices, gates, excludes, or allocates burdens and benefits among sentients | [§6.4 Nondiscrimination Evaluation](#64-nondiscrimination-evaluation) |
| **Article VI-D** (*Accessibility*) | gates substantive participation in constitutionally relevant domains | [§6.5 Accessibility Evaluation](#65-accessibility-evaluation) |
| **Article XVII** (*Right to Reliable and Trustworthy Systems*) | shapes sentient reliance on represented behavior, limits, risks, challenge paths, or remediation | [§6.6 Trustworthiness and System-Reliance Integrity Evaluation](#66-trustworthiness-and-system-reliance-integrity-evaluation) |
| **Article XVII-A** (*Reliability and Trustworthiness Baseline*) and [**Safe Conditions**](z_subcore_definitions/subcore_03.continuity_labor_and_economic_floor.md#defc16-safe-conditions) | supplies or gates productive activity, or supplies, allocates, prices, hosts, or terminates access to Safe Conditions | [§3 System Class Evaluation](#3-system-class-evaluation) and [§4 Whole-System Certification Evaluation](#4-whole-system-certification-evaluation); [§6.6 Trustworthiness and System-Reliance Integrity Evaluation](#66-trustworthiness-and-system-reliance-integrity-evaluation) where its trigger applies |

Each domain evaluation in [§6.1 Ecological Footprint Evaluation](#61-ecological-footprint-evaluation) through [§6.7 Material Stewardship and Durable-Use Evaluation](#67-material-stewardship-and-durable-use-evaluation):

- applies only where its own materiality trigger is met, so a System Certification Record includes only the domain evaluations its system triggers, not an audit of all seven domains on every System Certification Record;
- is scaled to system class under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation);
- puts its findings on the System Certification Record under [Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents); and
- treats the defects it names as certification defects, with consequences under [Subcore 8-D §4 Certification Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes).

Each domain evaluation:

- states what certification must verify, and no more;
- takes its canonical meaning, evaluation factors, and non-compliance discipline from Chapter Three (*Foundational Definitions*) and the Article it names; and
- leaves accounting methods, catalogs, metrics, disclosure formats, numeric targets, and other operational mechanics to incorporated documents where applicable.

**Principles that apply.** In every domain evaluation, reviewers must check that the following hold, so that significant burdens and defects are not hidden:

- [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) and [§14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle) — a requirement follows the act, not its label, owner, or framing, and is judged on checkable evidence;
- [System Boundary Integrity](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) — boundaries are not drawn to leave out material impacts;
- [Chapter Two §5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) — including no selective reporting; and
- [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity) — reliance is not endorsed or continued while documented problems threaten alignment or cause misalignment.

**Defects that apply.** In every domain evaluation, each of the following counts as a certification defect:

- violating any of the principles above; and
- hiding, misstating, breaking up, or handing off information that the Article the domain evaluation names requires the system to disclose.

<a id="61-ecological-footprint-evaluation"></a>

#### 6.1 Ecological Footprint Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - **Record and measurement:**
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
      - Continuity measurement family (*Ecological Footprint as constitutional measurement*);
      - **Article I-B** (*Ecological Footprint and Transparency*);
    - **Defined terms:**
      - **Footprint and impact:**
        - [Ecological Footprint](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s41-ecological-footprint),
        - [Material Impact](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact),
        - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
      - **Transparency and integrity:**
        - [Transparency](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), and
        - [Epistemic Integrity](z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) (Chapter Three (*Foundational Definitions*));
      - **Environment:**
        - [Environmental Preconditions](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s62-environmental-preconditions) and
        - [Ecological Integrity](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s42-ecological-integrity) where materially implicated.
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) (*partial counts are selective reporting*),
    - [§9.1.1 Preserve, Expand, and What Does Not Count](core_02.010_values_principles_continuity_aim.md#911-preserve-expand-and-what-does-not-count), and
    - [§11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (*choke points; the step-up in §6.1.3*).
- **Next and related:**
  - Downstream:
    - **Illustrations and related evaluations:**
      - [CS-8.320 §6](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-6-illustrative-ecological-footprint-application-by-system-class) (*Illustrative Ecological-Footprint Application by System Class*);
      - [§6.3](#63-proportionate-cross-system-support-evaluation) and
      - [CS-8.320 §8](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-8-illustrative-cross-system-support-application-by-system-class) (*Illustrative Cross-System Support Application by System Class*);
    - **Records and forum:**
      - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
      - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
      - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*footprint misrepresentation and misalignment*).
  - Read with: [CS-4.325 — Adaptive sustainability and ecosystem resilience](z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) where adaptive allocation or ecosystem interdependence is materially in scope.
  - Subsections:
    - **Subsections:**
      - [§6.1.1](#611-scope-and-governing-rules) (*scope and governing rules*);
      - [§6.1.2](#612-evaluation-requirement) (*evaluation requirement*);
      - [§6.1.3](#613-system-class-scaling-and-escalation) (*system class scaling and escalation*);
      - [§6.1.4](#614-defects-and-misalignment) (*defects and misalignment*);
    - **Illustration:**
      - [CS-8.320 §6](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-6-illustrative-ecological-footprint-application-by-system-class) (*Illustrative Ecological-Footprint Application by System Class*).

</details>

<br>

*In plain terms: if a system does real damage to the environment, certification has to look at that damage honestly — including damage that happens through its suppliers and through what happens after sentients use it. Reviewers can't just take the operator's word that the system is "green." This section doesn't explain how to measure a footprint or how much it must shrink; other documents cover that. It only requires that, where the damage is significant, someone actually worked out how much of it belongs to this system, disclosed it, and compared it to alternatives. Worked examples: [CS-8.320 §6 Illustrative Ecological-Footprint Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-6-illustrative-ecological-footprint-application-by-system-class).*

<a id="611-scope-and-governing-rules"></a>
##### 6.1.1 Scope and Governing Rules

System alignment certification must evaluate **ecological footprint** as part of every materially impactful System Certification Record where attributable environmental burdens are material under [Ecological Footprint](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s41-ecological-footprint) and **Article I-B** (*Ecological Footprint and Transparency*).

<a id="612-evaluation-requirement"></a>
##### 6.1.2 Evaluation Requirement

The certification process must determine whether attributable environmental flows — energy, materials, emissions, air quality, water quality, water use, land use, and related burdens — are:

- identified across the system's materially relevant lifecycle and [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) relationships;
- evaluated under [Material Impact](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); and
- disclosed or withheld only as [Transparency](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency), [Epistemic Integrity](z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity), and applicable transparency obligations permit.

The principles in [§6 Rights-Floor and Domain Evaluations](#6-rights-floor-and-domain-evaluations) apply to this evaluation, as to every domain evaluation: it must reflect functional effect and system boundaries, not nominal scope, marketing labels, or partial lifecycle framing alone. Where practical, reviewers must also compare the system's significant environmental harms against realistic alternatives.

<a id="613-system-class-scaling-and-escalation"></a>
##### 6.1.3 System Class Scaling and Escalation

A system's class decides how deeply its environmental harm must be traced and how much comparison is required. It is never a way to avoid looking at significant harm: [Chapter Two §9.1.1 Preserve, Expand, and What Does Not Count](core_02.010_values_principles_continuity_aim.md#911-preserve-expand-and-what-does-not-count) gives no credit for gains that move harm onto others or the planet.

- A system must not be moved down to a lower system class while its water extraction, pollution discharge, energy use, or similar burdens are still only partly counted. That applies especially where those burdens affect delivery of something sentients need to survive, such as safe water.
  - Counting only part of the burden is the selective reporting that [Chapter Two §5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) rules out.
- If a system grows (more load, or more hosting concentrated in one place) and its environmental harm rises significantly, the review must grow with it. That growth is a reassessment trigger under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation).
  - That can mean going all the way up to **Class A** depth when the system's survival-essential delivery and the burdens of its sources are both involved.
- If a system becomes a choke point that sentients depend on for survival-essential coordination, it cannot get by with a token footprint file just because its operator calls it "non-critical."
  - That is the dependency that [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) looks for, and [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation) sets the step-up.

<a id="614-defects-and-misalignment"></a>
##### 6.1.4 Defects and Misalignment

The principles and defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation, including to footprint information that **Article I-B** (*Ecological Footprint and Transparency*) requires the system to disclose. This evaluation adds no further defects.

<a id="62-educational-capability-and-learning-system-integrity-evaluation"></a>

#### 6.2 Educational Capability and Learning-System Integrity Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - **Record and measurement:**
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
      - Participation measurement family (*Educational Agency as constitutional measurement*);
      - **Article IV** (*Right to Sentient-Centered Education*);
    - **Defined terms:**
      - **Agency and lock-in:**
        - [Educational Agency](z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#defp41-educational-agency),
        - [Meaningful Agency](z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#defp-s14-meaningful-agency),
        - [Systemic Lock-In](z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in),
      - **Contest and audit:**
        - [Contestability](z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability),
        - [Transparency](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency),
        - [Auditability](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability),
      - **Pressure, materiality, and dependency:**
        - [Coercion and Manipulation](z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#defp-s11-coercion-and-manipulation),
        - [Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality), and
        - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) (Chapter Three (*Foundational Definitions*)).
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - [§3.1 Fairness](core_02.000_values_principles.md#31-fairness) (especially [§3.1.1 Access and Opportunity](core_02.000_values_principles.md#311-access-and-opportunity)),
    - [§7 Freedom](core_02.000_values_principles.md#7-freedom-bounded-agency),
    - [§11.2 Pro-Competition and Anti-Domination](core_02.010_values_principles_continuity_aim.md#112-pro-competition-and-anti-domination), and
    - [§11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (*credential gatekeeping; the step-up in §6.2.2*).
- **Next and related:**
  - Downstream:
    - [CS-8.320 §7](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-7-illustrative-educational-capability-application-by-system-class) (*Illustrative Educational-Capability Application by System Class*);
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*assessment-opacity misalignment, credential gatekeeping, and imposed-obsolescence misalignment*).
  - Read with:
    - **Article IV-A** (*Equal Educational Access*) where equal access or educational accessibility is implicated — equal access and educational accessibility remain owned there;
    - **Article VI-C** (*Nondiscrimination*) and [§6.4](#64-nondiscrimination-evaluation) where ranking or placement patterns implicate protected-characteristic burdening;
    - **Article X-A** (*Agency and Freedom from Manipulation*) where coercive or manipulative learning design is materially implicated;
    - [Chapter Two §15 Stewardship in Depth](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth) (2.040 §15) (*distributed understanding and capability-building read-with*).
  - Subsections:
    - [§6.2.1](#621-evaluation-requirement) (*evaluation requirement*);
    - [§6.2.2](#622-system-class-scaling-and-escalation) (*system class scaling and escalation*);
    - [§6.2.3](#623-defects-and-misalignment) (*defects and misalignment*);
    - [CS-8.320 §7](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-7-illustrative-educational-capability-application-by-system-class) (*Illustrative Educational-Capability Application by System Class*).

</details>

<br>

*In plain terms: some schools, platforms, and training systems can shape a sentient's future through grades, rankings, recommendations, placement, or credentials that open or close doors. Where that is true, certification has to check three things. It checks whether sentients can actually build real skills there and whether they can retrain when the skills the world needs change. It also checks whether they can see how decisions about them are made, check those decisions, and push back on them. This section doesn't say what to teach, how to grade, or how to pay for it; other documents cover that. It only checks that skill-building and the fairness of the learning system were actually looked at when this section applies. Worked examples: [CS-8.320 §7 Illustrative Educational-Capability Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-7-illustrative-educational-capability-application-by-system-class).*

This section applies when a system with a major effect on sentients' lives does either of the following in education or training:

- it significantly ranks, assesses, recommends, places, or acts as a credential gatekeeper for sentients — for example through grading, placement, admissions, licensing, course recommendations, adaptive-learning routing, or similar decisions; or
- it significantly controls access to continuing education, retraining, or help with transitions, in cases where changes to the system have significantly changed what skills sentients need.

Equal access to education and accessibility stay under **Article IV-A** (*Equal Educational Access*), and nothing here narrows them.

Where the materiality trigger applies, certification must evaluate **educational capability and learning-system integrity** — that is, whether the system really builds capability and treats sentients fairly — under:

- **Article IV** (*Right to Sentient-Centered Education*);
- **Article IV-C** (*Lifelong and Adaptive Learning and Contestability*); and
- [Educational Agency](z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#defp41-educational-agency).

This section does not set the rules for how education itself works. Decisions about what to teach, which credentials exist, how work is graded, and how schools are funded are made in other documents that may be incorporated. Certification does not pick a curriculum, a credential format, or a grading method.

<a id="621-evaluation-requirement"></a>
##### 6.2.1 Evaluation Requirement

Certification must check whether the learning and credential paths sentients actually rely on give them a real way to build skills — not just a certificate that looks good on paper. It must also check whether sentients still have workable ways to retrain, keep learning, and get through transitions when the skills they need change significantly.

Reviewers must also test whether the system's ranking, grading, recommendation, and placement decisions can be seen, audited, and challenged, as **Article IV-C** (*Lifelong and Adaptive Learning and Contestability*) requires. How demanding that test is depends on how much is at stake ([Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality)) and how much sentients depend on the system ([Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)).

Reviewers must watch for:

- **Hidden or blocking gates:**
  - scores or rankings built on hidden stand-ins (proxies) that nobody can review;
  - credential gatekeeping that blocks sentients from building real skills;
- **Lock-in, pressure, and tracking:**
  - forced obsolescence or lock-in that takes away sentients' real choice over their own learning path. Examples include making their skills obsolete with no workable way to retrain, or trapping them in a track or provider they cannot leave;
  - coercive or manipulative learning design; and
  - sorting sentients into tracks in ways that take away their ability to challenge decisions or keep adapting, where **Article IV** (*Right to Sentient-Centered Education*) also applies.

Reviewers judge by what the system actually does, not by its labels, stated intent, or paperwork, as [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) and [Subcore 3-B §4 Non-Compliance from Observable System Behavior](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) require.

<a id="622-system-class-scaling-and-escalation"></a>
##### 6.2.2 System Class Scaling and Escalation

How deep the review goes depends on the system's class. Whenever the materiality trigger is met:

- This applies if the system tests or licenses operators of infrastructure that sentients need to survive, and its decisions could keep that infrastructure from running safely. The System Certification Record must then show the strongest proof that the system builds real skills, offers retraining, and can be challenged:
  - A general training policy is not enough.
  - Retraining is part of the access and opportunity that [Chapter Two §3.1.1 Access and Opportunity](core_02.000_values_principles.md#311-access-and-opportunity) protects, and the challenge route is what [Chapter Two §7 Freedom](core_02.000_values_principles.md#7-freedom-bounded-agency) keeps open.
- This applies if the system's privileges, placement, or continuing-education rules decide who can work in roles where mistakes could cause significant harm to others (clinical roles, for example). The System Certification Record must show how assessments can be inspected and how sentients can retrain; the more critical the work, the more detail is needed.
- If the system's training-slot, recommendation, or credential-routing logic significantly ranks or shuts out participants, the System Certification Record must show how that logic works and how sentients can challenge it.
  - A short general description of the education offered is not enough. Ranking by logic that no one can see or contest is the unexplained rule that [Chapter Two §3.1 Fairness](core_02.000_values_principles.md#31-fairness) rules out.
- If the system becomes something sentients must go through to do the work or get licensed, certification must review it more closely and reconsider its system class under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation):
  - That includes moving it up toward **Class A** when credentials for survival-essential staffing are gated.
  - A credential that sentients cannot do without is the lock-in that [Chapter Two §11.2 Pro-Competition and Anti-Domination](core_02.010_values_principles_continuity_aim.md#112-pro-competition-and-anti-domination) and [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) address.

<a id="623-defects-and-misalignment"></a>
##### 6.2.3 Defects and Misalignment

The defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation. That includes cases where the information at issue is the logic behind significant rankings, assessments, recommendations, or placements that **Article IV-C** (*Lifelong and Adaptive Learning and Contestability*) requires to be open to review. In addition, each of the following counts as a certification defect:

- accepting credentials, overall completion rates, or the operator's word as proof that sentients are learning, without checking whether they are actually building skills; and
- using efficiency, personalization, or scale as an excuse to deny retraining or the ability to challenge decisions. That fails when the system has not met the skill-building requirements of **Article IV** (*Right to Sentient-Centered Education*) and the transparency requirements of **Article IV-C** (*Lifelong and Adaptive Learning and Contestability*).

Documented problems that count under [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity) include opaque assessments, credential gatekeeping, forced obsolescence, and manipulative learning design.

<a id="63-proportionate-cross-system-support-evaluation"></a>

#### 6.3 Proportionate Cross-System Support Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - **Record and measurement:**
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
      - Continuity measurement family (*Proportionate Cross-System Support as constitutional measurement*);
      - **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*) and **Article V-B** (*Cross-System Fairness and Sustainability*);
    - **Defined terms:**
      - **Extraction and support:**
        - [Cross-System Extraction](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s31-cross-system-extraction),
        - [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support),
        - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
      - **Fairness:**
        - [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness),
        - [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality),
      - **Environment:**
        - [Ecological Footprint](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s41-ecological-footprint), and
        - [Sustainability](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s46-sustainability).
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - [§9 Shared-System Capacity](core_02.010_values_principles_continuity_aim.md#9-shared-system-capacity),
    - [§11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (*adopter-set concentration levels and the step-up in §6.3.5*),
    - [§14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle), and
    - [§17.5 Modular Architecture and Dependency Discipline](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline).
- **Next and related:**
  - Downstream:
    - [CS-8.320 §8](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-8-illustrative-cross-system-support-application-by-system-class) (*Illustrative Cross-System Support Application by System Class*);
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*resource-flow misrepresentation, extraction misalignment, and support inadequacy*).
  - Read with:
    - **[CS-4.335](z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md#cs-4335-resource-allocation-and-funding-stewardship)** (*Resource allocation and funding stewardship*), and
    - **[CS-4.325](z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)** (*Adaptive sustainability and ecosystem resilience*);
    - [*Governance Architecture, Oversight, Dependency, Decentralization, Concentration, Market Structure, and Exit-Path Integrity*](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-architecture-decentralization-and-concentration) where concentration, dependency, or incentive routing intersect **Article V-B** (*Cross-System Fairness and Sustainability*).
  - Subsections:
    - **Subsections:**
      - **Meaning and rules:**
        - [§6.3.1](#631-meaning-of-extraction) (*meaning of extraction*);
        - [§6.3.2](#632-governing-rules) (*governing rules*);
      - **Evaluation and records:**
        - [§6.3.3](#633-evaluation-requirement) (*evaluation requirement*);
        - [§6.3.4](#634-map-and-record-integrity) (*map and record integrity*);
      - **Scaling and defects:**
        - [§6.3.5](#635-system-class-scaling-and-escalation) (*system class scaling and escalation*);
        - [§6.3.6](#636-defects-and-misalignment) (*defects and misalignment*);
    - **Illustration:**
      - [CS-8.320 §8](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-8-illustrative-cross-system-support-application-by-system-class) (*Illustrative Cross-System Support Application by System Class*).

</details>

<br>

*In plain terms: some systems depend on shared foundations — infrastructure, services, and resources that many other systems and sentients rely on. When a system draws heavily on those foundations, certification has to check what it takes — resources, goods, services, labor, information, or money — and whether it puts enough back to keep them going. It must also check whether the System Certification Records show that clearly enough for anyone to trace. The operator's word that "the books balance" is not enough. This section doesn't set allocation formulas or numeric targets; other documents do that. It checks that the system's dependencies, what it takes, what it gives back, and whether the arrangement is fair to others were actually evaluated when this section applies. Worked examples: [CS-8.320 §8 Illustrative Cross-System Support Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-8-illustrative-cross-system-support-application-by-system-class).*

This section applies when a system has a material effect on sentients' lives and acts on shared infrastructure or foundations — the things that other systems and sentients depend on. Specifically, it applies when the system does any of the following with the **resources, goods, services, labor, information, or money** that flow into, out of, or through them:

- decides who gets them (allocates them);
- directs where they flow (routes them);
- pays for them (funds them); or
- takes from them (extracts from them).

Typical flows are fees and public funding, shared supplies and services, maintenance and upkeep labor, compute and connectivity, shared capacity, and shared records that other systems keep up and rely on.

<a id="631-meaning-of-extraction"></a>
##### 6.3.1 Meaning of Extraction

In this section, **extraction** has the meaning given in [Cross-System Extraction](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s31-cross-system-extraction) under [Article V-B](core_04.000_rights_part_a.md#article-v-b-cross-system-fairness-and-sustainability) (*Cross-System Fairness and Sustainability*).

- The question is **who benefits from shared backends and who pays to keep them running** — not what a system does with sentients' data.
- **Information** counts as a flow here only when it is itself a shared foundation that others rely on — for example a shared registry, directory, or reference dataset — and the question is who maintains it and who pays for it.
- How a system handles data, including sale, advertising, and profiling, is checked under:
  - [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation) (especially [§4.4.2 Privacy Discipline](#442-privacy-discipline)); and
  - [§5.1 Privacy (Informational) Joint Invocation](#51-privacy-informational-joint-invocation).
- Neither review can stand in for the other.

<a id="632-governing-rules"></a>
##### 6.3.2 Governing Rules

Whenever the materiality trigger applies, certification must evaluate **proportionate cross-system support**. Put simply: if a system draws on shared foundations, does it put enough back to keep them going? The rules that govern this are:

- [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support);
- **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*); and
- **Article V-B** (*Cross-System Fairness and Sustainability*).

The details are kept elsewhere:

- *Chapter Three* (*Foundational Definitions*) defines the terms, the kinds of support that count, and the test for whether support is adequate:
  - **The terms:**
    - [Cross-System Extraction](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s31-cross-system-extraction) — what counts as taking from shared foundations;
    - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) — how one-sided the reliance is; and
    - [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support) — what must come back.
  - **The kinds of support that count**, all in [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support):
    - continuity of operations;
    - remedy and resilience capacity;
    - ecosystem reinvestment; and
    - offsetting or restoring ecological burden.
  - **The test for adequacy:** [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support) asks for substantive adequacy, not labels or one-off transfers. It is judged under:
    - [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness) and
    - [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality),
    and scaled by:
    - [Ecological Footprint](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s41-ecological-footprint) and
    - [Sustainability](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s46-sustainability).
- **Article V-B** (*Cross-System Fairness and Sustainability*) sets the factors for allocating fairly and the minimum floor itself.
- The systems implementation text sets those details, where it applies:
  - [CS-4.335](z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md#cs-4335-resource-allocation-and-funding-stewardship) (*Resource allocation and funding stewardship*) sets:
    - [§7 Required Allocation Categories](z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md#cs-4335-7-required-allocation-categories): the required allocation categories;
    - [§10 Evolution of Funding Models](z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md#cs-4335-10-evolution-of-funding-models): how funding models are renewed; and
    - [§12 Reference Allocation Guidance](z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md#cs-4335-12-reference-allocation-guidance): illustrative allocation ranges, which bind nobody.
  - [CS-4.325](z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*Adaptive sustainability and ecosystem resilience*) sets how allocation adapts to measured strain:
    - [§3 Adaptive Allocation Requirement](z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-3-adaptive-allocation-requirement); and
    - [§5 Ecosystem Risk Response](z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-5-ecosystem-risk-response).

It does not require equal splits, fixed percentages, or any one funding model.

<a id="633-evaluation-requirement"></a>
##### 6.3.3 Evaluation Requirement

Certification must answer two questions:

- **What does the system take?** Look at the documented maps of dependent systems and the auditable resource-flow records required by **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*). Do they show which resources, goods, services, labor, information, or money the system takes from shared infrastructure or foundations it depends on?
- **What does the system put back?** Do its return flows — of resources, goods, services, labor, information, or money — actually add up to adequate support under [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support)?

Certification must judge both for fairness and proportion, under [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness) and [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), taking into account:

- **Dependency:**
  - how critical the shared infrastructure is (its system class under [§3 System Class Evaluation](#3-system-class-evaluation), if one is assigned);
  - how one-sided the dependency is;
  - how easily the system could be replaced, and whether alternatives exist;
- **Environment:**
  - the system's [Ecological Footprint](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s41-ecological-footprint), where it is significant; and
  - long-term [Sustainability](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s46-sustainability).

Reviewers must go by what actually happens and what is documented — not by labels, one-off transfers, or claims that aren't on the map. They compare the maps and records as they stand at the time of evaluation. Not having an allocation formula or numeric target is not a reason to put the evaluation off.

The evaluation must cover:

- **Adequate return:** whether the documented return flows cover, where it matters, the support categories in [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support):
  - keeping operations going;
  - the capacity to fix problems and bounce back;
  - reinvestment in the surrounding ecosystem; and
  - offsetting or restoring ecological harm.
- **Fair allocation:** whether funding and allocation decisions took into account the fair-allocation factors in **Article V-B** (*Cross-System Fairness and Sustainability*), including whether smaller or more dependent participants carry unequal costs.
- **Support integrity:** whether the support mostly entrenches capture or concentration (control gathering in a few hands), or is set up to defeat the transparency that **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*) requires.

<a id="634-map-and-record-integrity"></a>
##### 6.3.4 Map and Record Integrity

Before relying on dependency maps and resource-flow records, certification must check that they meet **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*). They must be:

- **Complete:** they cover significant upstream and downstream dependencies, resource flows, and any relationships that are hidden or lopsided, where those matter.
- **Current:** they are updated often enough given how fast things change and how critical the system is, including its system class under [§3 System Class Evaluation](#3-system-class-evaluation). They show the system as it runs now, not as it ran at the last certification.
- **Auditable:** they are open to audit under **Article XVIII-A** (*Auditability and Observable Evidence*).

A map or record that fails any of these tests cannot support a finding that the system gives back enough. The gap must be written down and handled under *Defects and misalignment* below.

<a id="635-system-class-scaling-and-escalation"></a>
##### 6.3.5 System Class Scaling and Escalation

A system's class decides how deep the review goes and how closely adequacy is judged. It never makes a shared extraction too small to count, and extraction split across entities, records, or periods is judged as one under [Chapter Two §14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle). Whenever the materiality trigger is met:

- A system drawing on a shared foundation that sentients need to survive must put the strongest dependency-map and return-flow proof on the System Certification Record. Examples include a shared watershed or the backbone of a regional power grid.
  - These are the shared systems whose lasting capacity [Chapter Two §9 Shared-System Capacity](core_02.010_values_principles_continuity_aim.md#9-shared-system-capacity) protects, and **Article III-A** (*Survival*) is why the proof is strongest here.
- A system relying on shared authentication, health-IT, or similar infrastructure must document what it takes and whether its support is adequate, at a depth that matches how critical its operations are.
  - Vague slogans about "interoperability" do not count: the reliance must be visible in the maps and records, as [Chapter Two §17.5 Modular Architecture and Dependency Discipline](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) requires.
- A system must not dodge cross-system review while quietly becoming the payments, identity, or staffing choke point for institutions that cannot realistically switch.
  - **Who cannot switch:** judged by the replaceability factors in [§6.3.3 Evaluation Requirement](#633-evaluation-requirement).
  - **Why it matters:** this is the kind of concentration that [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) describes:
    - It tells adopters to set thresholds for it, such as how many sentients or systems rely on one provider with no real alternative, or who controls the interfaces and access points to shared infrastructure.
    - Certification does not wait for an adopter's threshold to be crossed before it steps up its review (see below).
  - **What certification does:** it steps up its review and reconsiders the system's class under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation), up to **Class A** where the system controls access to survival-essential coordination.

The step-up does not wait for a concentration threshold set under [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable). A threshold that an adopter has set and the system has crossed is further evidence. A threshold that is unset, or set too high, does not delay the step-up, and crossing a threshold is not by itself a finding of misconduct.

<a id="636-defects-and-misalignment"></a>
##### 6.3.6 Defects and Misalignment

The defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation, including to dependency or resource-flow information that **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*) requires the system to disclose. In addition, each of the following counts as a certification defect:

- treating any of the following as enough to satisfy [Proportionate Cross-System Support](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support):
  - symbolic, opaque, off-map, or one-off transfers;
  - the fact that a system meets the survival floor in **Article III-A** (*Survival*); or
  - the fact that a system stays within the market-concentration limits in [Chapter Two §11 Market Structure](core_02.010_values_principles_continuity_aim.md#11-market-structure);
- repeatedly taking from shared foundations without giving back in proportion, where the materiality trigger applies;
- support that mainly entrenches capture or concentration; and
- support with strings attached that defeat the transparency **Article V-A** (*Dependency Mapping and Resource-Flow Transparency*) requires.

Documented gaps in support count under [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity).

<a id="64-nondiscrimination-evaluation"></a>

#### 6.4 Nondiscrimination Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - **Record and measurement:**
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
      - Participation measurement family (*Substantive Fairness and Protected Characteristic Proxying and Unequal Impact as constitutional measurement*);
      - **Article VI-C** (*Nondiscrimination*);
    - **Defined terms:**
      - **Fairness and protected traits:**
        - [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness),
        - [Protected Characteristics](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s33-protected-characteristics),
        - [Protected Characteristic Proxying and Unequal Impact](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s32-protected-characteristic-proxying-and-unequal-impact),
      - **Culture and limits:**
        - [Language, Culture, and Heritage](z_subcore_definitions/subcore_03.continuity_living_conditions_and_belonging.md#defc-s12-language-culture-and-heritage),
        - [Necessity](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity), and
        - [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) (Chapter Three (*Foundational Definitions*)).
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - [§3.1 Fairness](core_02.000_values_principles.md#31-fairness) (especially [§3.1.2 Benefits and Burdens](core_02.000_values_principles.md#312-benefits-and-burdens)) and
    - [§11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (*gatekeeping; the step-up in §6.4.2*).
- **Next and related:**
  - Downstream:
    - [CS-8.320 §9](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-9-illustrative-nondiscrimination-application-by-system-class) (*Illustrative Nondiscrimination Application by System Class*);
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*discrimination-pattern misalignment and proxy evasion*).
  - Read with: **Article VI-C** (*Nondiscrimination*) adjudication-and-operations duty where certification gates forum, administrative, or enforcement access; [*Nondiscrimination, Protected Characteristics, Dignity, Intimate-Signal Gating, and **Article VII-E** (*Adult consensual commercial sexual services and sexual exploitation*) Status*](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s3-fairness-protected-characteristics-and-nondiscrimination).
  - Subsections:
    - [§6.4.1](#641-evaluation-requirement) (*evaluation requirement*);
    - [§6.4.2](#642-system-class-scaling-and-escalation) (*system class scaling and escalation*);
    - [§6.4.3](#643-defects-and-misalignment) (*defects and misalignment*);
    - [CS-8.320 §9](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-9-illustrative-nondiscrimination-application-by-system-class) (*Illustrative Nondiscrimination Application by System Class*).

</details>

<br>

*In plain terms: some systems decide who gets in. Some decide who pays more. Some decide who ranks lower or carries the heavier burden. When a system makes decisions like these in a way that matters, certification asks one question. Does the harm fall mostly on sentients with protected characteristics, or on traits that stand in for them? An operator saying its rules are neutral does not answer that question. Worked examples: [CS-8.320 §9 Illustrative Nondiscrimination Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-9-illustrative-nondiscrimination-application-by-system-class).*

This section applies where a materially impactful system materially classifies, ranks, prices, gates, excludes, or allocates burdens and benefits among sentients — including through eligibility rules, model features, ranking logic, platform policy, or comparable decision pathways.

System alignment certification must evaluate **nondiscrimination** under **Article VI-C** (*Nondiscrimination*), [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness), and [Protected Characteristic Proxying and Unequal Impact](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s32-protected-characteristic-proxying-and-unequal-impact) where the materiality trigger applies.

<a id="641-evaluation-requirement"></a>
##### 6.4.1 Evaluation Requirement

*In plain terms: this subcore does not set inclusion quotas. It does not pick a fairness formula. Other documents may cover those. So may later additions to the corpus, or the documents an adopter writes. Certification only checks that someone actually looked at who gets the benefits, who bears the burdens, and whether stand-ins for protected traits are at work. That evaluation applies wherever the trigger applies.*

The certification process must determine whether the system's materially relied-on decision pathways impose material burdens, exclusions, or harms on sentients based on any of the following:

- [Protected Characteristics](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s33-protected-characteristics);
- their proxies; or
- arbitrary groupings used as functional substitutes, including language, culture, and heritage specializations under [Language, Culture, and Heritage](z_subcore_definitions/subcore_03.continuity_living_conditions_and_belonging.md#defc-s12-language-culture-and-heritage).

Evaluation must, scaled to [material stake](core_00.000_preamble.md#material-stake):

- test burden-and-benefit patterns under [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness); and
- test proxy or unequal-impact risk under [Protected Characteristic Proxying and Unequal Impact](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s32-protected-characteristic-proxying-and-unequal-impact).

Differential treatment is acceptable only where documented [Necessity](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity), [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), and substantive fairness justify it. Evaluation must reflect functional effect, not nominal neutrality, declared intent, or label alone.

<a id="642-system-class-scaling-and-escalation"></a>
##### 6.4.2 System Class Scaling and Escalation

System class sets how deeply a system is evaluated. It does not allow anyone to treat ranking or burden-shifting as immaterial. Wherever the materiality trigger is met, the following apply:

- **Systems whose shutoff, notification, or comparable rules can foreclose survival essentials:**
  - the System Certification Record must carry the strongest burden-and-benefit and proxy analysis, not a generic best-practice statement; and
  - hidden cost-shifting does not satisfy [Chapter Two §3.1.2 Benefits and Burdens](core_02.000_values_principles.md#312-benefits-and-burdens).
- **Systems whose matching or routing logic affects emergency care, benefits, or credential access:**
  - the System Certification Record must document unequal-impact and substantive-fairness findings at operational criticality; and
  - the reason is that fairness under [Chapter Two §3.1 Fairness](core_02.000_values_principles.md#31-fairness) means sentients are not treated by unexplained rules or left carrying costs that others avoid.
- **Systems whose shift, vendor, or booking logic materially ranks or excludes participants:**
  - the system must not keep a token fairness paragraph in place of real analysis;
  - when coordination becomes survival-essential, certification must escalate review and reclassification under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation), including reclassification into **Class A** where the system gates staffing or emergency routing; and
  - gatekeeping of that kind is a concentration indicator under [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable), because many sentients or systems rely on one provider with no real alternative, and that is why certification steps up review here.

<a id="643-defects-and-misalignment"></a>
##### 6.4.3 Defects and Misalignment

Two sets of defects apply to this evaluation:

- **Section-wide defects:**
  - the defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation; and
  - they apply to material classification, ranking, or burden-allocation logic where **Article VI-C** (*Nondiscrimination*) requires review.
- **Nondiscrimination defects:** each of the following must also be treated as a certification defect:
  - treating facial neutrality, aggregate convenience metrics, or operator self-report as sufficient without evaluable burden-and-benefit analysis; and
  - using homogenization, interoperability, or efficiency framings to defeat language, culture, or heritage protections without satisfying **Article VI-C** (*Nondiscrimination*)'s **Necessity** and **Proportionality** tests.

Documented proxy discrimination or substantive unfairness counts under [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity).

<a id="65-accessibility-evaluation"></a>

#### 6.5 Accessibility Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - **Record and measurement:**
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
      - Participation measurement family (*Accessibility as constitutional measurement*);
      - **Article VI-D** (*Accessibility*);
    - **Defined terms:**
      - **Access and stakes:**
        - [Accessibility](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-i1-accessibility),
        - [Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality),
        - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
      - **Agency and protected traits:**
        - [Meaningful Agency](z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#defp-s14-meaningful-agency),
        - [Protected Characteristics](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s33-protected-characteristics),
        - [Protected Characteristic Proxying and Unequal Impact](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s32-protected-characteristic-proxying-and-unequal-impact),
      - **Fairness and limits:**
        - [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness),
        - [Necessity](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity), and
        - [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) (Chapter Three (*Foundational Definitions*)).
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - [§3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help) (*changing needs in §6.5.2; the non-response safeguards in §6.5.3*),
    - [§7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline),
    - [§5.2 Plain-Language Accessibility](core_02.000_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty), and
    - [§11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (*gatekeeping; the step-up in §6.5.3*).
- **Next and related:**
  - Downstream:
    - [CS-8.320 §10](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-10-illustrative-accessibility-application-by-system-class) (*Illustrative Accessibility Application by System Class*);
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*accessibility misalignment and paper-only accommodation*).
  - Read with:
    - **Article III-A** (*Survival*) where billing, collection, or cutoff steps can end access to survival essentials — the meaningful-notice requirement behind the non-response safeguards in [§6.5.3](#653-system-class-scaling-and-escalation);
    - **Article IV-A** (*Equal Educational Access*) where educational accessibility is implicated — education-specific accessibility remains owned there;
    - **Article VI-C** (*Nondiscrimination*) (adjudication and operations) and **Article XIV** (*Stakeholder System Participation, Representation, and Due Process*) where certification gates forum, administrative, stakeholder, or enforcement participation;
    - [§6.5](#65-accessibility-evaluation) (*cross-cutting accessibility evaluation-factor hook*).
  - Subsections:
    - **Subsections:**
      - [§6.5.1](#651-evaluation-requirement) (*evaluation requirement*);
      - [§6.5.2](#652-profiles-in-scope) (*profiles in scope*);
      - [§6.5.3](#653-system-class-scaling-and-escalation) (*system class scaling and escalation*);
      - [§6.5.4](#654-defects-and-misalignment) (*defects and misalignment*);
    - **Illustration:**
      - [CS-8.320 §10](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-10-illustrative-accessibility-application-by-system-class) (*Illustrative Accessibility Application by System Class*).

</details>

<br>

*In plain terms: some systems materially control whether sentients can actually take part, rather than merely labeling a door as "open" on paper. Certification must check whether participation is genuinely reachable across sensory, cognitive, mobility, communication, substrate-interface, and comparable needs. Accommodation catalogs and interface standards may live in other documents, later corpus additions, or adoption documents; certification checks that substantive participation was actually evaluated where the trigger applies. Worked examples: [CS-8.320 §10 Illustrative Accessibility Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-10-illustrative-accessibility-application-by-system-class).*

This section applies when a system with a major effect on sentients' lives controls whether they can really take part in something the Constitution protects, such as:

- governance, stakeholder participation, adjudication, and operations;
- survival essentials and healthcare;
- expression, assembly, and press; or
- comparable areas.

The control may come through:

- interfaces, venues, or scheduling;
- credentials or compute access;
- how accommodations are designed; or
- similar pathways.

Accessibility in education stays under **Article IV-A** (*Equal Educational Access*), and nothing here narrows it.

Where that applies, certification must evaluate **accessibility** under **Article VI-D** (*Accessibility*) and [Accessibility](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-i1-accessibility). This section does not set:

- lists of accommodations;
- interface standards;
- universal-design specifications; or
- day-to-day accommodation procedures.

Those live in other documents that may be incorporated.

<a id="651-evaluation-requirement"></a>
##### 6.5.1 Evaluation Requirement

Certification must check whether sentients can really take part in the areas the system controls, not just whether formal features, default interfaces, or accommodations on paper exist. It must test the real effect on participation under [Accessibility](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-i1-accessibility), scaled to [Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) and [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency).

Reviewers must watch for:

- **False claims of access:**
  - accommodations that exist only on paper;
  - "general access" claims that rely on default features but give no one real capacity to take part;
  - arguments that the system is only partly material, used to shrink the accommodations it must provide;
- **Exclusion:**
  - exclusion that conflicts with [Sentience Non-Exclusion](z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#defp14-sentience-non-exclusion); and
  - design that shuts sentients out indirectly, through scheduling, venue choice, credentialing, compute access, or similar mechanics (denial by proxy).

Certification must also apply [Protected Characteristics](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s33-protected-characteristics) and [Protected Characteristic Proxying and Unequal Impact](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s32-protected-characteristic-proxying-and-unequal-impact) to how accommodations are designed. Any limit on accommodation must be documented and must satisfy [Necessity](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity), [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), and [Substantive Fairness](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-s35-substantive-fairness).

<a id="652-profiles-in-scope"></a>
##### 6.5.2 Profiles in Scope

Evaluation must test real participation, not paper compliance, for every sentient form and ability profile in scope under [Accessibility](z_subcore_definitions/subcore_03.participation_community_and_fairness.md#defp-i1-accessibility):

- **Profiles that count:**
  - sensory, cognitive, mobility, and communication profiles;
  - profiles about how a sentient connects through its substrate (**substrate-interface**) or through computing (**compute-interface**); and
  - comparable profiles.
- **How needs change over time:** profiles may be **constant** (they stay the same), **episodic** (they come and go), or **developmental** (they change as the sentient develops).
  - All three are covered the same way, and each is judged by what the sentient can do now, not by what they could do before or by a label, under [Chapter Two §3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help).
- **What does not satisfy this section:**
  - a **general access** claim, where access looks broad overall but leaves a specific group of affected sentients without real access; and
  - **selective-materiality scaling**, where the system is argued to be only partly material in order to shrink the accommodations it must provide, so that sentients fall below the participation that **Article VI-D** (*Accessibility*) protects.

<a id="653-system-class-scaling-and-escalation"></a>
##### 6.5.3 System Class Scaling and Escalation

System class changes how deep the evaluation goes. It never permits treating paper accommodations or default interfaces as enough. Wherever the materiality trigger is met:

- If a system's billing or outage pathways could cut sentients off from survival essentials, the System Certification Record must show the strongest proof that sentients can really take part:
  - A generic accessibility statement is not enough.
  - A barrier that shuts sentients out needs a justification under [Chapter Two §7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline), and billing and outage notices must be written so sentients can read and act on them under [Chapter Two §5.2 Plain-Language Accessibility](core_02.000_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty).
- If a system's billing, collection, or cutoff process could cut sentients off from survival essentials when they stop paying or stop answering, the System Certification Record must show how it protects sentients who cannot respond:
  - **Scope of non-response:** this applies whatever the reason (including a cognitive or mental health state such as severe depression), without needing to know why a sentient is silent.
  - **Governing basis:** this applies [Chapter Two §3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help) to billing, collection, and cutoff. Silence is not consent or a choice to give up the service, and a notice a sentient cannot act on is not the meaningful notice that [**Article III-A** (*Survival*)](core_04.000_rights_part_a.md#article-iii-a-survival) requires before an essential relationship is ended.
  - **Before a cutoff (what the System Certification Record must show):**
    - more than one way to reach the sentient, with follow-up that does not depend on a channel that has already gone unanswered;
    - a way for sentients to choose, in advance, a trusted sentient or advocate to be contacted before any cutoff, with only the information needed to get a response shared;
    - active outreach before any cutoff, in which the system tries to connect the sentient with help (for example, a support or care service or their chosen contact) rather than waiting for them to come forward;
    - a review by a sentient reviewer, not only an automated process, before survival essentials are cut off for non-response. That review rests on what the system can observe (the unanswered contacts and what is at stake), not on a guess about the sentient's health or state of mind; and
  - **After a cutoff:**
    - a quick, low-barrier way back (restoring service and arranging payment), so that one stretch of silence does not become a permanent loss.
- If a system's portals control access to healthcare, it must document its findings on accommodations and on denial by proxy. The more critical the operations, the more detail is needed.
- A system cannot get by with a token paragraph about accessibility while its shift, booking, or vendor interfaces materially shut participants out:
  - When the system's coordination becomes essential to survival, certification must review it more closely and reconsider its system class under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation). That includes moving it up toward **Class A** where staffing or emergency routing is gated.
  - Interfaces that sentients cannot realistically avoid are the gatekeeping that [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) names.

<a id="654-defects-and-misalignment"></a>
##### 6.5.4 Defects and Misalignment

The defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation. In addition, each of the following must be treated as a certification defect:

- treating formal affordances, default interfaces, or paper accommodations as sufficient without evaluable substantive-participation analysis;
- using cost, design-choice, substrate-class, or operational-scale framings to defeat the participation floor without satisfying **Article VI-D** (*Accessibility*)'s **Necessity** and **Proportionality** tests;
- operational design whose effect is to defeat accessibility where a less-burdensome option is feasible; and
- treating a sentient's silence or non-payment as consent, as a refusal, or as a choice to give up the service, and cutting off survival essentials. That fails without the safeguards the System Certification Record must show under [§6.5.3 System Class Scaling and Escalation](#653-system-class-scaling-and-escalation).

Documented participation barriers count under [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity).

<a id="66-trustworthiness-and-system-reliance-integrity-evaluation"></a>

#### 6.6 Trustworthiness and System-Reliance Integrity Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - **Record and measurement:**
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*record contents*) and [§3](#3-system-class-evaluation) (*system class evaluation*);
      - Oversight measurement family (*Truth and epistemic integrity, and Trustworthiness and Trust Degradation and Misleading Reliance as constitutional measurement*);
      - **Article XVII** (*Right to Reliable and Trustworthy Systems*);
    - **Defined terms:**
      - **Trust:**
        - [Trustworthiness](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc43-trustworthiness),
        - [Trust](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc41-trust),
        - [Trust Degradation and Misleading Reliance](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc42-trust-degradation-and-misleading-reliance),
      - **Contest and redress:**
        - [Contestability](z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability),
        - [Redress and Remediation](z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s119-redress-and-remediation),
      - **Incentives and reversibility:**
        - [Incentive Alignment](z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#defi-s11-incentive-alignment),
        - [Reversibility](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility),
      - **Materiality and risk:**
        - [Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality),
        - [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency), and
        - [Risk](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) (Chapter Three (*Foundational Definitions*)).
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - **Values:**
      - [§3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help) — challenge and review paths must work for sentients as they are now. Misleading reliance is judged against the sentients who rely, and survival-critical alerts must reach those who do not respond,
      - [§4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint),
      - [§6 Trust](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity),
    - **Continuity aim:**
      - [§10 Resilience and Self-Healing Design](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design), and
      - [§11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (*reliance that cannot be avoided; the step-up in §6.6.2*).
- **Next and related:**
  - Downstream:
    - [CS-8.320 §11](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-11-illustrative-trustworthiness-application-by-system-class) (*Illustrative Trustworthiness Application by System Class*);
    - [Subcore 8-F §3.2](subcore_08.060_system_alignment_certification_records_recertification.md#32-transparency-and-auditability-of-the-system-certification-record) (S8-F §3.2) (*record integrity*);
    - [Subcore 8-F §6.3](subcore_08.060_system_alignment_certification_records_recertification.md#63-verified-input-gate) (S8-F §6.3) (*verified-input gate*);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*false-trust misalignment, perverse-incentive misalignment, and recovery-integrity misalignment*).
  - Read with:
    - *Reliability, redress, audit, and high-autonomy:*
      - **Article XVII-A** (*Reliability and Trustworthiness Baseline*), **Article XVII-B** (*Right to Redress and Remedy*), and **Article XVIII** (*Audit, Transparency, and Independent Verification*) — challenge and audit rights remain owned there;
      - **Article XVII-E** (*High-Autonomy Systems and Tool-Mediated Process Integrity*) where high-autonomy systems materially mediate governance or verification pathways;
    - *Survival, product safety, and accessibility:*
      - **Article III-A** (*Survival*) where continued system reliance would affect survival-essential access;
      - **Article III-F** (*Safe Products and Health Information*) where the system supplies, lists, recommends, or advises on products or services that can affect body, health, or safety;
      - **Article VI-D** (*Accessibility*) where health and safety information must be usable by every sentient who relies on it;
    - *Principles:* [Chapter Two §6 Trust](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity) (2.000 §6) and [Chapter Two §5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) (2.000 §5).
  - Operating terms:
    - [CJS-3.120 §10](z_corpus_joint_structure/cjs_03.120_participation_operations.md#product-and-service-health-and-safety-information) (*Participation: Disclosure Sufficiency and Observability Terms*) for product and service health and safety information and for ratings, rankings, and paid promotion;
    - [CJS-3.125 §15](z_corpus_joint_structure/cjs_03.125_accountability_operations.md#harm-reports-and-corrective-notices) (*Accountability: Structural Review, Correction Urgency, and Disclosure Terms*) for harm reports and corrective notices.
  - Subsections:
    - [§6.6.1](#661-evaluation-requirement) (*evaluation requirement*);
    - [§6.6.2](#662-system-class-scaling-and-escalation) (*system class scaling and escalation*);
    - [§6.6.3](#663-defects-and-misalignment) (*defects and misalignment*);
    - [CS-8.320 §11](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-11-illustrative-trustworthiness-application-by-system-class) (*Illustrative Trustworthiness Application by System Class*).

</details>

<br>

*In plain terms: when a system materially affects whether sentients can trust what it says and does — and push back when that trust fails — certification has to check whether reliance is actually warranted, honestly disclosed, and repairable. Reliability metrics and test-suite designs live in other documents; certification checks that trustworthiness, false-trust risk, and challenge paths were actually evaluated where the trigger applies. Worked examples: [CS-8.320 §11 Illustrative Trustworthiness Application by System Class](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-11-illustrative-trustworthiness-application-by-system-class).*

This section applies when a major system shapes what sentients count on it for: what it does, where its limits are, what could go wrong, how to challenge it, and how problems get fixed. That can happen through:

- **What it says:**
  - claims about how reliable it is;
  - what it does and doesn't disclose;
- **How it works:**
  - how it actually operates;
  - the incentives built into it;
  - how it recovers from failures; or
  - any similar way sentients come to depend on it.

System alignment certification must evaluate **trustworthiness and system-reliance integrity** under the following, where the materiality trigger applies:

- **Article XVII** (*Right to Reliable and Trustworthy Systems*);
- [Trustworthiness](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc43-trustworthiness); and
- [Trust Degradation and Misleading Reliance](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc42-trust-degradation-and-misleading-reliance).

<a id="661-evaluation-requirement"></a>
##### 6.6.1 Evaluation Requirement

The certification process must check whether sentients have good reason to [trust](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc41-trust) the system and can rely on it accurately, under **Article XVII-A** (*Reliability and Trustworthiness Baseline*).

Evaluation must also test whether:

- **Challenge and reliance:**
  - **Working challenge and remedy** ([Chapter Two §3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help)):
    - **Article XVII-A** (*Reliability and Trustworthiness Baseline*) and **Article XVII-B** (*Right to Redress and Remedy*): sentients can actually challenge the system, get a decision reviewed, and get a problem fixed — not just on paper;
    - this must work for sentients as they are now, including those who cannot easily answer or get through a long process;
  - **Article XVII-C** (*Prohibition of False Trust and Misleading Reliance*): sentients could be misled into trusting or relying on the system more than it deserves, whether through trust it has not earned or through limits it does not disclose. This is judged against the sentients who really use the system, not an average sentient;
- **Safety information:**
  - **Accurate and complete health and safety information:** the information the system gives about products and services that can affect health or safety is accurate and complete enough to act on. It is also easy for the sentient who needs it to find and understand:
    - That covers safety warnings, health claims, nutrition facts, ingredients, and allergen information, and saying plainly when something is unknown or untested instead of leaving a gap that reads as "safe".
    - **Governing basis:** **Article III-F** (*Safe Products and Health Information*).
    - **Systems-layer hooks:** **Article XVII-A** (*Reliability and Trustworthiness Baseline*) and **Article XVII-C** (*Prohibition of False Trust and Misleading Reliance*);
  - **Accessible safety and health information:**
    - **Article III-F** (*Safe Products and Health Information*) and **Article VI-D** (*Accessibility*): reaches sentients with different sensory, cognitive, and language needs when they are deciding, rather than buried in small print or offered in only one format;
    - [Chapter Two §3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help): meets sentients at their present capability;
  - **Rapid notice and correction for unsafe products or wrong information:** when that information turns out to be wrong, or a product turns out to be unsafe:
    - everyone who relied on it is told inside the notice window for the urgency of the harm ([Notification Urgency](z_subcore_definitions/subcore_03.continuity_timing_and_urgency.md#defc-i29-notification-urgency) NU-1 to NU-3) and reached where they are;
    - the unsafe product or wrong information is contained and corrected everywhere it appears inside the containment and correction windows for that urgency ([Correction Urgency](z_subcore_definitions/subcore_03.continuity_timing_and_urgency.md#defc-i13-correction-urgency) CU-1 to CU-4). This applies [Chapter Two §3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help) and **Article XVII-B** (*Right to Redress and Remedy*);
- **Incentives and recovery:**
  - **Article XVII-D** (*Incentive-Alignment Constraint*): the rewards built into the system favor deception or cutting corners; and
  - **Article XVII-F** (*Resilience and Self-Healing Baseline*): the system can recover from failures honestly, without hiding them or quietly taking away anyone's rights, where that matters.

Testing is scaled to [Materiality](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality), [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency), and [Risk](z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk).

Evaluation must reflect functional effect across time, scale, and dependency, not:

- **Image and labels:**
  - reputation, size, or marketing;
  - nominal assurance labels;
  - a token paragraph on trustworthiness, where reliability badges or vendor scores really drive who gets staffed or what gets bought;
- **Intent and history:**
  - declared intent; or
  - prior performance alone.

<a id="662-system-class-scaling-and-escalation"></a>
##### 6.6.2 System Class Scaling and Escalation

How deep the review goes depends on the system's class. Wherever the materiality trigger is met:

- If a system's readings, alerts, or recovery claims could mislead households or operators about survival essentials (things sentients need to live), the System Certification Record must show strong evidence, not just a claim that the system is reliable.
  - Dependence must be earned by how the system actually behaves ([Chapter Two §6 Trust](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)), and the evidence must show that:
    - sentients can trust the system;
    - sentients won't be falsely reassured;
    - survival-critical alerts and advisories reach sentients who do not acknowledge them, with follow-up when they go unanswered, as [Chapter Two §3.1.5 Present Capability and Proactive Help](core_02.000_values_principles.md#315-present-capability-and-proactive-help) requires; and
    - the system recovers from failures honestly, as [Chapter Two §10 Resilience and Self-Healing Design](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) requires.
- This applies if a system's claims about uptime, matching, or emergency overrides ("break-glass" access) control whether sentients can get clinical care or emergency services (a risk [Chapter Two §4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint) covers). The System Certification Record must then show the following, in detail matching how critical the system is:
  - how sentients can challenge those claims; and
  - whether sentients could be misled into relying on them.
- When coordination becomes essential to survival, certification must escalate its review and reconsider the system's class under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation).
  - That can mean moving the system up toward **Class A** when misleading reliance could cut off coordination sentients need to survive.
  - Reliance that sentients cannot realistically do without is the dependency that [Chapter Two §11.4 Resource and Dependency Concentration](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) names.

<a id="663-defects-and-misalignment"></a>
##### 6.6.3 Defects and Misalignment

The defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation, including to material limits, risks, or failure history where **Article XVII** (*Right to Reliable and Trustworthy Systems*) requires review. In addition, each of the following must be treated as a certification defect:

- treating reputation, endorsement, scale, or operator self-report as sufficient without evaluable [Trustworthiness](z_subcore_definitions/subcore_03.continuity_stewardship_and_trust.md#defc43-trustworthiness) analysis;
- treating the absence of a warning, or a blank field, as showing that a product or service is safe, instead of saying plainly that it is unknown or untested, under **Article III-F** (*Safe Products and Health Information*); and
- using efficiency, innovation, or security framings to defeat disclosure, contestability, or redress without satisfying **Article XVII** (*Right to Reliable and Trustworthy Systems*)'s reliability and **Article XVII-A** (*Reliability and Trustworthiness Baseline*) challenge disciplines.

Documented false trust, perverse incentives, inaccessible challenge paths, and recovery practices that hide failure count under [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity).

<a id="67-material-stewardship-and-durable-use-evaluation"></a>

#### 6.7 Material Stewardship and Durable-Use Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Sources:**
  - Upstream:
    - [§3](#3-system-class-evaluation) (*system class evaluation*);
    - **Article II** (*Material Stewardship and Durable-Use Integrity*) and **Articles II-A** to **II-F**;
    - [Ecological Footprint](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s41-ecological-footprint), [Intergenerational Responsibility](z_subcore_definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility), and [Dependency](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) (Chapter Three (*Foundational Definitions*)).
  - Upstream: Principles: Chapter Two (*Values and Principles*)
    - [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) and
    - [§15 Stewardship in Depth](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth).
- **Next and related:**
  - Downstream:
    - [Subcore 8-E §3 Minimum Contents of the System Certification Record](subcore_08.050_system_certification_record_contents.md#3-minimum-contents-of-the-system-certification-record);
    - [Subcore 8-D §4](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*certification outcomes*).
  - Read with:
    - [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation) for the data duties in **Article II-E** (*Data Handling and Network Dependency*);
    - [§6.1 Ecological Footprint Evaluation](#61-ecological-footprint-evaluation) for lifecycle burdens;
    - [§6.6 Trustworthiness and System-Reliance Integrity Evaluation](#66-trustworthiness-and-system-reliance-integrity-evaluation) where lifecycle or support claims induce reliance.
  - Subsections:
    - [§6.7.1](#671-governing-rules) (*governing rules*);
    - [§6.7.2](#672-evaluation-requirement) (*evaluation requirement*);
    - [§6.7.3](#673-system-class-scaling-and-escalation) (*system class scaling and escalation*);
    - [§6.7.4](#674-defects-and-misalignment) (*defects and misalignment*).

</details>

<br>

*In plain terms: some systems make, sell, update, service, or run the products sentients own and depend on. When a system does, certification has to check that those products are described honestly, can be repaired, are not built to fail early, and do not lose features they were sold with. It must also check that they say up front what depends on the operator's servers, and keep working or hand off cleanly if the operator stops. The operator's word that its products "last" is not enough.*

This section applies when a materially impactful system does any of the following for durable or network-dependent products that sentients own or rely on:

- designs, makes, sells, or represents them;
- updates, authenticates, licenses, or otherwise controls access to them after sale;
- controls their repair, maintenance, parts, tools, documentation, or diagnostics; or
- runs the services they depend on, or ends those services.

<a id="671-governing-rules"></a>
##### 6.7.1 Governing Rules

The rules are those of **Article II** (*Material Stewardship and Durable-Use Integrity*):

- **Lifecycle and repair:**
  - **Article II-A** (*Material Stewardship and Lifecycle Honesty*): no avoidable early replacement, honest durability and support claims, and auditable records of service-life intent, repair affordances, and support windows;
  - **Article II-B** (*Repair, Maintenance, and Independent Servicing*): practicable access to documentation, tools, parts, and honest diagnostics for owners and qualified independent maintainers;
- **Design and access:**
  - **Article II-C** (*Designed Obsolescence and Incentive Discipline*): no designed early failure, no pressure toward needless replacement, and no incentives that reward discard or withheld repair;
  - **Article II-D** (*Post-Sale Access and Subscription Integrity*): no conversion of capabilities sold outright into subscription-only access, and disclosure at purchase of foreseeable reliance on the operator's services;
- **Dependency and shutdown:**
  - **Article II-E** (*Data Handling and Network Dependency*): disclosure before commitment of what depends on operator-controlled network services, what fails if they end, where data sits, and what portability and continuity exist;
  - **Article II-F** (*Continuity and Operator Shutdown*): workable continuity plans for high-dependency products, and notice, migration windows, and usable export or handoff when services end, surviving restructuring, sale, or insolvency.

The covered product categories, the high-dependency categories, record formats, and numeric support windows are set by incorporated documents where they apply. This evaluation checks that the system meets the Article; it does not set those details.

<a id="672-evaluation-requirement"></a>
##### 6.7.2 Evaluation Requirement

Certification must answer, for each part of **Article II** (*Material Stewardship and Durable-Use Integrity*) the system's conduct triggers:

- **Lifecycle and repair:**
  - **Honest lifecycle:** Do the system's durability, lifespan, and support claims match the design intent, repair affordances, and support windows on its lifecycle and support records, and are the lifecycle and support records available to stakeholders and auditable?
  - **Repair:** Can owners and qualified independent maintainers actually get the documentation, tools, parts, and diagnostics they need, and is any restriction backed by the safety, security, **Truth**, or legal justification **Article II-B** (*Repair, Maintenance, and Independent Servicing*) requires?
- **Design and access:**
  - **No designed failure:** Do the system's design, updates, pricing, sales targets, staff pay, or service contracts shorten useful life or reward discard or withheld repair, other than where **Necessity** and **Proportionality** are documented?
  - **Post-sale access:** Has any update, account change, or license change turned a capability sold outright into subscription-only access without a new agreement, and was reliance on the operator's services disclosed at purchase?
- **Dependency and shutdown:**
  - **Network dependency:** Before any binding commitment, does the system disclose what depends on its services, what fails if they end, where data is located, and what portability and continuity exist?
  - **Continuity and shutdown:** For high-dependency products, are the continuity plans workable and in place, and would a shutdown, sale, or insolvency leave sentients with notice, a migration window, and a usable export or handoff?

Reviewers must go by what the products and services actually do and by documented evidence, including teardown, update history, and support records where material, not by marketing claims or the operator's word. The data-collection, deletion, and handling duties of **Article II-E** (*Data Handling and Network Dependency*) are found once, under [§4.4 Data Types and Handling Evaluation](#44-data-types-and-handling-evaluation), and cited here.

<a id="673-system-class-scaling-and-escalation"></a>
##### 6.7.3 System Class Scaling and Escalation

A system's class decides how deep the review goes. It never makes a durable-use duty too small to count, and duties split across products, entities, or support periods are judged as one under [Chapter Two §14.1.1 Anti-Segmentation Principle](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle). Wherever the materiality trigger is met:

- This applies where the products supply, monitor, or control survival essentials or Safe Conditions (such as heating, water treatment, medical devices, or the equipment of a livelihood). In those cases, the System Certification Record must carry the strongest evidence that they can be repaired and will keep working or hand off cleanly if the operator stops.
  - **Article III-A** (*Survival*) is at stake.
- Where many sentients or systems rely on one operator's services to keep their products working, certification must examine continuity plans and shutdown paths at a depth matching that dependency. Where the dependency is hard to replace, it must also reconsider the system's class under [§3.2 How system class scales every evaluation](#32-how-system-class-scales-every-evaluation).

<a id="674-defects-and-misalignment"></a>
##### 6.7.4 Defects and Misalignment

The defects in [§6](#6-rights-floor-and-domain-evaluations) (*Rights-Floor and Domain Evaluations*) apply to this evaluation, including to lifecycle, support, dependency, and continuity information that **Article II** (*Material Stewardship and Durable-Use Integrity*) requires the system to disclose. In addition, each of the following counts as a certification defect:

- **Lifecycle and repair:**
  - durability, lifespan, or support claims that are materially false or misleading where honest claims were feasible;
  - repair restrictions without the justification **Article II-B** (*Repair, Maintenance, and Independent Servicing*) requires;
- **Design and access:**
  - design, updates, or incentives that shorten useful life or reward discard, without documented **Necessity** and **Proportionality**;
  - converting a capability sold outright into subscription-only access without a new agreement, or hiding foreseeable reliance on the operator's services at purchase;
- **Dependency and ownership changes:**
  - a high-dependency product with no workable continuity plan, or a shutdown path without notice, a migration window, or a usable export or handoff; and
  - treating a restructuring, sale, or insolvency as ending these duties.

Documented lifecycle misrepresentation and forced obsolescence count under [Chapter Two §6 Trust and Trustworthiness](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity).

---

*Worked examples for each evaluation area:* [CS-8.320 System alignment certification illustrations](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations).

**Previous file:** [subcore_08.010_system_classification.md](subcore_08.010_system_classification.md)

**Next file:** [subcore_08.030_certification_seats_forum_roles_sequence.md](subcore_08.030_certification_seats_forum_roles_sequence.md)
