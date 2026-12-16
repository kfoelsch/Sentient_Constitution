<a id="subcore-4-a-data-types"></a>
# SUBCORE 4-A: DATA TYPES
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](definitions/corpus_and_authority.md#subcore) file attached to [Chapter Four](core_04.000_rights_part_a.md#chapter-four-foundational-rights), with the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. It is **Subcore 4-A**. Until 2026-11-20 its text was implementation text in the systems corpus: §1 and §§3–8 were sections 1 to 7 of CS-4.305 (*Information types and handling*), §9 was its sections 1.1 to 1.3, and §10 was section 9 of CS-4.310 (*Data Classifications*). §2 was added on 2026-11-20.
>
> **Upstream:** [Chapter Four](core_04.000_rights_part_a.md#chapter-four-foundational-rights), the chapter this file is attached to.
> **Downstream:** [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md) (*Information types and handling*: the System Data Types Record and its governance).

</details>

<br>

Subcore 4-A is the constitutional owner of **data types**: how data is typed, the rule that the most restrictive applicable type governs, anti-circumvention, the access-posture bands, cross-domain governance, separation and attribution, the Type O public baseline, and the data types themselves (**Type E**, **F**, **G**, **O**, **H**, **I**, **K**, **N**, **S**, **Y**, **W**, **U**, and **T**). The procedures for recording, disclosing, auditing, and challenging a system's data types stay in the systems corpus.

---

### 1. Purpose, Role, and Scope

*In plain terms: this is where the Constitution says what kinds of data there are and how each kind must be handled, so that the Chapter Four Rights Floors rest on trustworthy data. Every material dataset gets a type, and the type sets who may see it and how it must be protected. This Subcore also sets rules for access, integrity, identity self-ownership, and Class A/B/C continuity. Systems must stay able to publish the truth, with safeguards that grow stronger as impact grows.*

**Sentient Constitution Chapter Four** (Articles **I**–**XXXIII**, presented in **Chapter Four Parts A–F**) states Foundational Rights that depend on strong, reproducible data handling, including info-sphere, audit, and comprehensibility duties. Examples include:

- **Article XVIII** (*Audit, Transparency, and Independent Verification*);
- **Article XX** (*Comprehensibility and Complexity Stewardship*); and
- **Article XXII** (*Info-Sphere Integrity*).

This Subcore implements those duties in the systems layer.

**Truthful publication:** Systems must preserve the practical ability to publish truthful information while maintaining safeguards for harm prevention, privacy, trust, and system integrity. Within its boundaries, a system must impose proportionate safeguards on publication where necessary to preserve trust, safety, and constitutional compliance, scaled to its class and potential impact.

<a id="privacy-owner-link"></a>
**Privacy:** This Subcore is also the systems-layer rulebook for the [**Def.C2** (*Privacy (Informational)* — peer-level cluster head)](definitions/privacy_and_information.md#defc2-privacy-informational--peer-level-cluster-head) privacy cluster:
- [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational)
- [Protected Internal-State Boundary](definitions/privacy_and_information.md#defc23-protected-internal-state-boundary)
- [Identity Data Protection](definitions/privacy_and_information.md#defc21-identity-data-protection)
- [Surveillance Boundary](definitions/privacy_and_information.md#defc24-surveillance-boundary)

It also carries out the collection, retention, and use disciplines in [Chapter Two §12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination). Those homes own meaning. Types, access defaults, and handling rules here carry them out and may not be read to narrow them. Each restricted or non-accessible type names its privacy homes in [§12 Data Classifications](#privacy-link).

This Subcore implements four groups of rules:

#### 1.1 How Data Is Typed

This Subcore sets four core rules for assigning data types:

- **Data typing** — every material dataset is assigned one or more types defined in **[§12 Data Classifications](#12-data-classifications)** (**Type E**, **F**, **G**, **O**, **H**, **I**, **K**, **N**, **S**, **Y**, **W**, **U**, and **T**)
- **Most-restrictive rule** — where more than one type applies, the strongest applicable protections govern ([§3.2 When It Is Unclear](#32-when-it-is-unclear)), scaled to [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality)
- **Classification integrity** — type follows the **functional nature of the data** and the **effects it enables**, not format, origin, or pipeline stage; systems may not evade typing by fragmentation, re-labeling, or indirection ([§3 Determination of Classification](#3-determination-of-classification)–[§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification))
- **Class scaling** — higher-impact systems get stricter data rules. How strict depends on the system's class under **CS-8.305** (*System classification machinery*) and **Subcore 8-A** (*System Classification*)

#### 1.2 Who May See Each Type

Access defaults and public-baseline rules set who may see each type:

- **Default access posture** — each data type belongs to one of six **access-posture bands** defined in **[§4 Access-posture bands](#4-access-posture-bands)** and **[§12 Data Classifications](#12-data-classifications)** (*open / accessible by default*; *audit-accessible, not public*; *restricted by default*; *non-accessible by default*; *public by creator release*; *licensed or assigned*), plus type-specific disclosure, consent, and handling rules. Bands group shared defaults; they are **not** a ranked sensitivity score
- **Type O public-baseline (Class A/B/C)** — for high-impact systems and institutions, [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) must be released by default as **Type O** data defined in **[§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data)**, with substitute and holding-back limits in [§10 Type O Baseline for Class A/B/C Systems and Institutions](#10-type-o-baseline-for-class-abc-systems-and-institutions)
- **Type O certification data (all classes)** — the published content of every System Certification Record and Institutional Certification Record is **Type O**, whatever the system class or institution class, under the same substitute and holding-back limits ([§10 Type O Baseline for Class A/B/C Systems and Institutions](#10-type-o-baseline-for-class-abc-systems-and-institutions))

#### 1.3 Sentients' Control over Their Own Data

Sentients keep control over their own identity, collection, deletion, and exit data:

- **Identity self-ownership** — identity and attribution data remain under sentient control through revocation, rotation, correction, and recoverability ([§11.1 Identity self-ownership and recoverability](#111-identity-self-ownership-and-recoverability); **Article VII** (*Self-Ownership*))
- **Collection notice and deletion** — every system that collects data about sentients must disclose what it collects, why, and how to delete it, and must honor deletion requests except on narrow, disclosed grounds ([§11.3 Collection notice and deletion](#113-collection-notice-and-deletion); **Article II-E** (*Data Handling and Network Dependency*))
- **Continuity and exit** — for **Class A**, **Class B**, and **Class C** systems, sentients must be able to take their continuity-critical data with them when a service ends or changes hands, under:
  - [§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability)
  - **Article II-E** (*Data Handling and Network Dependency*)
  - **Article II-F** (*Continuity and Operator Shutdown*)

  The formats and interfaces used for that handoff must meet **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*)

#### 1.4 How Typed Data Is Governed

Cross-domain governance, separation, and record-keeping rules carry out the data types:

- **Access and governance:**
  - [§4 Access-posture bands](#4-access-posture-bands)
  - [§7 Proportional access and handling](#7-proportional-access-and-handling)
  - [§8 Cross-Domain Governance Principles](#8-cross-domain-governance-principles):
    - **Lifecycle, transparency, and handling:**
      - [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance)
      - [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access)
      - [§8.3 Integrity of data handling and transformation](#83-integrity-of-data-handling-and-transformation)
    - **Attribution and classification integrity:**
      - [§8.4 Accountability and attribution in data use](#84-accountability-and-attribution-in-data-use)
      - [§8.5 Proportional attribution and retention](#85-proportional-attribution-and-retention)
      - **Typing integrity and anti-evasion:** these remain in [§3 Determination of Classification](#3-determination-of-classification)–[§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)
- **Separation and documentation:**
  - **Separation and attribution** — keep higher-sensitivity domains from leaking through linkage or inference, and preserve attributable action ([§9 Data Separation and Attribution](#9-data-separation-and-attribution))
  - **System Data Types Record** — for every system with **material impact**, operators must maintain a [System Data Types Record](definitions/system_certification.md#defc-s84-system-data-types-record) stating types in scope, handling posture, and re-evaluation status.
    - **System Charter access:** The System Charter points to the current System Data Types Record or its public view under [Chapter Five §5.1 What a System Charter States](core_05.000_charters.md#51-what-a-system-charter-states).
    - **Audited information:** That System Data Types Record is **material audited information**: auditing processes require it, and System Data Types Record audits check it between and beside [System Alignment Certification](definitions/system_certification.md#defc-s81-system-alignment-certification) cycles ([§8 System Data Types Record Governance](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance)).
    - **Certification bridge:** When System Alignment Certification runs, **[Subcore 8-B §4.4 Data Types and Handling Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation)** must produce or verify the System Data Types Record and include it in the [System Certification Record](definitions/system_certification.md#defc-s82-system-certification-record) under **[Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents)**


### 2. Why Data Is Typed

*In plain terms: the same rules cannot fit a weather report and a medical record. Typing data says which protections each kind carries, so a system cannot treat sensitive data as if it were open.*

Data about sentients can protect them or be used against them, and the difference often depends on what kind of data it is and who can reach it. Without fixed types, a system can label sensitive data as routine, combine harmless pieces into a profile, or hold back public information it owes. The types and their access bands give every system the same starting point: what is open by default, what only audits may see, what is restricted, and what belongs to its creator.

**Grounded in:**

- Preamble:
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad): the legs this file carries:
    - [Participation](definitions/apex_participation_leg.md#participation): sentients control and can see data about themselves;
    - [Accountability](definitions/apex_accountability_leg.md#accountability): a system answers for how it handles each type of data;
    - [Oversight](definitions/apex_oversight_leg.md#oversight): the type sets which protections reviewers can verify;
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims): both aims, which this file serves:
    - [Flourishing](core_00.000_preamble.md#flourishing): sensitive data is protected, so sentients are not exposed;
    - [Continuity](core_00.000_preamble.md#continuity): data that keeps systems running stays available and sound;
- Chapter Two principles: [§12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination);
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
If more than one type could fit, the **most protective** applicable protections govern. Use the most protective type that still fits, scaled to [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality).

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
- auditability where evidence is implicated (**Article XVIII-A** (*Auditability and Observable Evidence*))
- applicable rights under **Chapter Four, Articles VI through X**

### 4. Access-posture bands

*In plain terms: types share a default sharing style — open, audit-only, restricted, off-limits, public by the creator's choice, or licensed or assigned — so common rules can attach to that style. The letter codes are still not a least-to-most sensitive ranking.*

Each type belongs to one **access-posture band**; Type K belongs through its Public K and Private K subtypes, which occupy different bands. Bands define shared default access and restriction posture. They are **labels for shared defaults**, not a ranked list from “least sensitive” to “most sensitive.” Type-specific content and deltas are in **[§12 Data Classifications](#12-data-classifications)**.

| Band | Types | Shared default posture |
|---|---|---|
| **Open / accessible by default** | **Type O**, **Type E**, **Public K** | Strong presumption of openness or accessibility; hold-backs are narrow |
| **Audit-accessible, not public** | **Type G** | Fully auditable through structured or qualified audit access; not public by default; public face is [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) (**Type O**) |
| **Restricted by default** | **Type F**, **Type H**, **Type I**, **Private K**, **Type S**, **Type Y** | Access only for defined legitimate purposes, consent, or justified override as the type requires; **Type S** is also time-bound and review-bound; **Type Y** release, reuse, and retention follow the creator's direction |
| **Non-accessible by default** | **Type N** | Access only through explicit, informed, freely given consent or justified override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*) |
| **Public by creator release** | **Type W** | Open to view while the creator keeps it public; every other use needs the creator's consent; withdrawn or deleted on the creator's request |
| **Licensed or assigned** | **Type U**, **Type T** | Release scope and commercial use follow a recorded grant; uses the grant does not name need the consent of the creator (**Type U**) or rights-holder (**Type T**); the creator's reserved rights are never part of the grant |

#### 4.1 Band-level rules

The following subsections state the default rules for each access-posture band, plus privacy and precedence across bands.

##### 4.1.1 Open and Audit-Accessible Bands

These rules govern the two open and audit-accessible bands:

- **Open / accessible by default:** Presumptive accessibility or open release applies. Restrictions that withhold otherwise-accessible or disclosable material must satisfy [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access). For **Type E**, restriction is permitted only when disclosure would **itself** create material risk of enabling targeted or disproportionate harm, exploitation, or system compromise, unless a narrower type-specific rule applies.
- **Audit-accessible, not public:** Non-public status must **not** function as unreviewable secrecy. Structured or qualified audit access must remain functionally effective under:
  - **CJS-3.110 §3** (*Oversight: Auditability and Reconstructability Terms (Annex)*)
  - **CJS-3.115 §3** (*Audit process home*)
  - **CJS-3.110 §4** (*transparency levels and audit-access terms*)

  [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) is **Type O**, not a substitute satisfied by audit access alone.

##### 4.1.2 Restricted and Non-Accessible Bands

These rules govern the two restricted and non-accessible bands:

- **Restricted by default:** Collection, access, and use must stay limited to the justified purpose. Broader use requires consent, justified override, or another authority the applicable type states. **Type S** restrictions must remain time-bound and review-bound under [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access). Systems managing restricted-by-default data must **not**:
  - **expose** that data beyond what is necessary for its justified purpose
  - **create persistent tracking** across unrelated contexts **by default** — any cross-context aggregation or linkage requires explicit justification under [Chapter Two §7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality), including demonstration that it does **not** materially undermine autonomy or create **coercive power asymmetries**
- **Non-accessible by default:** Maximum restriction. No access, inference, reconstruction, or exposure without consent or justified override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*).

##### 4.1.3 Creator Release and Commercial Grants

These rules govern the two creator-release and commercial-grant bands:

- **Public by creator release:** Openness exists only by the creator's choice and only for viewing. The creator's withdrawal or deletion request is **not** a restriction subject to [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access), and systems must carry it out under [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*).
- **Licensed or assigned:** Commercial use by a licensee or rights-holder is lawful only within a grant recorded and made under [§12.15](#1215-commercial-grants) (*Commercial Grants*). A grant binds the creator for its term, but never reaches the creator's reserved rights, and never lets data other than eligible works be sold or licensed through these types.

##### 4.1.4 Privacy and Precedence across Bands

The privacy rules in [Chapter Two §12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination) apply most directly to data in the **restricted by default** and **non-accessible by default** bands. For information covered by those rules, systems must:

- collect and keep no more than is [necessary](definitions/harm_and_proportionality.md#defa-i6-necessity) for a constitutionally valid purpose
- keep the intrusion [proportionate](definitions/harm_and_proportionality.md#defa-i7-proportionality) to the constitutional interest served
- minimize collection, retention, and access to what that purpose needs
- obtain informed [consent](definitions/agency_consent_expression.md#defp-s12-consent) or another constitutionally adequate authority where required

The band rules put these protections into practice. They do not replace the [privacy provisions](#privacy-link) named for each type.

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

- **Owner's own copy:** A system does not have to encrypt a copy that the data's owner chooses to keep in their own hands — the creator for **Type Y**, or the sentient the data is about for **Type I**, **Type N**, and their own **Private K** credentials — as long as:
  - the choice is genuinely theirs under the [shared consent-integrity standard](#44-shared-consent-integrity), not nudged by defaults or pressure;
  - it does not weaken anyone else's protections in the same data (**Article IX-B** (*Experiential and Derived Data Rights*)); and
  - **Type S** data (safety, security, and restricted investigations) has no owner exception.
- **Keys are protected material:** Keys and other cryptographic material that protect this data are handled as **Type S** under [§12.9](#129-type-s-safety-security-and-restricted-investigation-data) (*Type S: Safety, Security, and Restricted Investigation Data*) where that entry applies.
- **No lock-out:** Encryption, key rotation, and key loss must not defeat export under [§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability) or access-control integrity under [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access).
- **Key destruction and deletion:** Destroying the only keys to encrypted data counts as deletion only when it is irreversible and no copy of the keys survives. **Article II-E** (*Data Handling and Network Dependency*) still applies: hiding data is not deletion.

#### 4.3 Shared anti-abuse limits
Across all types, systems must **not**:
- use data handling to enable **coercion, surveillance, or manipulation** (**Article VII-B** (*Self-Ownership of Mind*)), including consolidating power or control through data or identity dependency (**CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*))
- **restrict access** to participation, resources, or systems **without justified cause** (**CJS-3.125 §12** (*burden-of-justification and constraint terms*))

#### 4.4 Shared consent integrity
Where access, use, or disclosure depends on consent, systems must treat consent as:
- **explicit and informed**
- freely given without coercion, manipulation, or deceptive framing (**Article VII-B** (*Self-Ownership of Mind*))
- specific to intended use and scope
- revocable where technically feasible

Systems must **not**:
- use **dark patterns**, such as buried terms or a pressured checkbox, to coerce, manipulate, or deceive a sentient into giving consent
- **infer consent from behavior**
- assume consent through participation in unrelated systems
- transfer or repurpose consented data without **explicit reauthorization**, except for historical use after the historical-access period as authorized and limited by [§4.6.4 Biography and historical use](#464-biography-and-historical-use)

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
- use a security, intelligence, screening, or secret-investigation system to build any of the following, unless there is a specific, documented justification that an independent reviewer can check under **Article XXVII-A** (*Security, Intelligence, and Covert-Power Limits*) and the stricter protections in this section:
  - generalized **watchlisting**
  - persistent **cross-context tracking**
  - hidden **political, associational, or belief-linked profiling**

#### 4.6 Onward transfer of Type I personal data

*In plain terms: information about you cannot be sold as a product or used to build a data-broker stock. You can direct its use and sharing. It can also be shared for care, services, oversight, or other purposes when the Constitution authorizes that use, with limits that follow the data.*

This rule covers all **Type I personal data** ([§12.6 Type I](#126-type-i-personal-data)):

- **What counts as personal data:** any information about an identified sentient, or about a sentient who can reasonably be identified from that information alone or by combining it with other reasonably available information.
- **No matter where it came from:** the rule still applies if the data was taken from public registries, directories, web scraping, or an earlier publication (see [§3 Determination of Classification](#3-determination-of-classification) and [§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)).
- **Removing a name is not enough:** using a pseudonym or stripping out a name does not end this protection as long as the sentient can still reasonably be re-identified.

##### 4.6.1 What a holder may not do

The following prohibitions apply:

- **No sale or trade:** No holder may sell, license, trade, or exchange Type I personal data for money, services, or any other value. [§12.15.1 What Can Be Granted](#12151-what-can-be-granted) already keeps it out of a commercial grant. This rule closes every other route to sale. Payment for an authorized service or a work is not itself a sale of personal data, and a grant over a work does not grant a separate right to extract, sell as data, or use the personal data inside it for an unrelated purpose.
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
  - **Verification, attribution, and oversight:** Necessary handling for identity verification, required creator attribution, independent audit, a forum, or the custody of official information follows its applicable constitutional authority and safeguards. It does not authorize unrelated use, sale, or brokerage.
- **Consent and individual direction:**
  - **Consent does not waive the sale and compilation bars:** Consent can authorize disclosure to serve the sentient. It cannot authorize sale, trade, acquisition for resale, or compilation for brokerage or exploitation. Consent given in a bundle, under pressure, or as the price of a service is how brokers are supplied.
  - **A sentient's own disclosure:** A sentient may share its own Type I personal data with a recipient it names, for a purpose it names. The sentient’s direction does not waive the prohibition on selling the data or compiling it for brokerage or exploitation. It may be paid for taking part in research or a panel under the disclosure terms above. The payment is for taking part and not for the data.
- **Aggregation and fraud signals:**
  - **Standing aggregators are barred, a sentient's own data is not:** A credit bureau, screening service, or similar party that holds records about sentients it does not serve, in order to report them to others, is practicing data brokerage. A sentient may direct its own payment history, identity details, or other Type I personal data to a lender, landlord, employer, insurer, or other party it names, for the decision it names. That party may ask only for what the decision needs and handles the data under the disclosure terms above. An archive, researcher, or publisher is not a broker merely because it handles information for authorized biography or historical use under [§4.6.4 Biography and historical use](#464-biography-and-historical-use); it may not use that route for brokerage or exploitation.
  - **Fraud-signal sharing:** Holders may share an indicator of fraud or abuse with one another only where all of these hold:
    - **Indicator and use:**
      - the fraud or abuse has been confirmed, and the indicator is not a suspicion, score, or profile;
      - it is limited to what identifies the conduct, such as the account, device, or credential used, and carries no wider history or contact information about the sentient;
      - it is used only to stop that fraud or abuse;
    - **Review and access limits:**
      - the participants are named in a published arrangement that is open to independent review;
      - the sentient it concerns is told, may contest it, and has a wrong indicator removed;
      - it expires; and
      - it is never the only ground for denying Rights-Floor access, and access to the shared set is never sold.

##### 4.6.3 What the rule reaches

The following rules set what this rule reaches:

- **No workaround:** Intermediaries, affiliates, subsidiaries, and data that has been de-identified but can be re-identified do not escape this rule ([§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification); the [Chapter Two §14.1.2 Derived-Information Principle](core_02.030_constitutional_interpretation.md#1412-derived-information-principle)).
- **Aggregates:** Statistics and counts are not Type I personal data where no sentient can reasonably be identified from them alone or with other reasonably available information. Data that can reasonably be re-identified remains Type I.
- **What it does not bar:** Disclosure to a forum, auditor, or authority under a justified, documented override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*), and the handling each type already allows for its own justified purpose. An override never authorizes sale or compilation for brokerage or exploitation.
- **Limits of this rule:** It binds adopters and the systems within their reach. It cannot recall data already released, and it cannot reach actors outside the adopters. The most dependable protection is a sentient's own practice of keeping a public contact point, which may be listed, and separate private contact points given only to those it chooses. Systems must support that practice under [§12.6](#126-type-i-personal-data) (*Public and private contact points*).

##### 4.6.4 Biography and historical use

*In plain terms: you can tell a sentient’s story without asking permission for every ordinary fact. Private details stay protected. After the historical-access period following a verified death, historical use has a wider route, but other sentients and sensitive information still need protection.*

**Biography and bibliography.** A sentient may publish a good-faith biography or bibliography, including for payment, using non-intrusive information about an identified or reasonably identifiable sentient without that subject’s consent. Examples include a subject’s published works, public role, and observable accomplishments, where their use in context is not intrusive. Public availability alone does not make information non-intrusive. Apply **Article IX-A** (*Self-Ownership of Likeness and Reputation*) and **Article IX-C** (*Truthful Publication and High-Impact Publication Limits*) to likeness, accuracy, context, and the effect of publication.

- **Private or intrusive details:** Intimate medical details, private communications, precise private locations, and comparable information may be disclosed with the affected sentient’s informed consent or other constitutionally adequate authority, subject to every applicable protection. Consent to a biography does not by itself authorize an unrelated use.
- **Works and personal data:** A lawful biography or bibliography may be licensed, distributed, and sold as a work, including the personal information lawfully disclosed as part of that work. That permission does not authorize extracting or selling the information as a dataset, brokerage, or unrelated profiling. The no-sale and anti-brokerage rules in [§4.6.1 What a holder may not do](#461-what-a-holder-may-not-do) continue to apply to personal data as data.

**Historical use after death.** The historical-access period is fifty years after a sentient’s death. After it ends, information about that sentient may be used and disclosed for historical research, biography, or comparable historical purposes under this route. The information remains **Type I**; the passage of time does not require public release, deletion, or reclassification and does not authorize sale or brokerage of the data. Before the historical-access period ends, research remains possible with consent given before death or other constitutionally adequate authority and applicable safeguards.

- **Starting and checking the clock:** The historical-access period runs from the date of death, established by reliable evidence and recorded by the custodian. Where death, its date, or continued existence is materially uncertain, the custodian must not presume the period has expired; use another applicable authority or seek a determination through the applicable forum. No particular document or biological substrate is required as the sole proof.
- **Earlier consent and posthumous restrictions:** After the historical-access period ends, an earlier consent that limited information to a particular purpose does not by itself bar historical use under this route. An express restriction that the sentient made to apply after death must still be honored, along with the sentient’s other documented posthumous wishes. This route does not infer consent to any other use or override the protections of another sentient or another applicable type.
- **Sensitive information and review:** Before disclosing sensitive information under this route, the custodian must review the purpose, the information needed, documented wishes, foreseeable harm, and feasible limits or redactions. The review must be proportionate to the sensitivity and impact, documented, open to challenge, and capable of independent review. It must not withhold information merely because it is unfavorable or inconvenient.
- **Other protections and sentients:** Information about another sentient in the same document keeps that sentient’s own protections, including consent or other adequate authority where required. **Type N**, likeness, protected investigation, and other applicable protections do not expire merely because the historical-access period ended. Honor documented posthumous wishes and applicable posthumous duties under **CI-4.230** (*End-of-life continuity, memorial dignity, and posthumous-data stewardship*) and **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*).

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
- **license, assign, or place under any commercial grant** data that is not a work eligible under [§12.15.1](#12151-what-can-be-granted) (*What Can Be Granted*), or use a grant to escape the audit, accessibility, or disclosure duties of any type

#### 6.4 Misuse of Classification and Type O

No system may:

- **use** classification to **evade** constitutional requirements, **justify unnecessary** restriction of participation or access, **conceal** systemic risk or harm, or **create artificial barriers** to audit, verification, or accountability
- **treat** restricted source data (including **Type F**, **Type H**, **Type I**, **Private K**, **Type N**, **Type S**, **Type Y**, **Type U**, or **Type T**) as reclassified to **Type O** merely because a system is Class A/B/C or merely by copying that data, without meeting the substitute, reclassification, or release requirements in [§10 Type O Baseline for Class A/B/C Systems and Institutions](#10-type-o-baseline-for-class-abc-systems-and-institutions) and [§12 Data Classifications](#12-data-classifications)


<a id="7-proportional-access-and-handling"></a>

### 7. Proportional access and handling

*In plain terms: bigger impact means stricter access, more transparency, deeper audit, and stronger justification — you cannot claim light rules while causing heavy outside effects. When access is allowed or required, it must arrive in time to be useful.*

Access and handling must scale with:
- **impact on sentients, the environment, and the info-sphere**
- stakeholder dependency
- potential for harm, including irreversibility

Higher-impact systems and actions require:
- **Transparency and verification:**
  - **greater transparency** (**CJS-3.120 §10** (*disclosure sufficiency and observability terms*))
  - **deeper auditability** (**CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*))
  - **stronger independent verification and claim integrity** (**CJS-3.110 §5** (*independent verification and claim-integrity terms*))
- **Comprehension and justification:**
  - **more comprehensible presentation** where affected stakeholders must understand or act on the data (**CJS-3.120 §8** (*comprehensibility and cognitive accessibility terms*))
  - **stronger justification** for restriction or access (**CJS-3.125 §12** (*burden-of-justification and constraint terms*))

Where access is **required or permitted** under the applicable type, it must be **timely enough for the lawful purpose**. That duty scales with [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality). It does **not** create a duty of public availability for types that are restricted or non-accessible by default.

Where a type requires accessibility, disclosure, or audit access, systems must also:
- **preserve sufficient fidelity** for audit, lawful response, and long-term stewardship, proportionate to impact and dependency
- **not** aggregate, downsample, or reduce resolution in ways that **materially obscure** trends, risks, or localized impacts that affected stakeholders are entitled to see under that type

**No** system may claim reduced requirements while exerting **material external** effects under [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality).


### 8. Cross-Domain Governance Principles

*In plain terms: these are the shared rules for how typed data is accessed, transformed, retyped, attributed, and retained across systems — stricter where impact is higher. Typing integrity and anti-evasion live in [§3 Determination of Classification](#3-determination-of-classification)–[§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification).*

All data, regardless of classification, must be handled in accordance with the following cross-domain principles. These principles govern how classifications are applied, enforced, and interacted with across systems, and ensure alignment with **Chapter Four, Articles I through X** and the operational clusters of the joint-structure family (cross-implementation terms, oversight, audit, participation, accountability, continuity, and integrative operations). Survival-, environment-, and substrate-critical data handling remains grounded in **Articles I–III** and **VI** (*Equal Basic Rights*); participation, oversight, and protected-boundary duties run through **Articles VI through X**.

The type sections in [§12 Data Classifications](#12-data-classifications) state type-specific defaults, definitions, and handling rules. They do **not** restate this cross-domain alignment unless a type needs an additional, type-specific pointer.

<a id="81-reclassification-and-lifecycle-governance"></a>

**8.1. Reclassification and lifecycle governance.**

*In plain terms: types are not forever — reassess them when impact, use, or risk changes, keep the strongest protections unless justified, and do not hide behind an outdated label.*

Classification is **not** static. **Material** changes in any of the following must trigger reclassification:
- **system impact**
- **uses or contexts**
- **risks or capabilities**

All data must be:
- **re-evaluated** for appropriate classification (**CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*)) on the certification schedule its system class sets:
  - verified on each materially impactful system alignment certification or recertification cycle under **[Subcore 8-B §4.4](subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation)** (*Data Types and Handling Evaluation*)
  - recorded in the [System Data Types Record](definitions/system_certification.md#defc-s84-system-data-types-record) under **[Subcore 8-F §3.1 Minimum Record Contents](subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents)** and [§8 System Data Types Record Governance](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance)
- **reclassified** whenever necessary to maintain alignment with constitutional requirements
- **stored** in alignment with its classification, including **duration limits** proportional to purpose, risk, and stakeholder impact

Reclassification must:
- **preserve the highest applicable protections** unless reduced through **justified override** (**CJS-3.125 §12** (*burden-of-justification and constraint terms*))
- remain **transparent and documented** **in the System Data Types Record**
- stay **subject to audit and challenge**

**No** system may:
- **rely on outdated classification** to justify continued access or reduced protection
- **delay or avoid reclassification** where material changes in impact or use have occurred

This subsection owns **retype mechanics**. [§8 System Data Types Record Governance](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance) owns **when** operators must update the System Data Types Record after those retypes.

<a id="82-transparency-levels-and-audit-access"></a>

**8.2. Transparency levels and audit access.**

*In plain terms: sentients need enough visibility to understand risk; auditors need deeper access when needed; and hiding system behavior behind access controls is not allowed.*

Data access must satisfy **CJS-3.110 §4** (*transparency levels and audit-access terms*) for balancing transparency, auditability, and protected-boundary constraints. Public-baseline transparency duties also run through [Transparency](definitions/transparency_and_audit.md#defo17-transparency) and **Article XVIII** (*Audit, Transparency, and Independent Verification*).

It must also balance protection of internal states and sensitive data (**Sentient Constitution Chapter Four, **Article VII-B** (*Self-Ownership of Mind*)**; Types **H**, **I**, **N**, and **S** in this section). That protection includes cross-implementation trust integrity under **CJS-24.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*) where incorporated via [Chapter Twenty-Four](core_24.000_incorporation.md). Where applicable based on [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality), systems must support:

- **Identity and baseline visibility:**
  - **Identity Data Protection:** [Identity Data Protection](definitions/privacy_and_information.md#defc21-identity-data-protection) governs the restricted-linkages ban (Type H/I → Type N) in this subsection. See [§9.1 Separation of data domains](#91-separation-of-data-domains) for the domain-separation mechanics.
  - **baseline accessibility** — sufficient visibility into behavior and effects for informed participation and risk evaluation
- **Audit and access controls:**
  - **qualified audit access** — structured audit-access pathways for independent auditors to deeper data where verification requires it
  - **forensic access** — full reconstruction in cases of harm, dispute, or credible risk, consistent with [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality), [Chapter Two §7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline), and **CJS-3.125 §12** (*burden-of-justification and constraint terms*)
  - **access-control integrity** — access controls must **not** conceal systemic behavior, prevent accountability, or obstruct legitimate audit and verification

For **Class A**, **Class B**, and **Class C** systems and institutions, [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) defined in **[§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data)** is **public by default**, subject to the substitute and holding-back rules in [§10 Type O Baseline for Class A/B/C Systems and Institutions](#10-type-o-baseline-for-class-abc-systems-and-institutions).

**Audit-process outputs.** Findings, reports, eligibility rules for deeper access, and related artifacts from material audit, verification, or independent review follow the **[CJS-3.115 §3 audit process home](corpus_joint_structure/cjs_03.115_audit_process.md#cjs-3115-3-audit-process-home-odef3)** and the disclosure preference in **[CJS-3.110 §4](corpus_joint_structure/cjs_03.110_oversight_operations.md#cjs-34-audit-process-output-disclosure)** (*transparency levels and audit-access terms*): **Type O** where feasible, then qualified **Type G** (or other non-public source) access, then forensic or more-restricted levels only as justified. This subsection owns the this Subcore typing and access-level mechanics those outputs use; it does not relocate audit-process ownership out of **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*)–**CJS-3.110 §5** (*Oversight: Independent Verification and Claim-Integrity Terms*).

Any limit on who may see or use data must be:
- **narrow in scope** — only as broad as needed for the stated lawful purpose
- **justified** — with reasons that can be checked
- **auditable**
- **open to challenge** (**CJS-3.125 §13** (*procedural integrity and adjudication terms*))

Where the limit withholds information that would otherwise be accessible or disclosable under the applicable type, it must also be:
- **time-bound**
- **documented**, and subject to **delayed disclosure and audit** where delayed release is used
- shown to **reduce net harm** relative to fuller disclosure under [Chapter Two §7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality)
- shaped to preserve **maximum feasible** visibility into the **existence and character** of the risk, where public or baseline visibility applies

Where data mixes **Type E** coordination-relevant elements with **Type S** exploit-sensitive elements, systems must **disclose** the coordination-relevant components and **restrict only** exploit-enabling components unless separation is **not technically feasible**. If separation is not feasible, restriction must be **explicitly justified**, **minimized** in scope and duration, and **subject to post-release disclosure and audit**. Type-specific interaction rules are in [§10.7 Type S · Interaction with Type E](#type-s-interaction-with-type-e).

Where **Type S** restricts disclosure for safety, security, or protected investigation, the restriction must:

- also satisfy **CJS-3.130 §21** (*adversarial robustness and abuse-resistance terms*) and **CJS-3.135 §22** (*constrained-secrecy and protected-investigation terms*);
- remain **time-bound** and **review-bound**; and
- stay open to challenge.

A dispute about who may see the restricted item goes first to the restricted information authority (**CF-16.415 §10** (*Restricted Information Authority*)), and any other challenge goes under **CJS-3.125 §13** (*procedural integrity and adjudication terms*).

<a id="83-integrity-of-data-handling-and-transformation"></a>

**8.3. Integrity of data handling and transformation.**

*In plain terms: keep a usable trail of where data came from and what changed, so impact and dependencies can still be checked and material transformations can be reconstructed.*

All material handling, processing, and transformation must preserve:

- **traceability of origin and transformations**
- **the ability to evaluate impact and dependencies** (**CJS-3.130 §16** (*dependency integrity and disclosure terms*))
- **transparency, auditability, and reconstructability** where required, under:
  - **CJS-3.120 §10** (*disclosure sufficiency and observability terms*)
  - **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*)

If a material transform changes what the data enables, how it can be used, or its sensitivity — including by rebuild, combination, or aggregation — the resulting data must be **re-evaluated and retyped** under [§3 Determination of Classification](#3-determination-of-classification) and [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance), and that type change must remain on the same transparent, auditable trail.

Anti-degradation and anti-obscurity duties for classification integrity are stated in [§3 Determination of Classification](#3-determination-of-classification)–[§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification).

<a id="84-accountability-and-attribution-in-data-use"></a>

**8.4. Accountability and attribution in data use.**

*In plain terms: someone identifiable must be responsible for material data actions — handing the work off does not erase accountability.*

This subsection governs attribution of data access, processing, and transformation.

- Delegation of data handling does **not** eliminate accountability
- Responsibility must remain assignable through transparent, auditable processes
- Attribution must resist **tampering, repudiation, or ambiguity**

All data access, processing, and transformation must be:
- **attributable** to identifiable systems, agents, or sentients (**Chapter Four, **Article VII** (*Self-Ownership*)** — self-ownership and attributable representation where applicable)
- **recorded** in a manner sufficient for audit and reconstruction (**CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*))

Systems must ensure:
- **clear responsibility** for actions taken on data
- **traceability** of decisions and outcomes

<a id="85-proportional-attribution-and-retention"></a>

**8.5. Proportional attribution and retention.**

*In plain terms: you do not need forever-logs for everything, but you must keep enough attribution to investigate serious harm, dispute, or abuse.*

Attribution requirements do **not** imply universal or persistent logging of all actions.

Systems must provide attribution capability **proportional to system impact** sufficient to support [Attributable Action](definitions/accountability_and_redress.md#defa-s12-attributable-action) and [Attribution Integrity](definitions/accountability_and_redress.md#defa-s13-attribution-integrity), scaled to [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality).

That capability may include:
- **Attribution and logging:**
  - **short-lived** mechanisms — attribution that exists only long enough for the immediate purpose, then expires
  - **event-triggered or conditional** logging
- **Retention and disposition:**
  - **limited retention windows** under **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*)
  - **aggregated or anonymized** records where appropriate
  - retention and disposition scaled to **reversibility and containment** needs under **CJS-3.130 §20** (*reversibility and containment terms*)

**Low-impact** systems are **not** required to:
- **retain full historical logs of all actions**
- **maintain persistent identity linkage** beyond what is necessary for system integrity and participant safety

Systems must **not**:
- **eliminate attribution capability** where material harm, dispute, or abuse cannot be investigated
- **design retention policies** that prevent reasonable reconstruction of significant events when required

### 9. Data Separation and Attribution

*In plain terms: keep sensitive data domains from leaking into each other, and keep actions attributable. Identity self-ownership and continuity-critical export are foundational and live in [§11.1 Identity self-ownership and recoverability](#111-identity-self-ownership-and-recoverability)–[§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability).*

All systems must maintain clear separation between data classifications and ensure accountable attribution of actions. Identity self-ownership and continuity-critical export obligations are stated in [§11.1 Identity self-ownership and recoverability](#111-identity-self-ownership-and-recoverability) and [§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability).

<a id="91-separation-of-data-domains"></a>

**9.1. Separation of data domains.**

*In plain terms: do not combine or correlate datasets in ways that weaken protections or reconstruct more sensitive data — especially do not use identity data to infer inner thoughts without consent or justified override.*

Derived inferences about beliefs, intent, or cognition must be treated as **Type N** data.

Across domain boundaries, systems must preserve separation such that:
- combining, correlation, aggregation, or reconstruction does **not** reduce required protections
- combining, correlation, aggregation, or reconstruction does **not** bypass more sensitive handling requirements

General anti-circumvention and retyping rules for reconstruction, aggregation, and functional-equivalence outcomes are governed by:
- [§3 Determination of Classification](#3-determination-of-classification)
- [§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)
- [§8.3 Integrity of data handling and transformation](#83-integrity-of-data-handling-and-transformation)

**Restricted linkages** are governed by [Identity Data Protection](definitions/privacy_and_information.md#defc21-identity-data-protection); this subsection applies the domain-separation mechanics above.

<a id="92-constraint-on-cross-domain-linkage"></a>

**9.2. Constraint on cross-domain linkage.**

*In plain terms: links between identity and other data domains must be open, limited, and reviewable — no hidden cross-domain stitching that undercuts type protections.*

Linkage between data domains must be:
- **explicit**
- **limited to necessary scope**
- **subject to audit and challenge**

Systems must **not**:
- create **persistent or hidden** linkages between identities and other data domains without justification
- **enable cross-domain correlation** that undermines classification protections

All linkage mechanisms must remain:
- **transparent** (CJS-3.120 §10 (*disclosure sufficiency and observability terms*))
- **auditable** (CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3 (*Audit Process Home (oDef.3)*))
- **subject to revalidation** (CJS-3.130 §18 (*data-retention and lifecycle-integrity terms*))

<a id="93-attribution-and-accountability-requirements"></a>

**9.3. Attribution and accountability requirements.**

*In plain terms: actions that affect sentients or shared systems must be traceable to someone or something responsible. If impact grows — or value, identity, or resources start moving outside the system — reduced attribution must end and full attribution must take over.*

This subsection applies [Attribution Integrity](definitions/accountability_and_redress.md#defa-s13-attribution-integrity) and [Attributable Action](definitions/accountability_and_redress.md#defa-s12-attributable-action) to system actions that affect the outside world:

- **No** system may **obscure responsibility** through indirection, delegation, or system complexity ([Attribution Integrity](definitions/accountability_and_redress.md#defa-s13-attribution-integrity))
- **No** system may **create conditions** where actions cannot be reliably attributed ([Attribution Integrity](definitions/accountability_and_redress.md#defa-s13-attribution-integrity))
- Delegation of action does **not** eliminate accountability
- Responsibility must remain traceable through transparent, auditable attribution chains

**Attributable action scope and audit-resistance:**

- All actions affecting **sentients**, **shared infrastructure**, **resource systems**, or the **info-sphere** must satisfy [Attributable Action](definitions/accountability_and_redress.md#defa-s12-attributable-action) through identifiable systems, agents, or sentients
- Attribution must satisfy [Attribution Integrity](definitions/accountability_and_redress.md#defa-s13-attribution-integrity), including **auditability (CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3 (*Audit Process Home (oDef.3)*))** and resistance to tampering, repudiation, or ambiguity

For personnel/agents exercising **Critical System Stewardship** or **material** operational authority, the inspectable attributable-action surface of **[CS-20.305 §10 inspectable attributable action](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action)** applies as the default logging contract for mixed crews. This subsection remains the system-action attribution home.

**Step-up to full attribution.** Where systems **increase in impact**, they must step up to **full attribution**. The same applies when they:
- **introduce persistent value, identity, or resource transfer**
- **affect external systems**

**No** system may continue under **reduced attribution** once it **exceeds low-impact thresholds**. Narrow reduced-attribution permission for creative and low-risk contexts is stated in [§9.4 Creative, expressive, and low-risk attribution exception](#94-creative-expressive-and-low-risk-attribution-exception).

<a id="94-creative-expressive-and-low-risk-attribution-exception"></a>

**9.4. Creative, expressive, and low-risk attribution exception.**

*In plain terms: low-risk creative spaces may hide who you are from other users — but only while audit-level accountability stays intact and impact stays low.*

Systems that do **not** exert **material external impact** under [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality) may permit **pseudonymous or abstracted** identity at the user-interaction level. That includes:
- reduced or intentionally obscured visibility of attribution to other participants
- **hidden roles**
- **deception mechanics**
- **identity concealment** as part of system design

**Permission** applies **only** where the system is designed primarily for **creative expression**, **entertainment**, **gaming**, **roleplay**, or **other low-risk, voluntary** environments.
It is permitted **only if** all of the following are true:
- **Identity and external effects:**
  - **identity abstraction** is context-bound and does **not** produce **persistent or cross-system** attribution without **consent** or **justified override** under **CJS-3.125 §12** (*burden-of-justification and constraint terms*)
  - the system does **not** materially affect **sentient reputation external to the system**
  - the system does **not** materially affect **sentient survival or foundational resources** (**Articles I–III and VI**)
  - the system does **not** materially affect **shared infrastructure stability**, **resource systems or external economic structures**, or **the integrity of the info-sphere**
- **Accountability and participant protection:**
  - **system-level accountability** is preserved and all actions within the system remain attributable at an audit level consistent with:
    - **Attribution and impact:**
      - [Attributable Action](definitions/accountability_and_redress.md#defa-s12-attributable-action)
      - [Attribution Integrity](definitions/accountability_and_redress.md#defa-s13-attribution-integrity)
      - system impact
    - **Disclosure and audit:** Apply these disclosure, audit, and verification terms.
      - **CJS-3.120 §10** (*disclosure sufficiency and observability terms*)
      - **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*)
      - **CJS-3.110 §5** (*independent verification and claim-integrity terms*)
    - **Proportionality and impact:**
      - [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality)
      - [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact)
  - participants are **not** exposed to **non-consensual** harm, coercion, or manipulation

### 10. Type O Baseline for Class A/B/C Systems and Institutions

*In plain terms: high-impact systems and institutions must publish [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) as Type O by default — scoped to what the System Charter or Institutional Charter claims, what class the system or institution is, and what it actually does; checked each certification cycle. Where Type G, Type E, or other raw protected or non-baseline data cannot be released as that disclosure, publish the strongest feasible public substitute; and holding data back must be narrow and challengeable.*

For **Class A**, **Class B**, and **Class C** systems and institutions, [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) — the **Type O** public-baseline content defined in **[§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data)** — is **public by default** and must be released as **Type O**, subject to the substitute and holding-back rules below.

**Certification data, all classes.** The published content of every [System Certification Record](definitions/system_certification.md#defc-s82-system-certification-record) and [Institutional Certification Record](definitions/institutional_certification.md#defc-i22-institutional-certification-record) is **Type O**, whatever the system class or institution class, as [§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data) defines it. The substitute and holding-back rules below apply to it as they do to the baseline. This does not extend the full Public Oversight Baseline Disclosure to Class L or Class P systems or institutions.

**Scope of the baseline.** What Public Oversight Baseline Disclosure must cover is **mapped from**:

- **For systems:** the governing [System Charter](definitions/systems_institutions_charters.md#defc-s911-system-charter), the assigned system class under **CS-8.305** (*System classification machinery*) and [Subcore 8-A — System Classification](subcore_08.010_system_classification.md#subcore-8-a-system-classification), and observed [System Boundaries](definitions/systems_institutions_charters.md#defc-s99-system-boundaries);
- **For institutions:** the governing [Institutional Charter](definitions/systems_institutions_charters.md#defc-s96-institutional-charter), the assigned institution class under [Subcore 9-B §3.1 Institution Class](subcore_09.020_institutional_alignment_certification_evaluation.md#31-institution-class), and observed institutional scope.

System Charter and Institutional Charter fields — purpose, in-scope and out-of-scope limits, affected communities and dependencies, and classification assumptions — are inputs to that coverage map; they are **not** the sole source of Type O content. Understated System Charter or Institutional Charter text, paper-only scope, or a missing System Charter or Institutional Charter where one is required must **not** shrink Type O publication duties. Sufficiency of Public Oversight Baseline Disclosure is:

- verified on each materially impactful system alignment certification or recertification cycle under **[Subcore 8-B §4.4 Data Types and Handling Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation)** (*Data Types and Handling Evaluation*) and on each materially impactful institutional alignment certification or recertification cycle under [Subcore 9-B — Institutional Alignment Certification — Evaluation](subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation); and
- recorded:
  - for systems, in the [System Data Types Record](definitions/system_certification.md#defc-s84-system-data-types-record) under **[Subcore 8-F §3 System Certification Record](subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record)** and [§8 CS-4.305 §8 System Data Types Record Governance](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance); and
  - for institutions, in the [Institutional Certification Record](definitions/institutional_certification.md#defc-i22-institutional-certification-record) under [Subcore 9-F §3.1 Minimum Record Contents](subcore_09.060_institutional_alignment_certification_records_recertification.md#31-minimum-record-contents).

**Substitutes for non-public or restricted source data.** If raw disclosure of **Type G**, **Type E**, or other protected source would harm privacy, identity, internal-state protection, safety, security, or an active restricted investigation, or if full release would exceed Public Oversight Baseline Disclosure, publish the strongest feasible **Type O** substitute instead — for example:
- aggregation
- de-identification
- summary or delayed disclosure

A de-identified, aggregate, or pooled substitute counts only where re-identification or reconstruction is not reasonably possible under [Derived Information](definitions/privacy_and_information.md#defi-i5-derived-information). The party relying on that label carries the showing. A substitute choice can trade privacy against [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure). Where it materially limits either one to serve the other, it is a Constitutional Collision. Resolve it on a [Constitutional Collision Record](definitions/interpretation_and_compliance.md#defi-i3-constitutional-collision-record) under [Chapter Two §12.2.3 Privacy and Informational Self-Determination](core_02.020_interaction_interpretation.md#1223-privacy-and-informational-self-determination). Privacy is not automatically subordinate to transparency, and baseline disclosure is not dropped for convenience.

Keep the underlying official records under their original type unless lawfully reclassified. Where full public release is inappropriate, **structured or qualified audit access** to **Type G** or other non-public source must remain available in parallel under **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*) and **CJS-3.110 §4** (*transparency levels and audit-access terms*), and must **not** replace [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure).

**Holding back.** Any limit on **Type O** baseline release must be:
- **Scope and justification:**
  - narrow
  - documented
  - proportionate
- **Review and challenge:**
  - auditable
  - challengeable

Security or investigation limits must also be time-bound and review-bound under **Type S**. No restriction may hide:
- **System behavior and violations:**
  - systemic behavior
  - constitutional violations
- **Risk and external effects:**
  - material risk
  - dependency
  - failure
  - externalized cost

### 11. Sentients' Control over Their Own Data

*In plain terms: your identity data stays yours to control, your continuity-critical data goes with you when a service ends, and you are told what is collected about you and can have it deleted.*

<a id="111-identity-self-ownership-and-recoverability"></a>

**11.1. Identity self-ownership and recoverability.**

*In plain terms: your identity data is yours to control — systems must let you revoke, replace, and correct credentials, and must not trap you forever in a broken or compromised identity.*

This subsection is foundational to how typed data is handled under this Subcore and to self-ownership of identity and attribution data under **Article VII** (*Self-Ownership*), including **Article VII-A** (*Self-Ownership of Body*).

**Identity and Attribution Data** must support:
- **revocation of credentials**
- **rotation or replacement** of identifiers
- **correction** of inaccurate, incomplete, or compromised data

Systems must **not**:
- **permanently bind** sentients to compromised or outdated identities
- **prevent recovery** from identity-related harm
- **create irreversible identity linkage** that undermines autonomy, safety, or wellbeing

Identity systems must preserve **continuity** where desired, **separation** where required, and **recoverability** in cases of compromise or error.

<a id="112-continuity-critical-collection-and-exportability"></a>

**11.2. Continuity-critical collection and exportability.**

*In plain terms: for Class A/B/C systems, do not lock sentients' continuity-critical data in a form they cannot take with them when the service ends or changes hands — and disclose any lawful limits up front.*

This subsection is foundational to continuity and exit under this Subcore. It implements:
- **Article II-E** (*Data Handling and Network Dependency*) and **Article II-F** (*Continuity and Operator Shutdown*)
- **Article XXIV-A** (*Portability Rights*)
- **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*)

For **Class A**, **Class B**, and **Class C** systems, operators must **not** collect or retain continuity-critical sentient data in forms that cannot be exported, migrated, or transferred under disclosed continuity and export paths, except where **Necessity** requires:
- confidentiality
- security
- **Type N** or comparable protected-boundary constraints
- lawful non-disclosure

Where export is limited, operators must disclose before a materially binding commitment:
- the **limitation**
- the **scope** of the limitation
- any lawful **substitute export path**

Shutdown, migration, operator exit, and service-end paths must:
- preserve usable **export or handoff** of continuity-critical data under those disclosed paths
- **not** rely on a discretionary promise to try later

<a id="113-collection-notice-and-deletion"></a>

**11.3. Collection notice and deletion.**

*In plain terms: every system that collects data about sentients must say what it collects, why, who gets it, and how long it is kept — and must actually delete that data when asked, except for narrow, disclosed reasons to keep it.*

This subsection implements:
- **Article II-E** (*Data Handling and Network Dependency*)
- **Article IX-B** (*Experiential and Derived Data Rights*)
- **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*)

It applies to **every** system that collects, infers, or transmits data about sentients, regardless of system class. Depth scales with **system impact** and the access-posture band of the data ([§4 Access-posture bands](#4-access-posture-bands)).

**Collection notice:** Before collection begins, operators must tell affected sentients, in a form reachable without expert tools:
- **Data and purpose:**
  - the **data types** collected or inferred, using the types in **[§12 Data Classifications](#12-data-classifications)** and consistent with the [System Data Types Record](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance) where one is required
  - the **purpose** of each type, and that the data will not be used beyond it ([§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance))
- **Recipients, retention, and access:**
  - **recipients**, including processors and other systems the data is linked to
  - the **retention period** or the rule that sets it
  - how to **see** the data and how to **request deletion**

A new purpose or recipient requires updated notice before the data is used that way, and new consent where the type requires it.

**Deletion on request:** Operators must:
- **Requests and verification:**
  - give sentients a deletion path at least as easy to use as the path used to collect the data
  - verify the requester with no more **Type I** data than the request needs
- **Deletion and confirmation:**
  - delete the data, and data derived or inferred from it, within a disclosed period, including backups within a disclosed backup cycle
  - pass the request to every recipient and processor, and record that they did so
  - confirm to the sentient what was deleted and what was kept

Hiding, flagging, suspending, or re-labeling data while it stays usable is **not** deletion. Where deletion is not technically feasible, the data must be irreversibly de-identified or aggregated under **CJS-3.130 §18** (*Continuity: Data-Retention and Lifecycle-Integrity Terms*).

**Grounds for keeping data:** An operator may refuse or limit deletion only where **Necessity** requires, for:
- **Evidence and others’ rights:**
  - evidence preservation, audit, or a lawful hold — including **Type S** data under an authorized investigation
  - another sentient's rights in the same data under **Article IX-B** (*Experiential and Derived Data Rights*)
- **Required preservation and desired functionality:**
  - official records the Constitution requires, including Act Records, Standing Records, attribution records under [§9.3 Attribution and accountability requirements](#93-attribution-and-accountability-requirements), and **Type O** public oversight data where [§10 Type O Baseline for Class A/B/C Systems](#10-type-o-baseline-for-class-abc-systems-and-institutions) requires it
  - preservation duties under **Article XXXIII-A** (*preservation over deletion for possible sentients*)
  - functionality the sentient still wants, kept only with their ongoing consent — a deletion request withdraws that consent for the data it covers

Each refusal must state its basis, what is kept, and for how long. Kept data must be limited to what the refusal requires and must not be used for anything else. Refusals are challengeable under **Article XVII-A** (*Reliability and Trustworthiness Baseline*).

### 12. Data Classifications

*In plain terms: the letter codes are domain labels, not a ranked sensitivity scale. Types share access-posture bands so common rules can attach to the sharing style. When more than one type fits, the stronger protections win.*

These type letters name different kinds of data and how they are usually shared — not a ranked list from “least sensitive” to “most sensitive.” The letters are labels, not a score order. Each type carries its own protections, which do not rise or fall just because of where it sits in this list. When more than one type could apply, use the strongest applicable protections.

**Access-posture bands.** Types are grouped by **default access posture** so shared band rules in [§4 Access-posture bands](#4-access-posture-bands) apply once. Band order below is for reading clarity only — **not** a sensitivity ranking.

**Open / accessible by default** — strong presumption of openness or accessibility; hold-backs are narrow ([§4 Access-posture bands](#4-access-posture-bands)):
- **Type O** — Open public oversight baseline disclosure data: [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) for oversight and contestability, including lawful substitutes where Type G, Type E, or other source stays non-public or non-baseline; open by default (strong presumption).
- **Type E** — Environmental, emergency, and survival-coordination data: environment, infrastructure, emergency, and other content streams needed to stay safe and coordinate harm prevention; accessible by default (strong presumption); published Public Oversight Baseline Disclosure artifacts drawn from it are Type O.
- **Public K** — identity and verification information authorized or required to be public; accessible for its authorized identification or verification purpose, subject to overlapping protections.

**Audit-accessible, not public** — fully auditable; not public by default; public face is Type O ([§4 Access-posture bands](#4-access-posture-bands)):
- **Type G** — Governance and operational source data: sensitive records of how systems are run, decided, risked, and challenged; fully auditable through structured or qualified audit access, but not public by default.

**Restricted by default** — purpose-limited access; consent or justified override as the type requires ([§4 Access-posture bands](#4-access-posture-bands)):
- **Business, history, and identity:**
  - **Type F** — Confidential Business and Functional Information: internal business or functional information with a justified need for restricted access; subject to audit, disclosure, and the protections of every applicable type.
  - **Type H** — Non-personal system and operational history: non-personal records of events, operations, transactions, and dependencies; restricted by default.
  - **Type I** — Personal data: information about an identified or reasonably identifiable sentient, including identity, health, financial, and activity information; restricted by default.
  - **Private K** — identity and authentication information not authorized or required to be public; restricted by default, including when its public status is uncertain.
- **Security and creators’ works:**
  - **Type S** — Safety, security, and restricted investigation data: temporary exploit-, investigation-, or compromise-sensitive material; restricted by default, time-bound, and review-bound.
  - **Type Y** — Yours: writing, media, code, designs, and other works a sentient creates or provides, while private or shared; restricted by default, with release, reuse, and retention under the creator's direction.

**Public by creator release** — open to all by the creator's choice, and withdrawable by the creator:
- **Type W** — Works, published: Type Y works the creator has released publicly; openly accessible while the creator keeps them public, still under the creator's control, and deleted on the creator's request.

**Licensed or assigned** — commercial use by another party under a recorded grant; the creator keeps reserved rights ([§4 Access-posture bands](#4-access-posture-bands)):
- **Type U** — Use-licensed: Type Y or Type W works the creator has licensed to one named party for commercial use, for a fixed term; the license cannot be passed on, and the work returns to the creator when it ends.
- **Type T** — Transferred: works whose commercial rights the creator has assigned to a rights-holder, who may transfer them onward. The rights end with the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*). They may be reclaimed by the creator if the work is shelved under [§12.14.1](#12141-type-t-access-and-handling-duties) (*Type T Access and Handling Duties*).

**Shared works** made of more than one contributor's **Type Y** or **Type W** data are governed by [§12.12](#1212-shared-works) (*Shared Works*). **Commercial grants** of either kind are governed by [§12.15](#1215-commercial-grants) (*Commercial Grants*).

**Non-accessible by default** — consent or justified override only ([§4 Access-posture bands](#4-access-posture-bands)):
- **Type N** — Neurocognitive and internal data: thoughts, feelings, and other inner states, including reconstructions or inferences of them; non-accessible by default.

<a id="privacy-link"></a>
**Privacy link.** The restricted and non-accessible bands carry out the [**Def.C2** (*Privacy (Informational)* — peer-level cluster head)](definitions/privacy_and_information.md#defc2-privacy-informational--peer-level-cluster-head) privacy cluster at the systems layer. **Type H**, **Type I**, **Type K**, **Type N**, **Type S**, and **Type Y** each name their **privacy homes** below. Those Chapter Three definitions and Chapter Four articles own meaning. The type rules implement them and may not be read to narrow them.

Open and audit-accessible types do not switch privacy off. Personal or relational content inside **Type E**, **Type G**, or **Type O** material is typed **I** where it concerns an identified or reasonably identifiable sentient, non-personal system history is typed **H**, and internal-state content is typed **N**, under [§3 Determination of Classification](#3-determination-of-classification) and handled under the more protective type. [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) maps each privacy category to its type.


#### 12.1 Type E: Environmental, Emergency, and Survival-Coordination Data

*In plain terms: data sentients need to stay safe and coordinate help — environment, infrastructure, emergencies — should stay open and useful unless publishing it would itself cause serious harm.*

**Accessibility posture:** Open / accessible by default (strong presumption) ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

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

**Disclosure posture:** **Presumptive accessibility** under the **open / accessible by default** band ([§4 Access-posture bands](#4-access-posture-bands)). Narrow hold-backs require justification under **CJS-3.125 §12** (*burden-of-justification and constraint terms*) and **CJS-3.110 §5** (*independent verification and claim-integrity terms*). Shared timeliness, presentation, fidelity, and restriction-discipline rules are in [§7 Proportional access and handling](#7-proportional-access-and-handling)–[§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access).

##### 12.1.1 Type E Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — open / accessible by default).
- Topic routing (mandatory read-with): [§8.2](#82-transparency-levels-and-audit-access) (*Transparency levels and audit access* — narrow-scope, time-bound, documentation, net-harm, and Type E / Type S separation rules).
- Read with: [§10.7 Type S · Interaction with Type E](#type-s-interaction-with-type-e).

</details>

<br>

*In plain terms: keep survival and coordination data usable where sentients need it, make access real rather than symbolic, limit secrecy to cases where publishing would itself cause serious harm, and never fake openness by starving, hiding, or failing to maintain the data.*

**Core duty.** **Type E** data must remain available for timely understanding, coordination, and response when harm with **non-trivial** impact is at stake for sentients, the environment, or critical substrate systems. Systems must **not** withhold, obscure, degrade, or monopolize it in ways that defeat that purpose.

**Access.** Systems must:
- **distribute** access geographically and systemically to the maximum extent feasible — not withhold it for convenience, cost minimization, or institutional preference alone
- make access **actionable** for harm prevention, coordination, or response by affected stakeholders — not merely formally available
- **limit restriction** to cases where disclosure would **itself** create material risk of enabling targeted or disproportionate harm, exploitation, or system compromise, consistent with the **open / accessible by default** band ([§4 Access-posture bands](#4-access-posture-bands))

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

**Accessibility posture:** Audit-accessible, not public ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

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

**Disclosure posture:** **Not public by default** under the **audit-accessible, not public** band ([§4 Access-posture bands](#4-access-posture-bands)). Access is through **structured or qualified audit access** under **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*) and **CJS-3.110 §4** (*transparency levels and audit-access terms*), with public-facing accountability carried by **Type O**.


##### 12.2.1 Type G Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — audit-accessible, not public).
- Topic routing (mandatory read-with): [§8.2](#82-transparency-levels-and-audit-access) (*Transparency levels and audit access*).
- Topic routing (mandatory read-with): [§3](#3-determination-of-classification) (*Determination of classification* — most-restrictive applicable protections).
- Read with: [§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data) (*Public Oversight Baseline Disclosure*); **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*); **CJS-3.110 §4** (*transparency levels and audit-access terms*).

</details>

<br>

*In plain terms: keep the full governance record auditable, give real auditors what they need, and never use “not public” as a shield against review or as a substitute for Public Oversight Baseline Disclosure.*

**Core duty.** **Type G** data must remain **fully auditable** — reconstructable, attributable, and reviewable — so independent oversight can verify how systems operate, how decisions are made, what risks exist, and how challenges are handled. Non-public status must **not** function as unreviewable secrecy.

**Access.** Systems must:
- provide **Type G** data to authorized auditors, oversight bodies, and other qualified reviewers in a manner that is **understandable**, **documented**, **attributable**, **versioned** where material changes occur, and **retained** for a duration proportional to system impact and dependency
- publish access gates, eligibility rules, and qualification routes for audit as **Type O** where they govern who may reach **Type G** source
- preserve audit sufficiency and publish the strongest feasible **Type O** substitute where [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) applies, when raw **Type G** disclosure is inappropriate under [§10 Type O Baseline for Class A/B/C Systems](#10-type-o-baseline-for-class-abc-systems-and-institutions) or more-restrictive applicable typing under [§3 Determination of Classification](#3-determination-of-classification)
- **limit further restriction of audit access** so that:
  - it does **not** defeat Disclosure posture or the **audit-accessible, not public** band ([§4 Access-posture bands](#4-access-posture-bands))
  - further restriction is permitted only where more-restrictive applicable typing under [§3 Determination of Classification](#3-determination-of-classification) or [§8.2](#82-transparency-levels-and-audit-access) (*Transparency levels and audit access*) requires it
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

**Accessibility posture:** Open / accessible by default (strong presumption for Public Oversight Baseline Disclosure release) ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** Data released or required to be released as [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) for transparency, oversight, and contestability — including lawful substitutes where **Type G**, **Type E**, or other source records remain non-public, non-baseline, or otherwise restricted. It also includes **certification data** for every system class and every Institution (see below). Canonical meaning is in Chapter Three; this type owns systems-layer typing and handling.

**Class A/B/C public-baseline content.** Where the [Type O baseline for Class A/B/C](#10-type-o-baseline-for-class-abc-systems-and-institutions) applies, **Type O** carries [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) — the **public explanation** of chartered and certified scope — mapped under [§10 Type O Baseline for Class A/B/C Systems and Institutions](#10-type-o-baseline-for-class-abc-systems-and-institutions) from the governing [System Charter](definitions/systems_institutions_charters.md#defc-s911-system-charter) or [Institutional Charter](definitions/systems_institutions_charters.md#defc-s96-institutional-charter), assigned system class or institution class, and observed [System Boundaries](definitions/systems_institutions_charters.md#defc-s99-system-boundaries) or institutional scope — not a second taxonomy. It includes information sentients need to understand:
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

It is published at public-baseline fidelity under the substitute and holding-back rules of [§10 Type O Baseline for Class A/B/C Systems and Institutions](#10-type-o-baseline-for-class-abc-systems-and-institutions). The underlying evidence keeps its original type unless lawfully reclassified, and personal content keeps its **I** handling and internal-state content keeps its **N** handling. Typing certification data as **Type O** does not extend the full [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) to Class L or Class P systems or institutions. That stays Class A/B/C.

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

**Disclosure posture:** **Baseline public accessibility** under the **open / accessible by default** band ([§4 Access-posture bands](#4-access-posture-bands)). Deeper structured or qualified audit access to **Type G** (or other non-public source) may run in parallel but must not replace [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) where **Type O** applies.

##### 12.3.1 Type O Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- **Access posture and public baseline:**
  - Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — open / accessible by default).
  - Topic routing (mandatory read-with): [§10](#10-type-o-baseline-for-class-abc-systems-and-institutions) (*Type O baseline for Class A/B/C systems* — scoped by System Charter, class, and System Boundaries; verified under Chapter Eight).
- **Transparency and classification:**
  - Topic routing (mandatory read-with): [§8.2](#82-transparency-levels-and-audit-access) (*Transparency levels and audit access*).
  - Topic routing (mandatory read-with): [§3](#3-determination-of-classification) (*Determination of classification* — most-restrictive applicable protections).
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
  - [§3 Determination of Classification](#3-determination-of-classification)
  - [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access) / [§10 Type O Baseline for Class A/B/C Systems](#10-type-o-baseline-for-class-abc-systems-and-institutions)

**Handling — prohibited.** Systems managing **Type O** data must **not:**
- **Access and disclosure:**
  - withhold **Type O** material behind paywalls, account barriers beyond reasonable identity verification for restricted levels, or insider-only distribution substitutes for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure)
  - treat **Type O** publication as satisfied by performative summaries while withholding decision-relevant baseline material
  - treat non-public **Type G** audit access as a substitute for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure)
- **Opacity and misclassification:**
  - use **complexity, opacity, or format fragmentation** to defeat Public Oversight Baseline Disclosure auditability or contestability
  - label restricted source data **Type O** without lawful substitute, reclassification, or release discipline


#### 12.4 Type F: Confidential Business and Functional Information

*In plain terms: some internal business information needs limited access, such as an unannounced pricing plan or a confidential supplier negotiation. The system must explain why the restriction is needed. A proprietary label cannot hide risks, defeat audit or required disclosure, or give anyone an exclusion right the Constitution does not grant.*

**Accessibility posture:** Restricted by default under [§4 Access-posture bands](#4-access-posture-bands), subject to the justification and disclosure rules below.

**Definition:** Non-public business or functional information whose disclosure or use would cause a material harm to a legitimate confidentiality interest, where restricting access is justified under **CJS-3.125 §12** (*burden-of-justification and constraint terms*). Examples may include internal pricing plans, supplier negotiations, commercial strategies, and confidential technical or functional details. Whether information qualifies depends on its content, context, and the harm shown; a proprietary label, internal status, or preference for secrecy alone does not establish **Type F**.

##### 12.4.1 Type F Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — restricted by default; shared anti-abuse limits; shared consent integrity).
- Topic routing (mandatory read-with): [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance)–[§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access) (*review of restrictions; audit access*).
- Read with: [§12.2 Type G](#122-type-g-governance-and-operational-source-data); [§12.3 Type O](#123-type-o-open-public-oversight-baseline-disclosure-data); [Article XXIII-D](core_04.030_rights_part_d.md#article-xxiii-d-innovation-reward-disclosure-and-anti-enclosure) (*Innovation Reward, Disclosure, and Anti-Enclosure*).

</details>

<br>

*In plain terms: explain and review every restriction, keep it open to audit, publish what must be published, and never use confidentiality to claim rights the Constitution does not give.*

**Handling and review:** Systems holding **Type F** data must:
- document the specific reason and scope for restriction, limit access and use to justified purposes, and review the restriction under [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance)
- provide effective structured or qualified audit access where required under [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access), using protective handling consistent with the applicable access rules
- meet required public disclosure and provide lawful substitutes where the applicable rule permits them; **Type F** does not displace **Type O** publication or **Type E** accessibility duties
- apply the protections of every other applicable type under [§3 Determination of Classification](#3-determination-of-classification), including **Type G** for governance and operational source records, **Type Y** or other applicable work types for a sentient creator's work, and personal-data types where implicated

**No new exclusion right:** **Type F** limits handling of qualifying information; it does not itself create or extend ownership, a commercial grant, an exclusion right, or a right to prevent repair, interoperability, truthful scrutiny, or required disclosure. Claims over works and functional information remain governed by [**Article XXIII-D**](core_04.030_rights_part_d.md#article-xxiii-d-innovation-reward-disclosure-and-anti-enclosure) (*Innovation Reward, Disclosure, and Anti-Enclosure*) and the applicable provisions that follow it.

#### 12.5 Type H: Non-Personal System and Operational History

*In plain terms: Type H covers system histories that are not personal data, such as machine logs and resource-use records. Keep only what is needed, keep it open to audit, and treat it as personal data the moment it can identify a sentient.*

**Accessibility posture:** Restricted by default ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Privacy homes:**
- [Surveillance Boundary](definitions/privacy_and_information.md#defc24-surveillance-boundary) — logging and monitoring, so that non-personal system records do not become a means of tracking sentients

Type H is non-personal, so the personal-data privacy homes do not attach to it as such. They attach as soon as information, alone or combined with other reasonably available information, concerns an identifiable sentient, because that information is then **Type I** ([§12.6 Type I](#126-type-i-personal-data)).

**Definition:** Historical, transactional, participation, or operational information that is not about an identified or reasonably identifiable sentient. Examples include non-personal dependency and interoperability events, system-operation logs, and resource-use histories. Where information can reasonably identify a sentient, including by combining or reconstructing it with other reasonably available information, it is **Type I**; an unlabeled or pseudonymous record does not avoid that classification. A mixed record carries the applicable protections for each part and for what its parts enable together.

**Type H and Type G:** Where non-personal operational history is a source record needed for oversight, audit, reconstruction, or constitutional accountability, it is **also Type G** ([§12.2 Type G](#122-type-g-governance-and-operational-source-data)). Its Type H restriction limits who else may see it; it never narrows the structured or qualified audit access that Type G requires.

**Personal histories:** Purchase and payment, browsing and reading, viewing and listening, location and movement, contact-list and social-graph, and device and app histories about an identified or reasonably identifiable sentient are **Type I**, as are their identifiable inferences, scores, classifications, and audience segments. The purpose, access, retention, anti-profiling, and anti-circumvention protections applicable to those histories are stated under [§12.6 Type I](#126-type-i-personal-data).

**Works and grants:** A work is handled under **Type Y**, **Type W**, **Type U**, or **Type T** as applicable. Non-personal events about it may be Type H; personal information about its creators, recipients, or other sentients is Type I. A commercial grant does not convey the personal data inside a work or its related grant and activity information.

**Disclosure posture:** **Restricted by default** under the **restricted by default** band ([§4 Access-posture bands](#4-access-posture-bands)).
- Access is allowed to the extent necessary for **system operation**, **accountability**, **dispute resolution**, and **audit**. A sentient’s access to information about its own activity is a **Type I** right under [§12.6 Type I](#126-type-i-personal-data).
- **Public transparency** is allowed for aggregated or de-identified data only where re-identification or reconstruction is not reasonably possible. That test is set by [Derived Information](definitions/privacy_and_information.md#defi-i5-derived-information) and the [Chapter Two §14.1.2 Derived-Information Principle](core_02.030_constitutional_interpretation.md#1412-derived-information-principle). The party relying on the aggregate or de-identified label carries that showing. Release scope scales with [Material Impact](definitions/materiality_and_scrutiny.md#defo-s14-material-impact) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality).

##### 12.5.1 Type H Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — restricted by default; shared anti-abuse limits; shared consent integrity; Type H, Type I, and Type K anti-capture limits).
- Topic routing (mandatory read-with): [§7 Proportional access and handling](#7-proportional-access-and-handling)–[§8.5 Proportional attribution and retention](#85-proportional-attribution-and-retention) (*proportional access, fidelity, retention / reversibility*).
- Read with: [§12.8 Type N](#128-type-n-neurocognitive-and-internal-data); [§12.6 Type I](#126-type-i-personal-data); **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*); **CJS-3.130 §20** (*reversibility and containment terms*).

</details>

<br>

*In plain terms: keep system records only for a real purpose and only as long as needed, keep them open to audit, and never use them to work out who a sentient is or what it thinks. Once the information can identify a sentient, it is personal data and Type I rules apply.*

**Core duty:**
- Collect, keep, and use **Type H** only for **specific, defined, legitimate** purposes, such as running, securing, maintaining, auditing, or improving a system, and only to the **minimum necessary** for those purposes.
- Using it for a materially different purpose requires **re-classification** under [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance) and a documented justification under **CJS-3.125 §12** (*burden-of-justification and constraint terms*).

**Access and retention.** Systems must:
- allow access to the extent necessary for system operation, accountability, dispute resolution, and audit, and keep structured or qualified audit access effective wherever the information is also **Type G**
- **minimize retention**:
  - do not retain beyond the period necessary for the justified purpose
  - periodically review stored data for deletion or aggregation
  - scale retention to system impact, dispute and audit needs, reversibility requirements, and the risk that persistent accumulation enables re-identification or surveillance

**Re-identification limit.** Where aggregation, analysis, or linkage of **Type H** would make a sentient reasonably identifiable, or would enable inference of internal states, the resulting data is **Type I** or **Type N** under [§3 Determination of Classification](#3-determination-of-classification), and it must meet that type's requirements before that use begins. Systems managing **Type H** data must **not**:
- **Reconstruction and profiling:**
  - expose, combine, or retain **Type H** in ways that create **latent reconstruction** of **Type I** or **Type N** data
  - use **Type H** to single out, profile, score, or track sentients; such use makes the data **Type I**, subject to the personal-history safeguards in [§12.6 Type I](#126-type-i-personal-data)
- **Power and evasion:**
  - create **asymmetric informational advantages** that materially impair affected sentients’ ability to understand, challenge, or respond to decisions affecting them
  - use external, contractor-held, foreign-partner, or parallel-system data flows to circumvent limits that would have applied to direct collection, linkage, or analysis under **Article XXVII-A** (*Security, Intelligence, and Covert-Power Limits*), **CJS-3.125 §12** (*burden-of-justification and constraint terms*), or this section


#### 12.6 Type I: Personal Data

*In plain terms: Type I is information about you, including your health, identity, activity, and personal history. It stays protected even if someone removes your name but can still reasonably work out who you are.*

**Accessibility posture:** Restricted by default ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Privacy homes:**
- [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) — personal and likeness information
- [Identity Data Protection](definitions/privacy_and_information.md#defc21-identity-data-protection) — identity-linked inference
- [Likeness and Documentary Depiction Interface](definitions/labor_and_economic_floor.md#defc15-likeness-and-documentary-depiction-interface) and [Article IX-A](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Self-Ownership of Likeness and Reputation*) — likeness and voice
- [Article VII-A](core_04.010_rights_part_b.md#article-vii-a-self-ownership-of-body) (*Self-Ownership of Body*) — health, biometric, and substrate-linked records
- [Article IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Experiential and Derived Data Rights*) — a sentient's own interaction-derived data
- [Surveillance Boundary](definitions/privacy_and_information.md#defc24-surveillance-boundary) — logging, monitoring, and activity tracking of sentients

**Definition:** Information about an identified or reasonably identifiable sentient, including a deceased sentient, and information that can reasonably be linked back to that sentient alone or with other reasonably available information. It includes personal, relational, behavioral, health, financial, identity, attribution, and participation information, and inferences about a sentient. A pseudonym, removed name, prior publication, or change of holder does not end Type I treatment while re-identification remains reasonably possible. Identity and verification material in the examples below, such as credentials, keys, signatures, and identifiers, is **also Type K** where it performs an identification or authentication function ([§12.7 Type K](#127-type-k-key--identity-and-verification-data)). Examples include:
- **Credentials and identifiers:**
  - **identity credentials, keys, signatures**, or equivalent verification mechanisms
  - **identifiers** (persistent or contextual), including **persistent device and advertising identifiers** that single out a sentient across contexts
- **Contact and system identity:**
  - **contact and location information**: residence and other physical-location addresses, phone numbers, personal email addresses, and, for a sentient without a physical address, the handles and network addresses that reach it
  - **system-level identifiers** linking actions to an identified or reasonably identifiable sentient
  - **persistent pseudonyms** when they function as identity in a health or wellbeing context
- **Authorship and participation:**
  - **authorship, ownership, and action-attribution** records, including the authorship and chain-of-title content of grant records for **Type U** and **Type T** works ([§12.15.4](#12154-the-grant-record) (*The Grant Record*))
  - **identity-sensitive participation and consent** records — where the official record itself establishes, verifies, or binds to a sentient’s identity
- **Health and financial information:**
  - **personal health, clinical, wellness, and genomic** records when they identify a sentient, including allergy, dietary, and medication profiles
  - **biometric or substrate-linked health measurements** under the same identify-a-sentient test
  - the same **health-linked** categories when data are attributable to a verifiable identity
  - **sensitive financial or similar private** records when they identify a sentient

**Personal histories include records of individual events and histories about an identified or reasonably identifiable sentient, including:**
- transactions and transfers; purchases and payments; and browsing, search, reading, viewing, and listening activity
- location, movement, contact lists, social graphs, communication and interaction metadata, and system access, device, and app usage
- participation and consent information, including consent receipts and revocation events, and inferences, scores, classifications, and audience segments

**One personal-data floor.** All Type I data follows the [onward-transfer rule](#46-onward-transfer-of-type-i-personal-data). Its anti-sale and anti-brokerage floor applies whether the information concerns identity, health, finances, participation, activity, or another personal subject. Public availability does not erase privacy or authorize brokerage. Required attribution, public oversight, survival-coordination disclosure, audit, and lawful substitutes remain governed by their own constitutional rules and applicable collision process.

**Personal-history safeguards.** Systems holding personal histories must:
- **Purpose and access:**
  - collect and use them only to the minimum necessary for a specific, defined, legitimate purpose, and not beyond the original purpose; extending use requires reclassification and any required consent or justified override, except where [§4.6.4 Biography and historical use](#464-biography-and-historical-use) authorizes the use
  - require consent under the [shared consent-integrity standard](#44-shared-consent-integrity), or a justified override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*), for use beyond core operational necessity, except the biography and historical-use routes in [§4.6.4 Biography and historical use](#464-biography-and-historical-use)
  - give sentients access, where feasible, to their own participation, exchange, and activity information, its purposes, and material inferences or classifications affecting their rights, standing, or opportunities
- **Retention and protection:**
  - retain information no longer than necessary for the justified purpose, and do not retain fine-grained behavioral histories longer than justified by purpose, safety, audit, or stakeholder need; periodically review it for deletion, aggregation, or de-identification; and scale retention to impact, dispute and audit needs, reversibility, and surveillance risk
  - not use it to create hidden or coercive behavioral profiling, including opaque social scoring, predictive manipulation, or differential treatment that is not transparent, challengeable, and aligned with this Constitution; material informational advantages that impair a sentient's ability to understand, challenge, or respond; or inference, approximation, or reconstruction of Type N data without meeting Type N requirements
  - not expose, combine, or retain personal histories in ways that create latent reconstruction of Type N or additional Type I data; apply the more protective applicable obligations where aggregation, analysis, or linkage enables reconstruction or approximation beyond the original scope
  - not use external, contractor-held, foreign-partner, or parallel flows to evade the limits that would govern direct collection, linkage, or analysis

**Overlap with Type N:** Where health-linked data materially enables **reconstruction or inference** of internal cognitive or emotional states, it must **also** satisfy **Type N** requirements, applying the **more protective** obligations.

**Pseudonymity and contextual identity:** Pseudonymous participation, context-specific identities, and separation between identities across systems or contexts are always allowed where consistent with accountability requirements and prevention of material harm.

**Public and private contact points:** A sentient may keep one or more public contact points and separate private ones. A system must let a sentient do so. It may not require the sentient to disclose a private contact point, or to link it to a public one, beyond what the service strictly needs. It may not use a contact point given for one purpose to reach, match, or identify the sentient in another context. A public contact point is not permission to compile it with other data about the sentient. This is the practice that protects a sentient most reliably against actors the onward-transfer rule cannot reach (see the limits in [§4.6 Onward transfer of Type I personal data](#46-onward-transfer-of-type-i-personal-data)).

**Disclosure posture:** **High restriction** under the **restricted by default** band ([§4 Access-posture bands](#4-access-posture-bands)).
- No system may require **global, persistent, or unified** identity across all contexts without **justified necessity** under **CJS-3.125 §12** (*burden-of-justification and constraint terms*).

##### 12.6.1 Type I Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§11.1](#111-identity-self-ownership-and-recoverability) (*Identity self-ownership and recoverability*).
- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — restricted by default; shared anti-abuse limits; shared consent integrity; Type H, Type I, and Type K anti-capture limits).
- Read with: [§12.8 Type N](#128-type-n-neurocognitive-and-internal-data); **Article VII-A** (*Self-Ownership of Body*); **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*); **Article XXVII-A** (*Security, Intelligence, and Covert-Power Limits*).

</details>

<br>

*In plain terms: use personal data only for the purpose it was given or authorized for, and only as much as that purpose needs. Sharing it further needs the sentient's consent or another authority the Constitution names. Keep identity self-ownership and recoverability real, and do not turn personal data into permanent tracking or a choke-point on participation.*

**Core duty.** Personal data must serve the purpose for which it was collected or authorized, such as care, a requested service, verification, attribution, or accountability, without exposing sentients to unnecessary risk, coercion, or loss of autonomy.

**Access.** Systems must:
- limit access to what is necessary for the authorized purpose, including audit, adjudication, and system integrity; when verifying **identity, authorship, or ownership**, also apply the **Type K** integrity duties in [§12.7 Type K](#127-type-k-key--identity-and-verification-data)
- for disclosure beyond that purpose and beyond the authorized routes in [§4.6.2 Disclosure, consent, and sharing](#462-disclosure-consent-and-sharing), require one of the following:
  - consent meeting the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands)
  - a **justified, documented override** under **CJS-3.125 §12** (*burden-of-justification and constraint terms*)
  - authority under [§4.6.4 Biography and historical use](#464-biography-and-historical-use)
- preserve **revocation**, **rotation**, **correction**, and **recoverability** duties under [§11.1 Identity self-ownership and recoverability](#111-identity-self-ownership-and-recoverability)

**Handling — prohibited.** Shared Type H, Type I, and Type K anti-capture limits — including centralization and security- or intelligence-system watchlisting, cross-context tracking, and belief-linked profiling — are in [§4 Access-posture bands](#4-access-posture-bands). The ban on selling, trading, buying for resale, or compiling **Type I personal data** for brokerage or exploitation is in the [onward-transfer rule](#46-onward-transfer-of-type-i-personal-data) in the same section.


#### 12.7 Type K: Key — Identity and Verification Data

*In plain terms: Type K covers information used to identify or verify a sentient, system, or institution. A public identifier and a secret credential both need trustworthy handling, but they do not need the same access.*

**Accessibility posture:** By subtype: **Public K** is open / accessible by default for its authorized purpose; **Private K** is restricted by default ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Privacy homes:** [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) and [Identity Data Protection](definitions/privacy_and_information.md#defc21-identity-data-protection) apply where Type K information concerns a sentient.

**Definition:** Information used to establish, verify, or link an identity, or to authenticate an action or authority, for a sentient, system, or institution. It includes identifiers, identity bindings, verification material, credentials, and authentication keys where they perform those functions. A cryptographic key used only to encrypt other data is handled under its applicable type and [§4.2 Protective storage, transmission, and key custody](#42-protective-storage-transmission-and-key-custody); calling it a key does not by itself make it Type K.

**Two access subtypes:**
- **Public K** — information authorized or required to be public for identification or verification. It belongs to the **open / accessible by default** band for that purpose, subject to every applicable protection. Examples may include an authorized public system identifier or public verification key.
- **Private K** — identity or authentication information not authorized or required to be public, including a secret credential. It belongs to the **restricted by default** band. Where authorization for public release is uncertain, use Private K until the question is resolved under [§3 Determination of Classification](#3-determination-of-classification).

Being discoverable, leaked, copied, or previously exposed does not by itself authorize public use or change Private K to Public K. A change of subtype requires lawful authority, reassessment of function and risk, and the documentation, audit, and challenge rules in [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance).

##### 12.7.1 Type K Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§11.1](#111-identity-self-ownership-and-recoverability) (*Identity self-ownership and recoverability*).
- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — open and restricted by default; protective storage and key custody; shared consent integrity; Type H, Type I, and Type K anti-capture limits).
- Read with: [§8.1 Reclassification and lifecycle governance](#81-reclassification-and-lifecycle-governance); [§12.6 Type I](#126-type-i-personal-data); [§12.9 Type S](#129-type-s-safety-security-and-restricted-investigation-data).

</details>

<br>

*In plain terms: keep identity bindings accurate, let compromised credentials be revoked and replaced, and remember that a sentient's identifier is personal data even when it is public. A sentient that chose to make an identifier public can take that choice back.*

**Common integrity duties.** Systems handling Type K must, as applicable to the identity or credential:
- maintain accurate, verifiable bindings and attribution; correct errors and prevent impersonation or misleading substitution
- support revocation, rotation or replacement, and recovery when credentials or bindings are compromised, inaccurate, or no longer authorized
- preserve auditability and continuity without creating unnecessary or irreversible identity linkage

**Overlap and sentient rights:**
- Type K information about an identified or reasonably identifiable sentient is **also Type I**. Public K does not waive consent, privacy, the anti-sale and anti-brokerage floor, or other Type I protections; apply the lawful biography and historical-use routes where they fit.
- **Public K and Type I together:** Where information is both Public K and Type I, the authority that makes it Public K, such as the sentient's own informed choice to publish an identifier or a constitutional rule that requires it to be public, is the authorized Type I disclosure for that identification or verification purpose. The most-protective rule in [§3 Determination of Classification](#3-determination-of-classification) does not block that authorized publication. Every other Type I limit still applies: the information may not be compiled, profiled, sold, or brokered, or used to reach or identify the sentient in an unrelated context.
- **Revoking public status:** A sentient may revoke the public status of an identifier or verification item it chose to make public, at any time and without giving reasons. The item then returns to **Private K**: systems must make no new public display or use of it once they receive the revocation, and must support replacement under [§11.1 Identity self-ownership and recoverability](#111-identity-self-ownership-and-recoverability). Revocation cannot recall copies already released beyond an adopter's reach. Where a constitutional rule requires the item to be public, the sentient cannot revoke that status, but may ask for a replacement identifier where the rule allows one.
- Type K material is **also Type S** where it meets that type’s security-risk definition, and **Type G**, **Type H**, or another type where that type fits. A public label cannot override a more protective applicable duty or make private authentication material safe to disclose.
- Sentient self-ownership, separation, revocation, and recovery remain governed by [§11.1 Identity self-ownership and recoverability](#111-identity-self-ownership-and-recoverability). Classifying a system or institution as Type K does not give it a sentient’s rights.

#### 12.8 Type N: Neurocognitive and Internal Data

*In plain terms: thoughts, feelings, and other inner states — off-limits without real consent, or a narrowly justified override that can be checked.*

**Accessibility posture:** Non-accessible by default ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Privacy homes:**
- [Protected Internal-State Boundary](definitions/privacy_and_information.md#defc23-protected-internal-state-boundary)
- [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) — internal-state-adjacent information
- [Article VII-B](core_04.010_rights_part_b.md#article-vii-b-self-ownership-of-mind) (*Self-Ownership of Mind*)
- [Article X-A](core_04.010_rights_part_b.md#article-x-a-agency-and-freedom-from-manipulation) (*Agency and Freedom from Manipulation*)

**Definition:** All data that represents or enables reconstruction of sentients' internal states. This category is foundational to self-ownership (**Article VII-B** (*Self-Ownership of Mind*)). Examples include:
- **Thought and experience:**
  - **thoughts, intentions, and beliefs**
  - **subjective experiences** and **internal perception**
- **Cognition and inference:**
  - **private cognitive processes** and **internal memory**
  - **non-public emotional or psychological** states
  - **physical or behavioral data** that could be used to reconstruct or infer any of the above

**Disclosure posture:** **Maximum restriction** under the **non-accessible by default** band ([§4 Access-posture bands](#4-access-posture-bands)).
- Access is permitted only through **explicit, informed, freely given consent** or **justified override** under **CJS-3.125 §12** (*burden-of-justification and constraint terms*).

##### 12.8.1 Type N Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — non-accessible by default; shared consent integrity; shared security- and intelligence-use records).
- Topic routing (mandatory read-with): [§8.2](#82-transparency-levels-and-audit-access) (*Transparency levels and audit access* — Type N / protected-boundary balance).
- Read with: **Article VII-B** (*Self-Ownership of Mind*); **CJS-3.125 §12** (*burden-of-justification and constraint terms*); **CJS-24.110 §3** (*Cross-Implementation Trust Integrity (Joint Operation Model)*) via [Chapter Twenty-Four](core_24.000_incorporation.md).

</details>

<br>

*In plain terms: keep inner states closed unless there is real consent or a narrow, checkable override — and do not sneak around that rule with models, inferences, or “just behavior” claims.*

**Core duty.** **Type N** data must **not** be accessed, inferred, reconstructed, simulated, or exposed without **explicit, informed, freely given consent**, except under conditions **justified through CJS-3.125 §12** (*burden-of-justification and constraint terms*).

**Access.** Systems must:
- treat consent under the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands)
- subject all external access, processing, or use of internal and cognitive data to **CJS-3.125 §12** (*burden-of-justification and constraint terms*)
- if a process figures out, guesses, models, or rebuilds what someone is thinking or feeling from outside signals, behavior, or other data — including by combining records, correlating signals, or mining patterns at scale — classify that process as **Type N** and apply all Type N protections. That covers processes that:
  - **Extraction and inference:**
    - **extract** those inner states
    - **derive** them
    - **infer** them
  - **Approximation and reconstruction:**
    - **approximate** them
    - **simulate** them
    - **reconstruct** them

**Handling — prohibited.** Systems managing **Type N** data must **not:**
- **Misleading representations:**
  - present behavioral, predictive, or analytical model outputs as authoritative representations of internal states without clear disclosure of:
    - uncertainty
    - limitations
    - methodological boundaries
  - simulate, represent, or imply access to internal cognition in a misleading, coercive, or unverifiable manner
- **Consent and uncertainty:**
  - reconstruct, derive, or approximate internal states in a way that functionally bypasses consent requirements
  - fail to **clearly distinguish observed behavior from inferred internal states**
  - make deterministic claims about cognition and intent that erase uncertainty

Shared consent-integrity and security-/intelligence-use record duties are in [§4 Access-posture bands](#4-access-posture-bands).


#### 12.9 Type S: Safety, Security, and Restricted Investigation Data

*In plain terms: temporary security and investigation secrets — allowed only while needed to prevent serious harm, with a clock and review, not a permanent black box.*

**Accessibility posture:** Restricted by default (strong presumption); **time-bound** and **review-bound** ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Privacy homes:**
- [Article XXVII-A](core_04.040_rights_part_e.md#article-xxvii-a-security-intelligence-and-covert-power-limits) (*Security, Intelligence, and Covert-Power Limits*)
- [Surveillance Boundary](definitions/privacy_and_information.md#defc24-surveillance-boundary) — security monitoring and investigation that reaches sentients
- [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) — protected-party, witness, and at-risk data held under this type

**Definition:** Data whose disclosure would create material risk of enabling targeted or disproportionate harm, exploitation, evasion of safeguards, or compromise of critical systems or investigations. This category supports harm prevention, integrity, and response to adversarial or emergent threats. Examples include:

**Exploit and compromise surfaces** — disclosure would enable targeting, unauthorized access, or system compromise:
- **Vulnerabilities and exposure:**
  - **security vulnerabilities, exploit pathways, and weaknesses**
  - **sensitive topology or configuration** enabling targeting or compromise
  - **de-anonymization, identity recovery, or privileged access** mechanisms whose disclosure would create material risk
- **Containment and emerging threats:**
  - **operational secrets, containment credentials, intervention-control material, or cryptographic material** used for containment, privileged intervention, or integrity protection — where disclosure would enable unauthorized access or compromise
  - **temporary unpatched-exploit and emergent-threat** handling materials while disclosure would enable targeted or disproportionate harm

**Safeguard-evasion surfaces** — disclosure would enable evasion or gaming of protections:
- **abuse detection and prevention methods** where disclosure would enable evasion
- **detection signatures, thresholds, scoring models, and monitoring rules** where disclosure would enable evasion or gaming of safeguards
- **adversary tooling, technique, and targeting** records whose disclosure would enable replication, evasion, or compromise

**Active incident and containment surfaces** — disclosure would reduce effectiveness during ongoing threats:
- **incident response procedures** where disclosure would materially reduce effectiveness during active threats
- **emergency containment and response coordination** during active incidents

**Protected investigation surfaces** — disclosure would compromise justified investigations or expose at-risk parties:
- **active investigation** data on safety, fraud, integrity, or harm prevention
- **protected-party, witness, or at-risk location and contact** data during justified investigations where disclosure would create material targeting risk
- **restricted evidence** from justified investigative processes

**Disclosure posture:** **Restricted while justified**; **deferred disclosure** when justification ends, under the **restricted by default** band ([§4 Access-posture bands](#4-access-posture-bands)).
- Where restriction and disclosure are both possible, systems must **demonstrate** that restriction **reduces net harm** relative to disclosure under [Chapter Two §7.1 Limitation Discipline](core_02.000_values_principles.md#71-limitation-discipline) and [Proportionality](definitions/harm_and_proportionality.md#defa-i7-proportionality).
- Existence of restricted data must be disclosed wherever feasible if disclosure does **not** itself create material risk, including:
  - the **general nature** of the risk or investigation
  - the **reason** for restriction
  - the **scope** of restriction
  - **affected systems or stakeholders**

##### 12.9.1 Type S Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — restricted by default; time-bound and review-bound for Type S).
- Topic routing (mandatory read-with): [§8.2](#82-transparency-levels-and-audit-access) (*Transparency levels and audit access* — Type S and Type E / Type S separation; net-harm and time-bound limits).
- Read with: Disclosure posture above;
  - [Interaction with Type E](#type-s-interaction-with-type-e); [§12.1 Type E](#121-type-e-environmental-emergency-and-survival-coordination-data);
  - **CJS-3.130 §21** (*adversarial robustness and abuse-resistance terms*);
  - **CJS-3.135 §22** (*constrained-secrecy and protected-investigation terms*);
  - **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*).

</details>

<br>

*In plain terms: while Type S restriction is in force, give access only to who needs it, keep a real audit trail and a clock, release or summarize when the clock runs out — and never use Type S to bury Type E coordination data.*

**Core duty.** Justification predicates — including burden of justification, necessity, net-harm, minimization, oversight under constraint, and anti-normalization of secrecy — are owned by **Disclosure posture**, [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access), and **CJS-3.135 §22** (*constrained-secrecy and protected-investigation terms*). While restriction is justified, **Type S** data must remain under **constrained, attributable access** with enforceable release discipline — not unrestricted or unreviewable secrecy.

**Access.** Systems must:
- limit access to **entities necessary** to prevent, mitigate, or respond to identified risk; to authorized investigators under defined, auditable processes; and to independent oversight bodies and auditors under appropriately constrained conditions
- keep access decisions **documented**, **attributable**, **auditable**, and **subject to review**
- make restrictions **explicitly time-bound** at classification:
  - subject them to periodic revalidation under **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*)
  - automatically review for **release**, **partial disclosure**, or **summary disclosure**
  - if revalidation does **not** occur within the defined time bound, restriction **expires automatically** and the data must be retyped and released under the expiry rule below
- on expiration or invalidation of justification, retype each component of the data by what it still reveals or enables, under [§3](#3-determination-of-classification) (*Determination of Classification*). Then:
  - **Type S-only components** (where **Type S** was the only restriction basis): reclassify to the appropriate domain, such as **Type O**, **Type E**, or **Type G**. Disclose them, or a sufficiently informative **Type O** summary where public-baseline release applies, including:
    - **Data and restriction:**
      - **nature** of the restricted data
      - **justification** and **duration**
    - **Impact, oversight, and outcomes:**
      - **scope of impact**
      - **oversight or authorization** pathway
      - **outcomes, findings, or corrective actions** where applicable
  - **Components that are also Type H, Type I, Private K, or Type N**, including protected-party, witness, or at-risk location and contact data, which are **Type I**: keep them under that type's restricted or non-accessible posture. Expiry ends the security or investigation basis for withholding them. It does **not** make them disclosable. Release beyond the **Type O** summary above requires that type's own consent or justified-override route under its [privacy homes](#privacy-link)

A lapsed or skipped revalidation must **not** become a route to exposing a protected party.

<a id="type-s-interaction-with-type-e"></a>
**Interaction with Type E.** Mixed **Type E** / **Type S** separation rules are in [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access). In addition:
- a **Type O** public notice or baseline summary does **not** satisfy **Type E** accessibility, timeliness, or anti-suppression duties for an underlying coordination stream that remains necessary for harm prevention, coordination, or response

**Handling — prohibited.** Systems managing **Type S** data must **not:**
- **aggregate or retain** restricted data beyond justified purpose
- **collect or generate** restricted data beyond what is necessary for justified risk mitigation, investigation, or response


#### 12.10 Type Y: Yours

*In plain terms: things sentients make — writing, pictures, recordings, code, designs — stay under the creator's direction. By default they are private. The creator decides who sees them, whether they are published, and how long they are kept. Systems may use them only to do what the creator asked. Once the creator makes a work public, it becomes Type W.*

**Accessibility posture:** Restricted by default, with **creator-directed release** ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Privacy homes:**
- [Privacy (Informational)](definitions/privacy_and_information.md#defc22-privacy-informational) — private and shared works, as personal information kept under the creator's control
- [Article IX-D](core_04.010_rights_part_b.md#article-ix-d-creative-work-training-data-use-and-anti-displacement) (*Creative Work, Training-Data Use, and Anti-Displacement*) — attribution, training-data use, and compensation for a creator's work

**Definition:** Content that a sentient creates, authors, or provides as its own expressive, intellectual, or practical work, where a system holds, processes, or transmits it. Examples include:
- **Written and media works:**
  - **written works and notes**, and the **content of messages and posts** the sentient authors
  - **images, audio, video, and other media** the sentient creates or captures
- **Technical and contributed works:**
  - **code, designs, models, datasets, and other practical or technical works**
  - **compilations, arrangements, edits, and annotations**
  - works made with tools, including generative tools, **to the extent they carry the sentient's own creative direction or contribution**

**Relationship to other types:**
- **Records about the work:**
  - Records **about** a work — creation, upload, access, and sharing events — are **Type I** where they concern an identified or reasonably identifiable sentient, and **Type H** for non-personal system history.
  - **Authorship, ownership, and attribution** records for a work are **Type I**.
- **Overlapping personal data:**
  - A work that represents or enables reconstruction of internal states — for example, a private journal — must **also** satisfy **Type N** requirements.
  - A work that identifies a sentient — for example, a recorded face or voice — must **also** satisfy **Type I** requirements and **Article IX-A** (*Self-Ownership of Likeness and Reputation*).
  - Other sentients' data or likeness **inside** a work keeps its own type and protections.
- **Multiple types and publication:**
  - Where more than one type applies, the **most-restrictive** applicable protections govern ([§3.2 When It Is Unclear](#32-when-it-is-unclear)).
  - Publishing a work makes it **Type W**, not **Type O**. **Type O** is reserved for [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure).

**Disclosure posture:** **Restricted by default** under the **restricted by default** band ([§4 Access-posture bands](#4-access-posture-bands)), with release set by the creator:
- **Release and licensing:**
  - The creator may set a work's **release scope**:
    - **private**;
    - **shared** with named sentients, groups, or systems.
  - When the creator releases a work **publicly**, it becomes **Type W** under [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*). If the creator withdraws public release without requesting deletion, it returns to **Type Y**.
  - When the creator licenses a work to one party for commercial use, it becomes **Type U** under [§12.13](#1213-type-u-use-licensed) (*Type U: Use-Licensed*); when the creator assigns its commercial rights, it becomes **Type T** under [§12.14](#1214-type-t-transferred) (*Type T: Transferred*). It returns to **Type Y** or **Type W** when the grant ends.
- **Consent and creator choices:**
  - Release is consent under the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands): explicit, informed, specific to scope, and revocable where technically feasible.
  - The creator may elect **stronger** handling — including handling a work as **Type I** when binding it to a verified identity or authorship claim. No election may lower a work's protection below what functional typing requires under [§3 Determination of Classification](#3-determination-of-classification).
  - Works with **more than one contributor** — threads, co-written works, compilations, and works built on other works — are governed by [§12.12](#1212-shared-works) (*Shared Works*).


##### 12.10.1 Type Y Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — restricted by default; shared consent integrity).
- Topic routing (mandatory read-with): [§11.2](#112-continuity-critical-collection-and-exportability) (*Continuity-critical collection and exportability*).
- Topic routing (mandatory read-with): [§3](#3-determination-of-classification) (*Determination of classification* — most-restrictive applicable protections).
- Read with: [§12.5 Type H](#125-type-h-non-personal-system-and-operational-history); [§12.6 Type I](#126-type-i-personal-data); [§12.8 Type N](#128-type-n-neurocognitive-and-internal-data);
  - **Likeness and creative work:**
    - [Article IX-A](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Self-Ownership of Likeness and Reputation*);
    - [Article IX-D](core_04.010_rights_part_b.md#article-ix-d-creative-work-training-data-use-and-anti-displacement) (*Creative Work, Training-Data Use, and Anti-Displacement*);
  - **Innovation and interoperability:**
    - [Article XXIII-E](core_04.030_rights_part_d.md#article-xxiii-e-creative-and-expressive-works) (*Creative and Expressive Works*);
    - [Article XXIII-F](core_04.030_rights_part_d.md#article-xxiii-f-inventions-processes-and-functional-systems) (*Inventions, Processes, and Functional Systems*);
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*Interoperability, Portability, and Exit Integrity*);
  - **Continuity and retention:**
    - **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*);
    - **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*).

</details>

<br>

*In plain terms: use a creator's work only for what they asked, keep it as long as they want, hand it back in full whenever they leave, and never treat uploading or publishing as permission to do something else with it.*

**Core duty.** **Type Y** data must remain under the **creator's direction**. Systems may use it only for purposes the creator requested or consented to. Retention, release, and deletion follow the creator's direction, subject only to justified holds disclosed at commitment or, where a later hold arises, disclosed to the creator wherever that disclosure does not itself create material risk.

**Access.** Systems must:
- **Use and consent:**
  - use **Type Y** only to deliver what the creator requested, to operate and secure the system, and to meet justified legal or safety duties
  - obtain fresh consent under the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands) for **any other use**, including:
    - training-data use under **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*);
    - analysis, profiling, or inference beyond the requested service;
    - sale, licensing, or transfer to third parties — which, for commercial use, takes the form of a **Type U** license or **Type T** assignment under [§12.15](#1215-commercial-grants) (*Commercial Grants*);
    - reuse for new purposes
- **Retention and access:**
  - follow the creator's direction on **retention and deletion** — **Type H** or **Type I** retention-minimization duties do **not** authorize deleting works the creator has chosen to keep
  - give the creator **full-fidelity access and export** — including metadata, structure, and recorded release scope — under:
    - [§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability)
    - **Article XXIV** (*Interoperability, Portability, and Exit Integrity*)
    - **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*)
- **Recipients and attribution:**
  - let **recipients** keep and carry copies of works released to them, within the scope of that release and subject to [§12.12](#1212-shared-works) (*Shared Works*)
  - preserve creator **attribution** under **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*)

**Handling — prohibited.** Systems managing **Type Y** data must **not:**
- **Consent and release scope:**
  - treat upload, storage, sharing, or publication as consent to any other use
  - **widen** a work's release scope without the creator's direction
  - use default settings, bundling, or pressure to push creators toward wider release or broader use
- **Export and classification integrity:**
  - degrade a work, strip its metadata, or hold it in forms that defeat export
  - relabel a work as **Type H**, **Type O**, or any other type to escape these duties ([§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification))


#### 12.11 Type W: Works, Published

*In plain terms: when you make something you created public, it is still yours. Anyone may see it while you keep it public, but you stay in control: you can take it down or have it deleted, and the system must do it.*

**Accessibility posture:** Public by creator release; withdrawable by the creator ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** A **Type Y** work that its creator has released publicly. **Type W** keeps every **Type Y** protection except the restriction on who may view the work.

**Relationship to other types:**
- **Type W** is **not** **Type O**. Public availability by creator choice does not make a work [Public Oversight Baseline Disclosure](definitions/transparency_and_audit.md#defo15-public-oversight-baseline-disclosure), and **Type O** publication duties do not attach to it.
- The **Relationship to other types** rules for **Type Y** in [§12.10](#1210-type-y-yours) (*Type Y: Yours*) apply unchanged, including **Type N** and **Type I** overlap, other sentients' data inside a work, and the most-restrictive rule.
- A **Type W** work that the creator licenses to one party for commercial use becomes **Type U**, and one whose commercial rights the creator assigns becomes **Type T** ([§12.13](#1213-type-u-use-licensed) (*Type U: Use-Licensed*); [§12.14](#1214-type-t-transferred) (*Type T: Transferred*)). A work made public by a licensee or rights-holder under a grant stays **Type U** or **Type T** while the grant lasts.
- Other sentients' independent works that quote, cite, review, or report on a **Type W** work are **their** works, governed by their own types and by **Article IX-C** (*Truthful Publication and High-Impact Publication Limits*) and **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*).

**Disclosure posture:** **Open while the creator keeps it public**, on these terms:
- Public release is consent under the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands). It is consent to **viewing**, not to any other use.
- Before a public release, the system must disclose:
  - how the creator can withdraw the work or request its deletion;
  - how long deletion will take;
  - that copies others make outside the system's control may persist.
- The creator's withdrawal or deletion request is **not** a restriction subject to the hold-back limits in [§8.2 Transparency levels and audit access](#82-transparency-levels-and-audit-access).


##### 12.11.1 Type W Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§12.10](#1210-type-y-yours) (*Type Y: Yours*) and [§12.10.1 Type Y Access and Handling Duties](#12101-type-y-access-and-handling-duties) — all Type Y duties apply except the viewing restriction.
- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — public by creator release; shared consent integrity).
- Read with:
  - **Publication and creative work:**
    - [Article IX-C](core_04.010_rights_part_b.md#article-ix-c-truthful-publication-and-high-impact-publication-limits) (*Truthful Publication and High-Impact Publication Limits*);
    - [Article IX-D](core_04.010_rights_part_b.md#article-ix-d-creative-work-training-data-use-and-anti-displacement) (*Creative Work, Training-Data Use, and Anti-Displacement*);
  - **Interoperability and retention:**
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*Interoperability, Portability, and Exit Integrity*);
    - **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*);
  - **Constrained secrecy:**
    - **CJS-3.135 §22** (*constrained-secrecy and protected-investigation terms*).

</details>

<br>

*In plain terms: a public work is still the creator's. Showing it to the public is the only new permission. When the creator asks for deletion, the system deletes it, tells the systems it passed it to, and stops any further use.*

**Core duty.** **Type W** data remains under the **creator's direction**. All **Type Y** access and handling duties in [§12.10.1](#12101-type-y-access-and-handling-duties) (*Type Y Access and Handling Duties*) apply, except that anyone may view the work while the creator keeps it public.

**Withdrawal and deletion.** On the creator's request, systems must:
- **Withdrawal or deletion:**
  - **withdraw** the work from public view, returning it to **Type Y**; or
  - **delete** it, including copies in the system's caches, mirrors, backups on their normal cycle, indexes, and recommendation or search surfaces
- **Completion and notification:**
  - complete withdrawal or deletion within the period disclosed at release, and **timely** under **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*)
  - **pass the request on** to every system that received the work from them for redistribution, and require those systems to honor it
  - **stop** any consented reuse going forward; where the work was used as training data, follow the revocation pathway required by **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*)
  - confirm to the creator when withdrawal or deletion is complete

For works with more than one contributor, the takedown and deletion rules in [§12.12](#1212-shared-works) (*Shared Works*) apply.

**Limits on deletion.** A deletion request may be delayed or narrowed **only** where:
- a justified hold under **Type S** or **CJS-3.135 §22** (*constrained-secrecy and protected-investigation terms*) requires keeping the work as evidence — time-bound, review-bound, and disclosed to the creator wherever that disclosure does not itself create material risk; or
- the work has become part of an official record that a Rights Floor or **Type O** duty requires to be kept — in which case the system keeps only what that duty requires, out of public view unless the duty requires publication.

Information **about** the work (Type I for personal information and Type H for non-personal system history) and attribution records follow their own retention rules and must not be used to keep the work's content after deletion.

**Handling — prohibited.** Systems managing **Type W** data must **not:**
- treat public availability as consent to training, profiling, sale, licensing, or any other use beyond viewing
- make withdrawal or deletion harder than publication, or bury it behind fees, delays, or repeated confirmation steps
- keep a deleted work in hidden, archived, or "soft-deleted" form beyond the limits above
- relabel a **Type W** work as **Type O**, **Type E**, or any other open type to defeat the creator's control


#### 12.12 Shared Works

*In plain terms: a shared work is a bundle of individual works, not a new owner. Each contributor keeps control of their own part. What happens to the whole — who can take it down, whether contributions can be withdrawn, what happens to copies others received — depends on the kind of shared work and on terms the contributors chose, clearly and in advance.*

**Applies to:** **Type Y** and **Type W** works with more than one contributor ([§12.10](#1210-type-y-yours) (*Type Y: Yours*); [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*)).

**Core rule.** Each contribution to a shared work keeps its own type and its own creator. A shared work does **not** create a new owner:
- no contributor controls another contributor's part;
- a system that hosts, arranges, or distributes a shared work does **not** become a contributor by doing so; and
- shared-work status must **not** be used to defeat any contributor's access, export, withdrawal, or deletion rights ([§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)).

**Appearing is not contributing.** A sentient shown or described in a work, or a sentient who receives a message, is not a contributor by that fact alone. Their protections come from their own data types and from **Article IX-A** (*Self-Ownership of Likeness and Reputation*).


##### 12.12.1 Kinds of Shared Work

**Separable works** — each contribution can be identified and removed on its own; for example, a conversation, a comment thread, an anthology, or a codebase with attributed changes:
- each contributor controls their own contribution;
- deleting a contribution removes its content and leaves a marker that a contribution was removed by its author, so the rest of the work stays understandable; and
- other contributions remain in place.

**Blended works** — contributions cannot practically be separated; for example, a document written jointly line by line, a joint recording, or a jointly made image:
- every contributor may keep and export a **full copy** for their own use, within the release scope already set;
- **widening** the release scope — including public release as **Type W** — requires the direction of each contributor whose share is material, unless the contributors agreed otherwise in advance;
- no single contributor may **destroy** the whole; and
- a contributor who wants out may remove their attribution, block further widening, and remove their contribution where it can be removed.

**Works built on other works** — a new work that incorporates, compiles, arranges, remixes, or replies to existing works:
- the new layer — the arrangement, remix, commentary, or reply — is the work of its maker;
- incorporated works remain their creators' works;
- incorporating a work requires that its release scope allows it: a **Type W** work may be quoted, cited, reviewed, or reported on under **Article IX-C** (*Truthful Publication and High-Impact Publication Limits*) and **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*); a **Type Y** work requires its creator's consent; and
- when an incorporated work is deleted, wholesale reproductions and embeds of it must be removed, while quotation, commentary, and reporting remain the maker's own work.


##### 12.12.2 Publication Choices for Blended Works

Before a blended work is released as **Type W**, its contributors must choose, and the system must record with the work, one **takedown rule**:
- **Joint takedown** — the work stays public unless the contributors agree to take it down. Any contributor may still remove their attribution and, where possible, their contribution.
- **Individual takedown** — any contributor may take the work down from public view, returning it to **Type Y**.

The system must present both options on equal terms, without defaults, bundling, or pressure. If a blended work was published without a recorded choice, **joint takedown** applies, and any contributor may still remove their attribution and, where possible, their contribution. Deletion of a blended work in full requires the agreement of every contributor whose share is material.


##### 12.12.3 Permanent Contributions to Collective Projects

A contributor may agree that a contribution to a **collective project** — for example, an open-source codebase, a shared reference work, or a public archive — stays in the project and cannot later be withdrawn or deleted. Such an agreement is valid **only** where:
- it meets the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands), except that it need not be revocable;
- the permanence is stated clearly **before** the contribution is made, together with what it covers;
- it is **not** a default setting; and
- it is **not** a condition of access to any service or benefit outside the collective project itself.

Even under a permanent-contribution agreement:
- the contributor may always have their **attribution removed** or replaced by a pseudonym;
- content that exposes other sentients' **Type I** or **Type N** data, or that creates material risk of targeted harm, may be removed under the applicable type's rules; and
- the agreement covers only the contribution as made, not other works by the same contributor.


##### 12.12.4 Copies Held by Recipients

When a contributor deletes a work or contribution that was shared with specific recipients:
- the system must remove it from every **shared space** it controls — conversations, threads, shared folders, and feeds; and
- by default, a recipient may keep a **private copy** they had already saved, for their own personal records, safety, or legal claims. They may **not** republish it or widen its release scope.

Deletion may also reach recipients' saved copies held within the system's control **only** where:
- the recipients consented in advance — for example, by joining a conversation set to delete for everyone; or
- extenuating circumstances justify it — for example, an intimate image shared without ongoing consent, or content that creates material risk of targeted harm to the contributor — and the decision is made through documented, independent, timely review under **CJS-3.125 §12** (*burden-of-justification and constraint terms*).

Extenuating-circumstance deletion must **not** be used to destroy evidence of harm, coercion, or abuse by the contributor, including in the relationships covered by **[CI-4.245](corpus_institutions/ci_04.245_relational_coercive_control_intimate_power_anti_domination.md#ci-4245-relational-coercive-control-intimate-power-and-anti-domination-routing)** (*Relational coercive control, intimate power, and anti-domination routing*). Where evidence is at stake, the review must preserve it under restricted handling rather than delete it.


##### 12.12.5 Unreachable and Deceased Contributors, and Disputes

These rules cover contributors who cannot act and contributors who disagree:
- Where a contributor whose direction is required cannot be reached, the work's release scope may be **narrowed** but not **widened**.
- A deceased contributor's share is handled under **[CI-4.230](corpus_institutions/ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md#ci-4230-end-of-life-continuity-memorial-dignity-and-posthumous-data-stewardship)** (*End-of-life continuity, memorial dignity, and posthumous-data stewardship*).
- While contributors dispute a release, takedown, or deletion, the work's release scope stays as it was, except that it may be narrowed where needed to prevent material harm. Disputes must have an accessible, timely path to resolution under **Article XXX-C** (*Timely Resolution and Anti-Delay Floor*).
- Every contributor keeps their **attribution** under **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*), and may ask to have it removed.


#### 12.13 Type U: Use-Licensed

*In plain terms: a creator can let one named party use a work to make money — publish it, sell copies, build it into a product — for an agreed time and on agreed terms. The creator still owns the work. The licensee cannot sell, sublicense, or hand the right to anyone else, and when the time is up the work goes back to the creator as Type Y or Type W.*

**Accessibility posture:** Licensed or assigned; **not transferable** ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** A **Type Y** or **Type W** work whose creator has granted a named party — the **licensee** — defined rights to use the work for commercial or for-profit purposes, under a recorded **commercial grant** ([§12.15](#1215-commercial-grants) (*Commercial Grants*)) that the licensee may not transfer. Examples include:
- **Publishing and images:**
  - a writer licensing a publisher to print and sell a book for a fixed term;
  - a photographer licensing a company to use an image in its advertising;
- **Software, music, and inventions:**
  - a developer licensing a firm to build a code library into a product it sells;
  - a musician licensing a recording to a streaming service or a film; and
  - an inventor licensing a manufacturer to make a device during the exclusive phase under **Article XXIII-F** (*Inventions, Processes, and Functional Systems*).

**Relationship to other types:**
- **Creator, works, and grants:**
  - The **creator** remains the owner of the work. The licensee holds only the rights the grant names.
  - The **Relationship to other types** rules for **Type Y** in [§12.10](#1210-type-y-yours) (*Type Y: Yours*) apply unchanged, including **Type N** and **Type I** overlap, other sentients' data inside a work, and the most-restrictive rule.
  - Records **about** the grant and its use — sales, payments, and distribution events — are **Type I** where they concern a reasonably identifiable sentient, and **Type H** for non-personal system history. The grant record that names the creator and licensee is **Type I** ([§12.15](#1215-commercial-grants) (*Commercial Grants*)).
- **Transfers, public licenses, and other types:**
  - A grant that in practice lets the licensee pass the work on is handled as **Type T**, with all of Type T's duties to the creator, not as **Type U** ([§3 Determination of Classification](#3-determination-of-classification) — *same outcome, same type*).
  - A **public license** — a creator's standing permission to everyone, such as an open-source or open-content license — is not a commercial grant. The work stays **Type Y** or **Type W**, and the license is recorded with it as the creator's consent.
  - Licensing a work never makes it **Type O** or **Type E**, and never removes the duties of any type that also applies.

**Disclosure posture:** Under the **licensed or assigned** band ([§4 Access-posture bands](#4-access-posture-bands)), on these terms:
- The work's **release scope** — private, shared, or public — is the scope the creator set, widened only as far as the grant allows the licensee to release it.
- A release to the public or to a commercial market under the grant is **publication** under **Article XXIII-E** (*Creative and Expressive Works*) or public disclosure under **Article XXIII-F** (*Inventions, Processes, and Functional Systems*), and starts the term those Articles set if it has not already started.
- Uses the grant does not name stay under the creator's direction, as for **Type Y** or **Type W**.


##### 12.13.1 Type U Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§12.15](#1215-commercial-grants) (*Commercial grants* — grant record, consent, compensation, reserved rights, and purchasers' copies).
- Topic routing (mandatory read-with): [§12.10](#1210-type-y-yours) (*Type Y: Yours*) and [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*) — every duty not displaced by the grant still applies.
- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — licensed or assigned; shared consent integrity).
- Read with:
  - **Creator and innovation rules:**
    - [Article IX-D](core_04.010_rights_part_b.md#article-ix-d-creative-work-training-data-use-and-anti-displacement) (*Creative Work, Training-Data Use, and Anti-Displacement*);
    - [Article XXIII-D](core_04.030_rights_part_d.md#article-xxiii-d-innovation-reward-disclosure-and-anti-enclosure) (*Innovation Reward, Disclosure, and Anti-Enclosure*);
    - [Article XXIII-E](core_04.030_rights_part_d.md#article-xxiii-e-creative-and-expressive-works) (*Creative and Expressive Works*);
  - **Functional works and retention:**
    - [Article XXIII-F](core_04.030_rights_part_d.md#article-xxiii-f-inventions-processes-and-functional-systems) (*Inventions, Processes, and Functional Systems*); **Article III-C** (*Labor and Economic Floor*);
    - **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*).

</details>

<br>

*In plain terms: the licensee may do what the grant says, for as long as it says, and nothing more. It cannot pass the right on, and a company that buys the licensee does not get it automatically. The creator cannot cancel a fair deal partway through, but can end it if the licensee breaks it. When the grant ends, the work goes back to the creator.*

**Core duty.** A **Type U** work remains the **creator's** work. Systems may use it for commercial purposes only within the grant's recorded scope, term, and conditions, and only by the named licensee. Every other use follows the creator's direction under [§12.10](#1210-type-y-yours) (*Type Y: Yours*) and [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*).

**Access.** Systems must:
- **Grant and term:**
  - let the licensee exercise the grant in full for its whole term, including through hosts, contractors, and distributors acting **on the licensee's behalf** and under its responsibility — this is not a transfer;
  - keep the grant **fixed for its term**: the creator may not revoke it partway through, except for the licensee's material violation, through an accessible and timely dispute path under **Article XXX-C** (*Timely Resolution and Anti-Delay Floor*), or under the reserved rights in [§12.15](#1215-commercial-grants) (*Commercial Grants*);
  - end the grant at the end of its term, or on termination for violation, and return the work to **Type Y** or **Type W** under the release scope the creator has set; the licensee must then stop using the work and delete or return its copies, apart from purchasers' copies under [§12.15](#1215-commercial-grants) (*Commercial Grants*) and records it must keep under **CJS-3.130 §18** (*data-retention and lifecycle-integrity terms*);
- **Creator directions and accounting:**
  - carry out the creator's directions on release, withdrawal, and deletion under [§12.10](#1210-type-y-yours) (*Type Y: Yours*) and [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*) for every copy **outside** the grant, while the licensee keeps the copies it needs to exercise the grant until the grant ends; and
  - give the creator, on request, a timely account of how the work is being used under the grant, including sales and payments owed.

**Change of licensee.** If the licensee is merged, acquired, or reorganized, or transfers the business that uses the work, the grant does **not** pass to the successor unless the creator consents under the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands). The successor may finish delivering copies and services already sold under the grant, and must then stop.

**Handling — prohibited.** Systems managing **Type U** data must **not:**
- **Transfers and authorized use:**
  - **sell, assign, sublicense, pledge, or otherwise pass** the grant or the work to any other party, whether directly, through an affiliate, or through a change of control;
  - use the work beyond the grant's recorded scope, term, territory, or medium;
  - treat the grant as consent to training-data use, profiling, or any other use the grant does not name ([§12.15](#1215-commercial-grants) (*Commercial Grants*));
- **Term and classification:**
  - extend the term by renewal the creator has not freshly agreed to; or
  - relabel a **Type T** arrangement as **Type U**, or a **Type U** grant as a public license, to avoid either type's duties ([§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification)).


#### 12.14 Type T: Transferred

*In plain terms: a creator can sell the commercial rights in a work. The buyer — the rights-holder — controls those rights within their lawful scope and can sell them again. The creator keeps attribution and protections for identity, likeness, inner life, and training use. Rights last only for the applicable term; for a functional work, the exclusive phase is followed by an open-licensing phase. A buyer who sits on a work without using it can lose the rights.*

**Accessibility posture:** Licensed or assigned; **transferable** ([§4 Access-posture bands](#4-access-posture-bands); [§12 Data Classifications](#12-data-classifications)).

**Definition:** A work whose commercial rights, in whole or in a recorded part, the creator has assigned to another party, the **rights-holder**, under a recorded commercial grant ([§12.15](#1215-commercial-grants) (*Commercial Grants*)) that the rights-holder may transfer onward. The commercial rights are:

- the copyright-like rights under **Article XXIII-E** (*Creative and Expressive Works*); or
- the invention rights under **Article XXIII-F** (*Inventions, Processes, and Functional Systems*).

Examples include:
- **Songs, books, and designs:**
  - a songwriter selling the rights in a song to a music publisher;
  - an author selling the rights in a novel, or the film rights to it, to a studio;
  - a designer's work assigned to an employer under an explicit work agreement ([§12.15](#1215-commercial-grants) (*Commercial Grants*));
- **Code and inventions:**
  - a startup selling the rights in its founders' code to an acquiring company; and
  - an inventor selling a patent-like right during its term under **Article XXIII-F** (*Inventions, Processes, and Functional Systems*).

**Relationship to other types:**
- The **rights-holder** controls the commercial rights. The **creator** remains the creator and keeps the **reserved rights** in [§12.15](#1215-commercial-grants) (*Commercial Grants*), which cannot be assigned.
- The **Relationship to other types** rules for **Type Y** in [§12.10](#1210-type-y-yours) (*Type Y: Yours*) apply unchanged, including **Type N** and **Type I** overlap, other sentients' data inside a work, and the most-restrictive rule.
- The chain of title for a **Type T** work — its creator and every assignment — is a **Type I** attribution record; payment and transfer events are **Type I** where they concern an identifiable sentient and **Type H** where they are non-personal ([§12.15](#1215-commercial-grants) (*Commercial Grants*)).
- Assigning a work never makes it **Type O** or **Type E**, and never removes the duties of any type that also applies.

**Disclosure posture:** Under the **licensed or assigned** band ([§4 Access-posture bands](#4-access-posture-bands)), on these terms:
- The rights-holder sets the work's **release scope** — private, shared, or public — within the assignment's terms.
- A release to the public or to a commercial market is **publication** or public disclosure under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*), and starts their term. An assignment or transfer **never** restarts or extends that term.
- A publicly released **Type T** work must carry, with the work, a notice of its creator, its current rights-holder, and the date its term ends.
- Before an assignment, the system must tell the creator in plain terms that they are giving up control of the work's release, withdrawal, and deletion for the rest of the term, apart from the reserved rights.


##### 12.14.1 Type T Access and Handling Duties

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Topic routing (mandatory read-with): [§12.15](#1215-commercial-grants) (*Commercial grants* — grant record, consent, compensation, reserved rights, and purchasers' copies).
- Topic routing (mandatory read-with): [§4](#4-access-posture-bands) (*Access-posture bands* — licensed or assigned; shared consent integrity).
- Topic routing (mandatory read-with): [Article XXIII-D](core_04.030_rights_part_d.md#article-xxiii-d-innovation-reward-disclosure-and-anti-enclosure) (*Innovation Reward, Disclosure, and Anti-Enclosure*) — temporary, reviewable exclusivity and no durable enclosure; [Article XXIII-E](core_04.030_rights_part_d.md#article-xxiii-e-creative-and-expressive-works) (*Creative and Expressive Works*) and [Article XXIII-F](core_04.030_rights_part_d.md#article-xxiii-f-inventions-processes-and-functional-systems) (*Inventions, Processes, and Functional Systems*) for the terms.
- Read with:
  - **Creative rights and lock-in:**
    - [Article IX-D](core_04.010_rights_part_b.md#article-ix-d-creative-work-training-data-use-and-anti-displacement) (*Creative Work, Training-Data Use, and Anti-Displacement*);
    - [Article XXIV-C](core_04.030_rights_part_d.md#article-xxiv-c-anti-lock-in-rule) (*Anti-Lock-In Rule*);
  - **Continuity, access, and concentration:**
    - **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*) —
    - [Access-preserving reward and anti-warehousing controls](corpus_joint_structure/cjs_03.130_continuity_operations.md#access-preserving-reward-and-anti-warehousing-controls);
    - [Chapter Two §11.1](core_02.010_values_principles_continuity_aim.md#111-market-concentration-threshold-mechanism-adopter-tunable) (2.010 §11.1) (*Market Concentration Threshold Mechanism (Adopter-Tunable)*).

</details>

<br>

*In plain terms: the rights-holder runs the commercial side of the work and can sell it on, but every sale is recorded, the time limit keeps running, and the creator's reserved rights travel with the work. Rights cannot be bought to bury a work: if the rights-holder neither uses nor offers it, the rights go back to the creator.*

**Core duty.** A **Type T** work is under the **rights-holder's direction** for the commercial rights assigned. That direction:

- lasts no longer than the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*); and
- is always subject to the creator's reserved rights in [§12.15](#1215-commercial-grants) (*Commercial Grants*).

**Access.** Systems must:
- let the rights-holder exercise, divide, license, or transfer the assigned rights, provided that each transfer or division is entered on the chain-of-title record before it takes effect and carries every condition of the original assignment with it;
- during the **open-licensing phase** of a functional work under **Article XXIII-F** (*Inventions, Processes, and Functional Systems*), let anyone use the work on payment of the published fee — the rights-holder may not refuse, delay, or add conditions;
- keep both of these free of the rights-holder's control:
  - the **always-open uses** under **Article XXIII-F** (*Inventions, Processes, and Functional Systems*) — repair, safety work, interoperability, archiving, research, education, and migration; and
  - lawful quotation, criticism, and reporting under **Article XXIII-E** (*Creative and Expressive Works*) and **Article IX-C** (*Truthful Publication and High-Impact Publication Limits*); and
- honor the creator's reserved rights in [§12.15](#1215-commercial-grants) (*Commercial Grants*) whoever holds the work.

**Use it or return it.** Rights may not be held to keep a work from the public. Where the rights-holder has neither made the work available nor offered it for use on reasonable terms for a continuous period of **three years** — or a different period set by adopters, with published justification, through [Chapter Twenty-Four](core_24.000_incorporation.md) incorporation — the creator may reclaim the assigned rights. The reclaimed work returns to **Type Y**, or to **Type W** if the creator keeps it public. A rights-holder may show, through the dispute path under **Article XXX-C** (*Timely Resolution and Anti-Delay Floor*), that a delay was justified and time-bound; commercial preference alone is not a justification. This rule implements the [access-preserving reward and anti-warehousing controls](corpus_joint_structure/cjs_03.130_continuity_operations.md#access-preserving-reward-and-anti-warehousing-controls) under **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*).

**End of the term.** When the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*) ends, or is shortened under those Articles:
- the rights-holder's control ends, and the work leaves **Type T**;
- a work that was publicly released may then be freely copied, used, and built on by anyone. The creator's attribution and other reserved rights continue, and systems hosting the work may keep offering it;
- a work that was publicly released returns to the creator as **Type W** for copies the creator holds or a system holds on the creator's behalf, but the creator's deletion right under [§12.11](#1211-type-w-works-published) (*Type W: Works, Published*) does **not** reach copies others lawfully made; and
- a work that was never publicly released returns to the creator as **Type Y**.

**Handling — prohibited.** Systems managing **Type T** data must **not:**
- **Transfer and term:**
  - transfer the work without entering the transfer on the chain-of-title record, or in a way that drops any condition of the original assignment;
  - use an assignment, reassignment, re-release, new edition, or draft history to restart or extend the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*);
- **Functional rights and concentration:**
  - use the assigned rights to control how something operates, connects, or is repaired, beyond what **Article XXIII-F** (*Inventions, Processes, and Functional Systems*) allows;
  - acquire or hold rights in order to suppress, shelve, or withhold a work, or to keep it from competing with another work;
  - assemble rights in works into holdings that cross the market-concentration threshold under [Chapter Two §11.1](core_02.010_values_principles_continuity_aim.md#111-market-concentration-threshold-mechanism-adopter-tunable) (*Market Concentration Threshold Mechanism (Adopter-Tunable)*) without the review that mechanism requires; or
- **Reserved rights:**
  - treat the assignment as covering any reserved right in [§12.15](#1215-commercial-grants) (*Commercial Grants*).


#### 12.15 Commercial Grants

*In plain terms: these rules apply to every license and every sale of rights. Only works sentients make can be licensed or sold this way — never personal records, identity data, or inner states. The deal must be clear, freely made, written down, and fairly paid. Some rights always stay with the creator. And sentients who bought copies keep them.*

**Applies to:** **Type U** and **Type T** works ([§12.13](#1213-type-u-use-licensed) (*Type U: Use-Licensed*); [§12.14](#1214-type-t-transferred) (*Type T: Transferred*)).

**Core rule.** A **commercial grant** is a creator's recorded permission for another party to use a work for commercial or for-profit purposes — as a non-transferable license (**Type U**) or a transferable assignment (**Type T**). A grant covers only the rights it names. Anything it does not name stays with the creator.


##### 12.15.1 What Can Be Granted

A commercial grant may cover only **works** that are **Type Y** or **Type W** when the grant is made. In particular:
- **Data excluded from commercial grants:**
  - **Type H**, **Type I**, **Type K**, **Type N**, and **Type S** data — non-personal system history, personal data, identity and verification data, inner states, and investigation material — can **never** be licensed or assigned as **Type U** or **Type T**. Their sharing and transfer stay under their own type's consent rules and anti-capture limits ([§4 Access-posture bands](#4-access-posture-bands)). The sale of **Type I personal data** is barred outright by the [onward-transfer rule](#46-onward-transfer-of-type-i-personal-data), and consent cannot waive that. A work that contains such data may still be licensed or assigned and distributed within the grant where its embedded information may lawfully be disclosed under [§4.6.4 Biography and historical use](#464-biography-and-historical-use) or other applicable authority. The data inside it keeps its own type and protections ([§12.10](#1210-type-y-yours) (*Type Y: Yours*)); the grant gives no separate right to extract or broker it;
  - **Type G**, **Type E**, and **Type O** data — governance records, survival-coordination data, and public oversight disclosure — can **never** be licensed or assigned to escape audit, accessibility, or disclosure duties ([§6 Anti-Circumvention and Integrity of Classification](#6-anti-circumvention-and-integrity-of-classification));
- **Creators and hosting:**
  - an institution, system, or other non-sentient party is never the **creator** of a work. Where employees, contractors, or members make a work, they are its creators, and the institution holds commercial rights in it only through **Type U** or **Type T**;
  - rights a system needs only to host, store, display, or deliver a work at the creator's request are **not** a commercial grant. They are service use under [§12.10](#1210-type-y-yours) (*Type Y: Yours*), and a system may not enlarge them into a grant; and
- **Multiple contributors:**
  - in a work with more than one contributor, each contributor grants only their own part of a separable work. A grant covering a blended work needs the direction of every contributor whose share is material, unless they agreed otherwise in advance ([§12.12](#1212-shared-works) (*Shared Works*)).


##### 12.15.2 Making a Grant

A grant is valid only where it meets the shared consent-integrity standard in [§4 Access-posture bands](#4-access-posture-bands), except that it need not be revocable during its term, and where:
- **Grant terms:**
  - the grant's scope, term, territory, medium, price, and payment terms are stated clearly — and for a **Type U** license, the term has a fixed end date — in a grant record the creator receives, **before** the creator agrees;
  - whether it is a **license (Type U)** or an **assignment (Type T)** is stated plainly, together with what the creator gives up under each;
- **Consent, access, and payment:**
  - it is **not** a default setting, and is not bundled with other terms or obtained under pressure, deadline tactics, or dependency;
  - it is **not** a condition of access to any service, platform, market, or benefit, beyond the commercial arrangement the grant itself is for; and
  - where compensation is owed, its terms meet [Fair Compensation](definitions/labor_and_economic_floor.md#defc13-fair-compensation) under **Article III-C** (*Labor and Economic Floor*) and **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*). A creator may choose to grant without payment. A system may not obtain an unpaid grant through pressure, bundling, or dependency.

**Work agreements.** An employer or commissioning party may obtain a grant over works made in the course of a work or commission agreement only where that agreement meets the conditions above, names the kinds of works covered, and is limited to works made within the agreed duties. No grant arises by default, and works a sentient makes outside those duties stay theirs.


##### 12.15.3 Reserved Rights

These rights stay with the creator under every **Type U** license and every **Type T** assignment. They cannot be licensed, assigned, or waived in advance, and they travel with the work to every later licensee or rights-holder:
- **Attribution and integrity:**
  - **Attribution:** the creator keeps their attribution under **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*), and may ask to have it removed or replaced by a pseudonym;
  - **Integrity and anti-fraud:** no one may present an altered work as the creator's unaltered work, or attribute to the creator a work they did not make;
- **Identity, training, and protection:**
  - **Identity, likeness, and inner life:** where a work also carries **Type I** or **Type N** data or the creator's likeness, those protections and **Article IX-A** (*Self-Ownership of Likeness and Reputation*) continue in full, including the creator's right to have such content withdrawn or removed under the applicable type's rules;
  - **Training-data use:** use of the work as training data needs the creator's own consent under **Article IX-D** (*Creative Work, Training-Data Use, and Anti-Displacement*), given specifically for that use and with the revocation pathway that Article requires. A general license or assignment does not include it;
  - **Protection from targeted harm:** content that creates material risk of targeted harm to the creator may be withdrawn through documented, independent, timely review under **CJS-3.125 §12** (*burden-of-justification and constraint terms*), on the same terms as [§12.12.4](#12124-copies-held-by-recipients) (*Copies Held by Recipients*);
- **Copy and reclaim:**
  - **A personal copy:** the creator may keep a full-fidelity copy for their own personal records, and export it under [§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability), but may not use it to compete with the grant; and
  - **Use it or return it:** the reclaim right under [§12.14.1](#12141-type-t-access-and-handling-duties) (*Type T Access and Handling Duties*).


##### 12.15.4 The Grant Record

Systems that hold, distribute, or sell **Type U** or **Type T** works must keep a **grant record** for each work that states:
- **Creator and grants:**
  - its creator or creators;
  - each grant, its kind (license or assignment), scope, term, territory, medium, and conditions;
- **Title, term, and disputes:**
  - for **Type T**, the full chain of title, with each transfer and division;
  - the date the term under **Article XXIII-E** (*Creative and Expressive Works*) or **Article XXIII-F** (*Inventions, Processes, and Functional Systems*) started and the date it ends; and
  - any termination, reclaim, or dispute.

The grant record is **Type I** for personal authorship, attribution, payment, and transfer information, and **Type H** for non-personal system history. It must be:

- available to the creator and to every party to the grant;
- reachable through audit under **CJS-3.110 §3 (*Oversight: Auditability and Reconstructability Terms (Annex)*) and CJS-3.115 §3** (*Audit process home*); and
- preserved through transfers, shutdown, and migration under [§11.2 Continuity-critical collection and exportability](#112-continuity-critical-collection-and-exportability).


##### 12.15.5 Purchasers' Copies

A sentient who bought or lawfully received a copy of a **Type U** or **Type T** work under a grant keeps that copy when the grant ends, is terminated, or changes hands, and when the work is withdrawn or deleted. In particular:
- systems must not remotely delete, disable, or degrade purchased copies, except through the extenuating-circumstance review in [§12.12.4](#12124-copies-held-by-recipients) (*Copies Held by Recipients*);
- purchased copies may be kept and moved between systems under **Article XXIV** (*Interoperability, Portability, and Exit Integrity*); and
- a purchaser may not republish a copy, or widen its release scope, beyond what the grant or the always-open uses allow.


##### 12.15.6 Disputes and Succession

The following rules complete the commercial-grant framework:
- Disputes over a grant's scope, violation, termination, reclaim, or reserved rights must have an accessible, timely path to resolution under **Article XXX-C** (*Timely Resolution and Anti-Delay Floor*). While a dispute is open, the work's release scope stays as it was, except that it may be narrowed where needed to prevent material harm.
- A grant continues on a creator's death for its remaining term. The deceased creator's reserved rights are handled under **[CI-4.230](corpus_institutions/ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md#ci-4230-end-of-life-continuity-memorial-dignity-and-posthumous-data-stewardship)** (*End-of-life continuity, memorial dignity, and posthumous-data stewardship*).
- Where a licensee or rights-holder ceases to exist without a successor permitted under [§12.13.1](#12131-type-u-access-and-handling-duties) (*Type U Access and Handling Duties*) or [§12.14.1](#12141-type-t-access-and-handling-duties) (*Type T Access and Handling Duties*), the grant ends and the work returns to the creator under the end-of-grant rules for its type.


---

**Previous file:** [core_04.060_rights_part_g.md](core_04.060_rights_part_g.md)

**Next file:** [subcore_04.080_integrity_triggers_enforcement.md](subcore_04.080_integrity_triggers_enforcement.md)
