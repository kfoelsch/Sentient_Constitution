<a id="subcore-8-a-system-classification"></a>
# SUBCORE 8-A: SYSTEM CLASSIFICATION
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](definitions/corpus_and_authority.md#subcore) file attached to [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation), with the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. It is **Subcore 8-A**. Until 2026-11-20 its text was implementation text in the systems corpus: §1 and §§3–6 were sections 2 to 6 of CS-8.305 (*System classification machinery*), §§7–12 were sections 8 to 13 of CS-8.310 (*System Impact Classifications*), and §§13–14 were sections 2 and 3 of CS-20.305 (*Critical System Stewardship*). §2 was added on 2026-11-20; on 2026-12-23 §1 (*Purpose, Role, and Scope*) was added, moving *Classification Dimensions and Real-World Application* to §3 and shifting §§3–15 to §§4–16.
>
> **Upstream:** [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation), the chapter this file is attached to.
> **Downstream:** [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md) (classification governance, disclosure, and challenge); [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md) (steward obligations).

</details>

<br>

Subcore 8-A is the constitutional owner of **system classification**:

- the dimensions and factors a system is classified on;
- the dependency types (**Dep-A** to **Dep-P**);
- the impact classes (**Class A**, **Class B**, **Class C**, **Class L**, and **Class P**) and the duties each system class carries; and
- the stewardship criticality levels (**CSS-A** to **CSS-C**) that follow from them.

---

<a id="1-purpose-role-and-scope"></a>
### 1. Purpose, Role, and Scope

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Chapter Eight System Alignment Certification](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact); [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency); [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*).

</details>

<br>

*In plain terms: this file says how big a system's stakes are. Every system gets an impact class and a dependency type based on real-world effects, and that system class sets how much scrutiny, duty, and stewardship care it carries across the Constitution.*

**Purpose:** Subcore 8-A sets one constitutional standard for classifying systems by actual dependency, risk, and impact so that duties, oversight, and stewardship scale with what is at stake.

**Role:** Where it sits:

- [Chapter Eight System Alignment Certification](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) and [Subcore 8-B — System Alignment Certification — Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) apply system classification to certification and review.
- [Chapter Three Foundational Definitions](core_03.000_definitions_home.md#chapter-three-foundational-definitions) owns the canonical definitions of *Dependency*, *Risk*, and *Material Impact*; this Subcore owns how systems are classified using those meanings.
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) owns the procedures for recording, disclosing, auditing, and challenging a classification.
- [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical system stewardship*) owns steward obligations.

**Subcore scope:** This Subcore covers:

- **Classification framework and impact classes:**
  - [§3 Classification Dimensions and Real-World Application](#3-classification-dimensions-and-real-world-application) sets the core dimensions (dependency, risk, impact, and aggregate effects) and the highest-applicable real-world rule;
  - [§4 System Impact Classifications](#4-system-impact-classifications) compares all five impact classes across eligibility, boundaries, interpretation, reclassification edges, and scaled-duties intensity;
  - [§5 Class A](#5-class-a-survival-critical-foundational-and-irreplaceable-systems) through [§9 Class P](#9-class-p-personal-private-use-isolated-and-experimental-systems) state the system-class cards and duties for **Class A**, **Class B**, **Class C**, **Class L**, and **Class P**;
- **Dependency, resilience, and reclassification:**
  - [§10 Dependency Types (Dep-A–P)](#10-dependency-types-dep-ap) defines the standardized reliance categories (**Dep-A** to **Dep-P**);
  - [§11 Boundaries, Timeframes, and Resilience](#11-boundaries-timeframes-and-resilience) defines system boundaries, recovery timeframes, and scaled resilience;
  - [§12 Criticality, Concentration, Temporal, and Adversarial Factors](#12-criticality-concentration-temporal-and-adversarial-factors) sets concentration monitoring and triggers, operational criticality, temporal and adversarial dynamics, and reclassification requirements;
  - [§13 Domain Taxonomy, Ordinary Examples, and Scarce-Capacity Handling](#13-domain-taxonomy-ordinary-examples-and-scarce-capacity-handling) sets the domain taxonomy, ordinary-application examples, and scarce-capacity handling;
- **Stewardship and domain-crossing procedures:**
  - [§14 Classification as Steward](#14-classification-as-steward) and [§15 Stewardship Criticality Levels](#15-stewardship-criticality-levels) set when an organization is classified as a critical system steward and the **CSS-A** to **CSS-C** levels;
  - [§16 Domain-Crossing Procedures: Small Businesses, Insider Reporting, and Light Classification Challenges](#16-domain-crossing-procedures-small-businesses-insider-reporting-and-light-classification-challenges) sets the small-business policy-once rule, insider reporting, and light classification challenges.

<a id="2-why-systems-are-classified"></a>
### 2. Why Systems Are Classified

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [Chapter Two §18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement).

</details>

<br>

*In plain terms: a water supply and a hobby website do not carry the same duties. Classifying systems puts the heaviest duties where failure would do the most harm.*

If every system carried the full weight of every duty, small and private systems could not exist, and the burden would push work toward those best able to evade it. If duties were chosen by the operator, the systems sentients depend on most would choose the lightest. Classifying by actual impact and dependency sets duties by what is at stake, and the class follows what a system does, not what its operator calls it.

**Grounded in:**

- Preamble:
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad): the legs this file carries:
    - [Accountability](definitions/apex_accountability_leg.md#accountability): the heaviest duties fall where failure would do the most harm;
    - [Oversight](definitions/apex_oversight_leg.md#oversight): the class sets how closely a system is reviewed;
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims): both aims, which this file serves:
    - [Flourishing](core_00.000_preamble.md#flourishing): sentients get the most protection where they depend most;
    - [Continuity](core_00.000_preamble.md#continuity): critical shared systems get the strongest care;
  - [material stake](core_00.000_preamble.md#material-stake);
- Chapter Two (*Values, Principles, and Interpretation*) principles:
  - [§18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement);
- Chapter Four Articles:
  - [Article I-D](core_04.000_rights_part_a.md#article-i-d-existential-risk-and-ecological-recovery-capacity) (*Existential Risk and Ecological Recovery Capacity*);
  - [Article XVII](core_04.030_rights_part_d.md#article-xvii-right-to-reliable-and-trustworthy-systems) (*Right to Reliable and Trustworthy Systems*).

<a id="3-classification-dimensions-and-real-world-application"></a>
### 3. Classification Dimensions and Real-World Application

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency).

</details>

<br>

*In plain terms: this is where the Constitution says how big a system's stakes are. Assess dependency, risk, and impact together, apply that assessment to real operating conditions, and escalate to the highest class those conditions require. Every system gets an impact class and a dependency type, and the class sets how much scrutiny and duty the system carries everywhere else in the Constitution.*

<a id="31-classification-dimensions"></a>
#### 3.1 Classification Dimensions

*In plain terms: rate the system on dependency, risk, and impact together — including dependency chains, interactions, and scale effects — not one dial at a time.*

Classify every material-impact system on these together under real-world and foreseeable operation:

- **Dependency** — how much others rely on the system, and whether workable alternatives exist
  - **dependency chains** upstream and downstream
- **Risk** — harm from failure, misuse, or degradation, including:
  - **How it arrives:**
    - how **likely** it is
    - how **fast** it arrives
  - **How bad it is:**
    - how **severe** it is
    - whether it can be **undone**
  - **When effects land:**
    - **immediate**, **delayed**, **cumulative**, and **irreversible** effects
- **Impact** — how wide, how large, and how severe the effects are on sentients, environments, and other systems
  - **interaction** effects that produce emergent outcomes
- **Aggregate** effects at scale (actual and foreseeable), including when many similar systems produce cumulative effects that materially change conditions

These labels apply the [Chapter Three Foundational Definitions](core_03.000_definitions_home.md#chapter-three-foundational-definitions) Independent Definitions (*Dependency*, *Risk*, *Material Impact*, including irreversibility where applicable) inside **this Subcore**.

Where any of those factors materially change the picture, the classification must reflect that change.

<a id="32-real-world-application"></a>
#### 3.2 Real-World Application

*In plain terms: read the dimensions against how the system actually runs — then escalate or reclassify when real conditions raise the stakes.*

Classification must match how the system actually operates — not a best-case lab picture. Adjust the finding when dependency chains, interaction effects, aggregate effects, adversarial dynamics, or **threshold** behaviors materially alter conditions.

Use the **highest applicable** classification where credible risk touches **survival-critical** systems, **foundational** infrastructure, or **large-scale** sentient wellbeing. Reclassify when dependency, risk, impact, interaction, or scale changes conditions materially — including through aggregation, coupling, or adversarial dynamics.

### 4. System Impact Classifications

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-classification-dimensions-and-real-world-application) (*Classification dimensions and real-world application* — Chapter Three (*Foundational Definitions*) owns meanings; this Subcore applies them).
  - [§10](#10-dependency-types-dep-ap) (*Dependency types* — dual axis with this catalog).
- **Read with:**
  - **Definitions:**
    - [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact); [Materiality](definitions/materiality_and_scrutiny.md#defo-s16-materiality); [Classification-Scaled Governance](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Implementation terms:**
      - [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk);
      - [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Systemic](definitions/capture_and_resistance.md#defc-s103-systemic); [Systemic Materiality](definitions/capture_and_resistance.md#defc-s104-systemic-materiality); [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record).
  - **Related sections:**
    - [Chapter Seventeen §5](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (*forum materiality tiers A/B/C/L/P — alphabet mirror only*).
    - [§14 classification as steward](#14-classification-as-steward) (*Classification as steward* — CSS follows impact class and Dep-A / Dep-B; Class C gated).

</details>

<br>

*In plain terms: the Class letters here name impact classes, not the Dep-A–P dependency types in [§10 Dependency Types (Dep-A–P)](#10-dependency-types-dep-ap). Record both axes. When more than one impact class could fit, the highest applicable class governs. Compare classes by aspect below; open a class card only for class-specific extras and Trace.*

These class letters name **impact classes** — how severe and structural the system's effects are — and group shared scaled duties. Letter order in this catalog is for reading clarity; **highest applicable** classification governs under [§3.2 Real-world application](#32-real-world-application).

Impact-class findings apply the Chapter Three meanings of:

- [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact);
- [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency);
- [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk), including [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) and [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk) where implicated.

Duty intensity is scaled by [Materiality](definitions/materiality_and_scrutiny.md#defo-s16-materiality) and [Classification-Scaled Governance](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance). **Chapter Three** owns those meanings corpus-wide, and **this Subcore** owns how classification uses them.

**Dual-axis rule:** **Impact classes** use **Class A–P** in this catalog. **Dependency types** use **Dep-A–P** in [§10 Dependency Types (Dep-A–P)](#10-dependency-types-dep-ap) (Absolute / Operational / Coordination / Limited / No meaningful external dependency). Matching letter bands **correlate often** but **do not** mean the axes are the same finding. A [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record) must state **both** the **impact class** ([§5 Class A: Survival-Critical, Foundational, and Irreplaceable Systems](#5-class-a-survival-critical-foundational-and-irreplaceable-systems) through [§9 Class P: Personal, Private-Use, Isolated, and Experimental Systems](#9-class-p-personal-private-use-isolated-and-experimental-systems)) and the applicable **dependency type(s)** ([§10 Dependency Types (Dep-A–P)](#10-dependency-types-dep-ap)).

<a id="cs-local-systemic-classification-language"></a>
**Local “systemic” (classification posture):** In this impact-class catalog, **“systemic”** denotes capacity for cross-domain [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) across dependents — not merely large-scale or widespread impact. That posture language is **distinct from** two other things:

- Continuity [Systemic](definitions/capture_and_resistance.md#defc-s103-systemic) and [Systemic Materiality](definitions/capture_and_resistance.md#defc-s104-systemic-materiality), which carry interaction and amplification meanings;
- the **Tier A/B/C/L/P** dispute windows in [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), which mirror the alphabet only.

**Class posture strip (one-line differentials):**

| Class | Title | One-line differential |
|-------|--------|------------------------|
| **A** | Survival-critical, foundational, and irreplaceable | Failure within survival-relevant time with no viable substitute → loss of survival conditions |
| **B** | Critical, high-dependency, systemically significant | Dependents cannot keep core function without it; survival not immediately lost; substitution still possible in time |
| **C** | Coordinated, high-dependency, non-critical | Shapes coordination at scale; not an operational prerequisite for Class A/B function |
| **L** | Local, limited-impact, and non-critical | Effects beyond a private unit but local, replaceable, and containable |
| **P** | Personal, private-use, isolated, and experimental | Private use, or ordinary community activity below every domain-materiality line, without material externalization |

**Aspect-comparative reading (primary):**
- **Who belongs in a class:**
  - [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)
  - [§4.2 Neighbor Boundaries and Dependency-Axis Correlation](#42-neighbor-boundaries-and-dependency-axis-correlation)
- **How a class behaves:**
  - [§4.3 Boundaries, Failures, and Substrate Ladder](#43-boundaries-failures-and-substrate-ladder)
  - [§4.4 Operational Interpretation Posture](#44-operational-interpretation-posture)
- **How it changes and what it owes:**
  - [§4.5 Reclassification Edges](#45-reclassification-edges)
  - [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity)

**Per-class cards (citation / known-class lookup):**
- **Critical classes:**
  - [§5 Class A](#5-class-a-survival-critical-foundational-and-irreplaceable-systems) — Survival-critical, foundational, and irreplaceable systems
  - [§6 Class B](#6-class-b-critical-high-dependency-systemically-significant-systems) — Critical, high-dependency, systemically significant systems
  - [§7 Class C](#7-class-c-coordinated-high-dependency-non-critical-systems) — Coordinated, high-dependency, non-critical systems
- **Local and private classes:**
  - [§8 Class L](#8-class-l-local-limited-impact-and-non-critical-systems) — Local, limited-impact, and non-critical systems
  - [§9 Class P](#9-class-p-personal-private-use-isolated-and-experimental-systems) — Personal, private-use, isolated, and experimental systems


#### 4.1 Eligibility and Threshold Differentials

*In plain terms: pick the system class by comparing thresholds side by side — survival path, core-function necessity, coordination shaping, bounded external effects, or private containment. A risk line then sets a floor: the more harm a System can be expected to do to others per year, the higher its system class must be, whatever the other tests say.*

**Informed participation (general floor, not a class eligibility test):** participants must be able to **reasonably understand** role and impact. Intensity scales with class under transparency and comprehensibility duties ([§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity); [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*) / **Article XX** (*Comprehensibility and Complexity Stewardship*)).

<a id="risk-line"></a>
**Risk line (a floor for every system class):** a System's system class is at least the system class its **yearly LEQU at risk** reaches below, measured under [Subcore 2-A §3 Measuring a Process's Risk](subcore_02.010_process_monitoring_statistical_process_control.md#3-measuring-a-processs-risk) across all its processes, using the bands of the [Subcore 10-D §8 unified scale](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes):

- **At least Class L:** slot 3 or higher (at least 1/625 LEQU per year, about 47 days of an 80-year life);
- **At least Class C:** slot 5 or higher (at least 1/25 LEQU per year, about 3.2 years of an 80-year life);
- **At least Class B:** slot 6 or higher (at least 1/5 LEQU per year, about 16 years of an 80-year life); and
- **At least Class A:** slot 8 or higher (at least 5 LEQU per year).

The risk line only raises a system class. It never lowers one that the tests below set, and staying below it never releases a System from any Constitutional Constraint. Risk that **Subcore 2-A §3** (*Measuring a Process's Risk*) does not count, such as risk a sentient accepts for themselves alone, does not count here.

**Class A — threshold**
- Failure within **sentient survival-relevant timeframes** **directly** causes **loss of survival conditions**
- **No viable** fallback, redundancy, or substitution exists within those timeframes
- **Not Class A when:** a viable substitute exists in survival-relevant time **and** failure does not directly cause loss of survival conditions → evaluate **B** or below

**Class B — threshold** (all must hold)
- **All of these hold:**
  - Operationally required for **normal** dependent functioning
  - Failure does **not** independently cause **immediate** loss of survival conditions
  - Mitigable, bypassable, or recoverable within survival-relevant timeframes
  - Dependents **cannot** maintain **core functionality** (even degraded) without it
- **Exceptions:**
  - **Not Class B when:**
    - dependents can continue in degraded/alternative configurations → **C**
    - survival-critical path with no substitute → **A**

**Class C — threshold**
- At least Class C if it **materially shapes coordination outcomes** across populations or institutions (any geography), **or**
- distributed/coordinated use produces systemic [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk) under the [§4 local “systemic”](#cs-local-systemic-classification-language) posture
- **Not Class C when:**
  - the system is an operational prerequisite for Class A/B function → **B** (or **A**)
  - effects stay bounded/local without material coordination shaping → **L**

**Class L — threshold**
- External effects extend beyond a single private unit (as [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#domain-specific-materiality-private-unit) defines it) and are material, meaning either:
  - the Operating Party's own activity crosses a line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); or
  - its effects are a material externalization of harm, risk, dependency, or constitutional burden. Ordinary community activity below every line stays Class P
- Effects remain localized, bounded, non-systemic, and reasonably containable
- No high-dependency reliance for large populations, critical functions, or foundational systems
- **Not Class L when:**
  - it materially shapes coordination beyond a bounded replaceable context → **C**
  - effects stay inside a private unit, or reach others only as ordinary community activity below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) → **P**

**Class P — retention** (all must hold)
- External effects are incidental or, where recurring, stay below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), and create no material expectations, coordination, or reliance beyond the private unit
- Effects are substantially contained in a single sentient, household, or tightly bounded private unit, or the Operating Party is ordinary community activity that stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) (see **Class P — ordinary community activity** below)
- No material externalization of harm, risk, dependency, or constitutional burden
- **Not Class P when:**
  - material externalization of harm, risk, dependency, or constitutional burden → at least **L**
  - recurring/structured engagement, shared expectations, or measurable shared-infrastructure impact beyond the private unit that is material in a domain of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) → at least **L** (without such a crossing these are indicators that prompt a domain check)
  - its own activity is material in any domain of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) beyond the private unit (for example, it takes [Materially Binding Acts](definitions/governance_architecture.md#defa-s33-materially-binding-act) that others must follow or may rely on as settled) → at least **L**

**Class P — ordinary community activity.** An Operating Party whose activity stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) remains Class P even when it has many participants, meets regularly, and is relied on and valued by those it serves. A quilting circle that gives quilts to newly arrived refugees is the pattern. Participant count and recurrence are indicators: they prompt a domain check and never decide the class alone. An Operating Party that claims Class P carries the burden of showing it ([Subcore 3-C §3 Exclusive Enforcement and Burden Allocation](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation)), by the short written statement described in [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); a challenge must name a specific crossing in a named domain, and the Operating Party then shows it is below that line. Every [Constitutional Constraint](definitions/corpus_and_authority.md#defi12-constitutional-constraint) binds a Class P Operating Party in full, as it binds an Operating Party of every class: Safety, Truth, and the Rights Floor, including the environmental protections in **Article I-A** (*Environmental Preconditions and Ecological Integrity*) and **Article I-D** (*Existential Risk and Ecological Recovery Capacity*). What is lighter at Class P is process: publishing a System Charter or Institutional Charter, whole-system evaluation, and the forms and cadence in [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity). It is never a Constitutional Constraint.

**Binding eligibility detail (normative):**

- **Critical classes:**
  - **Class A**
    - A system is Class A if:
      - its failure would, within **sentient survival-relevant timeframes**, **directly** cause **loss of survival conditions**; and
      - **no viable** fallback, redundancy, or substitution exists within those timeframes
    - Class A also **includes** systems that:
      - **directly provide, control, or sustain** substrate-level systems required for sentient survival (e.g. food, water, energy, healthcare, environmental stability)
      - fail in ways that **result in immediate** loss of sentient life or survival conditions
      - **produce irreversible** loss of survival conditions or critical system integrity within relevant timeframes
      - **present credible** [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk), including low-probability, high-impact scenarios with irreversible consequences, regardless of baseline characteristics
    - **Critical-path dependency:** reclassify as Class A where the system **lies on a dependency path** whose failure would cause loss of survival conditions within **sentient survival-relevant timeframes** and has **no viable** fallback, redundancy, or substitution within those timeframes

  - **Class B typical patterns**
    - **Its role:**
      - do **not** directly determine survival
      - enable, mediate, or support survival-critical or other infrastructure-level systems without constituting a time-critical path whose failure independently causes immediate loss of sentient life
      - are **operationally required** under normal conditions for effective operation, coordination, or accessibility of critical systems
    - **Its failure:**
      - remain **recoverable, bypassable, or substitutable** within survival-relevant timeframes under contingency (even at significant disruption, degradation, or cost)
      - viable fallback/redundancy/substitution exists so failure does **not** independently produce **immediate survival-critical** outcomes
      - failures **propagate indirectly** through dependency chains

  - **Class C characteristics**
    - **Its role:**
      - **influence** coordination, interaction, or outcomes at scale
      - are **not** an **operational dependency** required for **Class A or Class B** functioning
      - serve as a **coordination or interaction layer**
      - **organize, mediate, or shape** collective coordination, information visibility, exchange, or institutional behavior at scale
    - **How it fails:**
      - **Failure behavior:**
        - disrupts coordination at scale **without** preventing critical systems from operating
        - remains **locally containable or sector-limited**
        - does **not** produce system-wide operational collapse or cross-domain disruption beyond bounded contexts

- **Local and private classes:**
  - **Class L includes** systems that:
    - **What it covers:**
      - **operate beyond** a single sentient, household, or tightly bounded private unit with multiple participants, and are not ordinary community activity below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
      - generate external effects **limited** in scope, scale, severity, and cumulative impact
      - are material in one or more domains of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) beyond the private unit (for example, may take [Materially Binding Acts](definitions/governance_architecture.md#defa-s33-materially-binding-act) that bind others), with effects that stay limited in scope, scale, and severity
    - **What it is not:**
      - are **not operational prerequisites** for critical infrastructure, essential services, large-scale coordination, or societal stability
      - involve participants who can **opt out, disengage, or transition** without disproportionate harm or loss
    - **Bounds and growth:**
      - **“Bounded”** covers:
        - **immediate scope**
        - **cumulative** scale and dependency intensity over time
      - **Re-evaluation triggers:**
        - incremental expansion in reliance, user base, or functional necessity that makes disengagement **materially difficult** requires **re-evaluation**
        - sufficient scale for **cumulative or systemic** effects requires **reclassification**

  - **Class P typical patterns** (two patterns: a private unit, and ordinary community activity)
    - **Private-unit pattern:**
      - **Who and how:**
        - operated **by and for** a single sentient, household, or tightly bounded unit
        - participants are **aware** and **consent** at a level appropriate to impact
        - contexts are **controlled, private, isolated, sandboxed**, or bounded
      - **Outside effects:**
        - **no meaningful dependency** for outside sentients or systems
        - **Shared infrastructure use** (networks, platforms, utilities) does not by itself disqualify Class P if:
          - use remains ordinary and non-disruptive
          - it introduces no nontrivial external risk/burden/dependency
          - it does not materially extend beyond private boundaries
    - **Ordinary community pattern:** a group that gives, makes, teaches, cares, hosts, or shares, where no one is required to accept what it gives, it gates no one's access to anything they need, and its activity stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) (a quilting circle that gives quilts to newly arrived refugees)


#### 4.2 Neighbor Boundaries and Dependency-Axis Correlation

| Edge | Classify as the higher class when… | Classify as the lower class when… |
|------|-------------------------------------|-----------------------------------|
| **A ↔ B** | Survival-critical path; no viable substitute in survival-relevant timeframes ([§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials) Class A / critical-path) | Failure does not independently cause immediate loss of survival conditions; substitution/recovery remains possible in those timeframes |
| **B ↔ C** | Dependents **cannot** maintain core functionality without the system, even in degraded or less-efficient modes (includes system-wide operational degradation across dependents disrupting coordination, functionality, or reliability across multiple systems or domains) | Dependents can **continue** in degraded or alternative configurations |
| **C ↔ L** | System **materially shapes coordination outcomes** across participants, organizations, or institutions (any geography) — including affecting decision-making, visibility, or interaction patterns **at scale**; creating shared coordination norms, expectations, or dependencies **beyond** a bounded local context; or functioning as a **persistent mediation layer** for multi-party interaction or exchange | System does **not** materially shape coordination beyond a **bounded, replaceable** context |
| **L ↔ P** | Effects extend beyond a private unit and cross a line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) (recurring or structured engagement, shared expectations, and measurable shared-infrastructure impact prompt that assessment and decide nothing alone), or cumulative effects are no longer meaningfully private | Effects stay incidental, non-recurring, and contained within the private unit with no meaningful outside reliance, or the Operating Party is ordinary community activity that stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) |

**Dependency type often matches the letter — but it is a separate finding:**

| Impact class | Often coincides with | Reminder |
|--------------|----------------------|----------|
| Class A | [Dep-A — Absolute dependency](#41-dep-a-absolute-dependency) | Same letter does **not** mean they are the same finding — record **both** |
| Class B | [Dep-B — Operational dependency](#42-dep-b-operational-dependency) | Class B asks how severe the effects are; Dep-B asks whether others need it for normal operation with substitutes still available in time |
| Class C | [Dep-C — Coordination dependency](#43-dep-c-coordination-dependency) | Class C asks about coordination influence without being required for Class A/B function; Dep-C asks whether others rely on it to coordinate while still able to operate without it |
| Class L | [Dep-L — Limited dependency](#44-dep-l-limited-dependency) | Same letter does **not** mean they are the same finding — record **both** |
| Class P | [Dep-P — No meaningful external dependency](#101-dependency-types-standardized-reliance-categories) | Same letter does **not** mean they are the same finding — record **both** |

A matching letter is never enough by itself. Record **both** the impact class and the dependency type(s).


#### 4.3 Boundaries, Failures, and Substrate Ladder

**Substrate / role**
- **Critical classes:**
  - **Class A**
    - Foundational survival substrate
    - Directly determines or constrains survival-critical resources, environmental conditions, or societal systems
  - **Class B**
    - Infrastructure, control/routing, or access/dependency gateway layers
    - May not directly operate physical survival infrastructure but may be required for operation, coordination, or accessibility
    - Systemic influence by enabling, constraining, or mediating other systems at scale
  - **Class C**
    - Indirect coordination-level: information flows, economic interaction, social coordination / collective behavior
    - May shape access, visibility, incentives, or outcomes
    - Do **not** directly determine physical survival infrastructure or function as required operational dependencies for essential services
- **Local and private classes:**
  - **Class L**
    - Limited, non-systemic: modest local coordination, service, or participation
    - Do not materially affect substrate beyond localized non-systemic effects
    - Do not materially shape large-scale public coordination, foundational systems, or survival-relevant conditions
  - **Class P**
    - Private, contained, non-systemic
    - May affect operator, voluntary participants, and immediate private environment
    - May involve experimentation/iteration/self-directed risk within the unit
    - Do **not** materially shape shared infrastructure, public coordination, third-party rights, or broader ecosystem conditions

**System boundaries**
- **Critical classes:**
  - **Class A**
    - Impacts extend to societal, environmental, or planetary scales
    - Not replaceable within survival-relevant timeframes under normal or reasonably foreseeable conditions
  - **Class B**
    - Impacts extend across societal, national, or cross-domain scales as an operational dependency layer
    - May mediate system-user interaction and enable or constrain dependents
  - **Class C**
    - Influence coordination among participants
    - **Not** operational prerequisites for critical infrastructure, essential services, or Class A/B systems
    - Dependents can continue (including degraded modes) for core functionality
- **Local and private classes:**
  - **Class L**
    - Effects extend beyond the operator
    - Remain localized, bounded, and containable within limited social, organizational, or technical scope
  - **Class P**
    - Consequences **predominantly borne** within the private unit
    - Failures contained under normal or reasonably foreseeable conditions
    - Do not materially propagate to nonparticipants, shared systems, or external domains

**Failures**
- **Critical classes:**
  - **Class A**
    - Immediate severe harm
    - Near-immediate loss of survival conditions propagating without viable containment
    - Cannot be meaningfully contained
    - May spread rapidly as [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure)
  - **Class B**
    - System-wide operational degradation across dependents (survival not immediately threatened)
    - Impair operation, coordination, or accessibility
    - May produce cascading failure that remains containable/recoverable within survival-relevant timeframes
    - Unmitigated/combined failures may escalate toward survival-critical impact
  - **Class C**
    - Disrupt coordination, participation, or interaction at scale
    - Do not directly prevent critical infrastructure or essential services from operating
    - Do not independently trigger systemic collapse
    - Remain locally containable or sector-limited
- **Local and private classes:**
  - **Class L**
    - May affect multiple participants within local boundaries
    - Disruption, inconvenience, or bounded harm
    - Must stay without systemic/cross-domain cascading failure
    - Must stay containable and non-systemic in propagation potential under the [§4 local “systemic”](#cs-local-systemic-classification-language) posture
  - **Class P**
    - Failures stay **within** the boundary
    - Do not create meaningful downstream dependency, public risk, or systemic harm

**Dependencies**
- **Critical classes:**
  - **Class A**
    - Absolute or near-absolute reliance
    - Viable alternatives do not exist or cannot be activated in relevant timeframes
  - **Class B**
    - Significant and operationally embedded
    - Not survival-critical in isolation where fallback exists in time
    - May be hard to replace short-term but recoverable under contingency
  - **Class C**
    - May become significant and hard to exit
    - Stay replaceable with substantial time, coordination, and effort
    - Recoverable without irreversible loss of critical societal function
    - Evaluated at participant/organization/coordination level, **not** as operational prerequisites
- **Local and private classes:**
  - **Class L**
    - May form among participants and local organizations
    - Limited in scope
    - Replaceable within reasonable time and effort
    - Not effectively non-optional for large populations or critical functions
  - **Class P**
    - May exist within the unit or among fully voluntary participants
    - Do not create meaningful outside reliance
    - Remain optional outside the private unit

**Effects / limits / mediation**
- **Critical classes:**
  - **Class A**
    - See Class A eligibility includes and substrate / role above
  - **Class B** — access and mediation
    - May control, gate, or mediate access to critical infrastructure or essential services
    - May materially affect reliability, coordination, or accessibility of dependents
    - Does **not** independently determine availability of survival-critical resources
    - Does **not** constitute a time-critical path whose failure directly causes immediate loss of sentient life or survival conditions
  - **Class C**
    - May materially affect economic coordination, info-sphere flows, and institutional behavior
    - Do not materially control critical infrastructure or essential survival services
    - Impacts may be significant or widespread
    - Does **not** produce cross-domain cascading failure or **systemic dependency collapse** (see [§4 local “systemic”](#cs-local-systemic-classification-language))
- **Local and private classes:**
  - **Class L**
    - May influence local coordination, services, exchanges, or participation
    - May create meaningful but bounded obligations
    - Do not materially affect critical infrastructure, foundational systems, or large-scale public coordination
    - Do not create systemic dependency or irreversible external effects beyond local scope
  - **Class P** — permitted private uses / hard limits
    - **What it may do:**
      - May support personal use, experimentation, learning, creativity, and private coordination
      - May process sensitive or high-value information if that processing creates no material external impact or dependency
    - **What it may not do:**
      - Does **not** materially affect public coordination, shared governance, third-party rights, critical infrastructure, or essential services
      - Does **not** materially or cumulatively externalize harm, risk, dependency, or constitutional burden
      - Remains Class P only if external effects stay incidental, non-recurring, and do not build expectations, coordination, or dependency beyond the unit, unless the Operating Party is ordinary community activity that stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)


#### 4.4 Operational Interpretation Posture

| Class | What it is | Accordingly |
|-------|------------|-------------|
| **Class A** | Foundational survival infrastructure; continuous reliable operation is a prerequisite for wellbeing and societal continuity; failures are immediate existential or large-scale survival-risk events | Requirements maximal, non-negotiable, continuously enforced and validated; extreme reliability, resilience, and integrity under all reasonably foreseeable and adversarial conditions including degraded states; operator discretion minimal and limited to preserving survival, safety, and system integrity |
| **Class B** | Infrastructure-dependency layer; failure propagates through dependency chains; may produce broad cascading destabilization, including indirect harm to survival-critical systems and large populations | Requirements strict, enforceable, continuously validated; high reliability, accountability, and integrity under normal and adversarial conditions; operator discretion limited where it could materially affect dependent populations or systems |
| **Class C** | Large-scale coordination and meaningful dependency in an influential ecosystem layer; failures can disrupt significantly but stay non-critical to immediate survival | Requirements fully applicable and enforceable; proportional to impact and dependency; robust accountability, transparency, and fairness; operator flexibility allowed with accountability for external effects, shared use, and dependency formation |
| **Class L** | Shared use and external effects beyond private scope, with limited scale, dependency, and constitutional burden | Requirements applicable and enforceable, scaled to limited impact and dependency; basic accountability, transparency, fairness, and correction; substantial operator flexibility; whole-system evaluation under [Subcore 8-B §4 Whole-System Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) is **mandatory** before classification, governance, limitation, or compliance claims stand; evaluation depth, record form, and re-evaluation cadence remain **proportionate** to Class L |
| **Class P** | Containment and private risk-bearing; substantial flexibility while conditions hold | Every Constitutional Constraint binds in full; the process that carries it is mainly guidance for operators and voluntary participants rather than fully externalized compliance; broad operator discretion over design and process, never over a Constitutional Constraint, while Class P holds; no formal external governance, oversight, or compliance structures until effects extend beyond Class P; for a private-unit system, containment includes informational and behavioral dimensions so outputs, data, or effects do not indirectly propagate into broader systems; ordinary community activity below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) is not held to that containment test |

**Class L classification reminders:** **Local or regional scope alone** does not govern classification. **Non-local coordination**, **cross-domain dependencies**, or **persistent population-wide reliance** → evaluate as **Class C**.


#### 4.5 Reclassification Edges

Adversarial and strategic dynamics that materially increase impact, dependency, or risk follow [§12](#12-criticality-concentration-temporal-and-adversarial-factors) (*Criticality, Concentration, Temporal, and Adversarial Factors*).

| From → toward | Reclassify when… |
|---------------|------------------|
| **Into A** (from any lower class) | System assumes essential survival functions (food, water, energy, healthcare, or environmental stability); becomes indispensable to survival-critical systems; reaches integration where continued operation is required for survival-critical systems; disruption causes immediate loss of access to essential resources with no fallback within sentient survival-relevant timeframes; failure would produce immediate, widespread, severe harm including collapse/sustained failure of essential environmental or societal systems; or failure would produce irreversible degradation of survival-critical conditions. Apply [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials) Class A eligibility and critical-path rules. |
| **B → A** | Apply the **Into A** row together with [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.2 Neighbor Boundaries and Dependency-Axis Correlation](#42-neighbor-boundaries-and-dependency-axis-correlation). |
| **C → B** | Dependents can no longer maintain core function without the system — apply Class B [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.2 Neighbor Boundaries and Dependency-Axis Correlation](#42-neighbor-boundaries-and-dependency-axis-correlation). Survival-critical conditions → **Into A**. |
| **L → C or higher** | Broad, durable, hard-to-replace dependency across larger populations, organizations, or systems; material systemic effects including [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) or cross-domain failures; the system affects, gates, or integrates with critical infrastructure, essential services, or foundational systems; it materially influences large-scale public coordination, governance processes, or access to essential resources; or external effects are no longer localized, bounded, containable, or proportionate to Class L. |
| **P → at least L** | Material externalization of harm, risk, or effects beyond the unit — including measurable off-unit harm risk; meaningful load, instability, or vulnerability on shared infrastructure; required external mitigation, governance, or response; meaningful dependency for outside sentients or systems; nontrivial interaction with shared or critical infrastructure; adverse effects on nonparticipants’ rights, resources, opportunities, or participation; activity that is material in a domain of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) beyond the unit, including [Materially Binding Acts](definitions/governance_architecture.md#defa-s33-materially-binding-act) taken over others, which they must follow or may rely on as settled; or accumulation of users, stakeholders, integrations, or external effects that crosses a line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality). **Indicators that prompt a domain check, and move the Operating Party up only if the domain check finds a crossing:** multiple independent participants beyond a private unit; recurring or structured inter-participant interaction; shared expectations, reliance, or coordination among nonparticipants; reliance by nonparticipants; accumulation of users, stakeholders, or integrations such that the system is no longer meaningfully private, isolated, or self-risk-bearing. |
| **Any system class → higher, by risk** | The System's yearly LEQU at risk reaches a higher band of the [§4.1 risk line](#risk-line). |

**Class P note:** Sensitive or high-value information processing alone does **not** trigger reclassification unless it introduces external impact, external dependency, or material risk beyond the private unit. A materially binding act taken wholly inside the private unit (for example, a household assistant approving the household's own spending) does not trigger reclassification. Giving aid, goods, labor, or services that no one is required to accept is conduct, not a [Materially Binding Act](definitions/governance_architecture.md#defa-s33-materially-binding-act); it is judged under the other triggers in this row.


#### 4.6 Scaled-Duties Intensity

*In plain terms: the same duty labels apply across classes; only intensity changes — from maximal and non-negotiable (A) down to self-assessed process and internal guidance (P). Every Constitutional Constraint binds at every class: the table scales how a duty is carried, never whether a constraint applies.*

Per-class Trace and citation homes remain on [§5.6 Scaled Duties](#56-scaled-duties)–[§9.6 Scaled Duties](#96-scaled-duties). Binding intensity and normative detail for all classes are stated here.

| Duty | Class A | Class B | Class C | Class L | Class P |
|------|---------|---------|---------|---------|---------|
| **CJS-3.105 (*Operational cluster library (oDef)*) through CJS-3.135 (*Integrative cross-leg operations (oDef.22–oDef.23)*) application profile** | Maximum, uncompromising levels for survival-critical impact and absolute dependency | Strict, high-assurance levels for systemic importance, entrenched dependency, and capacity to propagate disruption across dependents | Strong, enforceable levels for large-scale coordination, meaningful dependency, and non-trivial external impact | Standard but proportionate for bounded external impact and limited dependency | Primarily internal guidance and bounded design constraints for process, absent material external impact or dependency (Constitutional Constraints bind in full) |
| **Core duty** | Extreme reliability, resilience, and integrity under all reasonably foreseeable and adversarial conditions including degraded states; discretion minimal and limited to preserving survival, safety, and system integrity | Strict, enforceable, continuously validated; high reliability, accountability, and integrity under normal and adversarial conditions; limited operator discretion where it could materially affect dependent populations or systems | Fully applicable and enforceable; proportional to impact and dependency; robust accountability, transparency, and fairness; operator flexibility bounded by accountability for external effects, shared use, and dependency formation | Applicable and enforceable; scale to limited impact and dependency; basic accountability, transparency, fairness, and correction; substantial operator flexibility | Every Constitutional Constraint binds in full; the process that carries it is mainly guidance for operators and voluntary participants while Class P holds; broad operator discretion over design and process ends when effects extend beyond Class P |
| **Transparency** | Complete to the maximum extent consistent with system security and abuse resistance; precise and continuously maintained; sufficient for expert and institutional oversight of behavior, risks, and dependencies | Comprehensive, precise, and continuously maintained; stakeholders can understand behavior, dependencies, risks, and systemic interactions | Clear, accessible, and layered; participants and stakeholders understand behavior, dependencies, risks, and limitations at scale | Clear and accessible; support informed use, risk understanding, and contestability where needed | Sufficient for operator and voluntary participants to understand behavior, limits, and risks |
| **Auditability** | Continuous, high-fidelity, and independently verifiable; real-time monitoring and forensic analysis; systemic risk detection (cross-domain propagation and multi-system dependency impact) | Deep, continuous, and independently verifiable; covers integrity evaluation, systemic risk detection, and formal oversight | Robust, reliable, and practically usable; supports systemic investigation, tracing outcomes, fairness evaluation, and accountability across large interconnected bases | Present and practically usable; support investigation of issues, dispute resolution, and accountability for meaningful harms | Minimal or informal; self-assessment, debugging, recovery, and voluntary review |
| **Intervention capability** | Immediate, reliable, fail-safe mechanisms that remain functional under degraded or adversarial conditions; authorized stakeholders can halt, isolate, or reconfigure in real time; coordination across interconnected critical systems; clear priority, arbitration, or override hierarchies for conflicting interventions | Rapid, reliable, multi-layered mechanisms that halt, constrain, or modify behavior; coordinate across dependents; respond within timeframes aligned to reasonably foreseeable systemic harm | Defined, effective mechanisms to modify, pause, or constrain behavior; timeframes appropriate to scale and foreseeable harm; coordinated multi-party intervention where required | Modify, pause, correct, or constrain within **14 days**, the Tier B outer bound in [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Urgency classification and time-scale*), for **local** harm | Direct operator control to modify, pause, contain, or discontinue |
| **Failure integrity** | Failure modes explicitly modeled, minimized, and continuously tested; defaults fail-safe or survival-preserving; uncontrolled or unbounded [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) is unacceptable | Explicitly modeled and disclosed; fail-safe or fail-contained where possible; designed to prevent uncontrolled or unbounded cascading failure or systemic disruption | Observable, controlled, and non-deceptive; **must not** silently propagate or escalate beyond the system’s dependency domain | Observable and contained; **prevent** escalation to broader systemic harm | Failures **remain within** the private boundary; **must not** externalize material harm |
| **Resilience and continuity** | Continuous operation within survival-relevant tolerances; redundancy, geographic and systemic distribution, fallback/recovery for essential function, and contingency for degraded performance; controlled, observable, survival-preserving degradation under partial failure; treat prolonged disruption as a critical emergency | High-assurance continuity with redundancy, fallback modes, and cross-system recovery; treat prolonged disruption as a systemic risk event | Strong recovery expected; coordinated recovery that minimizes cascading disruption across dependent participants and systems | Reasonable recovery; prolonged disruption should **not** create disproportionate participant harm | Basic recovery, rollback, or correction where feasible; **no** formal continuity guarantees required |
| **Governance** | Formal, multi-layered, and capture-resistant; constrained-scope authority, independent oversight and audit, emergency protocols, and accountability in normal and crisis conditions; test structures against failure, capture, and adversarial manipulation; Class A organizational and steward intensity continues under [CS-20.305 — Critical system stewardship](corpus_systems/cs_20.305_critical_system_stewardship.md) (**CSS-A**; [Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab)) | Formal, structured, and enforceable; clear authority/accountability; independent oversight or audit where appropriate; stakeholder representation/challenge; safeguards against concentration of power or systemic capture; Class B intensity continues under [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md) (**CSS-B**; [Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab)) | Structured and accountable; clear responsibility; stakeholder feedback and challenge/dispute resolution; safeguards against capture, hidden control, and unilateral decisions that materially affect participants; Critical System Steward overlay under [§14 Classification as Steward](#14-classification-as-steward) only when gated | Lightweight but real; basic accountability, feedback, correction, and dispute handling; safeguards against avoidable opacity, arbitrariness, and abuse within bounded scope | **No** formal external governance or participatory requirements while validly Class P |
| **Comprehensibility / CS-4.315** | **Maximum** ([CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md) / **Article XX** (*Comprehensibility and Complexity Stewardship*)) | **Strict / high-assurance** | **Strong** — complexity audits when scale, coupling, or coordination depth warrant | **Proportionate** — deeper disclosure on contest; adversarial robustness scaled to bounded impact | **Internal / minimal external** — no standing independent complexity audits or public CS-4.315 reporting while Class P holds; CS-4.315 and corresponding [CJS-3.105 Operational Cluster Library (oDef)](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef) through [CJS-3.135 Integrative Cross-Leg Operations (oDef.22–oDef.23)](corpus_joint_structure/cjs_03.135_integrative_operations.md#cjs-3135-integrative-cross-leg-operations-odef22odef23) terms still guide design so opaque or brittle behavior does not cause material externalization that forces reclassification |
| **Process monitoring / [Subcore 2-A Process Monitoring and Statistical Process Control](subcore_02.010_process_monitoring_statistical_process_control.md#5-what-each-class-requires)** | **Maximum** — Class B duties, plus sensitive detection of small sustained shifts, monitoring as results arrive, and method and figures verified by the Public Audit Office at each certification and audit; tolerances tighten toward six sigma | **Strict** — control charts with stated limits, published tolerances, in-control and in-tolerance readings, capability reported, and method verified by the Public Audit Office | **Strong** — run charts with published signal rules; each signal investigated, fixed, and checked; summary published | **Basic** — comparable counts kept and reviewed in time order at each certification and audit | **None** under Subcore 2-A beyond records ordinary care needs |

### 5. Class A: Survival-Critical, Foundational, and Irreplaceable Systems

*In plain terms: if this system fails within survival-relevant time and there is no real substitute, sentients lose survival conditions — treat it as foundational infrastructure with maximal, non-negotiable duties.*

**Impact posture:** Highest applicable survival-critical class ([§3 Classification Dimensions and Real-World Application](#3-classification-dimensions-and-real-world-application); [§4 System Impact Classifications](#4-system-impact-classifications)).

Comparative home: [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) (Class A columns).


#### 5.1 Eligibility

See **§4.1** (*Eligibility and Threshold Differentials*) — **Class A** column and binding eligibility detail (including Existential Risk includes and critical-path dependency).


#### 5.2 Critical-Path Dependency and Dependency-Axis Relationship

See **§4.1** (*Eligibility and Threshold Differentials*) — critical-path dependency — and **§4.2** (*Neighbor Boundaries and Dependency-Axis Correlation*) — A↔B edge; Dep-A correlation.


#### 5.3 System Boundaries and Failure Behavior

See **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class A**.


#### 5.4 Operational Interpretation

See **§4.4** (*Operational Interpretation Posture*) — **Class A** row.


#### 5.5 Evolution and Reclassification

See **§4.5** (*Reclassification Edges*) — **Into A** row.


#### 5.6 Scaled Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-classification-dimensions-and-real-world-application) (*Classification Dimensions and Real-World Application*).
  - [§10](#10-dependency-types-dep-ap) (*Dependency types* — Absolute dependency often coincides).
  - [§11](#11-boundaries-timeframes-and-resilience) (*Boundaries, Timeframes, and Resilience*).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, and Challenge*).
- **Read with:**
  - **Implementation terms:**
    - **Comprehensibility and disclosure:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*); **Article XX** (*Comprehensibility and Complexity Stewardship*);
      - **CJS-3.120 §8** (*Participation: Comprehensibility and Cognitive Accessibility Terms*)–
      - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*),
    - **Continuity:**
      - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*),
      - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*),
      - **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
  - [CS-20.305 §11 Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*material classification-record honesty*).
  - [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk); [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 local “systemic”](#cs-local-systemic-classification-language).

</details>

<br>

*In plain terms: maximal transparency, continuous audit, fail-safe intervention, survival-preserving failure modes, and capture-resistant governance — with no room to understate the stakes.*

**Apply:** [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) — **Class A** column (maximum / uncompromising).

### 6. Class B: Critical, High-Dependency, Systemically Significant Systems

*In plain terms: dependents cannot keep core function without this system, but survival is not immediately lost if it fails and substitution remains possible within survival-relevant time — still strict, continuously validated duties.*

**Impact posture:** High-assurance infrastructure-dependency class ([§3 Classification Dimensions and Real-World Application](#3-classification-dimensions-and-real-world-application); [§4 System Impact Classifications](#4-system-impact-classifications)).

For classification purposes, **"systemic"** in this Class B catalog uses the [§4 local “systemic”](#cs-local-systemic-classification-language) posture (cross-domain [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) capacity across dependents), not Continuity [Systemic](definitions/capture_and_resistance.md#defc-s103-systemic) / [Systemic Materiality](definitions/capture_and_resistance.md#defc-s104-systemic-materiality) alone and not Chapter Seventeen (*Forum Families, Escalation, Timeliness, and Support*) forum tiers.

Comparative home: [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) (Class B columns).


#### 6.1 Eligibility and Typical Patterns

See **§4.1** (*Eligibility and Threshold Differentials*) — **Class B** column and typical-patterns binding detail.


#### 6.2 Class C Boundary and Dependency-Axis Relationship

See **§4.2** (*Neighbor Boundaries and Dependency-Axis Correlation*) — **B↔C** edge and Dep-B correlation. Escalation to Class A: **§4.5** (*Reclassification Edges*).


#### 6.3 Substrate Impact and System Boundaries

See **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class B** (including access and mediation).


#### 6.4 Operational Interpretation

See **§4.4** (*Operational Interpretation Posture*) — **Class B** row.


#### 6.5 Evolution and Reclassification

See **§4.5** (*Reclassification Edges*) — **B → A** / **Into A** rows.


#### 6.6 Scaled Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-classification-dimensions-and-real-world-application) (*Classification Dimensions and Real-World Application*).
  - [§10](#10-dependency-types-dep-ap) (*Dependency types* — Operational dependency often coincides).
  - [§11](#11-boundaries-timeframes-and-resilience) (*Boundaries, Timeframes, and Resilience*).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, and Challenge*).
- **Read with:**
  - **Implementation terms:**
    - **Comprehensibility and disclosure:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*); **Article XX** (*Comprehensibility and Complexity Stewardship*);
      - **CJS-3.120 §8** (*Participation: Comprehensibility and Cognitive Accessibility Terms*)–
      - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*),
    - **Continuity:**
      - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*),
      - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*),
      - **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
  - [CS-20.305 §11 Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*material classification-record honesty*).
  - [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 local “systemic”](#cs-local-systemic-classification-language).

</details>

<br>

*In plain terms: strict transparency and deep audit, rapid multi-layer intervention, high-assurance continuity, and formal governance that can be challenged — scaled to systemic importance without treating every failure as immediate survival loss.*

**Apply:** [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) — **Class B** column (strict / high-assurance).

### 7. Class C: Coordinated, High-Dependency, Non-Critical Systems

*In plain terms: the system shapes coordination at scale but is not an operational prerequisite for Class A/B function — still fully enforceable duties, proportional to impact and dependency.*

**Impact posture:** Strong coordination-layer class ([§3 Classification Dimensions and Real-World Application](#3-classification-dimensions-and-real-world-application); [§4 System Impact Classifications](#4-system-impact-classifications)).

Comparative home: [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) (Class C columns).


#### 7.1 Minimum Threshold and Characteristics

See **§4.1** (*Eligibility and Threshold Differentials*) — **Class C** column and characteristics / failure-behavior binding detail.


#### 7.2 Dependency-Axis Relationship and Substrate Impact

See **§4.2** (*Neighbor Boundaries and Dependency-Axis Correlation*) — Dep-C correlation — and **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class C** substrate / role.


#### 7.3 System Boundaries and Failure Behavior

See **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class C**.


#### 7.4 Operational Interpretation

See **§4.4** (*Operational Interpretation Posture*) — **Class C** row.


#### 7.5 Evolution and Reclassification

See **§4.5** (*Reclassification Edges*) — **C → B** and **Into A** rows.


#### 7.6 Scaled Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-classification-dimensions-and-real-world-application) (*Classification Dimensions and Real-World Application*).
  - [§10](#10-dependency-types-dep-ap) (*Dependency types* — Coordination dependency often coincides).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, and Challenge*).
- **Read with:**
  - **Implementation terms:**
    - **Comprehensibility and verification:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*); **Article XX** (*Comprehensibility and Complexity Stewardship*);
      - **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*),
      - **CJS-3.120 §8** (*Participation: Comprehensibility and Cognitive Accessibility Terms*)–
      - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*),
    - **Continuity:**
      - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*),
      - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*),
      - **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
  - **CJS-3.125 §15** (*material classification-record honesty*); [§4 local “systemic”](#cs-local-systemic-classification-language); [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure).

</details>

<br>

*In plain terms: clear layered transparency, robust audit for fairness and outcomes, defined intervention, controlled failure behavior, and accountable governance — strong but not survival-critical maximal.*

**Apply:** [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) — **Class C** column (strong / enforceable).

### 8. Class L: Local, Limited-Impact, and Non-Critical Systems

*In plain terms: effects go beyond a private unit but stay local, replaceable, and containable — real accountability at a lighter scale, with reclassification when coordination or dependency grows.*

**Impact posture:** Proportionate bounded-external-impact class ([§3 Classification Dimensions and Real-World Application](#3-classification-dimensions-and-real-world-application); [§4 System Impact Classifications](#4-system-impact-classifications)).

Comparative home: [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) (Class L columns).


#### 8.1 Eligibility and Bounded Scope

See **§4.1** (*Eligibility and Threshold Differentials*) — **Class L** column and includes / bounded / re-evaluation binding detail.


#### 8.2 Class C Boundary and Dependency-Axis Relationship

See **§4.2** (*Neighbor Boundaries and Dependency-Axis Correlation*) — **C↔L** edge and Dep-L correlation.


#### 8.3 Substrate Impact and System Boundaries

See **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class L**.


#### 8.4 Operational Interpretation

See **§4.4** (*Operational Interpretation Posture*) — **Class L** row and Class L classification reminders.


#### 8.5 Evolution and Reclassification

See **§4.5** (*Reclassification Edges*) — **L → C or higher** row.


#### 8.6 Scaled Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-classification-dimensions-and-real-world-application) (*Classification Dimensions and Real-World Application*).
  - [§12.5](#125-reclassification-requirement) (*Reclassification requirement* — proportionate Subcore 8-B §4 evaluation).
  - [§10](#10-dependency-types-dep-ap) (*Dependency types* — Limited dependency often coincides).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, and Challenge*).
- **Read with:**
  - **Implementation terms:**
    - **Comprehensibility and disclosure:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*); **Article XX** (*Comprehensibility and Complexity Stewardship*);
      - **CJS-3.120 §8** (*Participation: Comprehensibility and Cognitive Accessibility Terms*)–
      - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*),
    - **Continuity:**
      - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*),
      - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*),
      - **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
  - [§4 local “systemic”](#cs-local-systemic-classification-language); [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure).

</details>

<br>

*In plain terms: clear enough for informed local use, usable audit and correction, contained failure behavior, and lightweight but real governance — escalate when the system stops being bounded.*

**Apply:** [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) — **Class L** column (standard but proportionate).

### 9. Class P: Personal, Private-Use, Isolated, and Experimental Systems

*In plain terms: every Constitutional Constraint binds a Class P Operating Party, as it binds every class. If effects stay inside a private unit with no meaningful outside reliance, the process around the constraints is mainly internal guidance — reclassify at least to Class L when externalization becomes real. A group whose ordinary giving, making, teaching, caring, hosting, and sharing stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) also stays Class P, and it must show that.*

**Impact posture:** Contained private-unit class ([§3 Classification Dimensions and Real-World Application](#3-classification-dimensions-and-real-world-application); [§4 System Impact Classifications](#4-system-impact-classifications)).

Comparative home: [§4.1 Eligibility and Threshold Differentials](#41-eligibility-and-threshold-differentials)–[§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) (Class P columns).


#### 9.1 Retention Conditions and Typical Patterns

See **§4.1** (*Eligibility and Threshold Differentials*) — **Class P** column and typical-patterns / shared-infrastructure binding detail.


#### 9.2 Dependency-Axis Relationship and Substrate Impact

See **§4.2** (*Neighbor Boundaries and Dependency-Axis Correlation*) — Dep-P correlation — and **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class P** substrate / role.


#### 9.3 System Boundaries and Boundary Conditions

See **§4.3** (*Boundaries, Failures, and Substrate Ladder*) — **Class P** (including permitted private uses / hard limits).


#### 9.4 Operational Interpretation

See **§4.4** (*Operational Interpretation Posture*) — **Class P** row.


#### 9.5 Evolution and Reclassification

See **§4.5** (*Reclassification Edges*) — **P → at least L** row and Class P note.


#### 9.6 Scaled Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-classification-dimensions-and-real-world-application) (*Classification Dimensions and Real-World Application*).
  - [§12.5](#125-reclassification-requirement) (*Reclassification requirement* — Class P evaluation becomes mandatory on exit).
  - [§10](#10-dependency-types-dep-ap) (*Dependency types* — No meaningful external dependency often coincides).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, and Challenge*).
- **Read with:**
  - **Implementation terms:**
    - **Comprehensibility and disclosure:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*); **Article XX** (*Comprehensibility and Complexity Stewardship*);
      - **CJS-3.120 §8** (*Participation: Comprehensibility and Cognitive Accessibility Terms*)–
      - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*),
    - **Continuity:**
      - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*),
      - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*),
      - **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
  - [§4 local “systemic”](#cs-local-systemic-classification-language).

</details>

<br>

*In plain terms: enough transparency and control for private informed use, contained failures, and no formal external governance while Class P still holds — design so opacity does not force reclassification by externalizing harm.*

**Apply:** [§4.6 Scaled-Duties Intensity](#46-scaled-duties-intensity) — **Class P** column (internal / minimal external).

---

### 10. Dependency Types (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*In plain terms: separately record how hard it is to replace the system — Absolute, Operational, Coordination, Limited, or none meaningful — using Dep-A through Dep-P so the dependency axis stays distinct from impact Class A–P, even when the letter bands match.*

**Dual-axis rule:** **Impact classes** use **Class A–P**. **Dependency types** use **Dep-A–P** (same letter band, `Dep-` prefix). This section owns **dependency types** (reliance categories). **[Subcore 8-A §§4–9](#4-system-impact-classifications)** owns **impact classes** (Survival-critical through Personal/private). A [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record) must state **both** the applicable **dependency type(s)** and the **impact class**. Matching letter bands **correlate often** but **do not** collapse the axes into one finding.

**Dependency, interaction, and boundary classification overview:** System classification reflects combined impact, dependency, and risk. **Dependency classification** describes structure and strength of reliance, and must account for the following when they materially alter reliance:

- **How dependence spreads:**
  - dependency **chains**
  - **interaction** and **emergent** effects (reflect **combined** effects; **highest applicable** classification governs)
  - **aggregation**
- **Replacement and attack:**
  - **substitutability**
  - **adversarial** dynamics, including **intentional manipulation**, **coordinated attack**, and **strategic degradation** when they materially alter behavior or risk

All system classifications must:

- **explicitly identify** applicable **dependency type(s)**
- align with the **highest level** present under **normal, degraded, and adversarial** conditions

**Resilience** requirements scale with classification so systems maintain acceptable function under stress, degradation, and partial failure proportional to impact and dependency.

<a id="101-dependency-types-standardized-reliance-categories"></a>
#### 10.1 Dependency Types (Standardized Reliance Categories)

Standardized reliance categories:

- **Required dependencies:**
  - <a id="41-class-a-absolute-dependency"></a><a id="41-dep-a-absolute-dependency"></a>**Dep-A — Absolute dependency** — no viable fallback, redundancy, or substitution within **survival-relevant** timeframes; loss of continuity yields immediate or near-immediate loss of survival conditions
  - <a id="42-class-b-operational-dependency"></a><a id="42-dep-b-operational-dependency"></a>**Dep-B — Operational dependency** — required for **normal** functioning of dependents; fallback, redundancy, or substitution exists within survival-relevant timeframes
- **Lighter dependencies:**
  - <a id="43-class-c-coordination-dependency"></a><a id="43-dep-c-coordination-dependency"></a>**Dep-C — Coordination dependency** — materially shapes coordination, interaction, or outcomes across participants or systems, but is **not** required for core functional operation
  - <a id="44-class-l-limited-dependency"></a><a id="44-dep-l-limited-dependency"></a>**Dep-L — Limited dependency** — confined to **bounded** contexts; replaceable within reasonable time and effort without systemic impact
  - **Dep-P — No meaningful external dependency** — contained within a private unit or among voluntary participants; no reliance beyond that boundary

### 11. Boundaries, Timeframes, and Resilience

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure).

</details>

<br>

*In plain terms: decide what counts as “the system” by what it actually affects, say out loud how much time sentients have when it fails, make it tough enough to take a hit, and able to keep going or recover in time.*

This subsection sets out how system boundaries, timeframes, and resilience are assessed:

- <a id="111-system-boundaries"></a>**System boundaries**
  - Draw the boundary from what the system **actually does** to sentients and other systems — not from who owns it, which jurisdiction claims it, or what the operator’s org chart says
  - Harm or dependence that spills **outside** the operator’s nominal scope still counts as **inside** the system’s **effective boundary**
  - When more sentients or systems depend on it, and substitutes get harder to find, raise the classification and the governance that goes with it
  - Classification uses the **Chapter Three** meanings (*System Boundaries*, *Dependency*, *Material Impact*); it does **not** replace those definitions elsewhere
- <a id="112-sentient-survival-relevant-timeframes"></a>**Sentient survival-relevant timeframes**
  - Use a published, shared, checkable way to define how much time matters for survival when this system fails
  - State those time assumptions in the classification — including any environmental, technological, or local conditions they depend on
- <a id="113-resilience-and-continuity-requirements"></a>**Resilience**
  - **Matching the class:**
    - Build toughness that matches the class under stress, disruption, partial failure, or attack
    - Match the measures to how bad failure would be
  - **Holding up under stress:**
    - Keep the system working well enough under stress and partial failure
    - Stop failure from cascading through systems that depend on it
  - **Backups and limits:**
    - Include backup, fallback, or replacement options scaled to how much others depend on it and how risky failure is
    - Passing a checklist is not enough if the system is brittle, can fail without bound, or cannot stay safe under conditions that should have been expected
- <a id="114-continuity"></a>**Continuity**
  - Keep running, degrade safely, or shut down safely — whichever fits the class and the situation
  - Recover in timeframes that match the class
  - Scale continuity with how much sentients, environments, and the info-sphere are affected; how much others depend on it; and whether harm could cascade or become permanent

### 12. Criticality, Concentration, Temporal, and Adversarial Factors

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with:
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*);
  - [Market Concentration Threshold](definitions/markets_incentives_innovation.md#defa-s52-market-concentration-threshold);
  - [Chapter Two §11.4 Resource and Dependency Concentration (Adopter-Tunable)](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (2.010 §11.4);
  - **CJS-3.125 §11.1** (*Market concentration threshold-setting discipline (adopter-tunable)*).

</details>

<br>

*In plain terms: watch time-sensitive harm, concentration of control, delayed tipping points, and adversarial misuse — and reclassify when any of those change the picture.*

<a id="121-concentration-thresholds-and-mitigation-triggers"></a>
#### 12.1 Concentration Thresholds and Mitigation Triggers

**Concentration monitoring** is the ongoing tracking of how much control, dependency, interface gatekeeping, or allocation influence a system concentrates over time, measured against published trigger thresholds so mitigation and reclassification happen before single-point dependency or domination locks in. It applies [Market Concentration Threshold](definitions/markets_incentives_innovation.md#defa-s52-market-concentration-threshold) and [Chapter Two §11.4 Resource and Dependency Concentration (Adopter-Tunable)](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) inside system classification. Operators must maintain concentration monitoring tied to system-class-scaled obligations, including the following:

- **Setting up monitoring:**
  - For systems with **material external** impact (especially **Class A, B, and C**), define and maintain **concentration indicators** (e.g. control-share persistence, dependency concentration, interface gatekeeping, allocation-influence concentration)
  - Define **trigger thresholds** for escalation, independent review, and mitigation intervention
  - Define **mitigation playbooks** proportionate to severity, which may include:
    - authority partitioning
    - interoperability/portability expansion
    - access non-discrimination controls
    - structural separation where required
- **Acting on it:**
  - When triggers fire, **record and execute** a time-bound mitigation plan
  - Failure to define thresholds, disclose concentration status, or implement triggered mitigation is **classification-governance non-compliance** and may require **stricter** reclassification

<a id="122-operational-criticality-threshold"></a>
#### 12.2 Operational Criticality Threshold

**Critical** vs **non-critical** depends on **time sensitivity** of harm and **viable substitutes under stress**:

- A system is **operationally critical** where loss or degradation would, within **relevant operational timeframes**, cause **material harm** that **cannot** be prevented through available, timely, effective **substitution**
- Where substitution is feasible but **constrained, delayed, or degraded**, classification must reflect the **highest** dependency and risk present under those conditions

<a id="123-temporal-and-systemic-effects"></a>
#### 12.3 Temporal and Systemic Effects

Assessments must account for the following where they materially alter classification or risk:

- **delayed, cumulative, and probabilistic** effects
- **threshold, tipping-point, or phase-transition** behavior, with classification reflecting **post-threshold** conditions when they materially increase harm, systemic instability, or irreversibility

<a id="124-adversarial-and-strategic-dynamics"></a>
#### 12.4 Adversarial and Strategic Dynamics

Risk assessment must include the following where they materially alter impact, dependency, or risk:

- **adversarial use**
- **strategic exploitation**
- **coordinated misuse**

<a id="125-reclassification-requirement"></a>
#### 12.5 Reclassification Requirement

Systems must undergo **continuous or regularly scheduled** evaluation sufficient to detect material changes within timeframes appropriate to system class and risk profile. In [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification) (SAC), whole-system evaluation under **[Subcore 8-B §§4–6](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)** (*Whole-System Certification Evaluation*, *Evaluations Where Implicated*, and *Rights-Floor and Domain Evaluations*) is:

- **mandatory at full depth** for **Class A**, **Class B**, and **Class C**
- **mandatory but proportionate** for **Class L** (including a lighter default schedule and simplified records where permitted)
- **encouraged** for **Class P** while validly **Class P**

For a system claimed to remain **Class P**, that evaluation becomes mandatory upon reclassification to **Class L** or higher, or where the operator voluntarily asserts constitutional compliance for the system.

**System classification** must be **reassessed** whenever material changes alter impact, dependency, or risk. Reclassification must reflect the **highest applicable** classification under updated conditions, including the following:

- **Keep it current:**
  - **Do** **not** retain a prior classification where underlying conditions no longer support it
- **Reassess for growth:**
  - **Reassess** where **scale, reach, or adoption** materially increases
  - **Reassess** where **dependency** strengthens, expands, or becomes less substitutable
  - **Reassess** where **new couplings** introduce emergent or cross-domain effects
- **Reassess for new risk:**
  - **Reassess** where **adversarial** dynamics, misuse potential, or threat exposure changes materially
  - **Reassess** where **resilience, redundancy, or fallback** is degraded or removed
  - **Reassess** where **failure modes** (including delayed or cascading effects) are newly identified or materially revised

Classification reassessment under this subsection must be:

- **verified** on each materially impactful [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification) (SAC) or recertification cycle under **[Subcore 8-B §3](subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation)** (*System Class Evaluation*) and recorded under **[Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents)**
- **reopened** under **[Subcore 8-F §4.2 Reopening Triggers](subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers)** where a material reassess trigger fires, or where a prior system class is retained after underlying conditions no longer support it
- **carried through to [Institutional Alignment Certification](definitions/institutional_certification.md#defc-i21-institutional-alignment-certification) (IAC)** where an Institution operates the reclassified System and the higher system class raises the Institution's class or triggers system-linked reopening under [Subcore 9-E New Material Authority and Reopening the Institution's Systems](subcore_09.050_new_material_authority_system_reopening.md#subcore-9-e-new-material-authority-and-reopening-the-institutions-systems) and [Subcore 9-F §4.2 Reopening Triggers](subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers)

Governance timing for acting on these triggers — including reclassification inside the intake target of the matching tier, pre-deployment reassessment where feasible, the classification check at each certification interval, and failure-to-reclassify non-compliance — is in [CS-8.305 §7.5 Update the System Classification Record](corpus_systems/cs_08.305_system_classification_machinery.md#75-reclassification-and-continuous-update).

### 13. Domain Taxonomy, Ordinary Examples, and Scarce-Capacity Handling

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical System Stewardship*).

</details>

<br>

*In plain terms: publish a map of real-world domains so sentients can find what is governed, apply ordinary market and intermediary examples honestly, and when capacity is scarce put survival-critical traffic first.*

<a id="131-published-domain-map"></a>
#### 13.1 Published Domain Map

Adopters and governed institutions should keep a published crosswalk that places major industries and regulatory domains against **this Subcore** and **CS-20.305 — Critical system stewardship**. The map helps sentients locate governed scope and compare similar domains — it does **not** replace class, stewardship level, or impact analysis.

At minimum, publish entries for:
- **Land, resources, and building:**
  - **Agriculture and food** — growing, livestock, fisheries, processing, seeds, fertilizers, pesticides, irrigation, storage, and distribution
  - **Mining and extraction** — mining, quarrying, drilling, tailings, waste handling, refining interfaces, and site restoration
  - **Built environment** — architecture, construction, structural engineering, building operations, urban systems, building-code integrity, fire safety, and accessibility
- **Energy, transport, and industry:**
  - **Energy and utilities** — electricity, fuels, heat, grids, water delivery, wastewater, and comparable utilities
  - **Transportation and logistics** — roads, rail, shipping, aviation, ports, warehouses, dispatch, and freight coordination
  - **Manufacturing and industry** — production, fabrication, assembly, process safety, and industrial control
- **Health, information, and money:**
  - **Medicine and public health** — clinical care, laboratories, trials, drugs, devices, epidemiology, and public-health administration
  - **Information, computation, and communications** — software, AI, networks, platforms, telecom, info-sphere infrastructure, media distribution, and coordination infrastructure
  - **Finance and insurance** — banking, payments, clearing, credit, underwriting, risk transfer, market infrastructure, and contingent-claim / event-contract markets
- **Learning and services:**
  - **Education and knowledge** — schools, universities, credentialing, libraries, archives, textbooks, and research institutions
  - **Personal-service platforms and intermediaries** — systems that match, dispatch, schedule, settle payment for, or reputation-score in-person personal services, including high-vulnerability contexts

Add more domains where local economies, ecosystems, or dependency make them constitutionally material. Do **not** use a domain label to under-classify a system whose real impact, dependency, or risk is higher than that domain’s usual pattern.

<a id="132-ordinary-application-examples"></a>
#### 13.2 Ordinary Application Examples

Markets, payment rails, matchers, ranking engines, and other intermediaries stay in scope when sentients depend on them, when they coordinate others at scale, or when they shape what information sentients see and trust.

- **Market-mediated personal services**
  - Systems that match, dispatch, schedule, settle payment for, or reputation-score **in-person** personal services are presumptively material for dependency, safety, coercion risk, and fairness analysis when impact thresholds are approached — especially where intimacy, bodily contact, private-space or in-home access, or isolated work is involved
  - Rights Floor: Chapter Four. Institutional interface: [**CI-4.240**](corpus_institutions/ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md#ci-4240-vulnerable-personal-services-markets--general-regulation-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-interface) (*Vulnerable personal services markets — general regulation and Article VII-E (Adult consensual commercial sexual services and sexual exploitation) interface*). Stewardship scale: **CS-20.305 — Critical system stewardship**
- **Contingent claims and event markets**
  - Systems that match counterparties, pool stakes, or settle payments based on outside events are presumptively material for incentive, capture, manipulation, and stability analysis
  - Constitutional direction: [Chapter Two §19.5 Contingent Claims, Games of Chance, and Event-Contract Markets](core_02.050_governance_incentive_application.md#195-contingent-claims-games-of-chance-and-event-contract-markets). Stewardship scale: **CS-20.305 — Critical system stewardship**
  - Settlement prices or odds alone are **not** enough to settle truth questions under [**Article XXII** (*Info-Sphere Integrity*)](core_04.030_rights_part_d.md#article-xxii-info-sphere-integrity) and [**Article XVIII-A** (*Auditability and Observable Evidence*)](core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence)
  - This layer does **not** set licensing, criminal, or tax rules for gambling

<a id="133-scarce-capacity-apis-and-traffic-priority-class-abc"></a>
#### 13.3 Scarce Capacity, APIs, and Traffic Priority (Class A/B/C)

When a system offers scarce capacity — network access, compute, model inference, API calls, queue position, bandwidth, or similar throughput that can run short at peak demand — operators must publish **priority rules** scaled to classification and dependency.

- **Class A** traffic and API use gets the highest continuity protection when the request or dependent workflow is survival-critical, Rights-Floor-sustaining, emergency-response, or recovery-critical
  - Throttling, queuing, paid plans, or commercial prioritization must **not** crowd out the minimum safe capacity Class A continuity needs
  - A narrower emergency cut is allowed only under **Chapter Seventeen §5.1** (*Emergency Measures and Continuation Burden*), and only if it stays time-bounded, auditable, and restoration-triggered
- **Class B** traffic and API use gets enough priority to keep dependent systems running normally and to stop cascading degradation into Class A or broader systemic harm
  - Class B may be queued, rate-limited, or degraded **before** Class A when capacity is genuinely short
  - That degradation must be disclosed, proportionate, and designed around workable fallback or recovery paths
- **Class C** traffic and API use may use ordinary priority levels, commercial queues, rate limits, or paid high-volume interfaces where they do not create hidden exclusion, capture, or de facto operational necessity
  - If recurring peak shortages make Class C access practically necessary for dependent Class A or Class B workflows, re-evaluate both classification and priority rules under **this Subcore**

<a id="134-commercial-use-surcharges-and-reinvestment"></a>
#### 13.4 Commercial-Use Surcharges and Reinvestment

Commercial-scale use of shared capacity is governed as follows:

- Operators may charge commercial-scale API users, high-volume business interfaces, premium latency plans, or automated bulk consumers for the extra burden they put on shared capacity
- Those charges must be disclosed, proportionate, contestable where material, and consistent with [**CI-4.210**](corpus_institutions/ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md#ci-4210-public-revenue-fees-recurring-charges-and-billing-integrity) (*Public revenue, fees, recurring charges, and billing integrity*)
- Revenue should be traceably available for operations, security, resilience, compute expansion, remedy capacity, and ecosystem/public-good support under **CS-4.335** (*Resource allocation and funding stewardship*)
- Charges must **not** become a hidden way to deny baseline participation or lock in chokepoint control

### 14. Classification as Steward

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - **Drafting and roles:**
    - [CJS-24.105 §8](corpus_joint_structure/cjs_24.105_drafting_contracts.md#cjs-24105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Two-Layer Definition Contract (Binding Abstraction + Owner Detail)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*role definition preface*);
    - [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Stewardship role](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Classes:**
    - [§10 dependency types (Dep-A–P)](#10-dependency-types-dep-ap);
    - [§4 system impact classifications](#4-system-impact-classifications).
- Downstream: [§15 Stewardship Criticality Levels](#15-stewardship-criticality-levels); [CS-20.305 §13 Relationship to System Classes](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-13-relationship-to-system-classes).
- Read with:
  - [§11 Boundaries, Timeframes, and Resilience](#11-boundaries-timeframes-and-resilience) (*boundaries, timeframes, and resilience*);
  - **CJS-3.130 §16** (*dependency integrity and disclosure terms*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Critical system stewardship levels*).

</details>

<br>

*In plain terms: Steward status follows the class of what you actually run, recover, or gate. Class A or B — or a Dep-A / Dep-B dependency of one — makes you a Critical System Steward. Class C only if you have become a chokepoint. The four tests below prove that relationship; they are not a second classification scheme.*

Who counts as a steward is set by the [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) role. This section adds the systems-level tests that specialize that role. How demanding the duties are is set in [§15 Stewardship Criticality Levels](#15-stewardship-criticality-levels).

The tests use the affected system's [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record): its **impact class** ([§4 System Impact Classifications](#4-system-impact-classifications)) and its **dependency types** ([§10 dependency types (Dep-A–P)](#10-dependency-types-dep-ap)). They do not create a separate class scale. Ownership and chain rules are in [CS-20.305 §13 Relationship to System Classes](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-13-relationship-to-system-classes).

An organization is a **Critical System Steward** if any of these is true:

- **It stewards a Class A or Class B system:** to steward a system means to operate, govern, recover, or hold material authority over it.
- **It stewards a Dep-A or Dep-B dependency of a Class A or Class B system:** that includes a concentrated component, an infrastructure layer, or a restoration route those systems cannot run, recover, or be governed without. See [Dep-A](#41-dep-a-absolute-dependency) and [Dep-B](#42-dep-b-operational-dependency).
- **It stewards a Class C system or dependency and meets at least one relationship indicator below:** this is the "gated Class C" case.
  - **Chokepoints:** it usually means the organization is a chokepoint, for Class A or Class B dependents, or for Class C coordination that sentients cannot practically replace within the required time.
  - **Comparable harm:** it also applies where the organization's failure or withdrawal would hurt dependents about as much as a Class B failure, so that they could not keep core function even in degraded modes.

Other rules that follow from this:

- A Class C operator that does not meet a relationship indicator stays under the ordinary class duties of **this Subcore**, with no **CS-20.305** (*Critical system stewardship*) overlay.
- If a Class C layer has become something Class A or Class B function cannot do without, reclassify the system under [§4.2 neighbor boundaries and dependency-axis correlation](#42-neighbor-boundaries-and-dependency-axis-correlation) (**B ↔ C**) and apply the Class A or Class B presumption.
- Class L and Class P do not, by themselves, make an organization a steward.

**Relationship indicators.** Any one of these is enough to show the Class A/B or gated Class C relationship. None of them replaces the class finding:

- It has exclusive or highly concentrated control over operation, maintenance, or critical components.
- It holds expertise, access, or authority that no one else can supply for continuity or recovery.
- It is a chokepoint in intervention, override, or restoration routes that cannot be bypassed within the required time.
- Its failure would create system-level risk comparable to a partial failure of the affected class.

**Not every vendor.** A [Dep-L](#44-dep-l-limited-dependency) or [Dep-P](#101-dependency-types-standardized-reliance-categories) supplier, or any other bounded, replaceable contributor, does not become a steward just because it appears in an A/B dependency chain.

### 15. Stewardship Criticality Levels

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§14 Classification as Steward](#14-classification-as-steward).
- Read with: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical System Stewardship*).

</details>

<br>

*In plain terms: Three stewardship levels, CSS-A to CSS-C, set by how much depends on the steward and how bad its failure would be. The stewardship level sets how demanding the duties in CS-20.305 (*Critical System Stewardship*) are.*

Stewardship must reflect dependency and system impact. The stewardship level sets the scale and intensity of the obligations in [CS-20.305 — Critical System Stewardship](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship).

- **CSS-A (System-Critical):** The steward meets either of these:
  - It is a non-substitutable, or nearly non-substitutable, dependency for Class A operation, recovery, or governance.
  - Its failure would produce survival-relevant or system-collapse conditions within the required time.
- **CSS-B (High-Criticality):** The steward meets either of these:
  - It is a material, high-dependency component for Class B operation, recovery, or governance.
  - Its failure would cause widespread, systemic, or cross-domain disruption, without immediate loss of survival conditions.
- **CSS-C (Moderate-Criticality):** The steward runs a Class C system or dependency that entered under [§14 Classification as Steward](#14-classification-as-steward) (the gated Class C case), with significant coordination or dependency effects.
  - **Recovery time:** at this stewardship level, substitution or recovery remains achievable within **14 days**, the Tier B outer bound in [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Urgency classification and time-scale*).

If the same organization also affects Class A or Class B, the highest affected class governs under [CS-20.305 §4 Scaling Obligations](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations). An organization may not be held at CSS-C to avoid a higher level.

<a id="16-domain-crossing-procedures-small-businesses-insider-reporting-and-light-classification-challenges"></a>
### 16. Domain-Crossing Procedures: Small Businesses, Insider Reporting, and Light Classification Challenges

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); [Chapter Five §3 When System and Institutional Charters Are Required](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- Read with: [CS-8.305 §7.4 Challenge the System Classification Record](corpus_systems/cs_08.305_system_classification_machinery.md#74-challenge-and-contestability); [Subcore 9-F §5 Challenging a Certification](subcore_09.060_institutional_alignment_certification_records_recertification.md#5-challenging-a-certification).

</details>

<br>

*In plain terms: these three operational procedures govern how small businesses apply Domain-Specific Materiality without bureaucracy, how insiders report a Class P to Class L crossing safely, and how classification challenges run lightly without shutting anyone down.*

<a id="161-small-businesses-routine-decisions-and-policy-once-rule"></a>
#### 16.1 Small Businesses: Routine Decisions and Policy-Once Rule

A small business — one run by a single sentient or a few — decides its own affairs without placing constitutional seats unless an act crosses a line under [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality):

- **Its own decisions:** these are not materially binding acts where the business cannot shape the market's terms and those it deals with can walk away:
  - what it makes or sells;
  - its prices within ordinary trade;
  - whom it hires, and its hours; and
  - whom it buys from.

  It places seats only on an act that is material in at least one listed area, and its routine decisions are not split off one by one.
- **Policy once:** a recurring covered decision, such as a refund rule, a tenancy rule, or a booking policy, is a materially binding act once, when the business publishes or changes the policy:
  - **applying it:** applying the published policy to a case is a clerical step that carries out an act already recorded; and
  - **no seat of its own:** that step needs none, unless it departs from the policy or changes its effect.
- **Limits for routine choices:** an adopting document may publish limits for pre-authorized routine choices, such as spending or hiring, so that a business need not seek approval for each one. The limits sit at or below what the domain tests imply, are published and open to review, and cannot move the line. Core sets no number.
- **Seats in common:** a small business that does take a covered act may place its other seats with a local group under [Chapter Six §7 Proportional Scaling and Merged Hosting](core_06.000_functional_independence_separation_of_duties.md#7-proportional-scaling-and-merged-hosting) (*Seats Held in Common*).

<a id="162-insider-reporting-of-a-domain-crossing"></a>
#### 16.2 Insider Reporting of a Domain Crossing

Anyone inside an Operating Party that is below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) who notices it crossing a line has a duty to report the crossing:

- **Who and what:** a member, a worker, a participant, or an office-holder. The duty is to say what they see, not to investigate or to prove it. The report names a specific crossing in a named domain.
- **Where it goes:** the route in §16.3 (*Light Classification Challenge Procedure*) below. Where the report is about the Operating Party's own conduct and going to it first would be unsafe or would leave it in control of the first answer, the insider may go directly to a forum with jurisdiction, through its registrar ([Subcore 10-B §9.1 Institutional and Local Registrars](subcore_10.020_standing_assessment.md#91-institutional-and-local-registrars)).
- **Protection:** the report is [Protected Reporting (Whistleblowing)](definitions/accountability_and_redress.md#defa-s21-protected-reporting-whistleblowing), so reporting in good faith is never a valid basis for adverse action. A report made to harass, or known to be false, is not made in [Good Faith](definitions/truth_and_publication.md#defa-i4-good-faith) and has no protection.
- **Records kept:** from the day the Operating Party receives a report, it preserves the official records the report names and may not alter, hide, or delete them ([Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation)).
- **A crossing is not a wrong:** crossing a line is not itself a violation. It starts the duties that attach to it. Hiding the crossing, or leaving those duties undone once it is known, is the failure.
- **Suppression:** suppressing, burying, or refusing to receive a report through an institution or enterprise triggers the Institutional Authority Standing Lock ([Chapter Twelve §4.5 Special Locks](core_12.000_violation_consequences.md#45-special-locks)).
- **Contribution:** a report made in good faith may be recognized as contribution under the Constitutional Alignment descriptor ([Subcore 10-D §5.1 Contribution Route Descriptor Catalog and Measurement Roles](subcore_10.040_standing_measurement.md#51-contribution-route-descriptor-catalog-and-measurement-roles)). A report that turns out not to show a crossing is not a mark against the reporter.
- **Limits:**
  - **no risk to oneself:** the duty does not require anyone to act against their own safety or the Rights Floor;
  - **the vulnerable:** a sentient who is developing, dependent, or unable to leave safely may report and is protected, and is not held to the duty;
  - **judging silence:** silence is judged against what the sentient knew, what the sentient could safely do, and the sentient's power in the group. It is never a valid basis for punishing a sentient who was dependent or afraid; and
  - **which lines:** the duty reaches the lines in [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), which separate Class P from Class L. Moves between higher classes stay with §7.5 (*Reclassification Edges*) and [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*).
- **The burden stays:** the duty does not move the burden. Once a crossing is named, the Operating Party shows it is below that line.

<a id="163-light-classification-challenge-procedure"></a>
#### 16.3 Light Classification Challenge Procedure

A classification finding resting on [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) is challenged on the route that already exists for it, adding no office, forum, or fee:

- **For a System:** [CS-8.305 §7.4 Challenge the System Classification Record](corpus_systems/cs_08.305_system_classification_machinery.md#74-challenge-and-contestability);
- **For an Institution:**
  - [Subcore 9-F §4.2 Reopening Triggers](subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers); and
  - [Subcore 9-F §5 Challenging a Certification](subcore_09.060_institutional_alignment_certification_records_recertification.md#5-challenging-a-certification).

The challenger names a specific crossing, and the Operating Party answers with its written showing and reasons. Because one yes makes an Operating Party at least Class L, the route is kept light in six ways:

- **The Operating Party answers first:** a challenge goes first to the Operating Party's published challenge route:
  - **when the answer is due:** inside the **response window**, counted from the challenge. The window is the intake target of the Tier that matches the more critical of two classes: the class the Operating Party holds, and any class the challenge shows on a prima facie basis. Where the Operating Party holds no class, or holds Class P, it is Tier C ([Chapter Five §3.6 If a System Charter or Institutional Charter Is Missing](core_05.000_charters.md#36-if-a-system-charter-or-institutional-charter-is-missing)); and
  - **when a forum steps in:** when the answer does not settle the matter or does not come, and directly where delay would endanger rights, evidence, or independence.
- **A challenge that names no crossing is returned, not decided:** the Operating Party asks the challenger to name one:
  - **not a ruling:** this is a completeness step, not a ruling on the merits. It uses none of the challenger's clocks, and the challenge can be filed again; and
  - **at a forum:** such a filing goes to the family's routine class under [CF-16.415 §3 Published Intake Classes](corpus_forum/cf_16.415_routing_operations_transfer_certification_representative_treatment.md#cf-16415-3-published-intake-classes), and is not refused at intake.
- **Related challenges are heard once:** challenges naming the same crossing against the same Operating Party, or against Operating Parties counted as one operation under [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), are heard as one matter under [Chapter Sixteen §6 Transfer, Consolidation, and Anti-Self-Judging — Continuity and Anti-Capture](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture).
- **A finding stands until something changes:** a finding on a named crossing holds until the Operating Party's activity changes materially or new evidence about the crossing is shown, as [Subcore 9-F §4.2 Reopening Triggers](subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers) describes. A repeat challenge with neither is answered by pointing to the finding.
- **A challenge does not stop the Operating Party:** classification blocks no operation ([Article XIII-B](core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation) (*Institutional Formation and Business Creation*)):
  - a pending challenge leaves the Operating Party running, and the result is a System Charter or Institutional Charter to publish or correct;
  - where the challenge answers a request for a System Charter or Institutional Charter, the resolution window keeps running while it is pending unless the forum with jurisdiction judges the challenge review-worthy at intake, which it does as a quick look in the routine class and not as a refusal;
  - a challenge is review-worthy when it names a specific crossing in a named domain, and the Operating Party's written showing leaves a real question about it. The Operating Party does not judge that for itself;
  - a review-worthy challenge extends the due date: a new resolution window starts when it is decided;
  - when an Operating Party is found Class L, the date of the finding counts as a request under [Chapter Five §3.6 If a System Charter or Institutional Charter Is Missing](core_05.000_charters.md#36-if-a-system-charter-or-institutional-charter-is-missing): the response window and the resolution window run from it, at Tier L; and
  - a forum may still grant interim protection under [Chapter Seventeen §4 Escalation and Questions for Ruling](core_17.000_forum_families_escalation_timeliness_support.md#4-escalation-and-questions-for-ruling) where harm to others is shown.
- **Forums plan capacity for it:** waves of classification challenges, such as when a line moves or an Operating Party on a shared system is reclassified, are a foreseeable surge under [Subcore 17-C §13 Reserve, Substitute, and Surge Capacity](subcore_17.030_forum_continuity.md#13-reserve-substitute-and-surge-capacity). Core sets no number for it.

---

**Previous file:** [core_08.000_system_alignment_certification_evaluation.md](core_08.000_system_alignment_certification_evaluation.md)

**Next file:** [subcore_08.020_system_alignment_certification_evaluation.md](subcore_08.020_system_alignment_certification_evaluation.md)
