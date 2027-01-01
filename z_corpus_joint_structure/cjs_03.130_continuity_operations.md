# CJS-3.130: Continuity Aim Operations (oDef.16–oDef.21)

<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **binding incorporated implementation text** where [`corpus_joint_structure.md`](../corpus_joint_structure.md) is incorporated under [Chapter Twenty-Three Incorporation](../core_23.000_incorporation.md). It must satisfy the Sentient Constitution and does not override or narrow it. It holds **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*) through **CJS-3.130 §21** (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*).
>
> Start at the [Joint structure landing page](../corpus_joint_structure.md) for reading order, or the [joint-structure registry](cjs_00.105_registry_and_reading_rules.md) for identifier rules and the family map. Most readers reach this file from a citation rather than reading the folder front to back.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [CJS-0.110 §3](cjs_00.110_scope_purpose_boundary_interface.md#cjs-0110-3-shared-implementation-corpus-preamble-contract) (*Shared Implementation-Corpus Preamble Contract*) shared implementation-corpus contract;
  - [CJS-0.105 §1](cjs_00.105_registry_and_reading_rules.md#cjs-01-topic-router-stable-ids) (*Cross-File Routing*) topic router;
  - [Chapter Twenty-Three](../core_23.000_incorporation.md#chapter-twenty-three-incorporation-bridge) (23.000) incorporation discipline and
  - [Chapter Three](../core_03.000_definitions_home.md#chapter-three-foundational-definitions) (3.000) canonical definitions.
- Read with: [CJS-3.105 §1](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) (*Library: Constitutional Compass and Cluster Map*) constitutional compass.
</details>

<br>

Core home: 03

This file is the joint-structure implementation home for **Continuity aim operations (CJS-3.130 §16 (*Continuity: Dependency Integrity and Disclosure Terms*)–CJS-3.130 §21 (*Continuity: Adversarial Robustness and Abuse-Resistance Terms*) / oDef.16–oDef.21)**.

*In plain terms: These clusters keep a system working — and keep it possible to leave — under dependency, change, stress, and attack. They cover knowing what you depend on, being able to export and exit, retaining data for the right span, failing gracefully rather than catastrophically, being able to undo, and resisting deliberate abuse.*

## Purpose, Role, and Scope

**Purpose:** Provide shared operational terms for continuity across implementation layers.

**Role:** These clusters address dependency, portability and exit, data retention, graceful degradation, reversibility, and resistance to abuse. They apply the Continuity aim within their stated scopes.

This family operationalizes the constitutional [Continuity aim](../core_00.000_preamble.md#continuity): preserving lawful function under dependency, lifecycle change, stress, and adversarial conditions. **Continuity disambiguation:** constitutional **Continuity aim** (Chapter Two §1 (*Purpose, Role, and Scope*)) is distinct from operational or protocol continuity elsewhere in the corpus.

| Cluster | Section |
|---|---|
| **CJS-3.130 §16** / **oDef.16** | Continuity: dependency integrity and disclosure terms |
| **CJS-3.130 §17** / **oDef.17** | Continuity: interoperability, portability, and exit-integrity terms |
| **CJS-3.130 §18** / **oDef.18** | Continuity: data-retention and lifecycle-integrity terms |
| **CJS-3.130 §19** / **oDef.19** | Continuity: graceful degradation and failure-mode integrity terms |
| **CJS-3.130 §20** / **oDef.20** | Continuity: reversibility and containment terms |
| **CJS-3.130 §21** / **oDef.21** | Continuity: adversarial robustness and abuse-resistance terms |

---

## CJS-3.130 §16 Continuity: Dependency Integrity and Disclosure Terms
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with:
  - **Constitution:**
    - [Article XVIII-A](../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence) (*Auditability and Observable Evidence*)
  - **Joint Structure:**
    - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*);
    - **CJS-3.130 §17** (*Continuity: Interoperability, Portability, and Exit-Integrity Terms*), **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*), and **CJS-3.115 §3** (*Audit process home*);
    - **CJS-3.125 §15** (*Accountability: Structural Review, Correction Urgency, and Disclosure Terms*) and **CJS-3.110 §6** (*Oversight: Integrity Assurance and Resilience Operations*);
  - **Other corpora:**
    - **CI-4.215** (*Resource stewardship and incentive integrity*).
    - [**CS-4.345**](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*System lifecycle*)
  - **Topic router:**
    - Topic routing (mandatory read-with): **CJS-R17** (*Cross-implementation trust integrity (joint operation model)*) in **CJS-0.105 §1** (*Cross-File Routing*); primary owner **CJS-23.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*).
- Constitutional basis:
  - Constitutional frame: **Continuity band** leg, **Continuity** aim (primary), scaling with [material stake](../core_00.000_preamble.md#material-stake) via [Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).
  - Continuity disambiguation: Constitutional **Continuity** aim — not protocol or forum continuity alone.
  - Chapter Two (*Values and Principles*) basis: §14.1, §19.1, §15 (see [cluster map](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>

- [Accountability](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability-c)
- [Auditability](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Transparency](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-c)
- [Feasibility](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility) · [O](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility) · [M](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility-a) · [A](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility-a) · [C](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility-c)
- [Dependency](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Governance](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s43-governance) · [O](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s43-governance) · [M](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-a) · [A](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-a) · [C](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-c)
- [Oversight](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional) · [O](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional) · [M](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional-m) · [A](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional-a) · [C](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional-c)

</details>

<br>

*In plain terms: If a system leans on something important, that reliance must be named, watched, and disclosed. Unmapped dependencies are how a single outage becomes a systemic failure.*

Use this rule when dependency mapping, risk treatment, or accountability depends on standalone system behavior or combined system, dependency, or implementation-layer behavior.

<a id="dependency-integrity-and-disclosure-terms"></a>
dependency integrity and disclosure terms

*In plain terms: if a system relies on something important, that reliance must be named, explained, watched, and handled according to the risk it creates.*

- **What it is**
  - **In scope:** If a system relies on something important, that reliance must be named, explained, watched, and handled according to the risk it creates.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in dependency integrity and disclosure.
<a id="dependency-integrity-and-disclosure-terms-a"></a>
- **How to measure and assess**
  - **Primary measure:** the full dependency picture, not isolated pieces that make the system look safer than it is

    **Primary assessment:** Reviewers must look at the full dependency picture, not isolated pieces that make the system look safer than it is.
<a id="dependency-integrity-and-disclosure-terms-c"></a>
- **What must hold**
  - **Primary failure:** A system fails if it claims its dependencies are under control while leaving out, contradicting, or ignoring an important dependency.

<a id="care-respite-and-support-dependency-adequacy"></a>
Care, respite, and support-dependency adequacy

*In plain terms: Where care or support is a material dependency, the map must treat it as operational capacity and identify coverage, relief, and accessibility constraints.*

- **What it is**
  - **In scope:** This applies where a service pathway, institution, or supervised system materially depends on unpaid care, paid care, respite, elder or disability support, substrate maintenance, or comparable dependency labor. The dependency map must treat that support as operational capacity rather than private background:
    - It must identify substitution pathways, respite availability, crisis coverage, and accessibility constraints.
    - It must identify whether carers or dependents can access relief without abandonment, retaliation, or unreasonable eligibility burden.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in care, respite, and support-dependency adequacy.
<a id="care-respite-and-support-dependency-adequacy-a"></a>
- **How to measure and assess**
  - **Primary measure:** funding, staffing, scheduling, accessibility, household or platform dependence, market intermediaries, care-recipient safety, carer exploitation risk, and continuity of support together:
    - Reviewers must verify that dependency concentration, reproductive or embodiment-related labor, and maintenance burdens are visible enough for governance, fiscal, labor, and service-routing decisions, while institutional program design remains with the applicable **CI** owner section.

    **Primary assessment:** Evaluation must compare funding, staffing, scheduling, accessibility, household or platform dependence, market intermediaries, care-recipient safety, carer exploitation risk, and continuity of support together. Reviewers must verify that dependency concentration, reproductive or embodiment-related labor, and maintenance burdens are visible enough for governance, fiscal, labor, and service-routing decisions, while institutional program design remains with the applicable **CI** owner section.
<a id="care-respite-and-support-dependency-adequacy-c"></a>
- **What must hold**
  - **Primary failure:** A service pathway fails if it:
    - claims continuity or access while hiding material care labor or making crisis support practically unavailable;
    - treats reproductive or maintenance labor as an invisible default obligation; or
    - uses eligibility, payment, platform, household, or service-routing structures that predictably abandon carers or dependents without proportionate justification and usable remedy.

<a id="criticality-and-impact-classification"></a>
Criticality and impact classification

*In plain terms: **Class A, Class B, and Class C** systems must classify dependencies that materially affect their core mission, constitutional function, operation, recovery, governance, or coordinated continuity.*

- **What it is**
  - **In scope:** **Class A, Class B, and Class C** systems must classify dependencies that materially affect their core mission, constitutional function, operation, recovery, governance, or coordinated continuity. Classification must state reliance degree, substitutability, switching cost, exit feasibility, cascade risk, and affected parties or systems.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in criticality and impact classification.
<a id="criticality-and-impact-classification-a"></a>
- **How to measure and assess**
  - **Primary measure:** dependency classification aligns with the dependency classes in [CS-8.305](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and is useful for real decisions, including mitigation, audit, oversight, purchasing, participation, and exit planning

    **Primary assessment:** Reviewers must verify that dependency classification aligns with the dependency classes in [CS-8.305](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and is useful for real decisions, including mitigation, audit, oversight, purchasing, participation, and exit planning.
<a id="criticality-and-impact-classification-c"></a>
- **What must hold**
  - **Primary failure:** **Class A, Class B, and Class C** mission-impacting dependencies must be clearly identified, monitored, audited, and periodically reviewed. Dependencies that are critical to safety, rights, access, continuity, or systemic stability may not be left unclassified or treated as ordinary vendor or interface choices.

<a id="dependency-identification-and-disclosure-content"></a>
Dependency identification and disclosure content

*In plain terms: systems must keep current records of what they depend on and what depends on them, including suppliers, data sources, software, infrastructure, institutions, contracts, interfaces, and handoff points.*

- **What it is**
  - **In scope:** Systems must keep current records of what they depend on and what depends on them, including suppliers, data sources, software, infrastructure, institutions, contracts, interfaces, and handoff points.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in dependency identification and disclosure content.
<a id="dependency-identification-and-disclosure-content-a"></a>
- **How to measure and assess**
  - **Primary measure:** technical dependencies, financial or market dependence, governance control, and whether the system can actually work with or move away from other systems

    **Primary assessment:** Reviewers must check technical dependencies, financial or market dependence, governance control, and whether the system can actually work with or move away from other systems.
<a id="dependency-identification-and-disclosure-content-c"></a>
- **What must hold**
  - **Primary failure:** Leaving out an important dependency or letting dependency information go stale.

<a id="domain-and-sector-classification-mapping"></a>
Domain and sector classification mapping

*In plain terms: Authorities must map major domains they govern or materially rely on against applicable system classes and stewardship levels, including reclassification triggers.*

- **What it is**
  - **In scope:** This applies where an implementation authority regulates, supervises, charters, funds, or materially relies on major domains or sectors. It must map those domains against applicable [**CS-8.305**](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) classes and **CS-19.305 — Critical system stewardship** stewardship levels using the canonical domain taxonomy where one applies:
    - The map must identify domains present in governed scope, split classifications or stewardship levels, survival-relevant, operationally critical, or coordination-critical domains, and reclassification triggers when dependency criticality, cascade risk, or historical treatment changes.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in domain and sector classification mapping.
<a id="domain-and-sector-classification-mapping-a"></a>
- **How to measure and assess**
  - **Primary measure:**
    - domain maps cover material sectors such as food, extractive, built-environment, energy, transport, manufacturing, health, communications, finance, insurance, education, and knowledge infrastructure where present; and
    - the map supports proportional burden, audit, oversight, purchasing, participation, and exit planning rather than serving as a static label.

    **Primary assessment:** Reviewers must verify that domain maps cover material sectors such as food, extractive, built-environment, energy, transport, manufacturing, health, communications, finance, insurance, education, and knowledge infrastructure where present. They must also verify that the map supports proportional burden, audit, oversight, purchasing, participation, and exit planning rather than serving as a static label.
<a id="domain-and-sector-classification-mapping-c"></a>
- **What must hold**
  - **Primary failure:** Domain mapping if unlabeled, ad hoc, obsolete, or selectively applied sector categories hide dependency criticality, evade classification-scaled burdens, obscure review, or impose inconsistent treatment on comparable activities without a documented proportional basis.

<a id="hidden-indirect-and-externalized-risk-controls"></a>
Hidden, indirect, and externalized risk controls

*In plain terms: systems may not hide important dependencies by placing them behind subcontractors, platforms, affiliates, delayed steps, automated handoffs, or other middle layers.*

- **What it is**
  - **In scope:** Systems may not hide important dependencies by placing them behind subcontractors, platforms, affiliates, delayed steps, automated handoffs, or other middle layers.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in hidden, indirect, and externalized risk.
<a id="hidden-indirect-and-externalized-risk-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** reviewers must follow indirect dependencies when they can materially affect sentients, communities, institutions, the environment, or other systems

    **Primary assessment:** Reviewers must follow indirect dependencies when they can materially affect sentients, communities, institutions, the environment, or other systems.
<a id="hidden-indirect-and-externalized-risk-controls-c"></a>
- **What must hold**
  - **Primary failure:** A system fails if it pushes dependency risk onto others without clear disclosure, justification, mitigation, and where appropriate compensation or remedy pathways.

<a id="monitoring-cadence-map-adequacy-and-anti-evasion-structure"></a>
Monitoring cadence, map adequacy, and anti-evasion structure

*In plain terms: dependency maps must be updated when important facts change, and they must be detailed enough for audit, investigation, emergency response, and affected-party understanding.*

- **What it is**
  - **In scope:** Dependency maps must be updated when important facts change, and they must be detailed enough for audit, investigation, emergency response, and affected-party understanding.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in monitoring cadence, map adequacy, and anti-evasion structure.
<a id="monitoring-cadence-map-adequacy-and-anti-evasion-structure-a"></a>
- **How to measure and assess**
  - **Primary measure:** how often the map is refreshed, who can access it, and whether a qualified reviewer can understand and test it

    **Primary assessment:** Reviewers must check how often the map is refreshed, who can access it, and whether a qualified reviewer can understand and test it.
<a id="monitoring-cadence-map-adequacy-and-anti-evasion-structure-c"></a>
- **What must hold**
  - **Primary failure:** Stale disclosures, confusing structures, or deliberately manufactured dependencies used to dodge responsibility.

<a id="proportional-application"></a>
Proportional application

*In plain terms: the more harm a dependency failure could cause, and the more sentients or systems rely on it, the stronger the mapping, disclosure, monitoring, and mitigation duties must be.*

- **What it is**
  - **In scope:** The more harm a dependency failure could cause, and the more sentients or systems rely on it, the stronger the mapping, disclosure, monitoring, and mitigation duties must be.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in proportional application.
<a id="proportional-application-a"></a>
- **How to measure and assess**
  - **Primary measure:** simplified controls for lower-risk systems do not hide a real material exposure

    **Primary assessment:** Reviewers must make sure simplified controls for lower-risk systems do not hide a real material exposure.
<a id="proportional-application-c"></a>
- **What must hold**
  - **Primary failure:** A simplified dependency process fails if important risks still exist but are not disclosed, monitored, or addressed.

<a id="resource-and-continuity-dependency-adequacy"></a>
Resource and continuity dependency adequacy

*In plain terms: Where continuity depends on institutional resources, the dependency map must assess their adequacy, substitutability, and resilience under normal and stressed conditions.*

- **What it is**
  - **In scope:** When continuity, constitutional performance, or supervised operation depends on funding, staffing, compute, bandwidth, facilities, supplier capacity, reserve capacity, or comparable institutional resources, the dependency map must identify whether those resources are:
    - adequate, substitutable, and resilient under normal, degraded, and foreseeable stress conditions.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in resource and continuity dependency adequacy.
<a id="resource-and-continuity-dependency-adequacy-a"></a>
- **How to measure and assess**
  - **Primary measure:** resource adequacy as part of the dependency chain, including whether allocation choices, incentive designs, or short-term optics materially weaken safe continuity, recovery, or constitutional performance. Institutional sanctions, malus, clawback, or dissolution consequences remain with the applicable **CI** owner sections

    **Primary assessment:** Reviewers must verify resource adequacy as part of the dependency chain, including whether allocation choices, incentive designs, or short-term optics materially weaken safe continuity, recovery, or constitutional performance. Institutional sanctions, malus, clawback, or dissolution consequences remain with the applicable **CI** owner sections.
<a id="resource-and-continuity-dependency-adequacy-c"></a>
- **What must hold**
  - **Primary failure:** Treating a resource, funding, staffing, or capacity dependency as outside continuity review where that dependency materially affects rights, safety, access, institutional duties, supervised scope, or recovery from control failure.

<a id="substitutability-exit-constraints-and-mitigation-duties"></a>
Substitutability, exit constraints, and mitigation duties

*In plain terms: for important dependencies, disclosures must explain the practical alternatives, the cost and risk of switching, what a handoff would require, and any limits on exit, repair, portability, or interoperability.*

- **What it is**
  - **In scope:** For important dependencies, disclosures must explain the practical alternatives, the cost and risk of switching, what a handoff would require, and any limits on exit, repair, portability, or interoperability.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in substitutability, exit constraints, and mitigation.
<a id="substitutability-exit-constraints-and-mitigation-duties-a"></a>
- **How to measure and assess**
  - **Primary measure:** whether the system has a realistic mitigation plan, or a documented reason why mitigation is not feasible

    **Primary assessment:** Reviewers must check whether the system has a realistic mitigation plan, or a documented reason why mitigation is not feasible.
<a id="substitutability-exit-constraints-and-mitigation-duties-c"></a>
- **What must hold**
  - **Primary failure:** Hidden lock-in, hidden switching costs, or unaddressed exit barriers unless a lawful and proportionate justification is documented.

---

## CJS-3.130 §17 Continuity: Interoperability, Portability, and Exit-Integrity Terms
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with:
  - **Constitution:**
    - [Article II-E](../core_04.000_rights_part_a.md#article-ii-e-data-handling-and-network-dependency) (*Data Handling and Network Dependency*)
    - [Article II-F](../core_04.000_rights_part_a.md#article-ii-f-continuity-and-operator-shutdown) (*Continuity and Operator Shutdown*)
    - [Article XVIII-A](../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence) (*Auditability and Observable Evidence*)
    - [Article XXIV](../core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*Interoperability, Portability, and Exit Integrity*)
  - **Joint Structure:**
    - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*);
    - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*);
  - **Other corpora:**
    - **CI-4.205 §3** (*Digital Self-Service Pathway Integrity*).
    - [**CS-4.305**](../z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)
    - [**CS-8.305**](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*)
    - [**CS-19.305**](../z_corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Critical system stewardship*)
  - **Topic router:**
    - Topic routing (mandatory read-with): **CJS-R17** (*Cross-implementation trust integrity (joint operation model)*) in **CJS-0.105 §1** (*Cross-File Routing*); primary owner **CJS-23.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*).
- Constitutional basis:
  - Constitutional frame: **Continuity band** leg, **Continuity** aim (primary), scaling with [material stake](../core_00.000_preamble.md#material-stake) via [Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).
  - Continuity disambiguation: Constitutional **Continuity** aim — exit paths preserve lawful agency and system survivability.
  - Chapter Two (*Values and Principles*) basis: §14.1, §17.1, §19.1, §14, §15 (see [cluster map](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>

- [Proportionality](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
- [Auditability](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Transparency](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-c)
- [Feasibility](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility) · [O](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility) · [M](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility-a) · [A](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility-a) · [C](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility-c)
- [Dependency](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Necessity](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Material](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s12-material) · [O](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s12-material) · [M](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-a) · [A](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-a) · [C](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-c)

</details>

<br>

*In plain terms: Leaving must stay genuinely possible: real export, workable interfaces, and no design that makes departure technically available but practically impossible.*

Use this rule when lock-in, migration, interface design, or dependency exposure depends on standalone system behavior or combined system, dependency, or implementation-layer behavior.

<a id="interoperability-portability-and-exit-integrity-terms"></a>
interoperability, portability, and exit-integrity terms

*In plain terms: systems must preserve meaningful exit, usable portability, and fair interoperability.*

- **What it is**
  - **In scope:** Systems must preserve meaningful exit, usable portability, and fair interoperability.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in interoperability, portability, and exit-integrity.
<a id="interoperability-portability-and-exit-integrity-terms-a"></a>
- **How to measure and assess**
  - **Primary measure:** all relevant system components, dependencies, institutional roles, and implementation-layer interactions together

    **Primary assessment:** Evaluation must assess all relevant system components, dependencies, institutional roles, and implementation-layer interactions together.
<a id="interoperability-portability-and-exit-integrity-terms-c"></a>
- **What must hold**
  - **Primary failure:** Claim exit integrity when a material component has not been fully evaluated or remains unmet in practice.

<a id="access-preserving-reward-and-anti-warehousing-controls"></a>
Access-preserving reward and anti-warehousing controls

*In plain terms: Where feasible reward mechanisms differ, prefer the least restrictive one that can sustain innovation; the Type T use-it-or-return-it rule applies where relevant.*

- **What it is**
  - **In scope:** Where multiple reward mechanisms are feasible, implementation should prefer the least restrictive mechanism that can sustain future innovation before broad exclusion rights for high-dependency domains:
    - Examples include attribution, milestone prizes, public or cooperative buyouts, levy-funded reward pools, pooled or standardized licensing, compulsory-access tools, or equivalent public-access regimes.
    - Where rights in a work have been assigned as **Type T**, the use-it-or-return-it rule in [Subcore 4-E §7.1 Type T Access and Handling Duties](../subcore_04.050_data_types_creative_works_and_grants.md#71-type-t-access-and-handling-duties) applies.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in access-preserving reward and anti-warehousing.
<a id="access-preserving-reward-and-anti-warehousing-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** whether a corrective path (compulsory license, access order, buyout, sunset acceleration, interface condition, interoperability condition, reward conversion, or equivalent) is available where a claim is materially necessary for:
    - survival-relevant systems, standards-setting interfaces, public-interest implementation, or high-dependency handoff and continuity.

    **Primary assessment:** Evaluation must verify whether compulsory license, access order, buyout, sunset acceleration, interface condition, interoperability condition, reward conversion, or an equivalent corrective path is available. This applies wherever a claim is materially necessary for survival-relevant systems, standards-setting interfaces, public-interest implementation, or high-dependency handoff and continuity.
<a id="access-preserving-reward-and-anti-warehousing-controls-c"></a>
- **What must hold**
  - **Primary failure:** Warehouse, withhold, shelf, overbundle, or strategically maintain an innovation claim in a way that produces artificial scarcity, coercive lock-in, suppressed implementation, repair obstruction, migration obstruction, or public-interest access failure without proportionate justification.

<a id="closed-format-justification-and-open-format-adoption-transition-controls"></a>
Closed-format justification and open-format Adoption Transition controls

*In plain terms: when a system uses a closed format, interface, or protocol, it must show that no open option meets a real requirement, still offer an open way out, and review the choice over time. Systems already running have one year by default to move to open formats, apart from the way out, which applies at once.*

- **What it is**
  - **In scope:** Justification, disclosure, and Adoption Transition duties for closed formats, interfaces, and protocols under [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*).
    - A closed choice is justified only where no open alternative meets a material requirement — such as fidelity, performance, safety, security, accessibility, or a specialized function:
      - Where one is used, the system must:
        - record the justification in auditable form, and offer the best available open export and disclose what it loses;
        - document the closed format enough to enable migration or deposit that documentation with an independent escrow; and
        - review the choice periodically and at each materially impactful certification or revalidation.
    - Systems already in operation when the sub-article first applies must disclose a migration plan and meet the interoperability, internal-format, and public-data duties within one year by default.
    - Adopters may set a different period for classes of systems with published justification, and individual extensions require documented, reviewable, time-bound justification.
    - The exit duty is not subject to transition.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in closed-format justification and open-format Adoption Transition.
<a id="closed-format-justification-and-open-format-adoption-transition-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** the recorded justification for each material closed format, interface, or protocol, the open alternatives considered, and the open export offered and its disclosed losses. It also covers format documentation or escrow, review dates, and migration-plan milestones against the applicable Adoption Transition period

    **Primary assessment:** Evaluation must verify the recorded justification for each material closed format, interface, or protocol, along with the open alternatives considered and the open export offered with its disclosed losses. It must also verify format documentation or escrow, review dates, and migration-plan milestones against the applicable Adoption Transition period.
<a id="closed-format-justification-and-open-format-adoption-transition-controls-c"></a>
- **What must hold**
  - **Primary failure:** A closed format, interface, or protocol kept without a current justification, or justified only by convenience, operator cost savings, or incumbency. It also fails if left without an open export where one can carry the data, or maintained past the applicable Adoption Transition period without a documented, reviewed extension.

<a id="collection-time-exportability-and-continuity-critical-data-integrity"></a>
Collection-time exportability and continuity-critical data integrity

*In plain terms: Continuity-critical data must be exportable under disclosed paths unless protected boundaries or lawful non-disclosure require a limit; disclose limits and lawful substitutes before commitment.*

- **What it is**
  - **In scope:** Systems must not collect or retain continuity-critical sentient data in forms that cannot be exported, migrated, or transferred under disclosed continuity and export paths. Exceptions apply only where **Necessity** requires confidentiality, security, **Type N** or comparable protected-boundary constraints, or lawful non-disclosure.
    - Where export is limited, the limitation, scope, and any lawful substitute export path must be disclosed before commitment.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in collection-time exportability and continuity-critical data integrity.
<a id="collection-time-exportability-and-continuity-critical-data-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** collection design, format and protocol choices, retention, shutdown, migration, and operator-exit paths together. Reviewers must verify that confidentiality or security is the actual reason for any export limit — not convenience, proprietary lock-in, or deferred promises at service end

    **Primary assessment:** Evaluation must verify collection design, format and protocol choices, retention, shutdown, migration, and operator-exit paths together. Reviewers must verify that confidentiality or security is the actual reason for any export limit — not convenience, proprietary lock-in, or deferred promises at service end.
<a id="collection-time-exportability-and-continuity-critical-data-integrity-c"></a>
- **What must hold**
  - **Primary failure:** Collecting continuity-critical data in proprietary, undocumented, export-blocked, or shutdown-only forms without a current **Necessity**-based limitation. Relying on discretionary good-faith export at service end instead of collection-time exportability where export was reasonably available at design time.

<a id="commitment-renewal-and-charge-exit-integrity"></a>
Commitment, renewal, and charge-exit integrity

*In plain terms: Material paid commitments require informed agreement and disclosure of charges, renewal, and exit terms, and valid self-service cancellation or downgrade must be honored.*

- **What it is**
  - **In scope:** Paid commitments, renewals, trial-to-paid conversions, recurring charges, subscriptions, memberships, paid plans, and transaction-linked charges must:
    - rest on affirmative, informed commitment where material, and disclose amount, timing, renewal, bundled entitlements, and exit consequences before commitment; and
    - honor a valid cancellation, downgrade, or withdrawal instruction through the published self-service pathway.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in commitment, renewal, and charge-exit integrity.
<a id="commitment-renewal-and-charge-exit-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** commitment, renewal, billing, downgrade, cancellation, partial-exit, and evidence-of-release records together, including:
    - notice timing and content, default settings, preselected options, component bundling, notice-period disclosures, cutoff rules, post-cancel charges, accessibility parity, and whether stricter governing-law requirements have been met where they apply.

    **Primary assessment:** Evaluation must compare commitment, renewal, billing, downgrade, cancellation, partial-exit, and evidence-of-release records together. It must check notice timing and content, default settings, preselected options, component bundling, notice-period disclosures, cutoff rules, post-cancel charges, accessibility parity, and whether stricter governing-law requirements have been met where they apply.
<a id="commitment-renewal-and-charge-exit-integrity-c"></a>
- **What must hold**
  - **Primary failure:** A charge pathway fails if it relies on:
    - obscured defaults, preselected paid options, trial conversion without informed commitment, or renewal notice that hides amount or timing;
    - continued charges after valid exit except for a previously disclosed lawful notice period, or bundled structures whose primary effect is to block proportionate exit; or
    - post-cancel billing cycles that make users monitor for charges after the operator has accepted exit.

<a id="continuity-preserving-handoff-safeguards"></a>
Continuity-preserving handoff safeguards

*In plain terms: exit and migration should preserve identity, participation, and recoverable state where feasible.*

- **What it is**
  - **In scope:** Exit and migration should preserve identity, participation, and recoverable state where feasible.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in continuity-preserving handoff safeguards.
<a id="continuity-preserving-handoff-safeguards-a"></a>
- **How to measure and assess**
  - **Primary measure:** safe handoff paths, rollback or recovery options, and advance disclosure of unavoidable loss

    **Primary assessment:** Evaluation must verify safe handoff paths, rollback or recovery options, and advance disclosure of unavoidable loss.
<a id="continuity-preserving-handoff-safeguards-c"></a>
- **What must hold**
  - **Primary failure:** Forcing avoidable discontinuity.

<a id="dependency-based-coercion-and-reputation-lock-pathway-integrity"></a>
Dependency-based coercion and reputation-lock pathway integrity

*In plain terms: Where dependency or other chokepoints can defeat exit or recourse, exit and remedy pathways must account for coercive-control patterns as practical routing facts.*

- **What it is**
  - **In scope:** Where dependency, credential control, reputation scoring, platform visibility, housing, care access, workplace leverage, household control, or comparable chokepoints can materially defeat exit, reporting, remedy, or participation:
    - the affected exit, reporting, remedy, or participation pathway must treat coercive-control patterns as practical routing facts even when no single transaction, contract label, or criminal category captures the whole pattern.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in dependency-based coercion and reputation-lock pathway integrity.
<a id="dependency-based-coercion-and-reputation-lock-pathway-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** economic dependence, credential or account custody, data and reputation systems, visibility controls, retaliation risk, access to review, and practical alternatives together:
    - Reviewers must verify that formal labels such as marriage, employment, tenancy, membership, contract, or platform account status do not hide dependency sabotage, isolation, reproductive pressure, reputation threats, or comparable coercive leverage that blocks meaningful exit or remedy.

    **Primary assessment:** Evaluation must compare economic dependence, credential or account custody, data and reputation systems, visibility controls, retaliation risk, access to review, and practical alternatives together. Reviewers must verify that formal labels such as marriage, employment, tenancy, membership, contract, or platform account status do not hide dependency sabotage, isolation, reproductive pressure, reputation threats, or comparable coercive leverage that blocks meaningful exit or remedy.
<a id="dependency-based-coercion-and-reputation-lock-pathway-integrity-c"></a>
- **What must hold**
  - **Primary failure:** An exit, reporting, remedy, or participation pathway fails if it:
    - recognizes only isolated incidents while ignoring a pattern that functionally blocks exit or challenge;
    - requires a formal relationship label before dependency sabotage can be routed;
    - lets reputation, scoring, or visibility tools trap dependent participants; or
    - treats private association, conscience, household, or community context as a blanket reason to make coercive control illegible.

<a id="digital-self-service-pathway-integrity"></a>
Digital self-service pathway integrity

*In plain terms: Digital self-service must preserve meaningful entry, management, and exit in the same channel class where feasible.*

- **What it is**
  - **In scope:** User-facing digital self-service pathways through which parties start, manage, continue or renew, downgrade, transfer, or exit commitments or ongoing obligations must preserve meaningful entry, management, and exit within the same channel class where feasible.
    - This includes enrollment, account or preference changes, upgrades and downgrades in obligation level, fee or billing management where charges apply, renewal or continuation handling, withdrawal, cancellation, and release from ongoing obligation.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in digital self-service pathway integrity.
<a id="digital-self-service-pathway-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** entry, obligation-increasing, ongoing-management, renewal, downgrade, and exit paths together, including:
    - step count, elapsed time, cognitive burden, mediation mode, discoverability, label accuracy, accessibility parity, retention flows, operator-held artifacts, and evidence of obligation release or billing cessation where applicable.

    **Primary assessment:** Evaluation must compare entry, obligation-increasing, ongoing-management, renewal, downgrade, and exit paths together. That comparison must cover step count, elapsed time, cognitive burden, mediation mode, discoverability, label accuracy, accessibility parity, retention flows, operator-held artifacts, and evidence of obligation release or billing cessation where applicable.
<a id="digital-self-service-pathway-integrity-c"></a>
- **What must hold**
  - **Primary failure:** A self-service pathway fails if it:
    - **Friction and channel traps:**
      - substitutes choice architecture for informed consent;
      - makes exit, downgrade, renewal control, or obligation management materially harder than entry without a narrow documented exception;
      - requires telephone, postal mail, or in-person-only exit where comparable entry was self-service without a justified basis;
      - hides exit behind unrelated tasks;
    - **Deception, pressure, and accessibility:**
      - mislabels continued obligations or charges;
      - uses deceptive urgency, guilt, fear, or repetitive refusal cycles as the primary retention tactic; or
      - denies substantive accessibility parity for exit and obligation management.
    Where recurring or transaction-linked charges apply, this rule is read with the **primary owner**'s billing-integrity requirements.

<a id="exit-feasibility-disclosure-and-dependency-transparency"></a>
Exit-feasibility disclosure and dependency transparency

*In plain terms: systems must disclose dependencies affecting exit, including switching costs, migration risk, alternatives, substitutability, and downstream impact.*

- **What it is**
  - **In scope:** Systems must disclose dependencies affecting exit, including switching costs, migration risk, alternatives, substitutability, and downstream impact.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in exit-feasibility disclosure and dependency transparency.
<a id="exit-feasibility-disclosure-and-dependency-transparency-a"></a>
- **How to measure and assess**
  - **Primary measure:** exit-relevant disclosures are complete, attributable, and auditable

    **Primary assessment:** Evaluation must verify exit-relevant disclosures are complete, attributable, and auditable.
<a id="exit-feasibility-disclosure-and-dependency-transparency-c"></a>
- **What must hold**
  - **Primary failure:** Hidden dependencies that materially impair exit.

<a id="high-vulnerability-personal-service-pathway-integrity"></a>
High-vulnerability personal-service pathway integrity

*In plain terms: Lawful personal services with heightened vulnerability must preserve access, practical exit, non-retaliatory reporting, due care, and separation of ordinary regulation from exploitation response.*

- **What it is**
  - **In scope:** Where an implementation scope governs lawful personal services with heightened vulnerability, bodily proximity, in-home or isolated work, care dependence, migration or language stressors, platform matching, payments, reputation, visibility, licensing, housing, or comparable dependency chokepoints:
    - the personal-service route must preserve lawful access, practical exit, non-retaliatory reporting, proportionate due care, and anti-pretext separation between ordinary regulation and exploitation response;
    - comparable lawful personal services should use comparable regulatory families unless documented necessity and proportionality justify differentiation.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in high-vulnerability personal-service pathway integrity.
<a id="high-vulnerability-personal-service-pathway-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** labor, safety, contract, consumer, platform, payment, licensing, housing, data, reputation, reporting, dispute, and Adoption Transition routes together. Reviewers must verify that:
    - heightened controls rest on documented risk rather than stigma, moral disapproval, stereotype, blanket exclusion, or functional prohibition through fines, zoning, licensing, platform visibility, payment denial, housing exclusion, or data practices;
    - fraud, coercion, consent defects, exploitation, harassment, privacy injury, and unfair terms remain enforceable through accessible routes, and intermediaries or financial plumbing do not use generic risk categories to suppress lawful activity without proportionate justification.

    **Primary assessment:** Evaluation must compare labor, safety, contract, consumer, platform, payment, licensing, housing, data, reputation, reporting, dispute, and Adoption Transition pathways together. Reviewers must verify that heightened controls rest on documented risk rather than stigma, moral disapproval, stereotype, blanket exclusion, or functional prohibition through fines, zoning, licensing, platform visibility, payment denial, housing exclusion, or data practices. They must also verify that fraud, coercion, consent defects, exploitation, harassment, privacy injury, and unfair terms remain enforceable through accessible routes. Finally, they must verify that intermediaries or financial plumbing do not use generic risk categories to suppress lawful activity without proportionate justification.
<a id="high-vulnerability-personal-service-pathway-integrity-c"></a>
- **What must hold**
  - **Primary failure:** A personal-service route fails if:
    - it makes lawful participation functionally unavailable through fines, fees, zoning, licensing, platform visibility, payment denial, housing exclusion, data practices, or reporting design whose primary practical effect is prohibition or harassment without a lawful risk predicate;
    - decriminalization or non-penal treatment is used to deprioritize exploitation response, or Adoption Transition rules preserve obsolete penalties, records, or training norms after the governing rule has changed.

<a id="innovation-reward-boundary-and-anti-enclosure-controls"></a>
Innovation reward boundary and anti-enclosure controls

*In plain terms: Innovation rewards must preserve lawful and proportionate repair, safety work, research, interoperability, migration, and meaningful exit.*

- **What it is**
  - **In scope:** Innovation rewards must preserve repair, maintenance, safety work, independent verification, research, education, archiving, benchmark and compatibility testing, reverse engineering for interoperability, migration, and meaningful exit where those uses are otherwise lawful and proportionate.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in innovation reward boundary and anti-enclosure.
<a id="innovation-reward-boundary-and-anti-enclosure-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** dependency-critical exclusivity is narrow, time-bounded, disclosed, continuity-protective, and tested against dependency growth, coordination power, switching costs, interoperability burden, and whether the claimed innovation functions as shared infrastructure

    **Primary assessment:** Evaluation must verify dependency-critical exclusivity is narrow, time-bounded, disclosed, continuity-protective, and tested against dependency growth, coordination power, switching costs, interoperability burden, and whether the claimed innovation functions as shared infrastructure.
<a id="innovation-reward-boundary-and-anti-enclosure-controls-c"></a>
- **What must hold**
  - **Primary failure:** Innovation claims, contract terms, platform rules, or technical controls that create coercive lock-in, hidden barriers, artificial scarcity, suppressed implementation, or indirect negation of lawful public-interest pathways.

<a id="innovation-reward-duration-and-reclassification-controls"></a>
Innovation-reward duration and reclassification controls

*In plain terms: copyright-like claims over fixed expressive works carry an outer exclusivity term capped at the lesser of 100 years from publication or 70 years after the creator's death. Claims over inventions and other functional works use a disclosure-based two-phase term with LEQU-based open-licensing fees.*

- **What it is**
  - **In scope:** Exclusivity terms for innovation-reward claims, and their review as a claim's dependency profile changes. The terms are set in the core, and this entry does not restate them:
    - [Article XXIII-E](../core_04.030_rights_part_d.md#article-xxiii-e-creative-and-expressive-works) (*Creative and Expressive Works*): expressive works, including what counts as publication and initial appearance;
    - [Article XXIII-F](../core_04.030_rights_part_d.md#article-xxiii-f-inventions-processes-and-functional-systems) (*Inventions, Processes, and Functional Systems*): inventions, processes, and other functional works, with their exclusive and open-licensing phases; and
    - [Article XXIII-G](../core_04.030_rights_part_d.md#article-xxiii-g-open-licensing-fees-for-functional-works) (*Open-Licensing Fees for Functional Works*): fees in the open-licensing phase.

    Shorter terms, earlier conversion, or public-access treatment apply where those Articles say. This entry states how review tests whether a claim's scope, terms, and conversion still fit.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in innovation-reward duration and reclassification.
<a id="innovation-reward-duration-and-reclassification-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** evaluation must test whether an innovation-reward claim has become dependency-critical after adoption, including when the claim becomes a platform, protocol, model, marketplace, payment rail, standards interface, or comparable coordination layer.
    - Reviewers must verify whether claim scope, interface conditions, interoperability duties, access-order tools, reward conversion, or sunset timing still fit the current dependency and public-interest profile.

    **Primary assessment:** Evaluation must test whether an innovation-reward claim has become dependency-critical after adoption, including when the claim becomes a platform, protocol, model, marketplace, payment rail, standards interface, or comparable coordination layer. Reviewers must verify whether claim scope, interface conditions, interoperability duties, access-order tools, reward conversion, or sunset timing still fit the current dependency and public-interest profile.
<a id="innovation-reward-duration-and-reclassification-controls-c"></a>
- **What must hold**
  - **Primary failure:** Continued exclusion where a stale duration rule, author-life proxy, unrevised claim class, or refusal to reclassify:
    - preserves coercive lock-in, blocks public-interest access, or defeats repair, education, research, compatibility, safety, migration, continuity, or shared-infrastructure functions without a current proportionate justification.

<a id="interchange-and-open-interface-baseline"></a>
Interchange and open-interface baseline

*In plain terms: material-impact or material-dependency systems should use open, documented, interoperable formats and interfaces unless a closed choice is justified under [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*).*

- **What it is**
  - **In scope:** Material-impact or material-dependency systems should use open, documented, interoperable formats and interfaces unless a closed choice is justified under [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*). Integration boundaries relied on by others use open standards and protocols by default.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in interchange and open-interface baseline.
<a id="interchange-and-open-interface-baseline-a"></a>
- **How to measure and assess**
  - **Primary measure:** interface controls do not defeat migration, substitution, or independent verification

    **Primary assessment:** Evaluation must verify interface controls do not defeat migration, substitution, or independent verification.
<a id="interchange-and-open-interface-baseline-c"></a>
- **What must hold**
  - **Primary failure:** Closed or unstable interfaces used to create lock-in.

<a id="lock-in-and-anti-coercion-safeguards"></a>
Lock-in and anti-coercion safeguards

*In plain terms: systems must not design coercive lock-in or exploit data, identity, or network effects to block exit.*

- **What it is**
  - **In scope:** Systems must not design coercive lock-in or exploit data, identity, or network effects to block exit.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in lock-in and anti-coercion safeguards.
<a id="lock-in-and-anti-coercion-safeguards-a"></a>
- **How to measure and assess**
  - **Primary measure:** mitigation where natural lock-in emerges

    **Primary assessment:** Evaluation must verify mitigation where natural lock-in emerges.
<a id="lock-in-and-anti-coercion-safeguards-c"></a>
- **What must hold**
  - **Primary failure:** Retaliating against exit through degraded service, penalties, or forfeiture.

<a id="open-data-format-and-protocol-presumption"></a>
Open data-format and protocol presumption

*In plain terms: **Class A**, **Class B**, and **Class C** systems must use open data formats, schemas, APIs, and interchange protocols for material portability, audit, repair, continuity, and migration functions, unless no open alternative meets a material requirement. [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*) defines what counts as open.*

- **What it is**
  - **In scope:** **Class A**, **Class B**, and **Class C** systems must use open, documented, stable, and standards-compatible data formats, schemas, APIs, and interchange protocols for material portability, audit, repair, continuity, and migration functions. Closed formats or interfaces require justification under [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*):
    - "Open" has the meaning in that sub-article: a publicly available complete specification, implementable without permission, fees, or royalties, and not changeable unilaterally by a single party unless freely forkable.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in open data-format and protocol presumption.
<a id="open-data-format-and-protocol-presumption-a"></a>
- **How to measure and assess**
  - **Primary measure:** publicly available specifications, royalty-free implementability, versioning discipline, migration tooling, test vectors, conformance records, and a scrutinizable justification for any closed, proprietary, unstable, or non-standard format or protocol

    **Primary assessment:** Evaluation must verify publicly available specifications, royalty-free implementability, versioning discipline, migration tooling, test vectors, conformance records, and a scrutinizable justification for any closed, proprietary, unstable, or non-standard format or protocol.
<a id="open-data-format-and-protocol-presumption-c"></a>
- **What must hold**
  - **Primary failure:** Closed, proprietary, degraded, unstable, or undocumented data formats or protocols where they materially impair exit, repair, independent verification, continuity, substitution, or cross-implementation operation:
    - unless the restriction satisfies necessity, proportionality, least-restrictive-alternative, auditability, sunset, and revalidation requirements.

<a id="portability-quality-and-non-obstruction-controls"></a>
Portability quality and non-obstruction controls

*In plain terms: portability must be secure, usable, structured, and meaningful, including lawful identity, attribution, and continuity-critical state data.*

- **What it is**
  - **In scope:** Portability must be secure, usable, structured, and meaningful, including lawful identity, attribution, and continuity-critical state data.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in portability quality and non-obstruction.
<a id="portability-quality-and-non-obstruction-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** schemas, documentation, context, and tooling for practical reuse

    **Primary assessment:** Evaluation must verify schemas, documentation, context, and tooling for practical reuse.
<a id="portability-quality-and-non-obstruction-controls-c"></a>
- **What must hold**
  - **Primary failure:** Degrading, fragmenting, obscuring, or gating data to prevent reuse.

<a id="proportional-application-2"></a>
Proportional application

*In plain terms: interoperability, portability, and exit duties scale with impact, dependency, ecosystem integration, and lock-in irreversibility.*

- **What it is**
  - **In scope:** Interoperability, portability, and exit duties scale with impact, dependency, ecosystem integration, and lock-in irreversibility.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in proportional application.
<a id="proportional-application-2-a"></a>
- **How to measure and assess**
  - **Primary measure:** reduced rigor does not create hidden dependencies or external lock-in effects

    **Primary assessment:** Evaluation must verify reduced rigor does not create hidden dependencies or external lock-in effects.
<a id="proportional-application-2-c"></a>
- **What must hold**
  - **Primary failure:** Simplified controls where material lock-in remains.

<a id="right-to-exit-pathway-integrity"></a>
Right-to-exit pathway integrity

*In plain terms: exit must be functionally available without violating Foundational Rights.*

- **What it is**
  - **In scope:** Exit must be functionally available without violating Foundational Rights.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in right-to-exit pathway integrity.
<a id="right-to-exit-pathway-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** clear, time-bound, practical support for exit

    **Primary assessment:** Evaluation must verify clear, time-bound, practical support for exit.
<a id="right-to-exit-pathway-integrity-c"></a>
- **What must hold**
  - **Primary failure:** Nominal exit that is functionally blocked or coercive.

---

## CJS-3.130 §18 Continuity: Data-Retention and Lifecycle-Integrity Terms
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with:
  - **Oversight, accountability and continuity:**
    - **CJS-3.110 §4** (*Oversight: Transparency Levels and Audit-Access Terms*);
    - **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*);
    - **CJS-3.125 §15** (*Accountability: Structural Review, Correction Urgency, and Disclosure Terms*) and **CJS-3.110 §6** (*Oversight: Integrity Assurance and Resilience Operations*).
    - **CJS-3.130 §20** (*Continuity: Reversibility and Containment Terms*);
  - **Support roles:**
    - **CJS-6.105 §11** (*Classification Alignment for Supervised Scope*), **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*), and **CJS-3.115 §3** (*Audit process home*);
  - **Other corpora:**
    - [**CS-4.305**](../z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*), including Types **E**, **G**, **O**, **H**, **I**, **K**, **N**, and **S**
  - **Topic router:**
    - Topic routing (mandatory read-with): **CJS-R17** (*Cross-implementation trust integrity (joint operation model)*) in **CJS-0.105 §1** (*Cross-File Routing*); primary owner **CJS-23.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*).
- Constitutional basis:
  - Constitutional frame: **Continuity band** leg, **Continuity** aim (primary), scaling with [material stake](../core_00.000_preamble.md#material-stake) via [Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).
  - Continuity disambiguation: Constitutional **Continuity** aim — lifecycle rules must not narrow the Continuity aim.
  - Chapter Two (*Values and Principles*) basis: §14.2, §17.2, §19.1, §14, §15 (see [cluster map](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>

- [Proportionality](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
- [Accountability](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability-c)
- [Reversibility](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Auditability](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Transparency](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-c)
- [Stakeholder](../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#defp-s61-stakeholder) · [O](../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#defp-s61-stakeholder) · [M](../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#stakeholder-a) · [A](../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#stakeholder-a) · [C](../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#stakeholder-c)
- [Dependency](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)

</details>

<br>

*In plain terms: How long data is kept, how it changes, what gets linked to what, and what deletion actually means — because retention decisions quietly determine what can be audited or abused later.*

Use this rule when accountability, privacy, reversibility, or classification depends on how data is kept, changed, linked, or deleted within a standalone system, institution, forum, or bounded decision domain, or across more than one system or implementation layer.

<a id="data-retention-and-lifecycle-integrity-terms"></a>
data-retention and lifecycle-integrity terms

*In plain terms: data-retention compliance must be evaluated as one lifecycle claim across collection, use, retention, transformation, disclosure, deletion, de-identification, and reclassification.*

- **What it is**
  - **In scope:** Data-retention compliance must be evaluated as one lifecycle claim across collection, use, retention, transformation, disclosure, deletion, de-identification, and reclassification.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in data-retention and lifecycle-integrity.
<a id="data-retention-and-lifecycle-integrity-terms-a"></a>
- **How to measure and assess**
  - **Primary measure:** purpose, S1 data type or types, duration, detail, access, deletion or de-identification, reclassification, disclosure, and audit needs together

    **Primary assessment:** Reviewers must assess purpose, S1 data type or types, duration, detail, access, deletion or de-identification, reclassification, disclosure, and audit needs together.
<a id="data-retention-and-lifecycle-integrity-terms-c"></a>
- **What must hold**
  - **Primary failure:** A retention-integrity claim fails if those lifecycle elements cannot be reviewed together, if an important element has not been fully evaluated or is unusable, or if one element defeats another.

<a id="accountability-preserving-record-minimum"></a>
Accountability-preserving record minimum

*In plain terms: where required, retention must keep enough Type **E**, **G**, **O**, **H**, **I**, **K**, or **S** records to reconstruct material events, audit conduct, verify claims, support challenge and redress, preserve continuity, and recover from failure.*

- **What it is**
  - **In scope:** Where required, retention must keep enough Type **E**, **G**, **O**, **H**, **I**, **K**, or **S** records to reconstruct material events, audit conduct, verify claims, support challenge and redress, preserve continuity, and recover from failure.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in accountability-preserving record minimum.
<a id="accountability-preserving-record-minimum-a"></a>
- **How to measure and assess**
  - **Primary measure:** data minimization does not block investigations or hide responsibility

    **Primary assessment:** Reviewers must verify that data minimization does not block investigations or hide responsibility.
<a id="accountability-preserving-record-minimum-c"></a>
- **What must hold**
  - **Primary failure:** Invoking minimization to defeat accountability.

<a id="anti-surveillance-and-anti-coercion-accumulation-limits"></a>
Anti-surveillance and anti-coercion accumulation limits

*In plain terms: retention must not become hidden surveillance, coercive leverage, or a way to reconstruct protected internal states beyond the justified scope, especially through Type **H**, **I**, **K**, or **N** data.*

- **What it is**
  - **In scope:** Retention must not become hidden surveillance, coercive leverage, or a way to reconstruct protected internal states beyond the justified scope, especially through Type **H**, **I**, **K**, or **N** data.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in anti-surveillance and anti-coercion accumulation.
<a id="anti-surveillance-and-anti-coercion-accumulation-limits-a"></a>
- **How to measure and assess**
  - **Primary measure:** behavioral, relational, identity-linked, or internal-state-adjacent data is not being accumulated secretly or out of proportion to the stated purpose

    **Primary assessment:** Reviewers must verify that behavioral, relational, identity-linked, or internal-state-adjacent data is not being accumulated secretly or out of proportion to the stated purpose.
<a id="anti-surveillance-and-anti-coercion-accumulation-limits-c"></a>
- **What must hold**
  - **Primary failure:** A retention design that enables coercion, concealed surveillance, or meaningful barriers to exit or contestation.

<a id="classification-and-information-type-alignment"></a>
Classification and information-type alignment

*In plain terms: if accumulated, linked, or inferred data changes its data type under **Subcore 4-A** (*Data Types*) or becomes more sensitive in practice, stricter protections apply.*

- **What it is**
  - **In scope:** If accumulated, linked, or inferred data changes its data type under **Subcore 4-A** (*Data Types*) or becomes more sensitive in practice, stricter protections apply.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in classification and information-type alignment.
<a id="classification-and-information-type-alignment-a"></a>
- **How to measure and assess**
  - **Primary measure:** alignment with **Subcore 4-A** (*Data Types*) data-type duties and **CJS-6.105 §11 — Classification alignment for supervised scope** where supervision and systems classification overlap

    **Primary assessment:** Reviewers must verify alignment with **Subcore 4-A** (*Data Types*) data-type duties and **CJS-6.105 §11 — Classification alignment for supervised scope** where supervision and systems classification overlap.
<a id="classification-and-information-type-alignment-c"></a>
- **What must hold**
  - **Primary failure:** Continuing to use lower-type or lower-class handling after sensitivity has increased.

<a id="handoff-continuity-and-authority-transfer-lifecycle-integrity"></a>
Handoff continuity and authority-transfer lifecycle integrity

*In plain terms: material redesign, consolidation, dissolution, migration, or authority transfer must preserve continuity for rights, services, records, active challenge pathways, and accountable governance while the handoff is underway.*

- **What it is**
  - **In scope:** Material redesign, consolidation, dissolution, migration, or authority transfer must preserve continuity for rights, services, records, active challenge pathways, and accountable governance while the handoff is underway.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in handoff continuity and authority-transfer lifecycle integrity.
<a id="handoff-continuity-and-authority-transfer-lifecycle-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** authority custody, review authority, evidence custody, interim scope, sunset and reauthorization records, unresolved-risk explanations, rollback or recovery options, and whether the handoff prevents governance vacuum, unmanaged authority transfer, or anti-constitutional lock-in

    **Primary assessment:** Reviewers must verify authority custody, review authority, evidence custody, interim scope, sunset and reauthorization records, unresolved-risk explanations, rollback or recovery options, and whether the handoff prevents governance vacuum, unmanaged authority transfer, or anti-constitutional lock-in.
<a id="handoff-continuity-and-authority-transfer-lifecycle-integrity-c"></a>
- **What must hold**
  - **Primary failure:** A handoff lifecycle fails if interim authority becomes indefinite without recorded reauthorization, if evidence or challenge pathways are lost during transfer, or if unresolved risks are concealed. It also fails if redesign creates a governance gap that makes rights, services, records, or remedies unusable in practice.

<a id="justification-and-bounded-retention-minimum"></a>
Justification and bounded-retention minimum

*In plain terms: retention must remain justified over time.*

- **What it is**
  - **In scope:** Retention must remain justified over time. When the justification ends, the data must be reduced, deleted, de-identified, or otherwise removed from use.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in justification and bounded-retention minimum.
<a id="justification-and-bounded-retention-minimum-a"></a>
- **How to measure and assess**
  - **Primary measure:** the amount of data kept, and the time it is kept for, fit the S1 data type or types, purpose, legal obligations, impact, rights, safety, and accountability needs

    **Primary assessment:** Reviewers must verify that the amount of data kept, and the time it is kept for, fit the S1 data type or types, purpose, legal obligations, impact, rights, safety, and accountability needs.
<a id="justification-and-bounded-retention-minimum-c"></a>
- **What must hold**
  - **Primary failure:** Keeping data because it might be useful later, is convenient to keep, or gives an institution leverage.

<a id="lifecycle-expiry-deletion-de-identification-and-reclassification-controls"></a>
Lifecycle expiry, deletion, de-identification, and reclassification controls

*In plain terms: temporary data must not quietly become a permanent archive.*

- **What it is**
  - **In scope:** Temporary data must not quietly become a permanent archive.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in lifecycle expiry, deletion, de-identification, and reclassification.
<a id="lifecycle-expiry-deletion-de-identification-and-reclassification-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** deletion where feasible. If deletion is not feasible, they must verify irreversible de-identification or aggregation. Reclassification across S1 data types requires a new documented and time-limited justification

    **Primary assessment:** Reviewers must verify deletion where feasible. If deletion is not feasible, they must verify irreversible de-identification or aggregation. Reclassification across S1 data types requires a new documented and time-limited justification.
<a id="lifecycle-expiry-deletion-de-identification-and-reclassification-controls-c"></a>
- **What must hold**
  - **Primary failure:** Keeping data indefinitely without a continuing reason and working lifecycle controls.

<a id="proportional-application-3"></a>
Proportional application

*In plain terms: retention controls scale with S1 data type or types, impact, dependency, sensitivity, reconstructability, duration, scope, and governance role.*

- **What it is**
  - **In scope:** Retention controls scale with S1 data type or types, impact, dependency, sensitivity, reconstructability, duration, scope, and governance role.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in proportional application.
<a id="proportional-application-3-a"></a>
- **How to measure and assess**
  - **Primary measure:** simplified controls do not create surveillance, coercion, blocked investigations, or rights harm

    **Primary assessment:** Reviewers must verify that simplified controls do not create surveillance, coercion, blocked investigations, or rights harm.
<a id="proportional-application-3-c"></a>
- **What must hold**
  - **Primary failure:** Reduced safeguards where material exposure remains.

<a id="purpose-and-proportionality-criteria"></a>
Purpose and proportionality criteria

*In plain terms: data may be kept only for warranted purposes, such as integrity, continuity, safety, dispute resolution, restoration, or accountability.*

- **What it is**
  - **In scope:** Data may be kept only for warranted purposes, such as integrity, continuity, safety, dispute resolution, restoration, or accountability.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in purpose and proportionality criteria.
<a id="purpose-and-proportionality-criteria-a"></a>
- **How to measure and assess**
  - **Primary measure:** retention scales with S1 data type or types, impact, dependency, sensitivity, audit needs, and the need to challenge or correct a decision

    **Primary assessment:** Reviewers must verify that retention scales with S1 data type or types, impact, dependency, sensitivity, audit needs, and the need to challenge or correct a decision.
<a id="purpose-and-proportionality-criteria-c"></a>
- **What must hold**
  - **Primary failure:** Keeping more detail, identity linkage, or history than the purpose requires.

<a id="review-revalidation-and-prohibited-patterns"></a>
Review, revalidation, and prohibited patterns

*In plain terms: retention rules must be revalidated on a set schedule and updated when material conditions change.*

- **What it is**
  - **In scope:** Retention rules must be revalidated on a set schedule and updated when material conditions change.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in review, revalidation, and prohibited patterns.
<a id="review-revalidation-and-prohibited-patterns-a"></a>
- **How to measure and assess**
  - **Primary measure:** reviewers must screen for indefinite retention, use beyond the original purpose or S1 data type or types, unnecessary detail, complexity that hides consequences, evasive deletion, shadow stores, and designs that block audit

    **Primary assessment:** Reviewers must screen for indefinite retention, use beyond the original purpose or S1 data type or types, unnecessary detail, complexity that hides consequences, evasive deletion, shadow stores, and designs that block audit.
<a id="review-revalidation-and-prohibited-patterns-c"></a>
- **What must hold**
  - **Primary failure:** Stale, unreviewed, or evasive retention regimes.

<a id="transparency-disclosures-and-stakeholder-legibility"></a>
Transparency disclosures and stakeholder legibility

*In plain terms: systems must disclose retention details in proportion to impact.*

- **What it is**
  - **In scope:** Systems must disclose retention details in proportion to impact. The disclosure must identify the applicable S1 data type or types and what categories of data are kept. It must also state why data is kept, how long it is kept or how that period is chosen, when lifecycle changes occur, and what secondary uses are allowed.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in transparency disclosures and stakeholder legibility.
<a id="transparency-disclosures-and-stakeholder-legibility-a"></a>
- **How to measure and assess**
  - **Primary measure:** disclosures are clear enough for stakeholders to understand the practical consequences

    **Primary assessment:** Reviewers must verify that disclosures are clear enough for stakeholders to understand the practical consequences.
<a id="transparency-disclosures-and-stakeholder-legibility-c"></a>
- **What must hold**
  - **Primary failure:** Incomplete, obscure, or misleading retention disclosures.

---

## CJS-3.130 §19 Continuity: Graceful Degradation and Failure-Mode Integrity Terms
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with:
  - **Joint Structure:**
    - **CJS-3.120 §9** (*Participation: Attention Integrity and Allocation Terms*) and **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*);
    - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*);
    - **CJS-3.130 §20** (*Continuity: Reversibility and Containment Terms*) and **CJS-3.130 §18** (*Continuity: Data-Retention and Lifecycle-Integrity Terms*);
    - **CJS-3.125 §15** (*Accountability: Structural Review, Correction Urgency, and Disclosure Terms*) and **CJS-3.110 §6** (*Oversight: Integrity Assurance and Resilience Operations*).
  - **Other corpora:**
    - [**CS-4.345**](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*System lifecycle*)
  - **Topic router:**
    - Topic routing (mandatory read-with): **CJS-R17** (*Cross-implementation trust integrity (joint operation model)*) in **CJS-0.105 §1** (*Cross-File Routing*); primary owner **CJS-23.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*).
- Constitutional basis:
  - Constitutional frame: **Continuity band** leg, **Continuity** aim (primary), scaling with [material stake](../core_00.000_preamble.md#material-stake) via [Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).
  - Continuity disambiguation: Operational degradation discipline serves constitutional **Continuity** and is not a substitute for it.
  - Chapter Two (*Values and Principles*) basis: §14.1, §17.1, §13, §15 (see [cluster map](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>

- [Material Risk](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s15-material-risk) · [O](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s15-material-risk) · [M](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-risk-a) · [A](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-risk-a) · [C](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-risk-c)
- [Reversibility](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Auditability](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dependency](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Material](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s12-material) · [O](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s12-material) · [M](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-a) · [A](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-a) · [C](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-c)
- [Corpus](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#defi13-corpus) · [O](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#defi13-corpus) · [M](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#corpus-a) · [A](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#corpus-a) · [C](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#corpus-c)
- [System](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s98-system) · [O](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s98-system) · [M](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#system-definition-a) · [A](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#system-definition-a) · [C](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#system-definition-c)

</details>

<br>

*In plain terms: Under partial failure a system must behave honestly: degrade visibly rather than pretend to work, and fail in a way that can be recovered from.*

Use this rule when reliability, signaling, containment, or recovery depends on standalone system behavior or combined system, dependency, or implementation-layer behavior.

<a id="graceful-degradation-and-failure-mode-integrity-terms"></a>
graceful degradation and failure-mode integrity terms

*In plain terms: systems must behave honestly and safely under partial failure, uncertainty, or stress.*

- **What it is**
  - **In scope:** Systems must behave honestly and safely under partial failure, uncertainty, or stress.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in graceful degradation and failure-mode integrity.
<a id="graceful-degradation-and-failure-mode-integrity-terms-a"></a>
- **How to measure and assess**
  - **Primary measure:** all relevant system components, dependencies, institutional roles, and implementation-layer interactions together

    **Primary assessment:** Evaluation must assess all relevant system components, dependencies, institutional roles, and implementation-layer interactions together.
<a id="graceful-degradation-and-failure-mode-integrity-terms-c"></a>
- **What must hold**
  - **Primary failure:** Claim graceful degradation when a material component has not been defined, fully evaluated, and tested under relevant failure conditions.

<a id="bounded-operation-safe-mode-transitions-and-shutdown-discipline"></a>
Bounded operation, safe-mode transitions, and shutdown discipline

*In plain terms: degraded operation must stay within defined auditable bounds and avoid false, fabricated, overconfident, irreversible, or unbounded-harm outputs.*

- **What it is**
  - **In scope:** Degraded operation must stay within defined auditable bounds and avoid false, fabricated, overconfident, irreversible, or unbounded-harm outputs.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in bounded operation, safe-mode transitions, and shutdown discipline.
<a id="bounded-operation-safe-mode-transitions-and-shutdown-discipline-a"></a>
- **How to measure and assess**
  - **Primary measure:** safe limited mode or suspension when safe degraded operation is not feasible

    **Primary assessment:** Evaluation must verify safe limited mode or suspension when safe degraded operation is not feasible.
<a id="bounded-operation-safe-mode-transitions-and-shutdown-discipline-c"></a>
- **What must hold**
  - **Primary failure:** Continuing outside safety and integrity bounds.

<a id="cross-boundary-propagation-controls"></a>
Cross-boundary propagation controls

*In plain terms: degraded data, signals, or decisions crossing boundaries must carry disclosure of degraded state and limits.*

- **What it is**
  - **In scope:** Degraded data, signals, or decisions crossing boundaries must carry disclosure of degraded state and limits.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in cross-boundary propagation.
<a id="cross-boundary-propagation-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** downstream disclosure and cascade controls

    **Primary assessment:** Evaluation must verify downstream disclosure and cascade controls.
<a id="cross-boundary-propagation-controls-c"></a>
- **What must hold**
  - **Primary failure:** Transmitting degraded outputs without adequate disclosure and containment.

<a id="degraded-condition-preservation-order"></a>
Degraded-condition preservation order

*In plain terms: under partial failure, degraded operation, or stress, systems must prioritize **Safety**, then **Truth and Epistemic Integrity**, then **System Stability and justified Trust**, then functional performance.*

- **What it is**
  - **In scope:** Under partial failure, degraded operation, or stress, systems must prioritize **Safety**, then **Truth and Epistemic Integrity**, then **System Stability and justified Trust**, then functional performance.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in degraded-condition preservation order.
<a id="degraded-condition-preservation-order-a"></a>
- **How to measure and assess**
  - **Primary measure:** performance, convenience, throughput, or reputation preservation does not override truthful degradation signaling, safety containment, or auditability needed for later review

    **Primary assessment:** Evaluation must verify that performance, convenience, throughput, or reputation preservation does not override truthful degradation signaling, safety containment, or auditability needed for later review.
<a id="degraded-condition-preservation-order-c"></a>
- **What must hold**
  - **Primary failure:** Sacrificing Safety, Truth, epistemic integrity, or justified trust to preserve apparent functionality.

<a id="fail-soft-within-constraints-and-non-externalization"></a>
Fail-soft within constraints and non-externalization

*In plain terms: partial function may continue only within safety and integrity bounds.*

- **What it is**
  - **In scope:** Partial function may continue only within safety and integrity bounds.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in fail-soft within constraints and non-externalization.
<a id="fail-soft-within-constraints-and-non-externalization-a"></a>
- **How to measure and assess**
  - **Primary measure:** critical-function preservation, bounded failure scope, and anti-propagation controls

    **Primary assessment:** Evaluation must verify critical-function preservation, bounded failure scope, and anti-propagation controls.
<a id="fail-soft-within-constraints-and-non-externalization-c"></a>
- **What must hold**
  - **Primary failure:** Fail-soft mode may not justify out-of-bounds operation or undisclosed harm to dependents.

<a id="failure-integrity-minimum"></a>
Failure-integrity minimum

*In plain terms: failure, degradation, and stress are expected operating conditions.*

- **What it is**
  - **In scope:** Failure, degradation, and stress are expected operating conditions. When full functionality cannot be maintained, systems must degrade in a controlled, bounded, observable, and non-escalatory manner that preserves [Constitutional Constraints](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#defi12-constitutional-constraint).
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in failure-integrity minimum.
<a id="failure-integrity-minimum-a"></a>
- **How to measure and assess**
  - **Primary measure:** degradation does not conceal or distort system condition, that cascading or cross-system propagation is prevented where feasible, and that transparency remains sufficient to preserve epistemic integrity

    **Primary assessment:** Evaluation must verify that degradation does not conceal or distort system condition, that cascading or cross-system propagation is prevented where feasible, and that transparency remains sufficient to preserve epistemic integrity.
<a id="failure-integrity-minimum-c"></a>
- **What must hold**
  - **Primary failure:** Nominal operation, silent degradation, or performance-preserving behavior that hides capability loss, disables accountability, or relaxes Safety or Truth non-negotiable principle constraints.

<a id="graceful-degradation-minimum-and-defined-failure-mode-coverage"></a>
Graceful degradation minimum and defined failure-mode coverage

*In plain terms: systems must degrade in controlled, visible, non-deceptive ways and avoid silent degradation or disproportionate harm.*

- **What it is**
  - **In scope:** Systems must degrade in controlled, visible, non-deceptive ways and avoid silent degradation or disproportionate harm.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in graceful degradation minimum and defined failure-mode coverage.
<a id="graceful-degradation-minimum-and-defined-failure-mode-coverage-a"></a>
- **How to measure and assess**
  - **Primary measure:** defined failure modes, including component loss, data problems, dependency instability, adversarial compromise, and excessive uncertainty

    **Primary assessment:** Evaluation must verify defined failure modes, including component loss, data problems, dependency instability, adversarial compromise, and excessive uncertainty.
<a id="graceful-degradation-minimum-and-defined-failure-mode-coverage-c"></a>
- **What must hold**
  - **Primary failure:** Relying on undefined failure behavior where definition is required.

<a id="monitoring-transition-traceability-escalation-and-revalidation"></a>
Monitoring, transition traceability, escalation, and revalidation

*In plain terms: decline, anomalies, dependency instability, and uncertainty escalation must be monitored and recorded.*

- **What it is**
  - **In scope:** Decline, anomalies, dependency instability, and uncertainty escalation must be monitored and recorded.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in monitoring, transition traceability, escalation, and revalidation.
<a id="monitoring-transition-traceability-escalation-and-revalidation-a"></a>
- **How to measure and assess**
  - **Primary measure:** escalation, mitigation, recovery, root-cause support, and revalidation

    **Primary assessment:** Evaluation must verify escalation, mitigation, recovery, root-cause support, and revalidation.
<a id="monitoring-transition-traceability-escalation-and-revalidation-c"></a>
- **What must hold**
  - **Primary failure:** Unmanaged or untraceable degradation.

<a id="priority-order-and-honest-representation"></a>
Priority order and honest representation

*In plain terms: under constraint, systems apply the degraded-condition preservation order above and maintain auditability, reconstructability, reversibility, containment, and recovery to the extent feasible.*

- **What it is**
  - **In scope:** Under constraint, systems apply the degraded-condition preservation order above and maintain auditability, reconstructability, reversibility, containment, and recovery to the extent feasible.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in priority order and honest representation.
<a id="priority-order-and-honest-representation-a"></a>
- **How to measure and assess**
  - **Primary measure:** performance goals do not override truthful degradation signaling

    **Primary assessment:** Evaluation must verify performance goals do not override truthful degradation signaling.
<a id="priority-order-and-honest-representation-c"></a>
- **What must hold**
  - **Primary failure:** Sacrificing accurate signaling for convenience or throughput.

<a id="proportional-application-4"></a>
Proportional application

*In plain terms: degraded-mode duties scale with impact, dependency, and irreversibility risk.*

- **What it is**
  - **In scope:** Degraded-mode duties scale with impact, dependency, and irreversibility risk.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in proportional application.
<a id="proportional-application-4-a"></a>
- **How to measure and assess**
  - **Primary measure:** simplified handling does not hide capability loss or externalize harm

    **Primary assessment:** Evaluation must verify simplified handling does not hide capability loss or externalize harm.
<a id="proportional-application-4-c"></a>
- **What must hold**
  - **Primary failure:** Reduced controls where material risk remains.

<a id="signaling-integrity-and-anti-silent-failure-controls"></a>
Signaling integrity and anti-silent-failure controls

*In plain terms: when capability or reliability drops, that degraded state must be visible in proportion to impact.*

- **What it is**
  - **In scope:** When capability or reliability drops, that degraded state must be visible in proportion to impact.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in signaling integrity and anti-silent-failure.
<a id="signaling-integrity-and-anti-silent-failure-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** degraded outputs are distinguishable and signals propagate downstream where relevant

    **Primary assessment:** Evaluation must verify degraded outputs are distinguishable and signals propagate downstream where relevant.
<a id="signaling-integrity-and-anti-silent-failure-controls-c"></a>
- **What must hold**
  - **Primary failure:** Preserving a false appearance of normal operation.

---

## CJS-3.130 §20 Continuity: Reversibility and Containment Terms
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with:
  - **Constitution:**
    - [Article XIX](../core_04.030_rights_part_d.md#article-xix-system-lifecycle-environments-and-reversibility) (*System Lifecycle, Environments, and Reversibility*) and [Article XVII-F](../core_04.030_rights_part_d.md#article-xvii-f-resilience-and-self-healing-baseline) (*Resilience and Self-Healing Baseline*)
  - **Oversight and continuity:**
    - **CJS-3.110 §4** (*Oversight: Transparency Levels and Audit-Access Terms*);
    - **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*).
    - **CJS-3.130 §18** (*Continuity: Data-Retention and Lifecycle-Integrity Terms*);
    - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*);
  - **Continuity:**
    - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*), **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*), and **CJS-3.115 §3** (*Audit process home*);
  - **Other corpora:**
    - [**CS-4.345**](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*System lifecycle*)
  - **Topic router:**
    - Topic routing (mandatory read-with): **CJS-R17** (*Cross-implementation trust integrity (joint operation model)*) in **CJS-0.105 §1** (*Cross-File Routing*); primary owner **CJS-23.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*).
- Constitutional basis:
  - Constitutional frame: **Continuity band** leg, **Continuity** aim (primary), scaling with [material stake](../core_00.000_preamble.md#material-stake) via [Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).
  - Continuity disambiguation: Constitutional **Continuity** aim — reversibility protects against irreversible constitutional harm.
  - Chapter Two (*Values and Principles*) basis: §14.1, §17.1, §19.1, §15 (see [cluster map](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>

- [Irreversible Harm](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) · [O](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) · [M](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#irreversible-harm-a) · [A](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#irreversible-harm-a) · [C](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#irreversible-harm-c)
- [Reversibility](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Auditability](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Transparency](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-c)
- [Dependency](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Oversight](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional) · [O](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional) · [M](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional-m) · [A](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional-a) · [C](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional-c)
- [System](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s98-system) · [O](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s98-system) · [M](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#system-definition-a) · [A](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#system-definition-a) · [C](../z_subcore_definitions/subcore_03.continuity_systems_institutions_charters.md#system-definition-c)

</details>

<br>

*In plain terms: Design so that mistakes can be undone and damage stays local. Irreversible-by-default architecture converts every error into a permanent one.*

Use this rule when rollback, failure isolation, or restoration depends on a standalone system, institution, forum, or bounded decision domain, or on more than one system, dependency, institution, or implementation layer.

<a id="reversibility-and-containment-terms"></a>
reversibility and containment terms

*In plain terms: systems must be designed to limit irreversible harm, keep failures from spreading, and restore or compensate affected parties when rollback cannot fully undo the harm.*

- **What it is**
  - **In scope:** Systems must be designed to limit irreversible harm, keep failures from spreading, and restore or compensate affected parties when rollback cannot fully undo the harm.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in reversibility and containment.
<a id="reversibility-and-containment-terms-a"></a>
- **How to measure and assess**
  - **Primary measure:** rollback, containment, restoration, records, dependencies, and verification as one working chain

    **Primary assessment:** Reviewers must assess rollback, containment, restoration, records, dependencies, and verification as one working chain.
<a id="reversibility-and-containment-terms-c"></a>
- **What must hold**
  - **Primary failure:** A reversibility or containment claim fails if an important part of that chain is missing, unusable, or inconsistent with another part.

<a id="compensatory-restoration-and-limitation-disclosure"></a>
Compensatory restoration and limitation disclosure

*In plain terms: when full rollback is not feasible, systems must provide practical restoration or compensation and disclose the limits of rollback before affected parties rely on the system where feasible.*

- **What it is**
  - **In scope:** When full rollback is not feasible, systems must provide practical restoration or compensation and disclose the limits of rollback before affected parties rely on the system where feasible.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in compensatory restoration and limitation disclosure.
<a id="compensatory-restoration-and-limitation-disclosure-a"></a>
- **How to measure and assess**
  - **Primary measure:** restoration or compensation can actually be delivered, and that the limits were clear enough for affected parties, auditors, or oversight bodies to use

    **Primary assessment:** Reviewers must verify that restoration or compensation can actually be delivered, and that the limits were clear enough for affected parties, auditors, or oversight bodies to use.
<a id="compensatory-restoration-and-limitation-disclosure-c"></a>
- **What must hold**
  - **Primary failure:** Hiding rollback limits, overstating reversibility, or failing to plan for foreseeable restoration or compensation.

<a id="higher-impact-tested-recovery-requirement"></a>
Higher-impact tested-recovery requirement

*In plain terms: higher-impact systems must have tested paths for rollback, containment, and recovery before they are relied on.*

- **What it is**
  - **In scope:** Higher-impact systems must have tested paths for rollback, containment, and recovery before they are relied on.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in higher-impact tested-recovery requirement.
<a id="higher-impact-tested-recovery-requirement-a"></a>
- **How to measure and assess**
  - **Primary measure:** drills, simulations, red-team exercises, staged rollbacks, or equivalent validation appropriate to the system's impact

    **Primary assessment:** Reviewers must verify drills, simulations, red-team exercises, staged rollbacks, or equivalent validation appropriate to the system's impact.
<a id="higher-impact-tested-recovery-requirement-c"></a>
- **What must hold**
  - **Primary failure:** For higher-impact systems, relying on untested recovery assumptions.

<a id="irreversibility-limitation-minimum"></a>
Irreversibility-limitation minimum

*In plain terms: systems must prevent irreversible harm where feasible and minimize it where full prevention is infeasible.*

- **What it is**
  - **In scope:** Systems must prevent irreversible harm where feasible and minimize it where full prevention is infeasible.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in irreversibility-limitation minimum.
<a id="irreversibility-limitation-minimum-a"></a>
- **How to measure and assess**
  - **Primary measure:** foreseeable irreversible risks were identified before action and paired with practical limits, safeguards, or stop conditions

    **Primary assessment:** Reviewers must verify that foreseeable irreversible risks were identified before action and paired with practical limits, safeguards, or stop conditions.
<a id="irreversibility-limitation-minimum-c"></a>
- **What must hold**
  - **Primary failure:** In materially impactful contexts, proceeding without feasible safeguards against irreversible harm.

<a id="rollback-and-containment-capability"></a>
Rollback and containment capability

*In plain terms: systems must provide rollback and containment paths that can isolate a failure and stop it from cascading into other systems or affected groups.*

- **What it is**
  - **In scope:** Systems must provide rollback and containment paths that can isolate a failure and stop it from cascading into other systems or affected groups.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in rollback and containment capability.
<a id="rollback-and-containment-capability-a"></a>
- **How to measure and assess**
  - **Primary measure:** those paths are documented, testable, available in time to matter, and usable by the responsible actors

    **Primary assessment:** Reviewers must verify that those paths are documented, testable, available in time to matter, and usable by the responsible actors.
<a id="rollback-and-containment-capability-c"></a>
- **What must hold**
  - **Primary failure:** Rollback or containment that exists only on paper, has not been tested where testing is feasible, or cannot work in practice.

---

## CJS-3.130 §21 Continuity: Adversarial Robustness and Abuse-Resistance Terms
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Read with:
  - **Constitution:**
    - [Article XVII](../core_04.030_rights_part_d.md#article-xvii-right-to-reliable-and-trustworthy-systems) (*Right to Reliable and Trustworthy Systems*)
  - **Oversight, participation and accountability:**
    - **CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*).
    - **CJS-3.120 §10** (*Participation: Disclosure Sufficiency and Observability Terms*);
    - **CJS-3.125 §15** (*Accountability: Structural Review, Correction Urgency, and Disclosure Terms*) and **CJS-3.110 §6** (*Oversight: Integrity Assurance and Resilience Operations*) — Evolution, Revalidation, and Non-Entrenchment
    - **CJS-3.125 §11** (*Accountability: Distributed and Proportional Authority Terms*) and **CJS-3.120 §7** (*Participation: Quorum and Participatory Legitimacy Terms*) for distributed authority and participation legitimacy
  - **Accountability and continuity:**
    - **CJS-3.125 §12 — Burden of Justification and Constraint**
    - **CJS-3.130 §16** (*Continuity: Dependency Integrity and Disclosure Terms*);
    - **CJS-3.130 §19** (*Continuity: Graceful Degradation and Failure-Mode Integrity Terms*), **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*), and **CJS-3.115 §3** (*Audit process home*);
    - **CJS-3.130 §20** (*Continuity: Reversibility and Containment Terms*) and **CJS-3.130 §18** (*Continuity: Data-Retention and Lifecycle-Integrity Terms*) — Reversibility and Containment
  - **Integrative:**
    - **CJS-3.135 §22 — Integrative: constrained-secrecy and protected-investigation terms**
  - **Other corpora:**
    - [**CS-4.345**](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*System lifecycle*)
- Constitutional basis:
  - Constitutional frame: **Continuity band** leg, **Continuity** aim (primary), scaling with [material stake](../core_00.000_preamble.md#material-stake) via [Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).
  - Continuity disambiguation: Adversarial resilience serves constitutional **Continuity** under material stake.
  - Chapter Two (*Values and Principles*) basis: §14.1, §14.2, §19.1, §19.2, §15 (see [cluster map](cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definitions (O · M · A · C)</span></strong></summary>

- [Reversibility](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Auditability](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Transparency](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [O](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo17-transparency) · [M](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [A](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-a) · [C](../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency-c)
- [Dependency](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Good Faith](../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) · [O](../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) · [M](../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#good-faith-a) · [A](../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#good-faith-a) · [C](../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#good-faith-c)
- [Governance](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s43-governance) · [O](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s43-governance) · [M](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-a) · [A](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-a) · [C](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#governance-c)
- [Material](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s12-material) · [O](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s12-material) · [M](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-a) · [A](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-a) · [C](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-c)

</details>

<br>

*In plain terms: Assume someone will actively try to misuse the system, including by exploiting its incentives rather than its code, and build defenses that survive that.*

Use this rule when attack surfaces, incentive exploitation, or integrity defenses depend on a standalone system, institution, forum, or bounded decision domain, or on more than one system, dependency, institution, governance path, or implementation layer.

<a id="adversarial-robustness-and-abuse-resistance-terms"></a>
adversarial robustness and abuse-resistance terms

*In plain terms: systems must be designed and maintained to resist manipulation, exploitation, coordinated abuse, and integrity attacks.*

- **What it is**
  - **In scope:** Systems must be designed and maintained to resist manipulation, exploitation, coordinated abuse, and integrity attacks.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in adversarial robustness and abuse-resistance.
<a id="adversarial-robustness-and-abuse-resistance-terms-a"></a>
- **How to measure and assess**
  - **Primary measure:** threat modeling, controls, monitoring, response, testing, auditability, remediation, and governance updates as one working chain

    **Primary assessment:** Reviewers must assess threat modeling, controls, monitoring, response, testing, auditability, remediation, and governance updates as one working chain.
<a id="adversarial-robustness-and-abuse-resistance-terms-c"></a>
- **What must hold**
  - **Primary failure:** A robustness or abuse-resistance claim fails if an important part of that chain is missing, stale, ineffective, or inconsistent with another part.

<a id="adversarial-robustness-minimum"></a>
Adversarial robustness minimum

*In plain terms: material systems must not assume all participants act in good faith.*

- **What it is**
  - **In scope:** Material systems must not assume all participants act in good faith.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in adversarial robustness minimum.
<a id="adversarial-robustness-minimum-a"></a>
- **How to measure and assess**
  - **Primary measure:** resilience under bad-faith participation, partial compromise, and active subversion

    **Primary assessment:** Reviewers must verify resilience under bad-faith participation, partial compromise, and active subversion.
<a id="adversarial-robustness-minimum-c"></a>
- **What must hold**
  - **Primary failure:** Good-faith-only design for consequential decision pathways.

<a id="automated-auditing-where-feasible"></a>
Automated auditing where feasible

*In plain terms: where feasible, systems must use automated auditing to detect regressions, suspicious patterns, control misalignment, dependency changes, and evidence gaps without replacing human or independent review.*

- **What it is**
  - **In scope:** Where feasible, systems must use automated auditing to detect regressions, suspicious patterns, control misalignment, dependency changes, and evidence gaps without replacing human or independent review.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in automated auditing where feasible.
<a id="automated-auditing-where-feasible-a"></a>
- **How to measure and assess**
  - **Primary measure:** automated checks have defined scope, thresholds, logging, alert routing, false-positive handling, and human escalation for material findings

    **Primary assessment:** Reviewers must verify that automated checks have defined scope, thresholds, logging, alert routing, false-positive handling, and human escalation for material findings.
<a id="automated-auditing-where-feasible-c"></a>
- **What must hold**
  - **Primary failure:** Rely on unavailable, unaudited, or purely symbolic automated checks, or to omit feasible automated auditing for high-impact recurrent risks without justification.

<a id="best-practices-and-external-learning-revalidation"></a>
Best-practices and external-learning revalidation

*In plain terms: robustness programs must track relevant technical, operational, and governance best practices for the system's risk class and update safeguards when credible learning makes existing controls materially inadequate.*

- **What it is**
  - **In scope:** Robustness programs must track relevant technical, operational, and governance best practices for the system's risk class and update safeguards when credible learning makes existing controls materially inadequate.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in best-practices and external-learning revalidation.
<a id="best-practices-and-external-learning-revalidation-a"></a>
- **How to measure and assess**
  - **Primary measure:** practice reviews occur on a set cadence and after material incidents, dependency changes, new abuse patterns, or credible independent findings

    **Primary assessment:** Reviewers must verify that practice reviews occur on a set cadence and after material incidents, dependency changes, new abuse patterns, or credible independent findings.
<a id="best-practices-and-external-learning-revalidation-c"></a>
- **What must hold**
  - **Primary failure:** Treating obsolete safeguards as adequate after material practice or threat changes.

<a id="defense-boundary-and-rights-floor-limits"></a>
Defense-boundary and Rights-Floor limits

*In plain terms: defensive measures must be rights-bounded, proportionate, transparent where feasible, auditable, independently reviewable, and challengeable.*

- **What it is**
  - **In scope:** Defensive measures must be rights-bounded, proportionate, transparent where feasible, auditable, independently reviewable, and challengeable.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in defense-boundary and Rights-Floor.
<a id="defense-boundary-and-rights-floor-limits-a"></a>
- **How to measure and assess**
  - **Primary measure:** defenses do not become disproportionate surveillance, coercion, restriction, or security theater

    **Primary assessment:** Reviewers must verify that defenses do not become disproportionate surveillance, coercion, restriction, or security theater.
<a id="defense-boundary-and-rights-floor-limits-c"></a>
- **What must hold**
  - **Primary failure:** Defense architecture that violates Rights Floors without lawful justification.

<a id="detection-monitoring-and-response-integrity"></a>
Detection, monitoring, and response integrity

*In plain terms: systems must detect anomalous, adversarial, or coordinated behavior and trigger proportionate responses.*

- **What it is**
  - **In scope:** Systems must detect anomalous, adversarial, or coordinated behavior and trigger proportionate responses.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in detection, monitoring, and response integrity.
<a id="detection-monitoring-and-response-integrity-a"></a>
- **How to measure and assess**
  - **Primary measure:** responses are transparent in design where lawful, auditable, attributable where required, proportionate, and documented for later review

    **Primary assessment:** Reviewers must verify that responses are transparent in design where lawful, auditable, attributable where required, proportionate, and documented for later review.
<a id="detection-monitoring-and-response-integrity-c"></a>
- **What must hold**
  - **Primary failure:** Selective enforcement that creates hidden or unchallengeable bias.

<a id="false-positive-and-overreach-governance"></a>
False-positive and overreach governance

*In plain terms: defense systems must reduce false positives and overreach while preserving challenge and correction.*

- **What it is**
  - **In scope:** Defense systems must reduce false positives and overreach while preserving challenge and correction.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in false-positive and overreach governance.
<a id="false-positive-and-overreach-governance-a"></a>
- **How to measure and assess**
  - **Primary measure:** false-positive rates where measurable, overreach metrics, correction loops, and remedies for affected parties

    **Primary assessment:** Reviewers must verify false-positive rates where measurable, overreach metrics, correction loops, and remedies for affected parties.
<a id="false-positive-and-overreach-governance-c"></a>
- **What must hold**
  - **Primary failure:** Systematic uncorrected overreach.

<a id="high-risk-exploitation-surface-controls"></a>
High-risk exploitation-surface controls

*In plain terms: systems must protect data, training inputs, ranking, scoring, reputation, quorum, weighting, governance, and allocation channels where they affect constitutional outcomes.*

- **What it is**
  - **In scope:** Systems must protect data, training inputs, ranking, scoring, reputation, quorum, weighting, governance, and allocation channels where they affect constitutional outcomes.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in high-risk exploitation-surface.
<a id="high-risk-exploitation-surface-controls-a"></a>
- **How to measure and assess**
  - **Primary measure:** controls against sybil behavior, coalition capture, and inflated standing, dependency, or impact signals

    **Primary assessment:** Reviewers must verify controls against sybil behavior, coalition capture, and inflated standing, dependency, or impact signals.
<a id="high-risk-exploitation-surface-controls-c"></a>
- **What must hold**
  - **Primary failure:** Leaving critical decision pathways predictably exploitable.

<a id="partial-compromise-resilience-and-graceful-degradation"></a>
Partial-compromise resilience and graceful degradation

*In plain terms: under partial compromise, systems must remain bounded, limit downstream harm, and preserve auditability, reversibility, and visibility.*

- **What it is**
  - **In scope:** Under partial compromise, systems must remain bounded, limit downstream harm, and preserve auditability, reversibility, and visibility.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in partial-compromise resilience and graceful degradation.
<a id="partial-compromise-resilience-and-graceful-degradation-a"></a>
- **How to measure and assess**
  - **Primary measure:** degraded behavior under compromise, anti-collapse safeguards, escalation paths, and recovery records

    **Primary assessment:** Reviewers must verify degraded behavior under compromise, anti-collapse safeguards, escalation paths, and recovery records.
<a id="partial-compromise-resilience-and-graceful-degradation-c"></a>
- **What must hold**
  - **Primary failure:** Safety that depends on perfect detection or collapses into opaque modes.

<a id="proportional-application-5"></a>
Proportional application

*In plain terms: robustness duties scale with impact, dependency, and coordinated or systemic harm potential.*

- **What it is**
  - **In scope:** Robustness duties scale with impact, dependency, and coordinated or systemic harm potential.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in proportional application.
<a id="proportional-application-5-a"></a>
- **How to measure and assess**
  - **Primary measure:** simplification does not externalize risk, hide known abuse patterns, or enable downstream exploitation

    **Primary assessment:** Reviewers must verify that simplification does not externalize risk, hide known abuse patterns, or enable downstream exploitation.
<a id="proportional-application-5-c"></a>
- **What must hold**
  - **Primary failure:** Downscoping safeguards where material abuse risk remains.

<a id="testing-regression-and-hardening-cycle-obligations"></a>
Testing, regression, and hardening cycle obligations

*In plain terms: systems must run periodic adversarial evaluations, regression tests, and hardening reviews, then feed the results into mitigation and governance updates.*

- **What it is**
  - **In scope:** Systems must run periodic adversarial evaluations, regression tests, and hardening reviews, then feed the results into mitigation and governance updates.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in testing, regression, and hardening cycle obligations.
<a id="testing-regression-and-hardening-cycle-obligations-a"></a>
- **How to measure and assess**
  - **Primary measure:** known material vulnerabilities, abuse patterns, and incentive failures receive tracked remediation, bounded risk treatment, and regression coverage where feasible

    **Primary assessment:** Reviewers must verify that known material vulnerabilities, abuse patterns, and incentive failures receive tracked remediation, bounded risk treatment, and regression coverage where feasible.
<a id="testing-regression-and-hardening-cycle-obligations-c"></a>
- **What must hold**
  - **Primary failure:** Known material unaddressed vulnerabilities or fixes that are not regression-tested where feasible.

<a id="threat-modeling-and-vulnerability-mapping-discipline"></a>
Threat modeling and vulnerability mapping discipline

*In plain terms: threat models must include input/output manipulation, evaluation gaming, collusion, incentive and governance exploitation, dependency attacks, and audit/attribution evasion.*

- **What it is**
  - **In scope:** Threat models must include input/output manipulation, evaluation gaming, collusion, incentive and governance exploitation, dependency attacks, and audit/attribution evasion.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in threat modeling and vulnerability mapping discipline.
<a id="threat-modeling-and-vulnerability-mapping-discipline-a"></a>
- **How to measure and assess**
  - **Primary measure:** assumptions, attack surfaces, abuse vectors, pressure failure modes, transitive vulnerabilities, and information asymmetries are documented

    **Primary assessment:** Reviewers must verify that assumptions, attack surfaces, abuse vectors, pressure failure modes, transitive vulnerabilities, and information asymmetries are documented.
<a id="threat-modeling-and-vulnerability-mapping-discipline-c"></a>
- **What must hold**
  - **Primary failure:** Omitting a material attack class or relying on an undocumented threat model.

<a id="threat-model-transparency-auditability-and-update-cadence"></a>
Threat-model transparency, auditability, and update cadence

*In plain terms: threat models must be transparent in proportion to impact, auditable, challengeable, and updated as conditions change.*

- **What it is**
  - **In scope:** Threat models must be transparent in proportion to impact, auditable, challengeable, and updated as conditions change.
  - **Out of scope:** ordinary process talk, symbolic labels, or adjacent owner-file duties with no material stake in threat-model transparency, auditability, and update cadence.
<a id="threat-model-transparency-auditability-and-update-cadence-a"></a>
- **How to measure and assess**
  - **Primary measure:** update triggers, versioned evidence, and records of accepted and rejected mitigation choices

    **Primary assessment:** Reviewers must verify update triggers, versioned evidence, and records of accepted and rejected mitigation choices.
<a id="threat-model-transparency-auditability-and-update-cadence-c"></a>
- **What must hold**
  - **Primary failure:** Stale adversarial models after material change.

---

**Previous file:** [cjs_03.125_accountability_operations.md](cjs_03.125_accountability_operations.md)

**Next file:** [cjs_03.135_integrative_operations.md](cjs_03.135_integrative_operations.md)