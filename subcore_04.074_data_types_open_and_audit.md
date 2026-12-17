<a id="subcore-4-a-part-3-open-and-audit-accessible-data-types"></a>
# SUBCORE 4-A (PART 3): OPEN AND AUDIT-ACCESSIBLE DATA TYPES (E, G, O)
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](definitions/corpus_and_authority.md#subcore) file attached to [Chapter Four](core_04.000_rights_part_a.md#chapter-four-foundational-rights), with the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. It is **Subcore 4-A (Part 3 of 5)**, split from `subcore_04.070_data_types.md` on 2026-12-16 for reading clarity without changing section numbers or duties.
>
> **Upstream:** [Chapter Four](core_04.000_rights_part_a.md#chapter-four-foundational-rights), the chapter this file is attached to; [Subcore 4-A (Part 1)](subcore_04.070_data_types.md#subcore-4-a-data-types) (*Data Types — Rules and Access-Posture Bands*).
> **Downstream:** [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md) (*Information types and handling*: the System Data Types Record and its governance).

</details>

<br>

This file holds the **§12 Data Classifications** overview and the open and audit-accessible data types: **Type E** (Environmental and System-Behavior Data), **Type G** (Governance and Institutional Information), and **Type O** (Open and Public Information).

---

### 12. Data Classifications

*In plain terms: the letter codes are domain labels, not a ranked sensitivity scale. Types share access-posture bands so common rules can attach to the sharing style. When more than one type fits, the stronger protections win.*

These type letters name different kinds of data and how they are usually shared — not a ranked list from “least sensitive” to “most sensitive.” The letters are labels, not a score order. Each type carries its own protections, which do not rise or fall just because of where it sits in this list. When more than one type could apply, use the strongest applicable protections.

**Access-posture bands.** Types are grouped by **default access posture** so shared band rules in [§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands) apply once. Band order below is for reading clarity only — **not** a sensitivity ranking.

**Open / accessible by default** — strong presumption of openness or accessibility; hold-backs are narrow ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)):
- **Type O** — Open public oversight baseline disclosure data: [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) for oversight and contestability, including lawful substitutes where Type G, Type E, or other source stays non-public or non-baseline; open by default (strong presumption).
- **Type E** — Environmental, emergency, and survival-coordination data: environment, infrastructure, emergency, and other content streams needed to stay safe and coordinate harm prevention; accessible by default (strong presumption); published Public Oversight Baseline Disclosure artifacts drawn from it are Type O.
- **Public K** — identity and verification information authorized or required to be public; accessible for its authorized identification or verification purpose, subject to overlapping protections.

**Audit-accessible, not public** — fully auditable; not public by default; public face is Type O ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)):
- **Type G** — Governance and operational source data: sensitive records of how systems are run, decided, risked, and challenged; fully auditable through structured or qualified audit access, but not public by default.

**Restricted by default** — purpose-limited access; consent or justified override as the type requires ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)):
- **Business, history, and identity:**
  - **Type F** — Confidential Business and Functional Information: internal business or functional information with a justified need for restricted access; subject to audit, disclosure, and the protections of every applicable type.
  - **Type H** — Non-personal system and operational history: non-personal records of events, operations, transactions, and dependencies; restricted by default.
  - **Type I** — Personal data: information about an identified or reasonably identifiable sentient, including identity, health, financial, and activity information; restricted by default.
  - **Private K** — private identity, authentication, and cryptographic keys and credentials not authorized or required to be public; restricted by default, including when public status is uncertain; retired by rotation, revocation, or destruction, never by expiry-to-disclosure.
- **Security and creators’ works:**
  - **Type S** — Safety, security, and restricted investigation data: temporary exploit-, investigation-, or compromise-sensitive material; restricted by default, time-bound, and review-bound.
  - **Type Y** — Yours: writing, media, code, designs, and other works a sentient creates or provides, while private or shared; restricted by default, with release, reuse, and retention under the creator's direction.

**Public by creator release** — open to all by the creator's choice, and withdrawable by the creator:
- **Type W** — Works, published: Type Y works the creator has released publicly; openly accessible while the creator keeps them public, still under the creator's control, and deleted on the creator's request.

