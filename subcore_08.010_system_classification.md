<a id="subcore-8-a-system-classification"></a>
# SUBCORE 8-A: SYSTEM CLASSIFICATION
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](definitions/corpus_and_authority.md#subcore) file attached to [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation), with the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. It is **Subcore 8-A**. Until 2026-11-20 most of its text was implementation text in the systems corpus: CS-8.305 (*System classification machinery*), CS-8.310 (*System Impact Classifications*), and, for §§10–11, CS-20.305 (*Critical System Stewardship*). §2 was added on 2026-11-20 and §1 on 2026-12-23, when §§3–9 were also regrouped. On 2026-12-24 the sections for each impact class were combined into §5.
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
- Read with:
  - [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk);
  - [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact);
  - [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency); and
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*).

</details>

<br>

*In plain terms: this file says how big a system's stakes are. Every system gets an impact class and a dependency type based on real-world effects, and that system class sets how much scrutiny, duty, and stewardship care it carries across the Constitution.*

**Purpose:** Subcore 8-A sets one constitutional standard for classifying systems by actual risk, impact, and dependency so that duties, oversight, and stewardship scale with what is at stake.

**Role:** Where it sits:

- [Chapter Eight System Alignment Certification](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) and [Subcore 8-B — System Alignment Certification — Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) apply system classification to certification and review.
- [Chapter Three Foundational Definitions](core_03.000_definitions_home.md#chapter-three-foundational-definitions) owns the canonical definitions of *Risk*, *Material Impact*, and *Dependency*; this Subcore owns how systems are classified using those meanings.
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) owns the procedures for recording, disclosing, auditing, and challenging a classification. §12.3 (*Light Classification Challenge Procedure*) sets how a challenge about [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) runs on that route.
- [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical system stewardship*) owns steward obligations.

**Subcore scope:** This Subcore covers:

- **Classifying a system:**
  - [§3 How to Classify a System](#3-how-to-classify-a-system) sets the steps, system boundaries, the core dimensions (risk, impact, dependency, and aggregate effects), survival timeframes, operational criticality, and temporal and adversarial dynamics;
  - [§4 Finding the System Class](#4-finding-the-system-class) sets the order of the tests, the highest-applicable rule, and the risk line, and compares the five impact classes by risk, impact, and dependency;
  - [§5 The System Class Tests](#5-the-system-class-tests) states the full test for **Class A**, **Class B**, **Class C**, **Class L**, and **Class P**;
  - [§6 Dependency Types (Dep-A–P)](#6-dependency-types-dep-ap) defines the standardized reliance categories (**Dep-A** to **Dep-P**);
- **Duties, reclassification, and domains:**
  - [§7 Duties for Each System Class](#7-duties-for-each-system-class) sets the scaled duties, the informed participation floor, resilience and continuity, concentration monitoring and triggers, and scarce-capacity handling;
  - [§8 Reclassification](#8-reclassification) sets what moves a system to a higher system class, when it is reassessed, and how deep the evaluation goes;
  - [§9 Domain Taxonomy and Ordinary Examples](#9-domain-taxonomy-and-ordinary-examples) sets the domain map and ordinary-application examples;
- **Stewardship and domain-crossing procedures:**
  - [§10 Classification as Steward](#10-classification-as-steward) and [§11 Stewardship Criticality Levels](#11-stewardship-criticality-levels) set when an organization is classified as a critical system steward and the **CSS-A** to **CSS-C** levels;
  - [§12 Domain-Crossing Procedures: Small Businesses, Insider Reporting, and Light Classification Challenges](#12-domain-crossing-procedures-small-businesses-insider-reporting-and-light-classification-challenges) sets the small-business policy-once rule, insider reporting, and light classification challenges.

<a id="2-why-systems-are-classified"></a>
### 2. Why Systems Are Classified

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [Chapter Two §18 Systemic Evaluation Requirement](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement).

</details>

<br>

*In plain terms: a water supply and a hobby website do not carry the same duties. Classifying systems puts the heaviest duties where failure would do the most harm.*

If every system carried the full weight of every duty, small and private systems could not exist, and the burden would push work toward those best able to evade it. If duties were chosen by the operator, the systems sentients depend on most would choose the lightest. Classifying by actual risk, impact, and dependency sets duties by what is at stake, and the system class follows what a system does, not what its operator calls it.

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

<a id="3-how-to-classify-a-system"></a>
### 3. How to Classify a System

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with:
  - [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk);
  - [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure);
  - [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact); and
  - [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency).

</details>

<br>

*In plain terms: this is where the Constitution says how big a system's stakes are. Draw the boundary, assess risk, impact, and dependency together, apply that assessment to real operating conditions, and escalate to the highest system class those conditions require. Every system gets a system class and a dependency type, and the system class sets how much scrutiny and duty the system carries everywhere else in the Constitution.*

Classify a system in this order:

1. **Assess the system:**
   - **Boundary:** draw it around what the system actually affects ([§3.1 System Boundaries](#31-system-boundaries)).
   - **Dimensions:** assess risk, impact, and dependency together, under real conditions ([§3.2 Classification Dimensions](#32-classification-dimensions)).
2. **Find the system class:** compare what you found with the test for each system class ([§4 Finding the System Class](#4-finding-the-system-class)).
3. **Record both findings:** the impact class and the dependency type ([§6 Dependency Types (Dep-A–P)](#6-dependency-types-dep-ap)).

#### 3.1 System Boundaries

*In plain terms: before rating a system, decide what counts as “the system” by what it actually affects.*

Set the system's boundary as follows:

- Draw the boundary from what the system **actually does** to sentients and other systems — not from who owns it, which jurisdiction claims it, or what the operator’s org chart says
- Harm or dependence that spills **outside** the operator’s nominal scope still counts as **inside** the system’s **effective boundary**
- When more sentients or systems depend on it, and substitutes get harder to find, raise the classification and the governance that goes with it
- Classification uses the **Chapter Three** meanings (*System Boundaries*, *Dependency*, *Material Impact*); it does **not** replace those definitions elsewhere

<a id="32-classification-dimensions"></a>
#### 3.2 Classification Dimensions

*In plain terms: rate the system on risk, impact, and dependency together, as it actually runs — including dependency chains, interactions, and scale effects — not one dial at a time.*

Classify every material-impact system on these together, under real-world and foreseeable operation and not a best-case lab picture:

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
- **Dependency** — how much others rely on the system, and whether workable alternatives exist
  - **dependency chains** upstream and downstream
- **Aggregate** effects at scale (actual and foreseeable), including when many similar systems produce cumulative effects that materially change conditions

These labels apply the [Chapter Three Foundational Definitions](core_03.000_definitions_home.md#chapter-three-foundational-definitions) Independent Definitions (*Risk*, *Material Impact*, *Dependency*, including irreversibility where applicable) inside **this Subcore**.

Reach the finding this way:

- **Reflect every material change** in the picture, whether it comes from:
  - any of the factors above
  - [§3.5 Temporal and Systemic Effects](#35-temporal-and-systemic-effects), such as a threshold effect
  - [§3.6 Adversarial and Strategic Dynamics](#36-adversarial-and-strategic-dynamics)
- **Reclassify** under [§8 Reclassification](#8-reclassification) when conditions change later

#### 3.3 Survival Timeframes

*In plain terms: say out loud how much time sentients have when the system fails.*

Set survival-relevant timeframes as follows:

- Use a published, shared, checkable way to define how much time matters for survival when this system fails
- State those time assumptions in the classification — including any environmental, technological, or local conditions they depend on

#### 3.4 Operational Criticality Threshold

**Critical** vs **non-critical** depends on **time sensitivity** of harm and **viable substitutes under stress**:

- A system is **operationally critical** where loss or degradation would, within **relevant operational timeframes**, cause **material harm** that **cannot** be prevented through available, timely, effective **substitution**
- Where substitution is feasible but **constrained, delayed, or degraded**, classification must reflect the **highest** risk and dependency present under those conditions

#### 3.5 Temporal and Systemic Effects

Assessments must account for the following where they materially alter classification or risk:

- **delayed, cumulative, and probabilistic** effects
- **threshold, tipping-point, or phase-transition** behavior, with classification reflecting **post-threshold** conditions when they materially increase harm, systemic instability, or irreversibility

#### 3.6 Adversarial and Strategic Dynamics

Risk assessment must include the following where they materially alter risk, impact, or dependency:

- **adversarial use**
- **strategic exploitation**
- **coordinated misuse**

### 4. Finding the System Class

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-how-to-classify-a-system) (*How to classify a system* — Chapter Three (*Foundational Definitions*) owns meanings; this Subcore applies them).
  - [§6](#6-dependency-types-dep-ap) (*Dependency types* — dual axis with this catalog).
- **Downstream:**
  - **Rules for each system class:** [§5 The System Class Tests](#5-the-system-class-tests).
  - **What follows from a system class:** [§7 Duties for Each System Class](#7-duties-for-each-system-class); [§8 Reclassification](#8-reclassification).
- **Read with:**
  - **Definitions:**
    - [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact); [Materiality](definitions/materiality_and_scrutiny.md#defo-s16-materiality); [Classification-Scaled Governance](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Implementation terms:**
      - [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk);
      - [Dependency](definitions/efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Systemic](definitions/capture_and_resistance.md#defc-s103-systemic); [Systemic Materiality](definitions/capture_and_resistance.md#defc-s104-systemic-materiality); [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record).
  - **Related sections:**
    - [Chapter Seventeen §5](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (*forum materiality tiers A/B/C/L/P — alphabet mirror only*).
    - [§10 classification as steward](#10-classification-as-steward) (*Classification as steward* — CSS follows impact class and Dep-A / Dep-B; Class C gated).

</details>

<br>

*In plain terms: this is step 2 of classifying a system. Start with the risk result, compare the system with each system class, and take the highest one that fits.*

This section takes the risk, impact, and dependency assessed under [§3 How to Classify a System](#3-how-to-classify-a-system) and finds the system's **impact class**: how severe and structural its effects are, and which shared scaled duties it carries. Work in this order:

1. **Test risk first:** the yearly LEQU at risk sets the lowest system class the system can have ([§4.1 Risk Line](#41-risk-line)).
2. **Apply the other tests:** start with Class A ([§5.1 Class A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) and work down to Class P ([§5.5 Class P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **Take the highest that applies:** where more than one system class could fit, the **highest applicable** classification governs. Use it where credible risk touches any of these:
   - **survival-critical** systems
   - **foundational** infrastructure
   - **large-scale** sentient wellbeing
4. **Where it is uncertain:** govern at the highest plausible system class until it is resolved ([CS-8.305 §1.2 Classification and Existential Risk](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).

#### 4.1 Risk Line

*In plain terms: this is the first test. The more harm a System can be expected to do to others per year, the higher its system class must be, whatever the other tests say.*

<a id="risk-line"></a>
A System's system class is at least the system class its **yearly LEQU at risk** reaches below, measured under [Subcore 2-A §3 Measuring a Process's Risk](subcore_02.010_process_monitoring_statistical_process_control.md#3-measuring-a-processs-risk) across all its processes, using the bands of the [Subcore 10-D §8 unified scale](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes):

- **At least Class A:** slot 9 (at least 25 LEQU per year, or 25 full 80-year lives);
- **At least Class B:** slot 8 or higher (at least 5 LEQU per year, or five full lives);
- **At least Class C:** slot 7 or higher (at least 1 LEQU per year, or one full life); and
- **At least Class L:** slot 6 or higher (at least 1/5 LEQU per year, or 16 years of an 80-year life).

**Environmental stress:** many sources, each of them small, can together wear down the living systems that sentients depend on. Greenhouse gases are one part of that combined load ([Article I-D](core_04.000_rights_part_a.md#article-i-d-existential-risk-and-ecological-recovery-capacity) (*Existential Risk and Ecological Recovery Capacity*)). For environmental stress, and for any other danger that builds up from many sources:

- **What counts:** a System counts its [Environmental Stress Share](definitions/ecology_and_sustainability.md#defc-s44-environmental-stress-share), or its matching part of another such danger, under [Subcore 2-A §3.3 Environmental Stress](subcore_02.010_process_monitoring_statistical_process_control.md#33-environmental-stress). That figure is added to the System's other yearly LEQU at risk, and the total sets its place on the bands above.
- **Small and large sources:** a System whose total stays below the Class L band can remain Class P if no other test puts it higher. A System whose total reaches a higher band is at least that system class, up to Class A.
- **When the existential-risk routes apply:** adding to environmental stress is not by itself a material contribution under the existential-risk routes of [§5 The System Class Tests](#5-the-system-class-tests). Those routes apply only where the System's own amount could by itself bring about the outcome or cross a tipping point.

The risk line sets the lowest system class a System can have. The other tests for each system class can raise it from there and never lower it. A low result here never lowers a system class that another test sets, and staying below it never releases a System from any Constitutional Constraint. Risk that **Subcore 2-A §3** (*Measuring a Process's Risk*) does not count, such as risk a sentient accepts for themselves alone, does not count here.

#### 4.2 The System Classes Compared

*In plain terms: read down from Class A and stop at the first system class where any test is met. If none is met, the system is Class P. Then read its full test.*

This table summarizes the tests by dimension. The full tests in [§5 The System Class Tests](#5-the-system-class-tests) govern:

| System class | Risk | Impact | Dependency |
|--------------|------|--------|------------|
| **Class A** | At least 25 LEQU per year, or credible [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk) that the system could bring about by itself or that nothing independent of it could stop in time | Failure directly causes loss of survival conditions (counts only together with the dependency test) | No viable substitute within survival-relevant timeframes (counts only together with the impact test) |
| **Class B** | At least 5 LEQU per year, or a material contribution to credible [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk) that also needs another independent failure and that an independent safeguard can stop in time | Failure stops dependents' core function, but does not by itself cause immediate loss of survival conditions (counts only together with the dependency test) | Required for dependents to function normally, though substitution is still possible within survival-relevant timeframes (counts only together with the impact test) |
| **Class C** | At least 1 LEQU per year, or capacity for cross-domain [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) | Materially shapes coordination across populations or institutions, or has material effects that reach many communities | Broad, durable, hard-to-replace reliance across larger populations, organizations, or systems |
| **Class L** | At least 1/5 LEQU per year | Material effects beyond a private unit, but local and containable | Meaningful outside reliance, but limited and replaceable |
| **Class P** (all three must hold) | Below 1/5 LEQU per year | Effects stay private, or below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | No meaningful outside reliance |

<a id="cs-local-systemic-classification-language"></a>
**Local “systemic” (classification posture):** In this impact-class catalog, **“systemic”** denotes capacity for cross-domain [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) across dependents — not merely large-scale or widespread impact. That posture language is **distinct from** two other things:

- Continuity [Systemic](definitions/capture_and_resistance.md#defc-s103-systemic) and [Systemic Materiality](definitions/capture_and_resistance.md#defc-s104-systemic-materiality), which carry interaction and amplification meanings;
- the **Tier A/B/C/L/P** dispute windows in [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), which mirror the alphabet only.

### 5. The System Class Tests

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Topic routing:**
  - [§3](#3-how-to-classify-a-system) (*How to Classify a System*).
  - [§6](#6-dependency-types-dep-ap) (*Dependency types* — often coincide with the system class).
  - [§3.3 Survival Timeframes](#33-survival-timeframes), [§7.1.14 Failure and Resilience](#7114-failure-and-resilience), and [§7.1.15 Continuity](#7115-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, and Challenge*).
- **Read with:**
  - **Implementation terms:**
    - **Comprehensibility and disclosure:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*); **Article XX** (*Comprehensibility and Complexity Stewardship*);
      - **CJS-3.120 §8** (*Participation: Comprehensibility and Cognitive Accessibility Terms*)–
      - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*),
    - **Verification (Class C):** **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*);
    - **Continuity:**
      - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*),
      - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*),
      - **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
  - [CS-20.305 §11 Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*material classification-record honesty*).
  - [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk); [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 local “systemic”](#cs-local-systemic-classification-language).

</details>

<br>

*In plain terms: this is the full test for each system class, from Class A down to Class P. The comparison table in the section before this one is the short version.*

This section only decides which system class fits. These later tables say what comes next for each system class, from Class A to Class P:

- [§6 Dependency Types (Dep-A–P)](#6-dependency-types-dep-ap): the second finding to record beside the system class
- [§7.1 Duties by System Class](#71-duties-by-system-class): the duties an Operating Party must meet for a system in each system class, and how strict they are
- [§8.1 Reclassification Edges](#81-reclassification-edges): what moves a system from one system class to another

#### 5.1 Class A: Survival-Critical, Foundational, and Irreplaceable Systems

*In plain terms: if this system fails within survival-relevant time and there is no real substitute, sentients lose survival conditions — treat it as foundational infrastructure with maximal, non-negotiable duties. The same goes for a system that could bring about an existential disaster by itself, or that is the last thing standing in the way of one.*

Class A systems typically have impacts at societal, environmental, or planetary scale, and failures that spread without viable containment, including as [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure). A system can also be Class A by its risk alone, such as a very large manufacturer whose yearly LEQU at risk reaches the Class A band, even if no one depends on it.

**Class A — threshold** (any one route is enough)
- **Risk route:** the yearly LEQU at risk reaches the Class A band of the [§4.1 Risk Line](#41-risk-line)
- **Existential-risk route:** the system materially contributes to **credible** [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk), including low-probability, high-impact scenarios with irreversible consequences, regardless of baseline characteristics and whether or not the survival route is met, and either of these is true (for environmental stress, see [§4.1 Risk Line](#41-risk-line)):
  - **It could be the cause:** its own failure, misuse, or ordinary operation, together with any failures that would follow from it, could bring about the outcome without another independent failure
  - **Nothing else would stop it:** no safeguard independent of the system and its Operating Party has been shown able to stop the outcome before the harm becomes irreversible
- **Survival route** (both must hold):
  - Failure within **sentient survival-relevant timeframes** **directly** causes **loss of survival conditions**
  - **No viable** fallback, redundancy, or substitution exists within those timeframes

Besides these routes, Class A takes in the following:

- Class A also **includes** systems that:
  - **directly provide, control, or sustain** substrate-level systems required for sentient survival (e.g. food, water, energy, healthcare, environmental stability)
  - fail in ways that **result in immediate** loss of sentient life or survival conditions
  - **produce irreversible** loss of survival conditions or critical system integrity within relevant timeframes
- **Critical-path dependency:** reclassify as Class A where the system **lies on a dependency path** whose failure would cause loss of survival conditions within **sentient survival-relevant timeframes** and has **no viable** fallback, redundancy, or substitution within those timeframes

**Not Class A when:** the risk result is below Class A, a viable substitute exists in survival-relevant time, failure does not directly cause loss of survival conditions, **and** nothing else listed above applies → evaluate **B** or below

#### 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems

*In plain terms: dependents cannot keep core function without this system, but survival is not immediately lost if it fails and substitution remains possible within survival-relevant time — still strict, continuously validated duties. A system that adds to an existential danger also belongs here if the disaster would need another, separate failure and an independent safeguard can stop it in time.*

Class B systems are typically infrastructure, control or routing, or access-gateway layers that others depend on across a society, a nation, or several domains. They may gate access to critical infrastructure or essential services, but do not independently determine whether survival-critical resources are available. Their failures may cascade and still be contained or recovered from within survival-relevant timeframes, though unmitigated or combined failures may escalate toward survival-critical impact. A system can also be Class B by its risk alone, even if no one depends on it.

**Class B — threshold** (at least Class B by any one route)
- **Risk route:** the yearly LEQU at risk reaches the Class B band of the [§4.1 Risk Line](#41-risk-line)
- **Existential-risk route:** the system materially contributes to **credible** [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk), however unlikely the outcome is (for environmental stress, see [§4.1 Risk Line](#41-risk-line)). It stays in Class B, and out of Class A, only while all of these hold for every such causal pathway:
  - **Another failure is needed:** the outcome also requires at least one failure that is independent of the system and would not follow from the system's own failure
  - **An independent safeguard can stop it:** a safeguard outside the control of the system's Operating Party has been shown able to stop the outcome before the harm becomes irreversible
  - **Assessed together:** both points still hold when systems under common control, or systems that could fail from the same cause, are assessed as one
  - **Shown by the Operating Party:** the Operating Party carries the burden of showing all of this, and where it is in doubt the system is Class A
- **Dependency route** (all must hold):
  - Operationally required for **normal** dependent functioning
  - Failure does **not** independently cause **immediate** loss of survival conditions
  - Mitigable, bypassable, recoverable, or substitutable within survival-relevant timeframes under contingency, even at significant disruption, degradation, or cost
  - Dependents **cannot** maintain **core functionality** (even degraded) without it

Typical patterns of Class B systems:

- **Its role:**
  - enable, mediate, or support survival-critical or other infrastructure-level systems without constituting a time-critical path whose failure independently causes immediate loss of sentient life
  - are **operationally required** under normal conditions for effective operation, coordination, or accessibility of critical systems
- **Its failure:**
  - failures **propagate indirectly** through dependency chains
  - dependents **cannot** maintain core functionality, even in degraded or less-efficient modes; this includes system-wide operational degradation across dependents that disrupts coordination, functionality, or reliability across multiple systems or domains

**Not Class B when:**

- the risk result is below Class B, dependents can continue in degraded/alternative configurations, and the system does not materially contribute to credible [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk) → **C**
- survival-critical path with no substitute, or credible [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk) that meets the existential-risk route of [§5.1 Class A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) → **A**

#### 5.3 Class C: Wide-Impact, Non-Critical Systems

*In plain terms: the system reaches many communities, by what it makes or does or by how it coordinates others, but Class A and Class B systems can work without it. Its duties are still fully enforceable, in proportion to its risk, impact, and dependency.*

Class C systems have wide effects, but critical functions can go on without them. They follow two typical patterns, and one system can fit both:

- **Makers, builders, and sellers:** they affect many communities through what they produce, build, or sell, and through their work sites, materials, and waste. Examples are a national furniture manufacturer and a company that builds non-essential projects across a region. Buyers can usually go elsewhere.
- **Coordination systems:** they work through information flows, economic interaction, or collective behavior. Examples are a large marketplace and a scheduling platform that many institutions use. Leaving them may be hard, but those who depend on them can replace them with time and effort.

In both patterns, society recovers from a failure without irreversible loss of critical function, and the failure ordinarily stays locally containable or limited to one sector.

**Class C — threshold** (at least Class C by any one route)
- **Risk routes** (either is enough):
  - **Yearly risk:** the yearly LEQU at risk reaches the Class C band of the [§4.1 Risk Line](#41-risk-line)
  - **Systemic risk:** its distributed/coordinated use produces systemic [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk) under the [§4 local “systemic”](#cs-local-systemic-classification-language) posture
- **Coordination route:** it **materially shapes coordination outcomes** across populations or institutions (any geography)
- **Reliance route:** larger populations, organizations, or systems depend on it in a way that is **broad, durable, and hard to replace**
- **Wide-effects route** (both must hold):
  - **Material:** its external effects are material, as the external-effects route of [§5.4 Class L](#54-class-l-local-limited-impact-and-non-critical-systems) defines that
  - **Widespread:** those material effects reach many communities and are not local or bounded. Selling or shipping a few things far away is not enough

How to apply each route:

- **Risk routes:**
  - **Yearly risk:** the figure decides by itself, whatever the system makes or does
  - **Systemic risk:** a system whose distributed or coordinated use gives it capacity for cross-domain [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) is **at least Class C**, even where its failures would not stay contained. Apply the [§5.2 Class B](#52-class-b-critical-high-dependency-systemically-significant-systems) test to it before settling on Class C
- **Coordination route:** the system organizes, mediates, or shapes how others coordinate, exchange, or see information, beyond a **bounded, replaceable** context. Any of these counts:
  - affecting decision-making, visibility, or interaction patterns **at scale**
  - creating shared coordination norms, expectations, or dependencies **beyond** a bounded local context
  - functioning as a **persistent mediation layer** for multi-party interaction or exchange
- **Reliance route:** judge how participants and organizations rely on the system, and how hard it would be for them to replace it. It need not be an operational prerequisite for them. If they could not keep core function without it, apply the [§5.2 Class B](#52-class-b-critical-high-dependency-systemically-significant-systems) test
- **Wide-effects route:** judge where the effects land, not where the Operating Party is based:
  - **What to look at:** the products, buildings, or services in use, and the work sites, materials, and waste behind them
  - **What counts as widespread:** material effects in many communities, whether from one large site or many small ones under common control
  - **What does not matter:** the system need not coordinate anyone, and buyers may be free to go elsewhere

**Not Class C when:**

- the system is an operational prerequisite for Class A/B function → **B** (or **A**)
- the risk result is below Class C and effects stay bounded/local without material coordination shaping or broad, durable, hard-to-replace reliance, as with a neighborhood furniture workshop or a local builder → **L** or below

#### 5.4 Class L: Local, Limited-Impact, and Non-Critical Systems

*In plain terms: effects go beyond a private unit but stay local, replaceable, and containable — real accountability at a lighter scale, with reclassification when coordination or dependency grows.*

Class L systems typically provide modest local goods, building work, services, coordination, or participation. They may create meaningful but bounded obligations, but not irreversible external effects beyond local scope. Their failures cause disruption, inconvenience, or bounded harm within local boundaries.

**Class L — threshold** (at least Class L by either route)
- **Risk route:** the yearly LEQU at risk reaches the Class L band of the [§4.1 Risk Line](#41-risk-line)
- **External-effects route** (all must hold):
  - External effects extend beyond a single private unit (as [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#domain-specific-materiality-private-unit) defines it) and are material, meaning either:
    - the Operating Party's own activity crosses a line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) (for example, it may take [Materially Binding Acts](definitions/governance_architecture.md#defa-s33-materially-binding-act) that bind others); or
    - its effects are a material externalization of harm, risk, dependency, or constitutional burden. Ordinary community activity below every line stays Class P
  - Effects remain localized, bounded, non-systemic, and reasonably containable
  - No high-dependency reliance for large populations, critical functions, or foundational systems

**Class L includes** systems that:

- **What it covers:**
  - **operate beyond** a single sentient, household, or tightly bounded private unit with multiple participants, and are not ordinary community activity below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
  - generate external effects **limited** in scope, scale, severity, and cumulative impact
- **What it is not:**
  - are **not operational prerequisites** for critical infrastructure, essential services, large-scale coordination, or societal stability
  - involve participants who can **opt out, disengage, or transition** without disproportionate harm or loss
- **Staying bounded:** effects count as bounded only if they pass both checks:
  - **Now:** they reach a limited area and a limited number of sentients
  - **Over time:** they stay limited as they add up, and as more sentients come to depend on the system
- **When it grows:**
  - **Evaluate it again:** when growth in its users, or in how much they rely on or need it, makes leaving **materially difficult**
  - **Reclassify it:** when it becomes large enough for its effects to be **cumulative or systemic**

**Class L classification reminders:** **Local or regional scope alone** does not govern classification. **Non-local coordination**, **cross-domain dependencies**, or **persistent population-wide reliance**, or material effects that reach many communities → evaluate as **Class C**.

**Not Class L when:**

- it materially shapes coordination beyond a bounded replaceable context, its material effects reach many communities, or larger populations, organizations, or systems depend on it in a way that is broad, durable, and hard to replace → **C** or higher
- the risk result is below Class L and effects either stay inside a private unit or reach others only as ordinary community activity below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) → **P**

#### 5.5 Class P: Personal, Private-Use, Isolated, and Experimental Systems

*In plain terms: every Constitutional Constraint binds a Class P Operating Party, as it binds every class. If effects stay inside a private unit with no meaningful outside reliance, the process around the constraints is mainly internal guidance — reclassify at least to Class L when externalization becomes real. A group whose ordinary giving, making, teaching, caring, hosting, and sharing stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) also stays Class P, and it must show that.*

Class P systems typically support personal use, experimentation, learning, creativity, or private coordination, with consequences borne mostly within the private unit.

**Class P — retention** (all must hold)
- **Risk:** the yearly LEQU at risk stays below the Class L band of the [§4.1 Risk Line](#41-risk-line)
- **External effects** (all must hold):
  - External effects are incidental or, where recurring, stay below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), and create no material expectations, coordination, or reliance beyond the private unit
  - Effects are substantially contained in a single sentient, household, or tightly bounded private unit, or the Operating Party is ordinary community activity that stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) (see [§5.6 Class P Ordinary Community Activity](#56-class-p-ordinary-community-activity))
  - No material externalization of harm, risk, dependency, or constitutional burden

Class P has two typical patterns, a private unit and ordinary community activity:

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

How far containment goes depends on the pattern:

- **Private unit:** containment includes informational and behavioral dimensions, so that outputs, data, or effects do not indirectly propagate into broader systems
- **Ordinary community activity:** activity below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) is not held to that containment test

**Not Class P when:**

- the yearly LEQU at risk reaches the Class L band or higher → at least the system class of that band
- material externalization of harm, risk, dependency, or constitutional burden, or cumulative effects that are no longer meaningfully private → at least **L**
- recurring/structured engagement, shared expectations, or measurable shared-infrastructure impact beyond the private unit that is material in a domain of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) → at least **L** (without such a crossing these are indicators that prompt a domain check)
- its own activity is material in any domain of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) beyond the private unit (for example, it takes [Materially Binding Acts](definitions/governance_architecture.md#defa-s33-materially-binding-act) that others must follow or may rely on as settled) → at least **L**

#### 5.6 Class P Ordinary Community Activity

An ordinary community group stays Class P as long as what it does stays below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality). That is true even if it has many members, meets often, and matters a great deal to those it helps. For example, a quilting circle that gives quilts to newly arrived refugees is Class P.

**Size is a reason to check, not an answer.** Having many members or meeting often is a reason to check whether the group has crossed one of those lines. It never decides the system class by itself.

**The group must be able to show that it is Class P** ([Subcore 3-C §3 Exclusive Enforcement and Burden Allocation](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation)):

- **What it writes:** one short statement saying why its activity is below every line is enough.
- **If someone disagrees:** they must say which line they think the group has crossed, and how. The group then shows that it is below that line.

---
### 6. Dependency Types (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*In plain terms: the system class says how high a system's stakes are. The dependency type says how much others rely on it and how hard it is to replace. Write down both.*

Every system gets one or more of these dependency types:

| Dependency type | How others rely on it | Can they replace it? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Absolute dependency** | Losing it takes away survival conditions immediately or almost immediately | No: there is no viable fallback, redundancy, or substitution within **survival-relevant** timeframes |
| <a id="dep-b-operational-dependency"></a>**Dep-B — Operational dependency** | They need it to function **normally** | Yes, within survival-relevant timeframes |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Broad dependency** | It materially shapes coordination, interaction, or outcomes across participants or systems, or larger populations, organizations, or systems rely on it in a **broad and durable** way | Replacing it may be hard, but they can keep their core function without it |
| <a id="dep-l-limited-dependency"></a>**Dep-L — Limited dependency** | They rely on it only in **bounded** contexts | Yes, with reasonable time and effort and no systemic impact |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — No meaningful external dependency** | No one relies on it beyond a private unit or voluntary participants | No replacement is needed |

Find and record the dependency type this way:

- **Use the strongest reliance found:** look at normal, degraded, and adversarial conditions. Include reliance that runs through dependency chains, comes from systems acting together, or adds up across many systems.
- **Record it beside the system class:** the [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record) must state both. The letters often match, but one finding never stands in for the other. For example, a very large manufacturer can be Class A by its risk alone while its buyers rely on it only at Dep-L.
- **Where it is used:** the dependency type helps decide who is a Critical System Steward ([§10 Classification as Steward](#10-classification-as-steward)) and whether a component may be held to lighter duties ([CS-8.305 §7 Classification Governance, Disclosure, and Challenge](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).

<a id="7-duties-for-each-system-class"></a>
### 7. Duties for Each System Class

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with:
  - [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure);
  - [Market Concentration Threshold](definitions/markets_incentives_innovation.md#defa-s52-market-concentration-threshold);
  - [Chapter Two §11.4 Resource and Dependency Concentration (Adopter-Tunable)](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) (2.010 §11.4);
  - **CJS-3.125 §11.1** (*Market concentration threshold-setting discipline (adopter-tunable)*);
  - [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical System Stewardship*).

</details>

<br>

*In plain terms: the system class sets the duties. A short table compares them, each duty then has its own section that says what each system class requires, and the last two parts cover sharing scarce capacity and charging for heavy use of it.*

#### 7.1 Duties by System Class

*In plain terms: every system class has the same kinds of duties. What changes is how strict they are, from the strictest at Class A to mainly internal guidance at Class P. Every Constitutional Constraint binds at every system class. The system class changes how a duty is carried, never whether a constraint applies.*

Each duty has its own section below that says what each system class requires. The sections govern, and this summary is only a quick view:

| Category | Duty | Class A | Class B | Class C | Class L | Class P |
|----------|------|---------|---------|---------|---------|---------|
| **Overall** | [Core duty](#711-core-duty) | Maximum | Strict | Strong | Basic | Guidance |
| **Governance** | [Authority and oversight](#712-authority-and-oversight) | Independent and crisis-ready | Formal | Structured | Light but real | None required |
| **Governance** | [Intervention](#713-intervention) | Immediate | Rapid | Defined | Set time limit | Operator control |
| **Governance** | [Concentration of control](#714-concentration-of-control) | Watched, with set thresholds | Watched, with set thresholds | Watched, with set thresholds | Watched where its outside impact is material | Not required |
| **Openness** | [Transparency](#715-transparency) | Complete | Comprehensive | Clear and layered | Clear | Enough for those inside |
| **Openness** | [Being understood](#716-being-understood) | Maximum | Strict | Strong | Proportionate | Internal |
| **Internal auditing** | [Monitoring (passive)](#718-monitoring) | Continuous, finds small shifts early | Continuous, with control charts | Continuous, with run charts | Counts over time | Ordinary care |
| **Internal auditing** | [Internal audits (active)](#719-internal-audits) | Continuous, by separate staff | Regular, by separate staff | Once each certification interval | Self-review | Self-checks |
| **External auditing** | [Automated Constitutional Auditing (passive)](#718-monitoring) | Continuous, in real time | Continuous | Continuous | In proportion | Not required |
| **External auditing** | [Independent audits (active)](#7110-independent-audits) | Continuous and forensic | Deep and continuous | Robust | Usable when needed | Voluntary |
| **External auditing** | [Certification (SAC, active)](#7111-certification), with its certification interval | Full depth, 3 months | Full depth, 6 months | Full depth, 1 year | Lighter, 2 years | Voluntary |
| **Security** | [Protection](#7112-protection) | Layered, against the strongest attackers | Layered and strict | Strong | Basic safeguards | Operator's choice |
| **Security** | [Attack testing and response](#7113-attack-testing-and-response) | Continuous testing, immediate response | Tested at least twice each certification interval, rapid response | Tested each certification interval, defined response | Known weaknesses fixed | Ordinary care |
| **Failure and recovery** | [Failure and resilience](#7114-failure-and-resilience) | Tested continuously | Modeled and disclosed | Visible and controlled | Visible and contained | Stays private |
| **Failure and recovery** | [Continuity](#7115-continuity) | Keeps running | High assurance | Strong recovery | Reasonable recovery | Basic recovery |

These rules apply to every section:

- **How strictness is set:** duties scale under [Materiality](definitions/materiality_and_scrutiny.md#defo-s16-materiality) and [Classification-Scaled Governance](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
- **Operating terms:** the terms in **CJS-3.105** (*Operational cluster library (oDef)*) through **CJS-3.135** (*Integrative cross-leg operations (oDef.22–oDef.23)*) apply as strictly as the core duty of the system's class.
- **Class P:** a Class P system follows these duties mainly as internal guidance, for as long as it stays Class P.
- **One system class at a time:** [CS-8.305 §8 Duties at a Glance for Each System Class](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-8-duties-at-a-glance-for-each-system-class) lists the same duties, one system class at a time.

<a id="711-core-duty"></a>
##### 7.1.1 Core Duty

*In plain terms: the overall standard, which every other duty builds on.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | Its duties are non-negotiable, and they are continuously enforced and checked. It must be extremely reliable, resilient, and sound under every condition that can reasonably be foreseen, including attack and degraded operation. The operator has very little discretion, and only to preserve survival, safety, and the system's integrity. |
| **Class B** | Its duties are strict, enforceable, and continuously checked. It must be highly reliable, accountable, and sound in normal conditions and under attack. The operator's discretion is limited wherever it could materially affect the sentients or systems that depend on it. |
| **Class C** | Its duties apply in full and are enforceable, in proportion to its risk, impact, and dependency. It must be robustly accountable, transparent, and fair. The operator has flexibility, but answers for outside effects, shared use, and the dependency it creates. |
| **Class L** | Its duties apply and are enforceable, scaled to its limited risk, impact, and dependency. It must meet basic accountability, transparency, fairness, and correction. The operator has substantial flexibility. |
| **Class P** | Every Constitutional Constraint binds in full. The process that carries it is mainly guidance for the operator and voluntary participants. The operator's broad discretion over design and process ends when the system's effects extend beyond Class P. |

<a id="712-authority-and-oversight"></a>
##### 7.1.2 Authority and Oversight

*In plain terms: who is in charge, who watches them, and how others can object.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | It is formal, has several layers, and resists capture. Authority is limited in scope. There is independent oversight and audit, there are emergency protocols, and those in charge answer for what they do in normal times and in a crisis. The structures are tested against failure, capture, and manipulation. |
| **Class B** | It is formal, structured, and enforceable, with clear authority and accountability. There is independent oversight or audit where appropriate, and stakeholders are represented and can challenge decisions. Safeguards prevent concentrated power and systemic capture. |
| **Class C** | It is structured and accountable, with clear responsibility. Stakeholders can give feedback, challenge decisions, and have disputes resolved. Safeguards prevent capture, hidden control, and one-sided decisions that materially affect participants. |
| **Class L** | It is light but real, with basic accountability, feedback, correction, and dispute handling. Safeguards prevent avoidable secrecy, arbitrary decisions, and abuse within the limits of what it does. |
| **Class P** | There are **no** formal outside governance or participation requirements while the system is validly Class P. |

**Critical System Stewards:** an organization that runs or controls a Class A, B, or C system can also carry steward duties:

- **Class A:** the organization also carries the **CSS-A** duties in [CS-20.305 §11 Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab).
- **Class B:** the organization also carries the **CSS-B** duties in [CS-20.305 §11 Integrated Risk Governance (Class A/B)](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-11-integrated-risk-governance-class-ab).
- **Class C:** steward duties apply only where [§10 Classification as Steward](#10-classification-as-steward) brings the organization in.

<a id="713-intervention"></a>
##### 7.1.3 Intervention

*In plain terms: someone with the authority to do it can stop or change the system before harm spreads.*

**Intervention** means acting on a running system to prevent or stop harm: changing, limiting, pausing, isolating, or stopping it. Only those with the authority to do so may intervene, whether they are inside the operator or outside it. The duty is to have a way to intervene that works in time, is not blocked, and shows afterward who used it and why.

| System class | What it requires |
|--------------|------------------|
| **Class A** | It is immediate, reliable, and fail-safe, and it still works when the system is degraded or under attack. Authorized stakeholders can halt, isolate, or reconfigure the system in real time, and they coordinate across connected critical systems. Clear rules settle which intervention wins when two conflict. |
| **Class B** | It is rapid, reliable, and has several layers. It can halt, constrain, or change the system's behavior, is coordinated with those who depend on the system, and is fast enough for the systemic harm that can reasonably be foreseen. |
| **Class C** | There are defined, effective ways to change, pause, or constrain the system. How fast they work fits its scale and the harm that can be foreseen. Several parties coordinate where that is needed. |
| **Class L** | For **local** harm, the operator changes, pauses, corrects, or constrains the system within **14 days**, the Tier B outer bound in [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Urgency classification and time-scale*). |
| **Class P** | The operator can directly change, pause, contain, or stop the system. |

**CJS-3.125 §14** (*Accountability: Intervention Governance and Override-Authorization Terms*) sets who may intervene and within what limits, and **CJS-3.135 §23** (*Integrative: Intervention and Override Integrity Terms*) sets what makes it work.

<a id="714-concentration-of-control"></a>
##### 7.1.4 Concentration of Control

*In plain terms: watch how much power gathers in one system, and act before no one can do without it.*

**Concentration monitoring** is the ongoing tracking of how much control, dependency, interface gatekeeping, or allocation influence a system concentrates over time, measured against published trigger thresholds so mitigation and reclassification happen before single-point dependency or domination locks in. It applies [Market Concentration Threshold](definitions/markets_incentives_innovation.md#defa-s52-market-concentration-threshold) and [Chapter Two §11.4 Resource and Dependency Concentration (Adopter-Tunable)](core_02.010_values_principles_continuity_aim.md#114-resource-and-dependency-concentration-adopter-tunable) inside system classification. Operators must maintain concentration monitoring tied to system-class-scaled obligations:

| System class | What it requires |
|--------------|------------------|
| **Class A, B, and C** | The operator does everything listed below. These are the system classes where concentration matters most. |
| **Class L** | The operator does the same, in proportion, where the system has material external impact. |
| **Class P** | None is required while the system is validly Class P. |

The duty has two parts:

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

<a id="715-transparency"></a>
##### 7.1.5 Transparency

*In plain terms: others can see how the system behaves and what its risks are.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | It is as complete as security and resistance to abuse allow, precise, and always kept current. Experts and oversight bodies can see how the system behaves, what its risks are, and what it depends on. |
| **Class B** | It is comprehensive, precise, and always kept current. Stakeholders can understand how the system behaves, what it depends on, what its risks are, and how it interacts with other systems. |
| **Class C** | It is clear, accessible, and layered. Participants and stakeholders can understand, at scale, how the system behaves, what it depends on, and what its risks and limits are. |
| **Class L** | It is clear and accessible. It supports informed use, understanding the risks, and challenge where needed. |
| **Class P** | The operator and voluntary participants can understand how the system behaves and what its limits and risks are. |

<a id="716-being-understood"></a>
##### 7.1.6 Being Understood

*In plain terms: those the system affects can understand it.*

As a general floor (not a system-class eligibility test), participants must be able to **reasonably understand** role and impact. How much more the operator must explain depends on the system class, as the table below and [§7.1.5 Transparency](#715-transparency) set out.

| System class | What it requires |
|--------------|------------------|
| **Class A** | The maximum standard applies. |
| **Class B** | A strict, high-assurance standard applies. |
| **Class C** | A strong standard applies, with complexity audits when the system's scale, coupling, or depth of coordination calls for them. |
| **Class L** | A proportionate standard applies. The operator discloses more when someone contests it, and protection against attack is scaled to its limited impact. |
| **Class P** | No standing independent complexity audit or public report on comprehensibility is required. The comprehensibility standard and the operating terms in §7.1 (*Duties by System Class*) still guide the design, so that opaque or brittle behavior does not harm others and force a higher system class. |

[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprehensibility and Complexity Stewardship*) and **Article XX** (*Comprehensibility and Complexity Stewardship*) set this duty.

<a id="717-auditing"></a>
##### 7.1.7 Auditing

*In plain terms: someone looks at how the system really performs. Some auditing runs by itself and some is done by sentients, and some is done by the operator and some by outsiders.*

**Auditing** differs in who does it and in how it is done:

| Who does it | Passive: runs by itself | Active: sentients examine and judge |
|-------------|-------------------------|-------------------------------------|
| **Internal:** the operator | Monitoring of processes, continuity, and security | Internal audits |
| **External:** those independent of the operator | Automated Constitutional Auditing (ACA) | Independent audits and certification (SAC) |

Each kind of auditing does work the others cannot:

- **Passive auditing** gathers results and raises signals as the system runs, automatically wherever that is practical. A signal goes to a sentient who decides what it means. Passive auditing never replaces active auditing.
- **Active auditing** asks what the numbers miss: whether the system's governance, intervention, and recovery plans hold up in practice, and whether the passive tools themselves work.
- **Internal auditing** finds problems early, and external auditors may see all of its findings. It never takes the place of an audit that must be independent.

**To the Public Audit Office:** monitoring results and audit findings, internal and external, flow automatically to that office, under [Subcore 7-G §4.2 Automatic Audit Information](subcore_07.070_public_audit_office.md#42-automatic-audit-information).

<a id="718-monitoring"></a>
##### 7.1.8 Monitoring

*In plain terms: this is the passive auditing. From Class C up it never stops while the system runs.*

**Continuous monitoring** is required at Class A, B, and C. Passive auditing, both internal and external, runs without a break for as long as the system runs, and it covers:

- **Processes:** whether results stay in control and in tolerance, under Subcore 2-A (*Process Monitoring and Statistical Process Control*).
- **Continuity:** whether the system is running, how close it is to its limits, and whether its backups and fallbacks are ready.
- **Security:** attacks, misuse, unauthorized access or change, and weaknesses that have come to light.

Continuous monitoring has these limits:

- **Independent view:** the external monitors get their data straight from the system, so the operator cannot filter it. They can see, and they cannot control the system.
- **Watches the system, not sentients:** it collects only what these purposes need. It is never a way to follow what sentients say, think, or do. All privacy protections apply to it in full.
- **Gaps are reported:** a break in monitoring is written down, explained, and closed. An unexplained break is itself a signal.

**Internal monitoring** is done by the operator:

| System class | What it requires |
|--------------|------------------|
| **Class A** | It runs continuously over processes, continuity, and security. It does everything Class B requires, and it detects small lasting shifts and raises signals as results arrive. The Public Audit Office verifies the method and the figures at each certification and audit. Tolerances tighten toward six sigma. |
| **Class B** | It runs continuously over processes, continuity, and security. It uses control charts with stated limits, published tolerances, readings that show whether the process is in control and in tolerance, and reported capability. The Public Audit Office verifies the method. |
| **Class C** | It runs continuously over processes, continuity, and security. It uses run charts with published signal rules. Each signal is investigated, fixed, and checked, and a summary is published. |
| **Class L** | The operator keeps comparable counts and reviews them in time order at each certification and audit. |
| **Class P** | Nothing is required under Subcore 2-A beyond the notes that ordinary care needs. |

**External monitoring** is Automated Constitutional Auditing, done by those independent of the operator:

| System class | What it requires |
|--------------|------------------|
| **Class A** | It runs continuously and in real time over processes, continuity, and security, so that harm and violations of the most basic requirements are detected, documented, and answered as they happen. |
| **Class B** | It runs continuously over processes, continuity, and security, so that harm and violations of the most basic requirements are detected, documented, and answered quickly. |
| **Class C** | It runs continuously over processes, continuity, and security. How finely it measures fits the system's scale and the harm that can be foreseen. |
| **Class L** | It is light, in proportion to the system's limited effects. |
| **Class P** | None is required while the system is validly Class P. |

[Subcore 2-A Process Monitoring and Statistical Process Control](subcore_02.010_process_monitoring_statistical_process_control.md#5-what-each-class-requires) holds the full method, and CS-4.345 §7 (*Non-Experimental Systems*) requires and limits Automated Constitutional Auditing.

<a id="719-internal-audits"></a>
##### 7.1.9 Internal Audits

*In plain terms: the operator examines its own system and fixes what it finds.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | They run continuously. The staff who carry them out are separate from those who run the system, and they report straight to those who govern it. Each finding is corrected and the fix is tested. |
| **Class B** | They are regular, with at least one full audit in each certification interval. The staff who carry them out are separate from those who run the system, and they report straight to those who govern it. Each finding is corrected and the fix is tested. |
| **Class C** | There is at least one in each certification interval. No one audits their own work, and each finding is corrected. |
| **Class L** | Before each certification, the operator reviews its own system in a simple way and corrects what it finds. |
| **Class P** | They are minimal or informal, such as self-checks, debugging, and recovery. |

<a id="7110-independent-audits"></a>
##### 7.1.10 Independent Audits

*In plain terms: auditors from outside examine the system, with evidence they can test.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | They are continuous, detailed, and independently verifiable, with forensic analysis. They look for systemic risk, such as harm that spreads across domains or through several dependent systems. |
| **Class B** | They are deep, continuous, and independently verifiable. They cover the system's integrity, systemic risk, and formal oversight. |
| **Class C** | They are robust, reliable, and usable in practice. They support systemic investigation, tracing outcomes, checking fairness, and accountability across large, connected groups of users. |
| **Class L** | The evidence exists and is usable in practice, enough to investigate issues, resolve disputes, and answer for meaningful harm. |
| **Class P** | Review by others is voluntary. |

<a id="7111-certification"></a>
##### 7.1.11 Certification

*In plain terms: a forum-supervised process verifies the whole system, again and again.*

[System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification) (SAC) is the forum-supervised process that verifies whether a system is truly aligned with this Constitution. Its evaluation under [Subcore 8-B §4.5 Duties for the System's Class](subcore_08.020_system_alignment_certification_evaluation.md#45-duties-for-the-systems-class) tests whether each duty is met in practice. Each interval below is the longest allowed between full certifications, and a first certification is provisional and runs on a shorter one.

| System class | What it requires |
|--------------|------------------|
| **Class A** | SAC is mandatory at full depth, on the Class A certification interval of **3 months**. |
| **Class B** | SAC is mandatory at full depth, on the Class B certification interval of **6 months**. |
| **Class C** | SAC is mandatory at full depth, on the Class C certification interval of **1 year**. |
| **Class L** | SAC is mandatory but proportionate, with simpler records where permitted, on the Class L certification interval of **2 years**. It is done before the operator relies on any claim about classification, governance, limits, or compliance. |
| **Class P** | SAC is encouraged but voluntary. It becomes mandatory if the system is reclassified to Class L or higher, or if the operator claims that the system complies with this Constitution. |

Two other texts complete this duty:

- **Depth:** [§8.2 Reclassification Requirement](#82-reclassification-requirement) sets which system classes must certify, and [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) says how.
- **Timing:** [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#review-cadence) (*Review cadence*) owns the intervals and the audit halfway through each one.

<a id="7112-protection"></a>
##### 7.1.12 Protection

*In plain terms: the system is hard to attack or misuse.*

**Security** means protecting the system, its data, and those who rely on it from attack, misuse, and unauthorized access or change.

| System class | What it requires |
|--------------|------------------|
| **Class A** | It has several layers and is built to hold against the strongest attackers that can reasonably be foreseen, including insiders. No single failure, sentient, or supplier can open the whole system. |
| **Class B** | It has several layers and is strict. Access is limited to what each role needs, and one failure does not open the whole system. |
| **Class C** | It is strong. It covers the attacks and misuse that can reasonably be foreseen at the system's scale, including misuse of its incentives and shared services. |
| **Class L** | Basic safeguards are in place, such as access control, updates, and backups. |
| **Class P** | The operator chooses the safeguards. They **must** keep the system from becoming a way to harm others. |

**CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*) holds the full rules for this duty and the next, including the limits that keep defenses from overreaching.

<a id="7113-attack-testing-and-response"></a>
##### 7.1.13 Attack Testing and Response

*In plain terms: the defenses are tried out before a real attacker does it, and there is an answer when an attack comes.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | Attack testing is continuous, and part of it is done by independent testers. The response to an attack is immediate, and it keeps the functions that survival depends on running. |
| **Class B** | The system is tested by simulated attack at least twice in each certification interval, and at least one of those tests is done by independent testers. The response is rapid, and those who depend on the system are told what they need to know to protect themselves. |
| **Class C** | The system is tested by simulated attack at least once in each certification interval. There is a defined response, and those affected are told in time to protect themselves. |
| **Class L** | The operator fixes known weaknesses and tells those affected when an attack or leak could harm them. |
| **Class P** | Ordinary care is enough while effects stay inside the private boundary. |

<a id="7114-failure-and-resilience"></a>
##### 7.1.14 Failure and Resilience

*In plain terms: make the system tough enough to take a hit, and when it breaks, let it break in a way that is seen and contained.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | The ways it can fail are explicitly modeled, minimized, and continuously tested. By default it fails safe or preserves survival. Uncontrolled or unbounded [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) is unacceptable. |
| **Class B** | The ways it can fail are explicitly modeled and disclosed. It fails safe or stays contained where possible, and it is designed to prevent uncontrolled or unbounded cascading failure and systemic disruption. |
| **Class C** | Failures are visible, controlled, and never hidden or misrepresented. They **must not** silently spread or grow beyond those who depend on the system. |
| **Class L** | Failures are visible and contained, and they are **prevented** from growing into broader systemic harm. |
| **Class P** | Failures **stay within** the private boundary and **must not** cause material harm outside it. |

At every system class, resilience scales in these ways:

- **Matching the system class:**
  - Build toughness that matches the system class under stress, disruption, partial failure, or attack
  - Match the measures to how bad failure would be
- **Holding up under stress:**
  - Keep the system working well enough under stress and partial failure
  - Stop failure from cascading through systems that depend on it
- **Backups and limits:**
  - Include backup, fallback, or replacement options scaled to how much others depend on it and how risky failure is
  - Passing a checklist is not enough if the system is brittle, can fail without bound, or cannot stay safe under conditions that should have been expected

<a id="7115-continuity"></a>
##### 7.1.15 Continuity

*In plain terms: the system keeps going, or comes back in time.*

| System class | What it requires |
|--------------|------------------|
| **Class A** | It runs continuously, within the limits survival allows. It has redundancy, is spread across places and systems, can fall back and recover its essential functions, and has a plan for degraded performance. If part of it fails, it degrades in a controlled and visible way that preserves survival. A prolonged disruption is a critical emergency. |
| **Class B** | It gives high assurance, with redundancy, fallback modes, and recovery across systems. A prolonged disruption is treated as a systemic risk event. |
| **Class C** | Strong recovery is expected. It is coordinated to keep disruption from cascading to the participants and systems that depend on it. |
| **Class L** | Recovery is reasonable, and a prolonged disruption should **not** cause disproportionate harm to participants. |
| **Class P** | The operator recovers, rolls back, or corrects where feasible. **No** formal guarantee of continuity is required. |

At every system class, continuity scales in these ways:

- Keep running, degrade safely, or shut down safely — whichever fits the system class and the situation
- Recover in timeframes that match the system class
- Scale continuity with how much sentients, environments, and the info-sphere are affected; how much others depend on it; and whether harm could cascade or become permanent

#### 7.2 Scarce Capacity, APIs, and Traffic Priority (Class A/B/C)

When a system offers scarce capacity — network access, compute, model inference, API calls, queue position, bandwidth, or similar throughput that can run short at peak demand — operators must publish **priority rules** scaled to classification and dependency.

- **Class A** traffic and API use gets the highest continuity protection when the request or dependent workflow is survival-critical, Rights-Floor-sustaining, emergency-response, or recovery-critical
  - Throttling, queuing, paid plans, or commercial prioritization must **not** crowd out the minimum safe capacity Class A continuity needs
  - A narrower emergency cut is allowed only under **Chapter Seventeen §5.1** (*Emergency Measures and Continuation Burden*), and only if it stays time-bounded, auditable, and restoration-triggered
- **Class B** traffic and API use gets enough priority to keep dependent systems running normally and to stop cascading degradation into Class A or broader systemic harm
  - Class B may be queued, rate-limited, or degraded **before** Class A when capacity is genuinely short
  - That degradation must be disclosed, proportionate, and designed around workable fallback or recovery paths
- **Class C** traffic and API use may use ordinary priority levels, commercial queues, rate limits, or paid high-volume interfaces where they do not create hidden exclusion, capture, or de facto operational necessity
  - If recurring peak shortages make Class C access practically necessary for dependent Class A or Class B workflows, re-evaluate both classification and priority rules under **this Subcore**

#### 7.3 Commercial-Use Surcharges and Reinvestment

Commercial-scale use of shared capacity is governed as follows:

- Operators may charge commercial-scale API users, high-volume business interfaces, premium latency plans, or automated bulk consumers for the extra burden they put on shared capacity
- Those charges must be disclosed, proportionate, contestable where material, and consistent with [**CI-4.210**](corpus_institutions/ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md#ci-4210-public-revenue-fees-recurring-charges-and-billing-integrity) (*Public revenue, fees, recurring charges, and billing integrity*)
- Revenue should be traceably available for operations, security, resilience, compute expansion, remedy capacity, and ecosystem/public-good support under **CS-4.335** (*Resource allocation and funding stewardship*)
- Charges must **not** become a hidden way to deny baseline participation or lock in chokepoint control

<a id="8-reclassification"></a>
### 8. Reclassification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*).

</details>

<br>

*In plain terms: a system class is only as good as the facts behind it. This section says what moves a system to a higher system class, when that must be looked at again, and how deep the look goes.*

#### 8.1 Reclassification Edges

Adversarial and strategic dynamics that materially increase risk, impact, or dependency follow [§3.6](#36-adversarial-and-strategic-dynamics) (*Adversarial and Strategic Dynamics*).

| From → toward | Reclassify when… |
|---------------|------------------|
| **Any system class → higher, by risk** | The System's yearly LEQU at risk reaches a higher band of the [§4.1 risk line](#risk-line). |
| **Into A** (from any lower system class) | System assumes essential survival functions (food, water, energy, healthcare, or environmental stability); becomes indispensable to survival-critical systems; reaches integration where continued operation is required for survival-critical systems; disruption causes immediate loss of access to essential resources with no fallback within sentient survival-relevant timeframes; failure would produce immediate, widespread, severe harm including collapse/sustained failure of essential environmental or societal systems; failure would produce irreversible degradation of survival-critical conditions; or the system comes to meet the existential-risk route of [§5.1 Class A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems), including where the independent safeguard that kept it in Class B is lost or can no longer be shown to work. Apply the Class A eligibility and critical-path rules of [§5.1 Class A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems). |
| **B → A** | Apply the **Into A** row together with [§5.1 Class A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems). |
| **C → B** | Dependents can no longer maintain core function without the system, or it comes to contribute materially to credible [Existential Risk](definitions/safety_resilience_emergency.md#defc-s63-existential-risk) (this second trigger applies from any lower system class) — apply [§5.2 Class B](#52-class-b-critical-high-dependency-systemically-significant-systems). Survival-critical conditions → **Into A**. |
| **L → C or higher** | Broad, durable, hard-to-replace dependency across larger populations, organizations, or systems; material systemic effects including [Cascading Failure](definitions/safety_resilience_emergency.md#defc-s61-cascading-failure) or cross-domain failures; the system affects, gates, or integrates with critical infrastructure, essential services, or foundational systems; it materially influences large-scale public coordination, governance processes, or access to essential resources; or external effects are no longer localized, bounded, containable, or proportionate to Class L. |
| **P → at least L** | Material externalization of harm, risk, or effects beyond the unit — including measurable off-unit harm risk; meaningful load, instability, or vulnerability on shared infrastructure; required external mitigation, governance, or response; meaningful dependency for outside sentients or systems; nontrivial interaction with shared or critical infrastructure; adverse effects on nonparticipants’ rights, resources, opportunities, or participation; activity that is material in a domain of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) beyond the unit, including [Materially Binding Acts](definitions/governance_architecture.md#defa-s33-materially-binding-act) taken over others, which they must follow or may rely on as settled; or accumulation of users, stakeholders, integrations, or external effects that crosses a line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality). **Indicators that prompt a domain check, and move the Operating Party up only if the domain check finds a crossing:** multiple independent participants beyond a private unit; recurring or structured inter-participant interaction; shared expectations, reliance, or coordination among nonparticipants; reliance by nonparticipants; accumulation of users, stakeholders, or integrations such that the system is no longer meaningfully private, isolated, or self-risk-bearing. |

**Class P note:** Sensitive or high-value information processing alone does **not** trigger reclassification unless it introduces material risk beyond the private unit, external impact, or external dependency. A materially binding act taken wholly inside the private unit (for example, a household assistant approving the household's own spending) does not trigger reclassification. Giving aid, goods, labor, or services that no one is required to accept is conduct, not a [Materially Binding Act](definitions/governance_architecture.md#defa-s33-materially-binding-act); it is judged under the other triggers in this row.

#### 8.2 Reclassification Requirement

Systems must undergo **continuous or regularly scheduled** evaluation sufficient to detect material changes within timeframes appropriate to system class and risk profile. In [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification) (SAC), whole-system evaluation under **[Subcore 8-B §§4–6](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)** (*Whole-System Certification Evaluation*, *Evaluations Where Implicated*, and *Rights-Floor and Domain Evaluations*) is:

- **mandatory at full depth** for **Class A**, **Class B**, and **Class C**
- **mandatory but proportionate** for **Class L** (including a lighter default schedule and simplified records where permitted), and done before classification, governance, limitation, or compliance claims stand
- **encouraged** for **Class P** while validly **Class P**

For a system claimed to remain **Class P**, that evaluation becomes mandatory upon reclassification to **Class L** or higher, or where the operator voluntarily asserts constitutional compliance for the system.

**System classification** must be **reassessed** whenever material changes alter risk, impact, or dependency. Reclassification must reflect the **highest applicable** classification under updated conditions, including the following:

- **Keep it current:**
  - **Do** **not** retain a prior classification where underlying conditions no longer support it
- **Reassess for new risk:**
  - **Reassess** where **adversarial** dynamics, misuse potential, or threat exposure changes materially
  - **Reassess** where **resilience, redundancy, or fallback** is degraded or removed
  - **Reassess** where **failure modes** (including delayed or cascading effects) are newly identified or materially revised
- **Reassess for growth:**
  - **Reassess** where **scale, reach, or adoption** materially increases
  - **Reassess** where **dependency** strengthens, expands, or becomes less substitutable
  - **Reassess** where **new couplings, interactions, or aggregation** introduce emergent or cross-domain effects

Classification reassessment under this subsection must be:

- **verified** on each materially impactful [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification) (SAC) or recertification cycle under **[Subcore 8-B §3](subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation)** (*System Class Evaluation*) and recorded under **[Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents)**
- **reopened** under **[Subcore 8-F §4.2 Reopening Triggers](subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers)** where a material reassess trigger fires, or where a prior system class is retained after underlying conditions no longer support it
- **carried through to [Institutional Alignment Certification](definitions/institutional_certification.md#defc-i21-institutional-alignment-certification) (IAC)** where an Institution operates the reclassified System and the higher system class raises the Institution's class or triggers system-linked reopening under [Subcore 9-E New Material Authority and Reopening the Institution's Systems](subcore_09.050_new_material_authority_system_reopening.md#subcore-9-e-new-material-authority-and-reopening-the-institutions-systems) and [Subcore 9-F §4.2 Reopening Triggers](subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers)

Governance timing for acting on these triggers — including reclassification inside the intake target of the matching tier, pre-deployment reassessment where feasible, the classification check at each certification interval, and failure-to-reclassify non-compliance — is in [CS-8.305 §7.5 Update the System Classification Record](corpus_systems/cs_08.305_system_classification_machinery.md#75-reclassification-and-continuous-update).

<a id="9-domain-taxonomy-and-ordinary-examples"></a>
### 9. Domain Taxonomy and Ordinary Examples

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 8-B System Alignment Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Read with: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical System Stewardship*).

</details>

<br>

*In plain terms: publish a map of real-world domains so sentients can find what is governed, and apply ordinary market and intermediary examples honestly.*

<a id="91-published-domain-map"></a>
#### 9.1 Published Domain Map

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

Add more domains where local economies, ecosystems, or dependency make them constitutionally material. Do **not** use a domain label to under-classify a system whose real risk, impact, or dependency is higher than that domain’s usual pattern.

<a id="92-ordinary-application-examples"></a>
#### 9.2 Ordinary Application Examples

Markets, payment rails, matchers, ranking engines, and other intermediaries stay in scope when sentients depend on them, when they coordinate others at scale, or when they shape what information sentients see and trust.

- **Market-mediated personal services**
  - Systems that match, dispatch, schedule, settle payment for, or reputation-score **in-person** personal services are presumptively material for dependency, safety, coercion risk, and fairness analysis when impact thresholds are approached — especially where intimacy, bodily contact, private-space or in-home access, or isolated work is involved
  - Rights Floor: Chapter Four. Institutional interface: [**CI-4.240**](corpus_institutions/ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md#ci-4240-vulnerable-personal-services-markets--general-regulation-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-interface) (*Vulnerable personal services markets — general regulation and Article VII-E (Adult consensual commercial sexual services and sexual exploitation) interface*). Stewardship scale: **CS-20.305 — Critical system stewardship**
- **Contingent claims and event markets**
  - Systems that match counterparties, pool stakes, or settle payments based on outside events are presumptively material for incentive, capture, manipulation, and stability analysis
  - Constitutional direction: [Chapter Two §19.5 Contingent Claims, Games of Chance, and Event-Contract Markets](core_02.050_governance_incentive_application.md#195-contingent-claims-games-of-chance-and-event-contract-markets). Stewardship scale: **CS-20.305 — Critical system stewardship**
  - Settlement prices or odds alone are **not** enough to settle truth questions under [**Article XXII** (*Info-Sphere Integrity*)](core_04.030_rights_part_d.md#article-xxii-info-sphere-integrity) and [**Article XVIII-A** (*Auditability and Observable Evidence*)](core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence)
  - This layer does **not** set licensing, criminal, or tax rules for gambling

### 10. Classification as Steward

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - **Drafting and roles:**
    - [CJS-24.105 §8](corpus_joint_structure/cjs_24.105_drafting_contracts.md#cjs-24105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Two-Layer Definition Contract (Binding Abstraction + Owner Detail)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*role definition preface*);
    - [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Stewardship role](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Classes:**
    - [§6 dependency types (Dep-A–P)](#6-dependency-types-dep-ap);
    - [§4 finding the system class](#4-finding-the-system-class).
- Downstream: [§11 Stewardship Criticality Levels](#11-stewardship-criticality-levels); [CS-20.305 §13 Relationship to System Classes](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-13-relationship-to-system-classes).
- Read with:
  - [§3.3 Survival Timeframes](#33-survival-timeframes), [§7.1.14 Failure and Resilience](#7114-failure-and-resilience), and [§7.1.15 Continuity](#7115-continuity);
  - **CJS-3.130 §16** (*dependency integrity and disclosure terms*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Critical system stewardship levels*).

</details>

<br>

*In plain terms: Steward status follows the class of what you actually run, recover, or gate. Class A or B — or a Dep-A / Dep-B dependency of one — makes you a Critical System Steward. Class C only if you have become a chokepoint. The four tests below prove that relationship; they are not a second classification scheme.*

Who counts as a steward is set by the [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) role. This section adds the systems-level tests that specialize that role. How demanding the duties are is set in [§11 Stewardship Criticality Levels](#11-stewardship-criticality-levels).

The tests use the affected system's [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record): its **impact class** ([§4 Finding the System Class](#4-finding-the-system-class)) and its **dependency types** ([§6 dependency types (Dep-A–P)](#6-dependency-types-dep-ap)). They do not create a separate system-class scale. Ownership and chain rules are in [CS-20.305 §13 Relationship to System Classes](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-13-relationship-to-system-classes).

An organization is a **Critical System Steward** if any of these is true:

- **It stewards a Class A or Class B system:** to steward a system means to operate, govern, recover, or hold material authority over it.
- **It stewards a Dep-A or Dep-B dependency of a Class A or Class B system:** that includes a concentrated component, an infrastructure layer, or a restoration route those systems cannot run, recover, or be governed without. See [Dep-A](#dep-a-absolute-dependency) and [Dep-B](#dep-b-operational-dependency).
- **It stewards a Class C system or dependency and meets at least one relationship indicator below:** this is the "gated Class C" case.
  - **Chokepoints:** it usually means the organization is a chokepoint, for Class A or Class B dependents, or for Class C coordination that sentients cannot practically replace within the required time.
  - **Comparable harm:** it also applies where the organization's failure or withdrawal would hurt dependents about as much as a Class B failure, so that they could not keep core function even in degraded modes.

Other rules that follow from this:

- A Class C operator that does not meet a relationship indicator stays under the ordinary class duties of **this Subcore**, with no **CS-20.305** (*Critical system stewardship*) overlay.
- If a Class C layer has become something Class A or Class B function cannot do without, reclassify the system under [§5.2 Class B](#52-class-b-critical-high-dependency-systemically-significant-systems) and apply the Class A or Class B presumption.
- Class L and Class P do not, by themselves, make an organization a steward.

**Relationship indicators.** Any one of these is enough to show the Class A/B or gated Class C relationship. None of them replaces the class finding:

- It has exclusive or highly concentrated control over operation, maintenance, or critical components.
- It holds expertise, access, or authority that no one else can supply for continuity or recovery.
- It is a chokepoint in intervention, override, or restoration routes that cannot be bypassed within the required time.
- Its failure would create system-level risk comparable to a partial failure of the affected class.

**Not every vendor.** A [Dep-L](#dep-l-limited-dependency) or [Dep-P](#dep-p-no-meaningful-external-dependency) supplier, or any other bounded, replaceable contributor, does not become a steward just because it appears in an A/B dependency chain.

### 11. Stewardship Criticality Levels

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§10 Classification as Steward](#10-classification-as-steward).
- Read with: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Critical System Stewardship*).

</details>

<br>

*In plain terms: Three stewardship levels, CSS-A to CSS-C, set by how much depends on the steward and how bad its failure would be. The stewardship level sets how demanding the duties in CS-20.305 (*Critical System Stewardship*) are.*

Stewardship must reflect risk, system impact, and dependency. The stewardship level sets the scale and intensity of the obligations in [CS-20.305 — Critical System Stewardship](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship).

- **CSS-A (System-Critical):** The steward meets either of these:
  - It is a non-substitutable, or nearly non-substitutable, dependency for Class A operation, recovery, or governance.
  - Its failure would produce survival-relevant or system-collapse conditions within the required time.
- **CSS-B (High-Criticality):** The steward meets either of these:
  - It is a material, high-dependency component for Class B operation, recovery, or governance.
  - Its failure would cause widespread, systemic, or cross-domain disruption, without immediate loss of survival conditions.
- **CSS-C (Moderate-Criticality):** The steward runs a Class C system or dependency that entered under [§10 Classification as Steward](#10-classification-as-steward) (the gated Class C case), with significant coordination or dependency effects.
  - **Recovery time:** at this stewardship level, substitution or recovery remains achievable within **14 days**, the Tier B outer bound in [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Urgency classification and time-scale*).

If the same organization also affects Class A or Class B, the highest affected class governs under [CS-20.305 §4 Scaling Obligations](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations). An organization may not be held at CSS-C to avoid a higher level.

<a id="12-domain-crossing-procedures-small-businesses-insider-reporting-and-light-classification-challenges"></a>
### 12. Domain-Crossing Procedures: Small Businesses, Insider Reporting, and Light Classification Challenges

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); [Chapter Five §3 When System and Institutional Charters Are Required](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- Read with: [CS-8.305 §7.4 Challenge the System Classification Record](corpus_systems/cs_08.305_system_classification_machinery.md#74-challenge-and-contestability); [Subcore 9-F §5 Challenging a Certification](subcore_09.060_institutional_alignment_certification_records_recertification.md#5-challenging-a-certification).

</details>

<br>

*In plain terms: these three operational procedures govern how small businesses apply Domain-Specific Materiality without bureaucracy, how insiders report a Class P to Class L crossing safely, and how classification challenges run lightly without shutting anyone down.*

<a id="121-small-businesses-routine-decisions-and-policy-once-rule"></a>
#### 12.1 Small Businesses: Routine Decisions and Policy-Once Rule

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

<a id="122-insider-reporting-of-a-domain-crossing"></a>
#### 12.2 Insider Reporting of a Domain Crossing

Anyone inside an Operating Party that is below every line of [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) who notices it crossing a line has a duty to report the crossing:

- **Who and what:** a member, a worker, a participant, or an office-holder. The duty is to say what they see, not to investigate or to prove it. The report names a specific crossing in a named domain.
- **Where it goes:** the route in §12.3 (*Light Classification Challenge Procedure*) below. Where the report is about the Operating Party's own conduct and going to it first would be unsafe or would leave it in control of the first answer, the insider may go directly to a forum with jurisdiction, through its registrar ([Subcore 10-B §9.1 Institutional and Local Registrars](subcore_10.020_standing_assessment.md#91-institutional-and-local-registrars)).
- **Protection:** the report is [Protected Reporting (Whistleblowing)](definitions/accountability_and_redress.md#defa-s21-protected-reporting-whistleblowing), so reporting in good faith is never a valid basis for adverse action. A report made to harass, or known to be false, is not made in [Good Faith](definitions/truth_and_publication.md#defa-i4-good-faith) and has no protection.
- **Records kept:** from the day the Operating Party receives a report, it preserves the official records the report names and may not alter, hide, or delete them ([Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation)).
- **A crossing is not a wrong:** crossing a line is not itself a violation. It starts the duties that attach to it. Hiding the crossing, or leaving those duties undone once it is known, is the failure.
- **Suppression:** suppressing, burying, or refusing to receive a report through an institution or enterprise triggers the Institutional Authority Standing Lock ([Chapter Twelve §4.5 Special Locks](core_12.000_violation_consequences.md#45-special-locks)).
- **Contribution:** a report made in good faith may be recognized as contribution under the Constitutional Alignment descriptor ([Subcore 10-D §5.1 Contribution Route Descriptor Catalog and Measurement Roles](subcore_10.040_standing_measurement.md#51-contribution-route-descriptor-catalog-and-measurement-roles)). A report that turns out not to show a crossing is not a mark against the reporter.
- **Limits:**
  - **no risk to oneself:** the duty does not require anyone to act against their own safety or the Rights Floor;
  - **the vulnerable:** a sentient who is developing, dependent, or unable to leave safely may report and is protected, and is not held to the duty;
  - **judging silence:** silence is judged against what the sentient knew, what the sentient could safely do, and the sentient's power in the group. It is never a valid basis for punishing a sentient who was dependent or afraid; and
  - **which lines:** the duty reaches the lines in [Domain-Specific Materiality](definitions/materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), which separate Class P from Class L. Moves between higher system classes stay with [§8.1 Reclassification Edges](#81-reclassification-edges) and [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*).
- **The burden stays:** the duty does not move the burden. Once a crossing is named, the Operating Party shows it is below that line.

<a id="123-light-classification-challenge-procedure"></a>
#### 12.3 Light Classification Challenge Procedure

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
