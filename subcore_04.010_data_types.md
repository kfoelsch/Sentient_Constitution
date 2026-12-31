<a id="subcore-4-a-data-types"></a>
# SUBCORE 4-A: DATA TYPES
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#subcore) file attached to [Chapter Four Foundational Rights](core_04.000_rights_part_a.md#chapter-four-foundational-rights), with the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. It is **Subcore 4-A**. Until 2026-11-20 its text was implementation text in the systems corpus: §1 and §§3–8 were sections 1 to 7 of CS-4.305 (*Information types and handling*), §9 was its sections 1.1 to 1.3, and §10 was section 9 of CS-4.310 (*Data Classifications*). §2 was added on 2026-11-20. On 2026-12-16 its §§7–12 were split into separate files, and on 2026-12-18 those became Subcores 4-B to 4-E; the §12 overview stayed here as §7. Until 2026-12-18 this file was `subcore_04.070_data_types.md`.
>
> **Upstream:** [Chapter Four Foundational Rights](core_04.000_rights_part_a.md#chapter-four-foundational-rights), the chapter this file is attached to.
> **Downstream:** [CS-4.305](z_corpus_systems/cs_04.305_information_types_and_handling.md) (*Information types and handling*: the System Data Types Record and its governance).

</details>

<br>

Subcore 4-A is the constitutional owner of **data types**: how data is typed, the rule that the most restrictive applicable type governs, anti-circumvention, the access-posture bands, and the list of data types with their bands (**Type E**, **F**, **G**, **O**, **H**, **I**, **K**, **N**, **S**, **Y**, **W**, **U**, and **T**). The procedures for recording, disclosing, auditing, and challenging a system's data types stay in the systems corpus.

---

### 1. Purpose, Role, and Scope

*In plain terms: this is where the Constitution says what kinds of data there are and how each kind must be handled, so that the Chapter Four Rights Floors rest on trustworthy data. Every material dataset gets a type, and the type sets who may see it and how it must be protected. Subcores 4-B to 4-E carry the rules for access, integrity, identity self-ownership, and Class A/B/C continuity, and the duties of each type. Systems must stay able to publish the truth, with safeguards that grow stronger as impact grows.*

**Purpose:** Subcore 4-A establishes the constitutional data-typing system so that every material dataset receives functional protections matched to its effects.

**Role:** This subcore implements Chapter Four (*Foundational Rights*) info-sphere, audit, privacy, and comprehensibility duties in the systems layer, alongside Subcores 4-B to 4-E.

**Subcore scope:** This file covers determination of classification, access-posture bands, temporal, systemic, and dependency scope of rights, anti-circumvention and classification integrity, and the data classifications.

**Sentient Constitution Chapter Four** (Articles **I**–**XXXIII**, presented in **Chapter Four Parts A–F**) states Foundational Rights that depend on strong, reproducible data handling, including info-sphere, audit, and comprehensibility duties. Examples include:

- **Article XVIII** (*Audit, Transparency, and Independent Verification*);
- **Article XX** (*Comprehensibility and Complexity Stewardship*); and
- **Article XXII** (*Info-Sphere Integrity*).

This Subcore implements those duties in the systems layer.

**Truthful publication:** Systems must preserve the practical ability to publish truthful information while maintaining safeguards for harm prevention, privacy, trust, and system integrity. Within its boundaries, a system must impose proportionate safeguards on publication where necessary to preserve trust, safety, and constitutional compliance, scaled to its class and potential impact.

<a id="privacy-owner-link"></a>
**Privacy:** This Subcore is also the systems-layer rulebook for the [**Def.C2** (*Privacy (Informational)* — peer-level cluster head)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc2-privacy-informational--peer-level-cluster-head) privacy cluster:
- [Privacy (Informational)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational)
- [Protected Internal-State Boundary](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc23-protected-internal-state-boundary)
- [Identity Data Protection](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc21-identity-data-protection)
- [Surveillance Boundary](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary)

It also carries out the collection, retention, and use disciplines in [Chapter Two §12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination). Those homes own meaning. Types, access defaults, and handling rules here carry them out and may not be read to narrow them. Each restricted or non-accessible type names its privacy homes in [§7 Data Classifications](#74-privacy-link).

Subcore 4-A and Subcores 4-B to 4-E carry four groups of rules:

#### 1.1 How Data Is Typed

This Subcore sets four core rules for assigning data types:

- **Data typing** — every material dataset is assigned one or more types defined in **[§7 Data Classifications](#7-data-classifications)** (**Type E**, **F**, **G**, **O**, **H**, **I**, **K**, **N**, **S**, **Y**, **W**, **U**, and **T**)
- **Most-restrictive rule** — where more than one type applies, the strongest applicable protections govern ([§3.2 When It Is Unclear](#32-when-it-is-unclear)), scaled to [Material Impact](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality)
- **Classification integrity** — type follows the **functional nature of the data** and the **effects it enables**, not format, origin, or pipeline stage; systems may not evade typing by fragmentation, re-labeling, or indirection ([§3 Determination of Classification](#3-determination-of-classification)–[§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification))
- **Class scaling** — higher-impact systems get stricter data rules. How strict depends on the system's class under **CS-8.305** (*System classification machinery*) and **Subcore 8-A** (*System Classification*)

#### 1.2 Who May See Each Type

Access defaults and public-baseline rules set who may see each type:

- **Default access posture** — each data type belongs to one of six **access-posture bands** defined in **[§4 Access-posture bands](#4-access-posture-bands)** and **[§7 Data Classifications](#7-data-classifications)** (*open / accessible by default*; *audit-accessible, not public*; *restricted by default*; *non-accessible by default*; *public by creator release*; *licensed or assigned*), plus type-specific disclosure, consent, and handling rules. Bands group shared defaults; they are **not** a ranked sensitivity score
- **Type O public-baseline (Class A/B/C)** — for high-impact systems and institutions, [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) must be released by default as **Type O** data defined in **[Subcore 4-C §5 Type O](subcore_04.030_data_types_open_and_audit.md#5-type-o-open-public-oversight-baseline-disclosure-data)**, with substitute and holding-back limits in [Subcore 4-B §6 Type O Baseline for Class A/B/C Systems and Institutions](subcore_04.020_data_governance_and_control.md#6-type-o-baseline-for-class-abc-systems-and-institutions)
- **Type O certification data (all classes)** ([Subcore 4-B §6 Type O Baseline for Class A/B/C Systems and Institutions](subcore_04.020_data_governance_and_control.md#6-type-o-baseline-for-class-abc-systems-and-institutions)): the published content of every System Certification Record and Institutional Certification Record is **Type O**, whatever the system class or institution class, under the same substitute and holding-back limits

#### 1.3 Sentients' Control over Their Own Data

Sentients keep control over their own identity, collection, deletion, and exit data:

- **Identity self-ownership** ([Subcore 4-B §7.1 Identity self-ownership and recoverability](subcore_04.020_data_governance_and_control.md#71-identity-self-ownership-and-recoverability); **Article VII** (*Self-Ownership*)): identity and attribution data remain under sentient control through revocation, rotation, correction, and recoverability
- **Collection notice and deletion** ([Subcore 4-B §7.3 Collection notice and deletion](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); **Article II-E** (*Data Handling and Network Dependency*)): every system that collects data about sentients must disclose what it collects, why, and how to delete it, and must honor deletion requests except on narrow, disclosed grounds
- **Continuity and exit** — for **Class A**, **Class B**, and **Class C** systems, sentients must be able to take their continuity-critical data with them when a service ends or changes hands, under:
  - [Subcore 4-B §7.2 Continuity-critical collection and exportability](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability)
  - **Article II-E** (*Data Handling and Network Dependency*)
  - **Article II-F** (*Continuity and Operator Shutdown*)

  The formats and interfaces used for that handoff must meet **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*)

#### 1.4 How Typed Data Is Governed

Cross-domain governance, separation, and record-keeping rules carry out the data types:

- **Access and governance:**
  - [§4 Access-posture bands](#4-access-posture-bands)
  - [Subcore 4-B §3 Proportional access and handling](subcore_04.020_data_governance_and_control.md#3-proportional-access-and-handling)
  - [Subcore 4-B §4 Cross-Domain Governance Principles](subcore_04.020_data_governance_and_control.md#4-cross-domain-governance-principles):
    - **Lifecycle, transparency, and handling:**
      - [Subcore 4-B §4.1 Reclassification and lifecycle governance](subcore_04.020_data_governance_and_control.md#41-reclassification-and-lifecycle-governance)
      - [Subcore 4-B §4.2 Transparency levels and audit access](subcore_04.020_data_governance_and_control.md#42-transparency-levels-and-audit-access)
      - [Subcore 4-B §4.3 Integrity of data handling and transformation](subcore_04.020_data_governance_and_control.md#43-integrity-of-data-handling-and-transformation)
    - **Attribution and classification integrity:**
      - [Subcore 4-B §4.4 Accountability and attribution in data use](subcore_04.020_data_governance_and_control.md#44-accountability-and-attribution-in-data-use)
      - [Subcore 4-B §4.5 Proportional attribution and retention](subcore_04.020_data_governance_and_control.md#45-proportional-attribution-and-retention)
      - **Typing integrity and anti-evasion:** these remain in [§3 Determination of Classification](#3-determination-of-classification)–[§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)
- **Separation and documentation:**
  - **Separation and attribution** ([Subcore 4-B §5 Data Separation and Attribution](subcore_04.020_data_governance_and_control.md#5-data-separation-and-attribution)): keep higher-sensitivity domains from leaking through linkage or inference, and preserve attributable action
  - **System Data Types Record** — for every system with **material impact**, operators must maintain a [System Data Types Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) stating types in scope, handling posture, and re-evaluation status.
    - **System Charter access:** The System Charter points to the current System Data Types Record or its public view under [Chapter Five §5.1 What a System Charter States](core_05.000_charters.md#51-what-a-system-charter-states).
    - **Audited information:** That System Data Types Record is **material audited information**: auditing processes require it, and System Data Types Record audits check it between and beside [System Alignment Certification](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) cycles ([§8 System Data Types Record Governance](z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance)).
    - **Certification bridge:** When System Alignment Certification runs, **[Subcore 8-B §4.4 Data Types and Handling Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation)** must produce or verify the System Data Types Record and include it in the [System Certification Record](z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) under **[Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents)**


### 2. Why Data Is Typed

*In plain terms: the same rules cannot fit a weather report and a medical record. Typing data says which protections each kind carries, so a system cannot treat sensitive data as if it were open.*

Data about sentients can protect them or be used against them, and the difference often depends on what kind of data it is and who can reach it. Without fixed types, a system can label sensitive data as routine, combine harmless pieces into a profile, or hold back information it must make public. The types and their access bands give every system the same starting point: what is open by default, what only audits may see, what is restricted, and what belongs to its creator.

**Grounded in:**

- Preamble:
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad): the legs this file carries:
    - [Participation](z_subcore_definitions/subcore_03.apex_participation_leg.md#participation): sentients control and can see data about themselves;
    - [Accountability](z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability): a system answers for how it handles each type of data;
    - [Oversight](z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight): the type sets which protections reviewers can verify;
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims): both aims, which this file serves:
    - [Flourishing](core_00.000_preamble.md#flourishing): sensitive data is protected, so sentients are not exposed;
    - [Continuity](core_00.000_preamble.md#continuity): data that keeps systems running stays available and sound;
- Chapter Two (*Values and Principles*) principles: [§12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination);
- Chapter Four Articles:
  - [Article II-E](core_04.000_rights_part_a.md#article-ii-e-data-handling-and-network-dependency) (*Data Handling and Network Dependency*);
  - [Article VII](core_04.010_rights_part_b.md#article-vii-self-ownership) (*Self-Ownership*);
  - [Article XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, Transparency, and Independent Verification*);
  - [Article XXII](core_04.030_rights_part_d.md#article-xxii-info-sphere-integrity) (*Info-Sphere Integrity*).

### 3. Determination of Classification

*In plain terms: type data by what it does and enables — not by format or pipeline stage. When unsure, protect more; weaken protection only with a documented justification; and do not dodge typing by rearranging the same outcome.*

#### 3.1 What Counts

Type the data by **what it is for** and **what it lets someone do** — not by file format, where it came from, or which step of a pipeline it sits in. The same rule applies when retyping data later.

#### 3.2 When It Is Unclear

<a id="most-restrictive-applicable-classification-governs"></a>
If more than one type could fit, the **most protective** applicable protections govern. Use the most protective type that still fits, scaled to [Material Impact](z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality).

Weaker protection is allowed only with a **justified, documented override** under **CJS-3.125 §12** (*burden-of-justification and constraint terms*). Systems must **not** selectively apply less restrictive classifications to enable access, processing, or disclosure that would otherwise be prohibited.

If pieces of data can be rebuilt, transformed, or combined into something more sensitive, treat them under that **more sensitive** type. This applies the [Chapter Two §14.1.2 Derived-Information Principle](core_02.030_constitutional_interpretation.md#1412-derived-information-principle).

#### 3.3 Same Outcome, Same Type

If two arrangements work the same way in practice, they get the same classification. Typing decisions and material changes must stay:

- **transparent** (**CJS-3.120 §10** (*disclosure sufficiency and observability terms*))
- **auditable** (**CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*))
- **open to challenge** (**CJS-3.125 §13** (*procedural integrity and adjudication terms*))

#### 3.4 Wrong Typing Is a Violation

Mislabeling data, arranging it to dodge the rules, or achieving the same harmful access through a different structure violates:

- **informational integrity** (**Article XXII** (*Info-Sphere Integrity*))
- **Article XVIII-A** (*Auditability and Observable Evidence*): auditability where evidence is implicated
- applicable rights under **Chapter Four, Articles VI through X**

### 4. Access-posture bands

*In plain terms: types share a default sharing style — open, audit-only, restricted, off-limits, public by the creator's choice, or licensed or assigned — so common rules can attach to that style. The letter codes are still not a least-to-most sensitive ranking.*

Each type belongs to one **access-posture band**; Type K belongs through its Public K and Private K subtypes, which occupy different bands. Bands define shared default access and restriction posture. They are **labels for shared defaults**, not a ranked list from “least sensitive” to “most sensitive.” Type-specific content and deltas are in **[§7 Data Classifications](#7-data-classifications)**.

| Band | Types | Shared default posture |
|---|---|---|
| **Open / accessible by default** | **Type O**, **Type E**, **Public K** | Strong presumption of openness or accessibility; hold-backs are narrow |
| **Audit-accessible, not public** | **Type G** | Fully auditable through structured or qualified audit access; not public by default; public face is [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) (**Type O**) |
| **Restricted by default** | **Type F**, **Type H**, **Type I**, **Private K**, **Type S**, **Type Y** | Access only for defined legitimate purposes, consent, or justified override as the type requires; **Type S** is also time-bound and review-bound; **Type Y** release, reuse, and retention follow the creator's direction |
| **Non-accessible by default** | **Type N** | Access only through explicit, informed, freely given consent or justified override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*) |
| **Public by creator release** | **Type W** | Open to view while the creator keeps it public; every other use needs the creator's consent; withdrawn or deleted on the creator's request |
| **Licensed or assigned** | **Type U**, **Type T** | Release scope and commercial use follow a recorded grant; uses the grant does not name need the consent of the creator (**Type U**) or rights-holder (**Type T**); the creator's reserved rights are never part of the grant |

#### 4.1 Band-level rules

The following subsections state the default rules for each access-posture band, plus privacy and precedence across bands.

##### 4.1.1 Open and Audit-Accessible Bands

These rules govern the two open and audit-accessible bands:

- **Open / accessible by default:** Presumptive accessibility or open release applies. Restrictions that withhold otherwise-accessible or disclosable material must satisfy [Subcore 4-B §4.2 Transparency levels and audit access](subcore_04.020_data_governance_and_control.md#42-transparency-levels-and-audit-access). For **Type E**, restriction is permitted only when disclosure would **itself** create material risk of enabling targeted or disproportionate harm, exploitation, or system compromise, unless a narrower type-specific rule applies.
- **Audit-accessible, not public:** Non-public status must **not** function as unreviewable secrecy. Structured or qualified audit access must remain functionally effective under:
  - **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*)
  - **CJS-3.115 §3** (*Audit process home*)
  - **CJS-3.110 §4** (*transparency levels and audit-access terms*)

  [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) is **Type O**, not a substitute satisfied by audit access alone.

##### 4.1.2 Restricted and Non-Accessible Bands

These rules govern the two restricted and non-accessible bands:

- **Restricted by default:** Collection, access, and use must stay limited to the justified purpose. Broader use requires consent, justified override, or another authority the applicable type states. **Type S** restrictions must remain time-bound and review-bound under [Subcore 4-B §4.2 Transparency levels and audit access](subcore_04.020_data_governance_and_control.md#42-transparency-levels-and-audit-access). Systems managing restricted-by-default data must **not**:
  - **expose** that data beyond what is necessary for its justified purpose
  - **create persistent tracking** across unrelated contexts **by default** — any cross-context aggregation or linkage requires explicit justification under [Chapter Two §7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline) and [Proportionality](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality), including demonstration that it does **not** materially undermine autonomy or create **coercive power asymmetries**
- **Non-accessible by default:** Maximum restriction. No access, inference, reconstruction, or exposure without consent or justified override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*).

##### 4.1.3 Creator Release and Commercial Grants

These rules govern the two creator-release and commercial-grant bands:

- **Public by creator release:** Openness exists only by the creator's choice and only for viewing. The creator's withdrawal or deletion request is **not** a restriction subject to [Subcore 4-B §4.2 Transparency levels and audit access](subcore_04.020_data_governance_and_control.md#42-transparency-levels-and-audit-access), and systems must carry it out under [Subcore 4-E §4 Type W: Works, Published](subcore_04.050_data_types_creative_works_and_grants.md#4-type-w-works-published).
- **Licensed or assigned:** Commercial use by a licensee or rights-holder is lawful only within a grant recorded and made under [Subcore 4-E §8 Commercial Grants](subcore_04.050_data_types_creative_works_and_grants.md#8-commercial-grants). A grant binds the creator for its term, but never reaches the creator's reserved rights, and never lets data other than eligible works be sold or licensed through these types.

##### 4.1.4 Privacy and Precedence across Bands

The privacy rules in [Chapter Two §12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination) apply most directly to data in the **restricted by default** and **non-accessible by default** bands. For information covered by those rules, systems must:

- collect and keep no more than is [necessary](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) for a constitutionally valid purpose
- keep the intrusion [proportionate](z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) to the constitutional interest served
- minimize collection, retention, and access to what that purpose needs
- obtain informed [consent](z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) or another constitutionally adequate authority where required

The band rules put these protections into practice. They do not replace the [privacy provisions](#74-privacy-link) named for each type.

Where more than one type applies, the **most-restrictive** applicable protections govern ([§3 Determination of Classification](#3-determination-of-classification)). Band membership does **not** displace **Type O** publication duties or **Type E** survival-coordination duties.

#### 4.2 Protective storage, transmission, and key custody

*In plain terms: restricted data stays encrypted wherever it is kept and while it travels between systems or components, is opened only inside the part of the system that needs it, and its keys go only to that part. The owner can still keep a plain copy of their own, and audit, export, and lawful-override routes keep working.*

Systems holding data in the **restricted by default** or **non-accessible by default** band must meet the storage, key-access, separation, and limit rules below.

##### 4.2.1 Storage and Transmission

Systems holding restricted or non-accessible data must:

- keep it **encrypted in storage**, including backups, caches, logs, swap, and crash dumps
- keep it **encrypted in transit** between systems or components

##### 4.2.2 Decryption and Key Access

Systems holding restricted or non-accessible data must:

- **decrypt it only** inside the process or component that needs it for the justified purpose, and hold plaintext in memory no longer than that purpose requires, with memory isolation or protection proportionate to system class under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*)
- **limit encryption keys** to the processes that need direct access to the data, enforced by the platform layer (operating system, hypervisor, runtime, or hardware) and kept separate from the data they protect

##### 4.2.3 Audit, Export, and Adopter Separation

Systems holding restricted or non-accessible data must:

- keep **audit, export, and lawful-override** paths working through logged, authorized use of keys, not through bypass or undisclosed key escrow
- keep **each adopter's own** encryption keys and data stack, so that across adopters keys are not shared with, escrowed with, or made reachable by another adopter or a federation, and data moves between adopters only as answers under [Chapter Thirteen §3.4 Gatekeeper Checks Across Adopters and Levels of Trust](core_13.000_final_effect_restoration_enforcement.md#34-gatekeeper-checks-across-adopters-and-levels-of-trust) or, at the joint level, by a transfer re-encrypted under a key plan agreed before the transfer

##### 4.2.4 Limits and Key Handling

These requirements have four limits:

- **Owner's own copy:** A system does not have to encrypt a copy that the data's owner chooses to keep in their own hands — the creator for **Type Y**, or the sentient the data is about for **Type I**, **Type N**, and their own **Private K** credentials or personal keys — as long as:
  - the choice is genuinely theirs under the [shared consent-integrity standard](#44-shared-consent-integrity), not nudged by defaults or pressure;
  - **Article IX-B** (*Experiential and Derived Data Rights*): it does not weaken anyone else's protections in the same data; and
  - **Type S** data (temporary safety, security, and restricted investigation material) has no owner exception; this limit applies to system or institutional security and investigation secrets, and does not override a sentient's right to keep their own **Private K** copy.
- **Keys are protected material:** Keys and other secret cryptographic material that protect this data are **Private K** under [Subcore 4-D §6 Type K: Key — Identity and Verification Data](subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data), governed by protective custody, rotation, revocation, and irreversible destruction rather than **Type S**'s temporary-secrecy and expiry-to-disclosure rules.
- **No lock-out:** Encryption, key rotation, and key loss must not defeat export under [Subcore 4-B §7.2 Continuity-critical collection and exportability](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) or access-control integrity under [Subcore 4-B §4.2 Transparency levels and audit access](subcore_04.020_data_governance_and_control.md#42-transparency-levels-and-audit-access).
- **Key destruction and deletion:** Destroying the only keys to encrypted data counts as deletion only when it is irreversible and no copy of the keys survives. **Article II-E** (*Data Handling and Network Dependency*) still applies: hiding data is not deletion.

#### 4.3 Shared anti-abuse limits
Across all types, systems must **not**:
- use data handling to enable **coercion, surveillance, or manipulation** (**Article VII-B** (*Self-Ownership of Mind*)), including consolidating power or control through data or identity dependency (**CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*))
- **restrict access** to participation, resources, or systems **without justified cause** (**CJS-3.125 §12** (*burden-of-justification and constraint terms*))

#### 4.4 Shared consent integrity
Where access, use, or disclosure depends on consent, systems must treat consent as:
- **explicit and informed**
- **Article VII-B** (*Self-Ownership of Mind*): freely given without coercion, manipulation, or deceptive framing
- specific to intended use and scope
- revocable where technically feasible

Systems must **not**:
- use **dark patterns**, such as buried terms or a pressured checkbox, to coerce, manipulate, or deceive a sentient into giving consent
- **infer consent from behavior**
- assume consent through participation in unrelated systems
- transfer or repurpose consented data without **explicit reauthorization**, except for historical use once the historical-access period begins as authorized and limited by [§4.6.4 Biography and historical use](#464-biography-and-historical-use)

#### 4.5 Security and intelligence use

Whenever a system uses data for security, intelligence, limiting who is eligible for something, or a secret investigation, it must keep a reviewable audit trail of how the data was used. That audit trail must show:
- **Models:** what role any models play
- **Authorization and scope:**
  - what authorizes the use
  - what data the operation was authorized to use, the limits of that authorization, and what data it actually used, so reviewers can compare the two
- **Safeguards:** measures for activities the Constitution protects
- **Data controls:** any required controls to minimize or isolate data, allow challenges, or delete data, under **Article XXVII-A** (*Security, Intelligence, and Covert-Power Limits*) or **CJS-3.125 §12** (*burden-of-justification and constraint terms*)

**Type H, Type I, and Type K anti-capture limits.** In addition to the band rules that apply to each type, systems managing **Type H**, **Type I**, or **Type K** data must **not**:
- **centralize** that data in a manner that creates systemic control or dependency
- use a security, intelligence, screening, or secret-investigation system to build any of the following (allowed only with a specific, written reason that an independent reviewer can check under **Article XXVII-A** (*Security, Intelligence, and Covert-Power Limits*) and the stricter rules in this section):
  - broad **watchlists**
  - ongoing **tracking across unrelated contexts**
  - hidden **profiles of someone's politics, groups, or beliefs**

#### 4.6 Onward transfer of Type I personal data

*In plain terms: information about you cannot be sold as a product or used to build a data-broker stock. You can direct its use and sharing. It can also be shared for care, services, oversight, or other purposes when the Constitution authorizes that use, with limits that follow the data.*

This rule covers all **Type I personal data** ([Subcore 4-D §5 Type I](subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data)):

- **What counts as personal data:** any information about an identified sentient, or about a sentient who can reasonably be identified from that information alone or by combining it with other reasonably available information.
- **No matter where it came from:** the rule still applies if the data was taken from public registries, directories, web scraping, or an earlier publication (see [§3 Determination of Classification](#3-determination-of-classification) and [§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)).
- **Removing a name is not enough:** using a pseudonym or stripping out a name does not end this protection as long as the sentient can still reasonably be re-identified.

##### 4.6.1 What a holder may not do

The following prohibitions apply:

- **No sale or trade:** No holder may sell, license, trade, or exchange Type I personal data for money, services, or any other value. [Subcore 4-E §8.1 What Can Be Granted](subcore_04.050_data_types_creative_works_and_grants.md#81-what-can-be-granted) already keeps it out of a commercial grant. This rule closes every other route to sale. Payment for an authorized service or a work is not itself a sale of personal data, and a grant over a work does not grant a separate right to extract, sell as data, or use the personal data inside it for an unrelated purpose.
- **No collecting to resell or broker:** No system may gather or hold Type I personal data in order to sell, license, or trade it, or to build a database or profile for data brokers or others to exploit:
  - **What is not brokerage:** grouping data about multiple sentients does not count as brokerage when it is necessary and authorized for care, a requested service, verification, research, an audit, or holding required official materials.
  - **Limits still follow the data:** even in those permitted cases, the data may be used only for that lawful purpose and keeps every protection that applies to it.
- **No transfer as an asset:** Type I personal data does not pass as a business asset — a merger, acquisition, reorganization, sale of a business, or insolvency sale does not by itself transfer it to the buyer or successor:
  - **What a successor may receive:** only what it needs to keep serving a sentient who chooses to stay (after notice and a fair chance to leave and have their data deleted, subject to applicable preservation duties), or what must be transferred to meet constitutional record-custody or evidence-preservation duties.
  - **Everything else:** information not needed for those purposes must be deleted or returned to the sentient, subject to applicable preservation duties.
  - **Every limit follows the data:** a successor or custodian receives the data under every limit that bound the previous holder, and may not sell it or use it for an unrelated purpose.

##### 4.6.2 Disclosure, consent, and sharing

The following rules govern disclosure, consent, and sharing:

- **Authorized uses:**
  - **Disclosure to serve the sentient:** Under this service route, a holder may disclose Type I personal data to another party only as far as needed to serve the sentient, at the sentient's direction or with consent that meets the [shared consent-integrity standard](#44-shared-consent-integrity), and for a purpose named when it is given. A courier receives the delivery address; a clinician may send necessary information to a laboratory or specialist for authorized care. A recipient:
    - uses only the information needed for the authorized purpose and keeps it only as long as that purpose or a binding preservation duty requires;
    - may pass it on only as needed for that same authorized purpose, with the required authority and safeguards, and must not use that route to evade this rule; and
    - may not sell it or use it to build a profile for brokerage or exploitation.
  - **Research and public health:** Use or disclosure for research or public health requires the sentient’s informed consent or other constitutionally adequate, documented authority, including the historical-use route in [§4.6.4 Biography and historical use](#464-biography-and-historical-use) where it applies, and remains limited to the authorized purpose, applicable safeguards, and oversight. This provision creates no other override. Type I data may not be sold or compiled for brokerage or exploitation under that authority.
  - **Verification, attribution, and oversight:**
    - **Covered uses** (each following its applicable constitutional authority and safeguards):
      - identity verification
      - required creator attribution
      - independent audit or a forum
      - custody of official information
    - **Limit:** none of these routes authorizes unrelated use, sale, or brokerage.
- **Consent and individual direction:**
  - **Consent does not waive the sale and compilation bars:**
    - **What consent can authorize:** disclosure to serve the sentient.
    - **What consent cannot authorize:** sale, trade, acquisition for resale, or compilation for brokerage or exploitation.
    - **Why:** consent given in a bundle, under pressure, or as the price of a service is how brokers are supplied, so it is not allowed.
  - **A sentient's own disclosure:** A sentient may share its own Type I personal data with a recipient it names, for a purpose it names. The sentient’s direction does not waive the prohibition on selling the data or compiling it for brokerage or exploitation. It may be paid for taking part in research or a panel under the disclosure terms above. The payment is for taking part and not for the data.
- **Aggregation and fraud signals:**
  - **Third-party data compilers are barred; sharing your own information is allowed:**
    - **What is barred:** a credit bureau, screening service, or similar party that holds records about sentients it does not serve, in order to report them to others, is practicing data brokerage.
    - **What a sentient may direct:** a sentient may send its own payment history, identity details, or other Type I personal data to a lender, landlord, employer, insurer, or other party it names, for the decision it names. That party may ask only for what the decision needs and handles the data under the disclosure terms above.
    - **Archives, researchers, and publishers:** an archive, researcher, or publisher is not a broker merely because it handles information for authorized biography or historical use under [§4.6.4 Biography and historical use](#464-biography-and-historical-use); it may not use that route for brokerage or exploitation.
  - **Fraud-signal sharing:** Holders may share an indicator of fraud or abuse with one another only where all of these hold:
    - **Indicator and use:**
      - the fraud or abuse rests on a verified violation finding — or, where urgent action is needed to stop ongoing fraud or abuse, on documented, independently reviewable evidence of that specific conduct — and the indicator is not a suspicion, score, or profile;
      - it is limited to what identifies the conduct, such as the account, device, or credential used, and carries no wider history or contact information about the sentient;
      - it is used only to stop that fraud or abuse;
    - **Review and access limits:**
      - the participants are named in a published arrangement that is open to independent review;
      - the sentient it concerns is told, may challenge it, and any wrong indicator must be removed;
      - it expires; and
      - it is never the only ground for denying Rights-Floor access, and access to the shared set is never sold.

##### 4.6.3 What the rule reaches

The rules below clarify what the Type I onward-transfer rule covers, what it leaves untouched, and where its reach ends:

- **No workaround:** Intermediaries, affiliates, subsidiaries, and data that has been de-identified but can be re-identified do not escape this rule ([§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification); the [Chapter Two §14.1.2 Derived-Information Principle](core_02.030_constitutional_interpretation.md#1412-derived-information-principle)).
- **Aggregates:** Statistics and counts are not Type I personal data where no sentient can reasonably be identified from them alone or with other reasonably available information. Data that can reasonably be re-identified remains Type I.
- **What it does not bar:** Disclosure to a forum, auditor, or authority under a justified, documented override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*), and the handling each type already allows for its own justified purpose. An override never authorizes sale or compilation for brokerage or exploitation.
- **Limits of this rule:**
  - **Who it binds:** adopters and the systems within their reach.
  - **What it cannot do:** it cannot recall data already released, and it cannot reach actors outside the adopters.
  - **Best practical protection:** keeping a public contact point (which may be listed) and separate private contact points given only to those the sentient chooses. Systems must support that practice under [Subcore 4-D §5 Public and private contact points](subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data).

##### 4.6.4 Biography and historical use

*In plain terms: you can tell a sentient’s story without asking permission for every ordinary fact. Private details stay protected. Once the historical-access period begins fifty years after a verified death, historical use has a wider route — likeness and other protections on the deceased’s material open up permanently, while Type N stays restricted and other sentients keep their protections.*

**Biography and bibliography.** A sentient may publish a good-faith biography or bibliography, including for payment, using non-intrusive information about an identified or reasonably identifiable sentient without that subject’s consent. Examples include a subject’s published works, public role, and observable accomplishments, where their use in context is not intrusive. Public availability alone does not make information non-intrusive. Apply **Article IX-A** (*Self-Ownership of Likeness and Reputation*) and **Article IX-C** (*Truthful Publication and High-Impact Publication Limits*) to likeness, accuracy, context, and the effect of publication.

- **Private or intrusive details:** Intimate medical details, private communications, precise private locations, and comparable information may be disclosed with the affected sentient’s informed consent or other constitutionally adequate authority, subject to every applicable protection. Consent to a biography does not by itself authorize an unrelated use.
- **Works and personal data:** A lawful biography or bibliography may be licensed, distributed, and sold as a work, including the personal information lawfully disclosed as part of that work. That permission does not authorize extracting or selling the information as a dataset, brokerage, or unrelated profiling. The no-sale and anti-brokerage rules in [§4.6.1 What a holder may not do](#461-what-a-holder-may-not-do) continue to apply to personal data as data.

**Historical use after death.** The historical-access period begins fifty years after a sentient’s death. Once it begins, information about that sentient may be used and disclosed for historical research, biography, or comparable historical purposes under this route. The information remains **Type I**; the passage of time does not require public release, deletion, or reclassification and does not authorize sale or brokerage of the data. Before the historical-access period begins, research remains possible with consent given before death or other constitutionally adequate authority and applicable safeguards.

- **Starting and checking the clock:** The fifty-year wait before the historical-access period begins runs from the date of death, established by reliable evidence and recorded by the custodian. Where death, its date, or continued existence is materially uncertain, the custodian must not presume the historical-access period has begun; use another applicable authority or seek a determination through the applicable forum. No particular document or biological substrate is required as the sole proof.
- **Earlier consent and posthumous restrictions:** Once the historical-access period begins, an earlier consent that limited information to a particular purpose does not by itself bar historical use under this route. An express restriction that the sentient made to apply after death must still be honored, along with the sentient’s other documented posthumous wishes. This route does not infer consent to any other use or override the protections of another sentient or **Type N**.
- **Sensitive information and review:**
  - **What to review before disclosing:** the purpose, the information needed, documented wishes, foreseeable harm, and feasible limits or redactions.
  - **Standard of review:** the review must be proportionate to the sensitivity and impact, documented, open to challenge, and capable of independent review.
  - **No censorship of inconvenient facts:** information must not be withheld merely because it is unfavorable or inconvenient.
- **Other protections and sentients:**
  - **Other sentients in the same document:** information about another sentient keeps that sentient’s own protections, including consent or other adequate authority where required.
  - **What stays restricted and what opens up:** **Type N** stays restricted even after the historical-access period begins. Likeness, protected-investigation holds on the deceased sentient’s own material, and other applicable protections on that sentient’s material open up permanently for historical use once the historical-access period begins, subject to the review, no-sale, and posthumous-wish rules above.
  - **Posthumous wishes and duties:** honor documented posthumous wishes and applicable posthumous duties under **CI-4.230** (*End-of-life continuity, memorial dignity, and posthumous-data stewardship*) and **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*).

### 5. Temporal, Systemic, and Dependency Scope of Rights

*In plain terms: protections cover delayed, stacked, and indirect harm too — including harm passed through other systems. You cannot push risk onto other sentients, times, or systems to dodge the rules.*

Data-handling protections under this Subcore apply not only to immediate and direct system effects. They also apply to delayed, cumulative, and indirect impacts arising through system interactions and dependency chains.

Where systems create or contribute to material risk to sentients, including through transitive dependencies, those risks fall within the scope of these protections.

- Systems must **not** externalize risk or harm across time, populations, or system boundaries. That prohibition includes layered or indirect dependencies.
- Those dependencies must not bypass, defer, or dilute the protections and constraints established in Sentient Constitution Chapters Two through Four.

### 6. Anti-Circumvention and Integrity of Classification

*In plain terms: you may not break, relabel, split, outsource, or pipeline data just to escape its type — and you may not use typing itself to block participation, hide risk, or shut down audit. Keep the strongest applicable protections, and document any de-anonymization.*

Data classification under this Subcore is binding across all systems, processes, and transformations.

#### 6.1 Classification and Transformation

No system may:

- **shift** data between classifications without maintaining the protections required by the **most restrictive applicable** classification
- **fragment, transform, aggregate, or re-label** data to avoid classification while preserving equivalent functional access or effect

#### 6.2 Pipelines and Indirect Action

No system may:

- **structure** data pipelines, processing stages, or system boundaries to bypass applicable classification requirements
- **distribute** processing across multiple systems, stages, agents, or time-separated operations to achieve outcomes that would be prohibited if performed within a single system
- **rely** on intermediate systems, agents, or third parties to perform actions that would be prohibited if performed directly

#### 6.3 De-Anonymization and Commercial Grants

No system may:

- **de-anonymize** anonymized data except under **CJS-3.125 §12** (*burden-of-justification and constraint terms*), with such actions **fully documented and auditable**
- **license, assign, or place under any commercial grant** data that is not a work eligible under [Subcore 4-E §8.1 What Can Be Granted](subcore_04.050_data_types_creative_works_and_grants.md#81-what-can-be-granted), or use a grant to escape the audit, accessibility, or disclosure duties of any type

#### 6.4 Misuse of Classification and Type O

No system may:

- **use** classification to **evade** constitutional requirements, **justify unnecessary** restriction of participation or access, **conceal** systemic risk or harm, or **create artificial barriers** to audit, verification, or accountability
- **treat** restricted source data (including **Type F**, **Type H**, **Type I**, **Private K**, **Type N**, **Type S**, **Type Y**, **Type U**, or **Type T**) as reclassified to **Type O** merely because a system is Class A/B/C or merely by copying that data, without meeting the substitute, reclassification, or release requirements in [Subcore 4-B §6 Type O Baseline for Class A/B/C Systems and Institutions](subcore_04.020_data_governance_and_control.md#6-type-o-baseline-for-class-abc-systems-and-institutions) and [§7 Data Classifications](#7-data-classifications)

---

### 7. Data Classifications

*In plain terms: the letter codes are domain labels, not a ranked sensitivity scale. Types share access-posture bands so common rules can attach to the sharing style. When more than one type fits, the stronger protections win.*

These type letters name different kinds of data and how they are usually shared — not a ranked list from “least sensitive” to “most sensitive.” The letters are labels, not a score order. Each type carries its own protections, which do not rise or fall just because of where it sits in this list. When more than one type could apply, use the strongest applicable protections.

**Access-posture bands.** Types are grouped by **default access posture** so shared band rules in [§4 Access-posture bands](#4-access-posture-bands) apply once. Band order below is for reading clarity only — **not** a sensitivity ranking.

<a id="71-open-and-audit-accessible-bands"></a>
#### 7.1 Open and Audit-Accessible Bands

Open / accessible by default types carry a strong presumption of openness or accessibility with narrow hold-backs ([§4 Access-posture bands](#4-access-posture-bands)):

- **Type O** — Open public oversight baseline disclosure data: [Public Oversight Baseline Disclosure](z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) for oversight and contestability, including lawful substitutes where Type G, Type E, or other source stays non-public or non-baseline; open by default (strong presumption).
- **Type E** — Environmental, emergency, and survival-coordination data: environment, infrastructure, emergency, and other content streams needed to stay safe and coordinate harm prevention; accessible by default (strong presumption); published Public Oversight Baseline Disclosure artifacts drawn from it are Type O.
- **Public K** — identity and verification information authorized or required to be public; accessible for its authorized identification or verification purpose, subject to overlapping protections.

Audit-accessible, not public types are fully auditable but not public by default; their public face is Type O ([§4 Access-posture bands](#4-access-posture-bands)):

- **Type G** — Governance and operational source data: sensitive records of how systems are run, decided, risked, and challenged; fully auditable through structured or qualified audit access, but not public by default.

<a id="72-restricted-by-default-band"></a>
#### 7.2 Restricted by Default Band

Restricted by default types carry purpose-limited access, with consent or justified override as each type requires ([§4 Access-posture bands](#4-access-posture-bands)):

- **Business, history, and identity:**
  - **Type F** — Confidential Business and Functional Information: internal business or functional information with a justified need for restricted access; subject to audit, disclosure, and the protections of every applicable type.
  - **Type H** — Non-personal system and operational history: non-personal records of events, operations, transactions, and dependencies; restricted by default.
  - **Type I** — Personal data: information about an identified or reasonably identifiable sentient, including identity, health, financial, and activity information; restricted by default.
  - **Private K** — private identity, authentication, and cryptographic keys and credentials not authorized or required to be public; restricted by default, including when public status is uncertain; retired by rotation, revocation, or destruction, never by expiry-to-disclosure.
- **Security and creators’ works:**
  - **Type S** — Safety, security, and restricted investigation data: temporary exploit-, investigation-, or compromise-sensitive material; restricted by default, time-bound, and review-bound.
  - **Type Y** — Yours: writing, media, code, designs, and other works a sentient creates or provides, while private or shared; restricted by default, with release, reuse, and retention under the creator's direction.

<a id="73-creator-release-commercial-grants-and-non-accessible-bands"></a>
#### 7.3 Creator Release, Commercial Grants, and Non-Accessible Bands

Public by creator release types are open to all by the creator's choice and withdrawable by the creator:

- **Type W** — Works, published: Type Y works the creator has released publicly; openly accessible while the creator keeps them public, still under the creator's control, and deleted on the creator's request.

Licensed or assigned types cover commercial use by another party under a recorded grant, while the creator keeps reserved rights ([§4 Access-posture bands](#4-access-posture-bands)):

- **Type U** — Use-licensed: Type Y or Type W works the creator has licensed to one named party for commercial use, for a fixed term; the license cannot be passed on, and the work returns to the creator when it ends.
- **Type T** — Transferred: works whose commercial rights the creator has assigned to a rights-holder, who may transfer them onward. The rights end with the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*). They may be reclaimed by the creator if the work is shelved under [Subcore 4-E §7.1 Type T Access and Handling Duties](subcore_04.050_data_types_creative_works_and_grants.md#71-type-t-access-and-handling-duties).

**Shared works** made of more than one contributor's **Type Y** or **Type W** data are governed by [Subcore 4-E §5 Shared Works](subcore_04.050_data_types_creative_works_and_grants.md#5-shared-works). **Commercial grants** of either kind are governed by [Subcore 4-E §8 Commercial Grants](subcore_04.050_data_types_creative_works_and_grants.md#8-commercial-grants).

Non-accessible by default types allow access only on consent or justified override ([§4 Access-posture bands](#4-access-posture-bands)):

- **Type N** — Neurocognitive and internal data: thoughts, feelings, and other inner states, including reconstructions or inferences of them; non-accessible by default.

<a id="74-privacy-link"></a>
#### 7.4 Privacy Link

The restricted and non-accessible bands carry out the [**Def.C2** (*Privacy (Informational)* — peer-level cluster head)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc2-privacy-informational--peer-level-cluster-head) privacy cluster at the systems layer. **Type H**, **Type I**, **Type K**, **Type N**, **Type S**, and **Type Y** each name their **privacy homes** in [Subcore 4-D Restricted and Non-Accessible Data Types](subcore_04.040_data_types_restricted_and_non_accessible.md#subcore-4-d-restricted-and-non-accessible-data-types-f-h-i-k-n-s) and [Subcore 4-E Creative Works and Commercial Grants](subcore_04.050_data_types_creative_works_and_grants.md#subcore-4-e-creative-works-and-commercial-grants-y-w-u-t). Those definitions and Articles own meaning. The type rules implement them and may not be read to narrow them.

Open and audit-accessible types do not switch privacy off. Personal or relational content inside **Type E**, **Type G**, or **Type O** material is typed **I** where it concerns an identified or reasonably identifiable sentient, non-personal system history is typed **H**, and internal-state content is typed **N**, under [§3 Determination of Classification](#3-determination-of-classification) and handled under the more protective type. [Privacy (Informational)](z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) maps each privacy category to its type.


---

**Previous file:** [core_04.060_rights_part_g.md](core_04.060_rights_part_g.md)

**Next file:** [subcore_04.020_data_governance_and_control.md](subcore_04.020_data_governance_and_control.md)