**Licensed or assigned** — commercial use by another party under a recorded grant; the creator keeps reserved rights ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)):
- **Type U** — Use-licensed: Type Y or Type W works the creator has licensed to one named party for commercial use, for a fixed term; the license cannot be passed on, and the work returns to the creator when it ends.
- **Type T** — Transferred: works whose commercial rights the creator has assigned to a rights-holder, who may transfer them onward. The rights end with the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*). They may be reclaimed by the creator if the work is shelved under [§12.14.1](subcore_04.078_data_types_creative_works_and_grants.md#12141-type-t-access-and-handling-duties) (*Type T Access and Handling Duties*).

**Shared works** made of more than one contributor's **Type Y** or **Type W** data are governed by [§12.12](subcore_04.078_data_types_creative_works_and_grants.md#1212-shared-works) (*Shared Works*). **Commercial grants** of either kind are governed by [§12.15](subcore_04.078_data_types_creative_works_and_grants.md#1215-commercial-grants) (*Commercial Grants*).

**Non-accessible by default** — consent or justified override only ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)):
- **Type N** — Neurocognitive and internal data: thoughts, feelings, and other inner states, including reconstructions or inferences of them; non-accessible by default.

<a id="privacy-link"></a>
**Privacy link.** The restricted and non-accessible bands carry out the [**Def.C2** (*Privacy (Informational)* — peer-level cluster head)](definitions/privacy_and_information.md#defc2-privacy-informational--peer-level-cluster-head) privacy cluster at the systems layer. **Type H**, **Type I**, **Type K**, **Type N**, **Type S**, and **Type Y** each name their **privacy homes** below. Those Chapter Three definitions and Chapter Four articles own meaning. The type rules implement them and may not be read to narrow them.

Open and audit-accessible types do not switch privacy off. Personal or relational content inside **Type E**, **Type G**, or **Type O** material is typed **I** where it concerns an identified or reasonably identifiable sentient, non-personal system history is typed **H**, and internal-state content is typed **N**, under [§3 Determination of Classification](subcore_04.070_data_types.md#3-determination-of-classification) and handled under the more protective type. [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) maps each privacy category to its type.


#### 12.1 Type E: Environmental, Emergency, and Survival-Coordination Data

*In plain terms: data sentients need to stay safe and coordinate help — environment, infrastructure, emergencies — should stay open and useful unless publishing it would itself cause serious harm.*

**Accessibility posture:** Open / accessible by default (strong presumption) ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** Data necessary to preserve sentient survival, environmental integrity, and critical substrate health. This data enables sentients and systems to perceive reality and coordinate harm prevention. Examples include:
- **Environment and infrastructure:**
  - **ecological and environmental condition** data; **air, water, soil, climate, biodiversity, and contamination** data
  - **infrastructure health and failure-state** data for survival-critical systems
  - **resource availability** for food, water, shelter, energy, processing continuity, and communication access
- **System health and hazards:**
  - **system health, reliability, and degradation** data for critical shared infrastructure
  - **emergency condition and hazard** signals (underlying coordination streams, not merely public-baseline notices)
  - **where environmental harm comes from and how heavy its load is** on the living world and the shared life-support systems sentients depend on

**Relationship to Type O:**
- **Type E** is the **content domain** for survival- and coordination-critical data — not [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure).
- Published Public Oversight Baseline Disclosure artifacts drawn from **Type E** — including aggregated public environmental or hazard summaries, published emergency notices at public-baseline fidelity, and other baseline disclosure artifacts — must be classified and handled as **Type O**.
- Where a **Type O** baseline applies, systems must still release sufficient [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) even when the underlying streams remain **Type E**.
- A **Type O** notice must leave the underlying coordination stream’s **Type E** accessibility, timeliness, and anti-suppression duties fully in force.

**Disclosure posture:** **Presumptive accessibility** under the **open / accessible by default** band ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)). Narrow hold-backs require justification under **CJS-3.125 §12** (*burden-of-justification and constraint terms*) and **CJS-3.110 §5** (*independent verification and claim-integrity terms*). Shared timeliness, presentation, fidelity, and restriction-discipline rules are in [§7 Proportional access and handling](subcore_04.072_data_governance_and_control.md#7-proportional-access-and-handling)–[§8.2 Transparency levels and audit access](subcore_04.072_data_governance_and_control.md#82-transparency-levels-and-audit-access).

##### 12.1.1 Type E Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](subcore_04.070_data_types.md#4-access-posture-bands) (*Access-posture bands* — open / accessible by default).
- Topic routing (mandatory read-with): [§8.2](subcore_04.072_data_governance_and_control.md#82-transparency-levels-and-audit-access) (*Transparency levels and audit access* — narrow-scope, time-bound, documentation, net-harm, and Type E / Type S separation rules).
- Read with: [§10.7 Type S · Interaction with Type E](subcore_04.076_data_types_restricted_and_non_accessible.md#type-s-interaction-with-type-e).

</details>

<br>

*In plain terms: keep survival and coordination data usable where sentients need it, make access real rather than symbolic, limit secrecy to cases where publishing would itself cause serious harm, and never fake openness by starving, hiding, or failing to maintain the data.*

**Core duty.** **Type E** data must remain available for timely understanding, coordination, and response when harm with **non-trivial** impact is at stake for sentients, the environment, or critical substrate systems. Systems must **not** withhold, obscure, degrade, or monopolize it in ways that defeat that purpose.

**Access.** Systems must:
- **distribute** access geographically and systemically to the maximum extent feasible — not withhold it for convenience, cost minimization, or institutional preference alone
- make access **actionable** for harm prevention, coordination, or response by affected stakeholders — not merely formally available
- **limit restriction** to cases where disclosure would **itself** create material risk of enabling targeted or disproportionate harm, exploitation, or system compromise, consistent with the **open / accessible by default** band ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands))

**Handling — prohibited.** Systems managing **Type E** data must **not:**
- **Concealment and restricted access:**
  - manipulate or selectively suppress it to conceal harm, scarcity, degradation, or externalized cost
  - create **artificial scarcity** of access to survival-relevant information
  - treat public need for survival-relevant data as **proprietary secrecy**
- **Classification and availability:**
  - reclassify or fragment it across domains in ways that reduce effective accessibility or obscure relevance to survival, coordination, or risk
  - **fail** to collect, maintain, or update it where such failure would produce **functional unavailability equivalent to withholding**


#### 12.2 Type G: Governance and Operational Source Data

*In plain terms: the sensitive internal records of how a system is run, what it decides, what can go wrong, and how it is challenged — fully open to real audit, but not dumped into public view. What the public must see is Type O.*

**Accessibility posture:** Audit-accessible, not public ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** Sensitive governance and operational **source** records required for meaningful oversight, audit, reconstruction, and constitutional accountability — including material whose full fidelity is inappropriate for public release but must remain **fully auditable**. Examples include:
- **Governance and decisions:**
  - **internal governance records**, working procedural materials, and non-public classification or policy working papers
  - **full deliberation, voting, quorum, and decision** records beyond what is lawfully published as **Type O**
- **Audit and operations:**
  - **detailed audit trails, compliance workpapers, and forensic reconstruction** materials
  - **operational telemetry, configuration, methodology, evaluation criteria, and assumption** records at source fidelity
- **Risk and corrective action:**
  - **full-fidelity risk, dependency, and system-impact** analyses
  - **challenge, review, and corrective-action** source dockets not themselves released as **Type O**

**Relationship to Type O:**
- **Type G** is **not** [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure).
- Public Oversight Baseline Disclosure publication — including summaries, aggregates, de-identified releases, delayed releases, and other lawful substitutes drawn from **Type G** source — must be classified and handled as **Type O**.
- When [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) is required, systems must still publish a usable Type O disclosure — even if the **Type G** source records stay non-public.

**Disclosure posture:** **Not public by default** under the **audit-accessible, not public** band ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)). Access is through **structured or qualified audit access** under **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*) and **CJS-3.110 §4** (*transparency levels and audit-access terms*), with public-facing accountability carried by **Type O**.


##### 12.2.1 Type G Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](subcore_04.070_data_types.md#4-access-posture-bands) (*Access-posture bands* — audit-accessible, not public).
- Topic routing (mandatory read-with): [§8.2](subcore_04.072_data_governance_and_control.md#82-transparency-levels-and-audit-access) (*Transparency levels and audit access*).
- Topic routing (mandatory read-with): [§3](subcore_04.070_data_types.md#3-determination-of-classification) (*Determination of classification* — most-restrictive applicable protections).
- Read with: [§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data) (*Public Oversight Baseline Disclosure*); **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*); **CJS-3.110 §4** (*transparency levels and audit-access terms*).

</details>

<br>

*In plain terms: keep the full governance record auditable, give real auditors what they need, and never use “not public” as a shield against review or as a substitute for Public Oversight Baseline Disclosure.*

**Core duty.** **Type G** data must remain **fully auditable** — reconstructable, attributable, and reviewable — so independent oversight can verify how systems operate, how decisions are made, what risks exist, and how challenges are handled. Non-public status must **not** function as unreviewable secrecy.

**Access.** Systems must:
- provide **Type G** data to authorized auditors, oversight bodies, and other qualified reviewers in a manner that is **understandable**, **documented**, **attributable**, **versioned** where material changes occur, and **retained** for a duration proportional to system impact and dependency
- publish access gates, eligibility rules, and qualification routes for audit as **Type O** where they govern who may reach **Type G** source
- preserve audit sufficiency and publish the strongest feasible **Type O** substitute where [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) applies, when raw **Type G** disclosure is inappropriate under [§10 Type O Baseline for Class A/B/C Systems](subcore_04.072_data_governance_and_control.md#10-type-o-baseline-for-class-abc-systems-and-institutions) or more-restrictive applicable typing under [§3 Determination of Classification](subcore_04.070_data_types.md#3-determination-of-classification)
- **limit further restriction of audit access** so that:
  - it does **not** defeat Disclosure posture or the **audit-accessible, not public** band ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands))
  - further restriction is permitted only where more-restrictive applicable typing under [§3 Determination of Classification](subcore_04.070_data_types.md#3-determination-of-classification) or [§8.2](subcore_04.072_data_governance_and_control.md#82-transparency-levels-and-audit-access) (*Transparency levels and audit access*) requires it
  - further restriction is **not** used for convenience, reputational protection, or power preservation

**Handling — prohibited.** Systems managing **Type G** data must **not:**
- classify governance-relevant or operationally material information as secret **merely** for convenience, reputational protection, or power preservation
- treat non-public **Type G** status as a substitute for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure)
- provide **performative summaries** while withholding information necessary for meaningful qualified audit
- use **complexity, opacity, or format fragmentation** to defeat auditability, contrary to:
  - **CJS-3.120 §8** (*comprehensibility and cognitive accessibility terms*)
  - **CJS-3.120 §10** (*disclosure sufficiency and observability terms*)
  - **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*)


#### 12.3 Type O: Open Public Oversight Baseline Disclosure Data

*In plain terms: [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) — what must be published so sentients can understand high-impact systems and institutions, including a strong public substitute when Type G, Type E, or other raw private or non-baseline records cannot be released as that disclosure.*

**Accessibility posture:** Open / accessible by default (strong presumption for Public Oversight Baseline Disclosure release) ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** Data released or required to be released as [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) for transparency, oversight, and contestability — including lawful substitutes where **Type G**, **Type E**, or other source records remain non-public, non-baseline, or otherwise restricted. It also includes **certification data** for every system class and every Institution (see below). Canonical meaning is in Chapter Three; this type owns systems-layer typing and handling.

**Class A/B/C public-baseline content.** Where the [Type O baseline for Class A/B/C](subcore_04.072_data_governance_and_control.md#10-type-o-baseline-for-class-abc-systems-and-institutions) applies, **Type O** carries [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) — the **public explanation** of chartered and certified scope — mapped under [§10 Type O Baseline for Class A/B/C Systems and Institutions](subcore_04.072_data_governance_and_control.md#10-type-o-baseline-for-class-abc-systems-and-institutions) from the governing [System Charter](definitions/systems_institutions_charters.md#defc-s911-system-charter) or [Institutional Charter](definitions/systems_institutions_charters.md#defc-s96-institutional-charter), assigned system class or institution class, and observed [System Boundaries](definitions/systems_institutions_charters.md#defc-s99-system-boundaries) or institutional scope — not a second taxonomy. It includes information sentients need to understand:
- **Purpose, classification, and dependencies:**
  - purpose and what the system or institution does
  - how it is classified
  - dependency structure and what depends on it
- **Operations, risks, and governance:**
  - operational status and how it is running
  - material risks, performance, and failures
  - how it is governed, including who holds material authority and answers for what, and the incentives and reward structures behind it
- **Audit, effects, and alignment:**
  - material audit outcomes
  - stakeholder effects
  - its degree of alignment with this Constitution

Where that baseline applies, **Type O** also carries — at public-baseline fidelity, including lawful substitutes — publication or a usable public view of:
- **For systems:**
  - the governing [System Charter](definitions/systems_institutions_charters.md#defc-s911-system-charter)
  - the [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record)
  - the [System Data Types Record](definitions/system_certification.md#defc-s84-system-data-types-record)
  - the [System Certification Record](definitions/system_certification.md#defc-s82-system-certification-record) produced by [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification), including material governance and audit outcomes required for baseline visibility
- **For institutions:**
  - the governing [Institutional Charter](definitions/systems_institutions_charters.md#defc-s96-institutional-charter)
  - the [Institutional Certification Record](definitions/institutional_certification.md#defc-i22-institutional-certification-record) (including institution class and institutional data-types handling under [Subcore 9-F §3.1 Minimum Record Contents](subcore_09.060_institutional_alignment_certification_records_recertification.md#31-minimum-record-contents))
  - the recurring Governance Disclosure Report under [Subcore 20-A — Governance Disclosure](subcore_20.010_governance_disclosure.md#subcore-20-a-governance-disclosure)

Baseline visibility into purpose, operational status, material risk, performance, failures, and stakeholder effects may be satisfied through those System Classification, System Data Types, and System Certification Records, or the Institutional Certification Record and Governance Disclosure Report, [Risk Disclosure](definitions/transparency_and_audit.md#defo16-risk-disclosure) where systemic risk is in scope, and other lawful **Type O** summaries or substitutes — not by omitting the topics.

**Certification data (all classes).** Certification data is **Type O** for every system class and every institution class, including Class L and Class P. It is the published content of a [System Certification Record](definitions/system_certification.md#defc-s82-system-certification-record) or an [Institutional Certification Record](definitions/institutional_certification.md#defc-i22-institutional-certification-record):
- scope, assumptions, evidence basis, and uncertainty
- findings, including the governance, incentive, and contestability facts established under [Subcore 8-B §4.1 Governance, Incentive, and Contestability Discipline](subcore_08.020_system_alignment_certification_evaluation.md#41-governance-incentive-and-contestability-discipline)
- outcome and status
- certification conditions and reliance limits

It is published at public-baseline fidelity under the substitute and holding-back rules of [§10 Type O Baseline for Class A/B/C Systems and Institutions](subcore_04.072_data_governance_and_control.md#10-type-o-baseline-for-class-abc-systems-and-institutions). The underlying evidence keeps its original type unless lawfully reclassified, and personal content keeps its **I** handling and internal-state content keeps its **N** handling. Typing certification data as **Type O** does not extend the full [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) to Class L or Class P systems or institutions. That stays Class A/B/C.

**Other examples include:**
- **Rules and public substitutes:**
  - **published procedural rules and disclosed assumptions** at public-baseline fidelity
  - **aggregated, de-identified, summary, or delayed** public releases that substitute for **Type G**, **Type E**, or other restricted or non-baseline source data
  - **published emergency notices and aggregated environmental or public-risk summaries** at public-baseline fidelity drawn from **Type E** streams
- **Audit access and change notices:**
  - **public eligibility rules and routing** for qualified audit access to **Type G** or other non-public source
  - **versioned public change notices, operational status, performance, failure, stakeholder-effect, and material-risk summaries** for baseline understanding

**Relationship to other types:**
- **Type G** holds sensitive governance and operational **source** that is audit-accessible but not public by default.
- **Type E** holds survival- and coordination-critical **content streams** that are accessible by default under Type E duties and are **not** themselves [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure).
- **Type O** governs the **publication posture** of Public Oversight Baseline Disclosure artifacts, including substitutes derived from **Type G** or **Type E**.
- Neither **Type E** nor **Type G** is the public floor; published baseline artifacts drawn from them are **Type O**, while underlying streams may remain under their original type.

**Disclosure posture:** **Baseline public accessibility** under the **open / accessible by default** band ([§4 Access-posture bands](subcore_04.070_data_types.md#4-access-posture-bands)). Deeper structured or qualified audit access to **Type G** (or other non-public source) may run in parallel but must not replace [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) where **Type O** applies.

##### 12.3.1 Type O Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Access posture and public baseline:**
  - Topic routing (mandatory read-with): [§4](subcore_04.070_data_types.md#4-access-posture-bands) (*Access-posture bands* — open / accessible by default).
  - Topic routing (mandatory read-with): [§10](subcore_04.072_data_governance_and_control.md#10-type-o-baseline-for-class-abc-systems-and-institutions) (*Type O baseline for Class A/B/C systems* — scoped by System Charter, class, and System Boundaries; verified under Chapter Eight).
- **Transparency and classification:**
  - Topic routing (mandatory read-with): [§8.2](subcore_04.072_data_governance_and_control.md#82-transparency-levels-and-audit-access) (*Transparency levels and audit access*).
  - Topic routing (mandatory read-with): [§3](subcore_04.070_data_types.md#3-determination-of-classification) (*Determination of classification* — most-restrictive applicable protections).
- **Related material:**
  - Read with:
    - **Public disclosure and system scope:**
      - [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure);
      - [System Charter](definitions/systems_institutions_charters.md#defc-s911-system-charter);
      - [System Boundaries](definitions/systems_institutions_charters.md#defc-s99-system-boundaries);
    - **Certification and records:**
      - [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification);
      - [System Certification Record](definitions/system_certification.md#defc-s82-system-certification-record);
      - [System Classification Record](definitions/system_certification.md#defc-s83-system-classification-record);
      - [System Data Types Record](definitions/system_certification.md#defc-s84-system-data-types-record);
    - **Evaluation and transparency:**
      - [Subcore 8-B §4.4](subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation) (S8-B §4.4) (*Data Types and Handling Evaluation*);
      - [Subcore 8-F §3](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*System Certification Record*);
      - [Transparency](definitions/transparency_and_audit.md#defo17-transparency); **Article XVIII** (*Audit, Transparency, and Independent Verification*).

</details>

<br>

*In plain terms: publish the Public Oversight Baseline Disclosure sentients need, keep it free and usable online where that infrastructure exists, and never treat audit-only access or thin summaries as good enough.*

**Core duty.** **Type O** data must remain sufficiently accessible for informed participation, oversight, and challenge at the Public Oversight Baseline Disclosure level.

**Access.** Systems must:
- provide **Type O** data in a manner that is **understandable**, **documented**, **attributable**, **versioned** where material changes occur, and **retained** for a duration proportional to system impact and dependency
- where lawful online publication infrastructure exists to support class-appropriate access, make **Type O** data **freely available online** — without paywalls or insider-only substitutes for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure)
- **limit redaction** so it does **not** prevent meaningful accountability at the Public Oversight Baseline Disclosure level; limited redaction is permitted only where a lawful **Type O** substitute still preserves meaningful accountability, and only where more-restrictive applicable typing requires it under either of:
  - [§3 Determination of Classification](subcore_04.070_data_types.md#3-determination-of-classification)
  - [§8.2 Transparency levels and audit access](subcore_04.072_data_governance_and_control.md#82-transparency-levels-and-audit-access) / [§10 Type O Baseline for Class A/B/C Systems](subcore_04.072_data_governance_and_control.md#10-type-o-baseline-for-class-abc-systems-and-institutions)

**Handling — prohibited.** Systems managing **Type O** data must **not:**
- **Access and disclosure:**
  - withhold **Type O** material behind paywalls, account barriers beyond reasonable identity verification for restricted levels, or insider-only distribution substitutes for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure)
  - treat **Type O** publication as satisfied by performative summaries while withholding decision-relevant baseline material
  - treat non-public **Type G** audit access as a substitute for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure)
- **Opacity and misclassification:**
  - use **complexity, opacity, or format fragmentation** to defeat Public Oversight Baseline Disclosure auditability or contestability
  - label restricted source data **Type O** without lawful substitute, reclassification, or release discipline

---

**Previous file:** [subcore_04.072_data_governance_and_control.md](subcore_04.072_data_governance_and_control.md)

**Next file:** [subcore_04.076_data_types_restricted_and_non_accessible.md](subcore_04.076_data_types_restricted_and_non_accessible.md)
