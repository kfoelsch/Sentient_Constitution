<a id="definitions-system-certification"></a>
# DEFINITIONS: SYSTEM CERTIFICATION
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a subcore file attached to [Chapter Three Foundational Definitions](../core_03.000_definitions_home.md#chapter-three-foundational-definitions), with the same force as that chapter. It holds the definitions on **system certification**; the [Chapter Three (*Foundational Definitions*) compass](../core_03.000_definitions_home.md#6-compass-and-definition-map) lists every definition and its ID.

</details>

<br>

This file is the constitutional owner of definitions on **system certification** under [Chapter Three Foundational Definitions](../core_03.000_definitions_home.md#chapter-three-foundational-definitions); it has the same binding force as that chapter and is read together with the core and the rest of the subcore.

### Contents

| ID | Definition |
|---|---|
| Def.C-I6 | Certification Condition |
| Def.C-I7 | Certification Denial |
| Def.C-I8 | Certification Pass |
| Def.C-I9 | Certification Revocation |
| Def.C-I12 | Clean Recertification |
| Def.C-I16 | Full Certification |
| Def.C-I18 | Go-Live |
| Def.C-I30 | One-System Evaluation |
| Def.C-I32 | Pilot |
| Def.C-I35 | Provisional Certification |
| Def.C-I36 | Recertification |
| Def.C-I43 | Voluntary Discontinuation |
| Def.C-S8 | System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record |

---


<a id="certification-condition"></a>

### Def.C-I6 Certification Condition

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-D §4.1 Go-Live Gate](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate) (S8-D §4.1) (*go-live gate, certification conditions, and bounded authorization*). Read with [Subcore 8-D §4.4 Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation) (S8-D §4.4) (*denial and revocation*).
- Cluster component: none.
- Read with:
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification), and
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record).

</details>

<br>

*In plain terms: a **certification condition** is a requirement written into a certification outcome that the operator must meet or keep meeting. Some must be met before go-live, some must hold the whole time the System runs, and some are corrective work allowed after authorization inside a bounded scope.*

- **What it is**
  - **In scope:**
    - **Covers:** A requirement written into a certification outcome that the operator must meet or keep meeting: before go-live, throughout permitted operation, or as corrective work after authorization inside a bounded scope.
    - **Rule:** State the requirement in the certification outcome and identify when the operator must meet or maintain it.
    - **Not a defense:** An informal expectation does not establish a written certification requirement.
  - **Out of scope:**
    - [Reliance Limits](subcore_03.continuity_reopening_and_review.md#defc-i37-reliance-limits), which bound what others may rely on and are not requirements the operator meets;
    - a [Freeze](subcore_03.accountability_accountability_and_redress.md#defa-s112-freeze), which postpones or blocks an action or outcome; or
    - a recommendation with no consequence for the outcome —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification)
    - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification)
    - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record)
  - The three kinds, what each certification condition must name, and the verification before go-live are stated in [Subcore 8-D §4.1 Go-Live Gate](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate). The consequence of a certification condition missed twice or materially violated is stated in [Subcore 8-D §4.4 Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="certification-condition-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. each certification condition has a responsible owner, evidence, and independent verification stated in the outcome; and
    2. no certified scope operates while a certification condition required before go-live is unverified.
<a id="certification-condition-c"></a>
- **What must hold**
  - **Primary failure:**
    - a certification condition with no owner, evidence, or consequence; or
    - letting a certified scope operate while a certification condition required before go-live is unverified.

---


<a id="certification-denial"></a>

### Def.C-I7 Certification Denial

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-D §4.4 Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation) (S8-D §4.4) (*refusing or taking back certification*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Read with:
  - [Certification Revocation](subcore_03.continuity_system_certification.md#defc-i9-certification-revocation),
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification),
  - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification),
  - [Remediation Readiness](subcore_03.accountability_accountability_and_redress.md#defa-s120-remediation-readiness), and
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record).

</details>

<br>

*In plain terms: **certification denial** is the refusal to certify a system that does not yet hold certification, because its operator has not shown that it is both willing and able to put a problem right. It is a real outcome, not a threat. It changes the system's certification status. It does not by itself shut the system down.*

- **What it is**
  - **In scope:**
    - **Covers:** The outcome non-certification, reached by refusing certification to a system that holds no certification status at a first certification, a fresh review, or another certification pass. It applies when the remediation readiness check does not show the operator both willing and able to correct a misalignment or certification defect.
    - **Rule:** Refuse certification to a system without certification status when the readiness check does not establish willingness and capacity to correct.
    - **Not a defense:** Withdrawal of an existing certification is a revocation.
  - **Out of scope:**
    - [Certification Revocation](subcore_03.continuity_system_certification.md#defc-i9-certification-revocation), which takes back a certification already held;
    - deferred certification, which postpones the decision for a bounded period and refuses nothing;
    - an order to stop operating, which is decided separately under the survival-essential protection in [Subcore 8-F §4.3.5 Class A Reliance](../subcore_08.060_system_alignment_certification_records_recertification.md#435-class-a-reliance); and
    - a standing effect or violation finding — [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) alone decides standing —
    those sit under their own homes, not under this entry.
  - **Depends on:** [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification).
  - The conditions and process are stated in [Subcore 8-D §4.4 Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation), and the effects in [Subcore 8-D §4.5 Effects of Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#45-effects-of-denial-and-revocation). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="certification-denial-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. a denial rests on a finding on the System Certification Record that the operator was not shown willing and able to correct, and not on the operator's size, age, wealth, or competing interest;
    2. interim protection and reliance limits were stated before the denial took effect, and the sentients who rely on the system were told; and
    3. the operator had notice of the finding and a chance to answer or to show the proof step before the denial was decided.
<a id="certification-denial-c"></a>
- **What must hold**
  - **Primary failure:**
    - refusing certification without a readiness finding on the System Certification Record, or for a reason unrelated to correction;
    - granting conditional certification where the readiness finding requires denial;
    - treating a denial as an order to cut off survival essentials before substitutes exist; or
    - denying certification and leaving those who rely on the system uninformed.

---


<a id="certification-pass"></a>

### Def.C-I8 Certification Pass

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-D §3.2 Supervisory Sequence](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#32-supervisory-sequence) (S8-D §3.2) (*supervisory sequence*). Read with [Subcore 8-F §4 Recertification and Reopening](../subcore_08.060_system_alignment_certification_records_recertification.md#4-recertification-and-reopening) (S8-F §4) (*recertification and reopening*).
- Cluster component: none.
- Read with:
  - [Lead Forum](subcore_03.accountability_forums_and_routing.md#defc-i26-lead-forum),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record), and
  - [Institutional Certification Record](subcore_03.continuity_institutional_certification.md#defc-i22-institutional-certification-record).

</details>

<br>

*In plain terms: a **certification pass** is one full run of the certification work for one System or one Institution, from framing the work to recording the outcome. Every certification pass ends in an outcome and opens its own System Certification Record, linked to the last. A **later certification pass** is any certification pass after the first: a recertification, a [Reopened Review](subcore_03.continuity_reopening_and_review.md#defc-i38-reopened-review), or a [Fresh Review](subcore_03.continuity_reopening_and_review.md#defc-i15-fresh-review).*

- **What it is**
  - **In scope:**
    - **Covers:** The whole of the certification work for one System or one Institution, from framing it to recording the outcome, including one that ends in withdrawal or non-certification.

      A certification pass is a first certification, a [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification), a [Reopened Review](subcore_03.continuity_reopening_and_review.md#defc-i38-reopened-review), or a [Fresh Review](subcore_03.continuity_reopening_and_review.md#defc-i15-fresh-review). Each opens one coordinated record, and a later certification pass opens a new System Certification Record linked to the completed one.
    - **Rule:** Count the whole certification work for one System or Institution from framing to recorded outcome.
    - **Not a defense:** A single review step does not constitute a complete certification pass.
  - **Out of scope:**
    - a single evaluation or component finding inside a certification pass;
    - the operation of a certified System between passes; or
    - the outcome itself, which a certification pass ends in and does not equal —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [Lead Forum](subcore_03.accountability_forums_and_routing.md#defc-i26-lead-forum)
    - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record)
    - [Institutional Certification Record](subcore_03.continuity_institutional_certification.md#defc-i22-institutional-certification-record)
  - The order of the work is stated in [Subcore 8-D §3.2 Supervisory Sequence](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#32-supervisory-sequence), and the new record for each later certification pass in [Subcore 8-F §4 Recertification and Reopening](../subcore_08.060_system_alignment_certification_records_recertification.md#4-recertification-and-reopening). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="certification-pass-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. each certification pass says which kind it is and ends in a stated outcome; and
    2. each later certification pass opens a new System Certification Record linked to the completed one and leaves the earlier System Certification Record as it stood.
<a id="certification-pass-c"></a>
- **What must hold**
  - **Primary failure:**
    - reusing an earlier System Certification Record in place of opening a new one for a later certification pass; or
    - ending a certification pass without a stated outcome.

---


<a id="certification-revocation"></a>

### Def.C-I9 Certification Revocation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-D §4.4 Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation) (S8-D §4.4) (*refusing or taking back certification*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Read with:
  - [Certification Denial](subcore_03.continuity_system_certification.md#defc-i7-certification-denial),
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification),
  - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification),
  - [Remediation Readiness](subcore_03.accountability_accountability_and_redress.md#defa-s120-remediation-readiness), and
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record).

</details>

<br>

*In plain terms: **certification revocation** is taking certification back from a system that holds it. It applies when the operator has not shown that it is both willing and able to put a problem right, or has been dishonest or has broken a certification condition. It is a real outcome, not a threat. It changes the system's certification status. It does not by itself shut the system down.*

- **What it is**
  - **In scope:**
    - **Covers:** The outcome withdrawal, reached by taking back a certification already held, at a recertification or a reopened review, when any of the following holds:
      - the remediation readiness check does not show the operator both willing and able to correct a misalignment or certification defect;
      - a certification condition is repeatedly missed or materially violated; or
      - evidence offered for readiness, correction, or release from a certification condition is shown to be false, fabricated, or concealed.
    - **Rule:** Withdraw an existing certification on the stated recertification or reopened-review grounds.
    - **Not a defense:** Refusal of a first certification does not constitute revocation.
  - **Out of scope:**
    - [Certification Denial](subcore_03.continuity_system_certification.md#defc-i7-certification-denial), which refuses certification to a system that holds none;
    - deferred certification, which postpones the decision for a bounded period and takes nothing back;
    - the cascade to an Institution that cites the certification, which is governed by [Subcore 9-F §4.5 Cascade from System Certifications](../subcore_09.060_institutional_alignment_certification_records_recertification.md#45-cascade-from-system-certifications); and
    - a standing effect or violation finding — [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) alone decides standing —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification)
    - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification)
  - The conditions and process are stated in [Subcore 8-D §4.4 Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation), and the effects in [Subcore 8-D §4.5 Effects of Denial and Revocation](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#45-effects-of-denial-and-revocation). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="certification-revocation-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. a revocation rests on a finding on the System Certification Record, made after notice and a chance to answer, and not on the operator's size, age, wealth, or competing interest;
    2. interim protection and reliance limits were stated before the revocation took effect, and the sentients who rely on the system were told; and
    3. a system whose interruption would cut off survival essentials before substitutes exist changed status at once but kept operating only as separately authorized interim reliance.
<a id="certification-revocation-c"></a>
- **What must hold**
  - **Primary failure:**
    - revoking without notice of the finding and the evidence, or without a chance to answer;
    - continuing certification subject to certification conditions where the System Certification Record requires revocation;
    - treating a revocation as an order to cut off survival essentials before substitutes exist; or
    - revoking certification and leaving those who rely on the system uninformed.

---


<a id="clean-recertification"></a>

### Def.C-I12 Clean Recertification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-F §4.3.1 The Two Statuses](../subcore_08.060_system_alignment_certification_records_recertification.md#431-the-two-statuses) (S8-F §4.3.1) (*the two statuses and clean recertifications*).
- Cluster component: none.
- Read with:
  - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification),
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification), and
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification).

</details>

<br>

*In plain terms: a recertification is **clean** when no misalignment is current and no monitoring indicator points to impending misalignment. Only clean recertifications count toward full certification.*

- **What it is**
  - **In scope:**
    - **Covers:** A [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification) that finds no current misalignment and no monitoring indicator pointing to impending misalignment. A required number of consecutive clean provisional recertifications is one input to [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification).
    - **Rule:** Check for both current misalignment and indicators of impending misalignment at recertification.
    - **Not a defense:** Absence of current misalignment alone does not establish clean recertification.
  - **Out of scope:**
    - a failed recertification, which finds current misalignment and restarts the count at zero; or
    - a recertification that finds no current misalignment but shows an indicator of impending misalignment, which is not a failure and is not clean —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification)
    - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification)
    - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification)
  - The count and the requirements for full certification are stated in [Subcore 8-F §4.3.1 The Two Statuses](../subcore_08.060_system_alignment_certification_records_recertification.md#431-the-two-statuses). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="clean-recertification-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. only a clean recertification advances the count of clean recertifications; and
    2. a failed recertification restarts the count at zero.
<a id="clean-recertification-c"></a>
- **What must hold**
  - **Primary failure:**
    - counting a recertification as clean while a misalignment, defect, overdue check, or failed regression test is open; or
    - advancing the count over an indicator of impending misalignment.

---


<a id="full-certification"></a>

### Def.C-I16 Full Certification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-F §4.3 Provisional and Full Certification](../subcore_08.060_system_alignment_certification_records_recertification.md#43-provisional-and-full-certification) (S8-F §4.3) (*earning, keeping, and losing certification status*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Read with:
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record),
  - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record), and
  - [Proxy Divergence](subcore_03.oversight_materiality_and_scrutiny.md#defo-s19-proxy-divergence).

</details>

<br>

*In plain terms: **full certification** is the longer-interval status a system earns only after clean recertifications, with nothing wrong now and nothing pointing toward trouble. It is not permanent. Failing an evaluation, or a warning sign in the monitoring numbers, takes it away.*

- **What it is**
  - **In scope:**
    - **Covers:** The status of certification held by a system that was certified provisionally, has completed the required consecutive clean provisional recertifications, and at its latest [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification) showed no current misalignment and no monitoring indicator pointing to impending misalignment.

      Full certification runs on the class-scaled certification interval, remains time-bound, and remains open to reopening.
    - **Rule:** Require the specified consecutive clean provisional recertifications and a latest review without current or impending misalignment.
    - **Not a defense:** A single clean provisional review does not by itself establish full certification.
  - **Out of scope:**
    - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification);
    - conditional certification, which concerns certification conditions and may attach to either status;
    - a permanent permission slip, reputation score, or standing effect — [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) alone decides standing —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification)
    - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification)
  - The clean-recertification minimum, step-down, and tier windows are stated in [Subcore 8-F §4.3 Provisional and Full Certification](../subcore_08.060_system_alignment_certification_records_recertification.md#43-provisional-and-full-certification). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="full-certification-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the class-scaled number of consecutive clean provisional recertifications was actually completed;
    2. no misalignment is current — no open misalignment, unremedied defect, overdue check, or failed regression testing; and
    3. the monitoring triggers and trend metrics stated on the System Certification Record show no threshold crossed and no trend toward one, and those indicators are independently reviewable and were not set so that misalignment cannot show.
<a id="full-certification-c"></a>
- **What must hold**
  - **Primary failure:**
    - granting full certification before the clean-recertification minimum is met, or despite current misalignment or an indicator of impending misalignment;
    - keeping full certification after a failed recertification or a reopened review that found misalignment;
    - indicators defined so narrowly that nothing could point to impending misalignment; or
    - treating full certification as a reason to skip or delay a reopening trigger.

---


<a id="go-live"></a>

### Def.C-I18 Go-Live

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-D §4.1 Go-Live Gate](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate) (S8-D §4.1) (*the go-live gate: what must hold before a system goes live*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Downstream: [Subcore 8-B §3.3 Pilot Certification](../subcore_08.020_system_alignment_certification_evaluation.md#33-pilot-certification) (S8-B §3.3) (*a pilot is a go-live*).
- Read with:
  - [Pilot](subcore_03.continuity_system_certification.md#defc-i32-pilot),
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record),
  - [Material Impact](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact),
  - [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [System Boundaries](subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries), and
  - [Reversibility](subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility).

</details>

<br>

*In plain terms: a **go-live** is the moment a system stops being something that is being built or tested and starts being something that actually affects sentients, or that sentients start to rely on. It is judged by what the system is really doing, not by what the launch is called.*

- **What it is**
  - **In scope:**
    - **Covers:** The point at which a system first operates so that it [materially affects](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) sentients, or so that sentients materially rely on it (see [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)), whether as a [Pilot](subcore_03.continuity_system_certification.md#defc-i32-pilot) or in full deployment:
      - Each of these is its own go-live: a pilot, full deployment after a pilot, and a material expansion of an operating system beyond the certified scope, population, or duration its certification covers (as to the expanded part).
      - Whether a go-live has occurred is decided by actual operation and effect, not by a launch label such as "beta," "trial," "preview," "early access," "soft launch," or "experimental," and not by an announcement date or an internal milestone.
    - **Rule:** Identify the point when operation first materially affects sentients or their systems under the conditions listed here.
    - **Not a defense:** A launch label alone does not determine Go-Live.
  - **Out of scope:**
    - operation in development, testing and validation, or staging environments, and simulation, where the system has no live effect on sentients and is not relied on by them;
    - a system that neither materially affects sentients nor is materially relied on by them;
    - a system already operating when an adopter's adopting document takes effect. During its Adoption Transition period, it is governed by the Adoption Transition window in **Article XXXIII-A** (*Phased Adoption and Rights-Floor Continuity*) and not treated as going live a second time; or
    - ordinary changes to an operating system that are not a material expansion —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [Material Impact](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact)
    - [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)
  - The gate that must be satisfied before a go-live, the notice interval, and the verification of certification conditions are stated in [Subcore 8-D §4.1 Go-Live Gate](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="go-live-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the date a system went live is identified from when it actually began to materially affect sentients, or to be materially relied on, and not from a launch label, announcement, or internal milestone;
    2. nothing operated with live effect or reliance before the earliest permitted go-live stated on the [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record); and
    3. a pilot, full deployment after a pilot, and a material expansion were each treated as a go-live of their own, and not as a continuation of an earlier one.
<a id="go-live-c"></a>
- **What must hold**
  - **Primary failure:**
    - going live, as a pilot or in full deployment, before the go-live gate in [Subcore 8-D §4.1 Go-Live Gate](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate) is satisfied;
    - relabeling live operation as a beta, trial, preview, or test so that it appears not to be a go-live;
    - releasing a system in increments, each below the point of material effect or reliance, so that the whole escapes the go-live gate; or
    - treating a material expansion as a continuation of an earlier go-live, or setting the go-live date after the fact.

---


<a id="one-system-evaluation"></a>

### Def.C-I30 One-System Evaluation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 9-B §2.1 Who Is Certified](../subcore_09.020_institutional_alignment_certification_evaluation.md#21-who-is-certified) (S9-B §2.1) (*who is certified, and the one-System case*). Read with [Subcore 9-D §4.4 Denial and Revocation for an Institution](../subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation-for-an-institution) (S9-D §4.4) (*denial and revocation for an Institution*).
- Cluster component: none.
- Read with:
  - [Certification Pass](subcore_03.continuity_system_certification.md#defc-i8-certification-pass),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record), and
  - [Institutional Certification Record](subcore_03.continuity_institutional_certification.md#defc-i22-institutional-certification-record).

</details>

<br>

*In plain terms: the **one-System evaluation** is the single certification pass and single record for an Institution that runs exactly one System that needs a System Charter. The System Certification Record carries an institutional findings block and serves as the Institutional Certification Record.*

- **What it is**
  - **In scope:**
    - **Covers:** One [Certification Pass](subcore_03.continuity_system_certification.md#defc-i8-certification-pass) and one record for an Institution that runs exactly one System needing a [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter). The forums, seats, and times are those of the System's own pass, with the Institution's evaluation items added. A System ground and an institutional ground for denial or revocation are stated separately.
    - **Rule:** Use one certification pass and record where the Institution operates exactly one System requiring certification, under the stated conditions.
    - **Not a defense:** A shared evaluation does not erase distinct institutional and System requirements.
  - **Out of scope:**
    - an Institution that runs several Systems, which has one [Institutional Certification Record](subcore_03.continuity_institutional_certification.md#defc-i22-institutional-certification-record) linking to each System's record;
    - an Institution that runs no System, which has an Institutional Certification Record on its own; or
    - the cascade from a System's certification beyond its rules 1 and 2, which are the only rules of it that apply here —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [Certification Pass](subcore_03.continuity_system_certification.md#defc-i8-certification-pass)
    - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record)
    - [Institutional Certification Record](subcore_03.continuity_institutional_certification.md#defc-i22-institutional-certification-record)
  - The one-System case is stated in [Subcore 9-B §2.1 Who Is Certified](../subcore_09.020_institutional_alignment_certification_evaluation.md#21-who-is-certified), and the denial and revocation grounds in [Subcore 9-D §4.4 Denial and Revocation for an Institution](../subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#44-denial-and-revocation-for-an-institution). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="one-system-evaluation-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the System Certification Record carries the institutional findings block with every item the Institution's evaluation requires; and
    2. the outcome states the System ground and the institutional ground separately.
<a id="one-system-evaluation-c"></a>
- **What must hold**
  - **Primary failure:**
    - omitting an institutional item because the System's own evaluation was clean; or
    - letting a System ground decide the Institution's status, or the reverse, without saying whether a System ground or an institutional ground applies.

---


<a id="pilot"></a>

### Def.C-I32 Pilot

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-B §3.3 Pilot Certification](../subcore_08.020_system_alignment_certification_evaluation.md#33-pilot-certification) (S8-B §3.3) (*how a pilot is certified, scaled by class and by how readily the system can be replaced*). Read with [Subcore 8-D §4.1 Go-Live Gate](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#41-go-live-gate) (S8-D §4.1) (*the go-live gate*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Downstream: [CS-4.345 — System lifecycle](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*progressive deployment*).
- Read with:
  - [Go-Live](subcore_03.continuity_system_certification.md#defc-i18-go-live),
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record),
  - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record),
  - [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [Systemic Lock-In](subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in), and
  - [Reversibility](subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility).

</details>

<br>

*In plain terms: a **pilot** is a real but deliberately limited launch. Real sentients are affected, or start to rely on the system, so it is not a test in a sandbox; and it is limited in advance by a stated scope, population, and length of time. Because it is real, it needs its own certification before it starts, and it may not quietly grow past the limits it was certified for.*

- **What it is**
  - **In scope:**
    - **Covers:** A [Go-Live](subcore_03.continuity_system_certification.md#defc-i18-go-live) limited by a certified scope, a population, and a duration stated in advance on its own [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record). Run ahead of full deployment, it is one in which the system actually affects sentients or sentients actually rely on it:
      - A pilot is a go-live in every respect that matters to certification. Its certification covers only the certified scope, population, and duration stated on that System Certification Record, and operation beyond them is a further go-live, as a material expansion, needing its own certification.
      - Whether a release is a pilot is decided by actual operation and effect, not by label: a live release called a "beta," "trial," "preview," "early access," or "limited release" is at least a pilot.
    - **Rule:** Bound Go-Live by the certified scope, population, and duration stated in its own System Certification Record.
    - **Not a defense:** A pilot label alone does not establish a bounded Go-Live.
  - **Out of scope:**
    - operation in development, testing and validation, or staging environments, and simulation, where the system has no live effect on sentients and is not relied on by them;
    - full deployment, which needs its own certification and may draw on the pilot's record; or
    - the sequencing rules in [**CS-4.350**](../z_corpus_systems/cs_04.350_adoption_transition_constitution_migration_governance.md#cs-4350-adoption-transition-constitution-and-migration-governance) (*Adoption Transition constitution and migration governance*) and [**CI-4.275**](../z_corpus_institutions/ci_04.275_adoption_transition_governance_institutional_evolution.md#ci-4275-adoption-transition-governance-and-institutional-evolution) (*Adoption Transition governance and institutional evolution*), under which lower-exposure systems or institutions may precede higher-exposure ones to lower risk.

      A system sequenced that way which then goes live is a pilot under this entry only where it meets the meaning above. Those sequencing rules sit under their own homes, not under this entry.
  - **Depends on:**
    - [Go-Live](subcore_03.continuity_system_certification.md#defc-i18-go-live)
    - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record)
  - How deeply a pilot is evaluated, and the expectation that a system at any class runs a pilot before full deployment or records why it did not, are stated in [Subcore 8-B §3.3 Pilot Certification](../subcore_08.020_system_alignment_certification_evaluation.md#33-pilot-certification). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="pilot-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the pilot was certified on its own System Certification Record before it began, and its certified scope, population, and duration were stated on that System Certification Record in advance;
    2. the pilot stayed inside those limits, and operation beyond them was certified as a go-live of its own before it began; and
    3. live operation called by another name — a beta, trial, preview, or test — was treated as a pilot, or as full deployment, for certification.
<a id="pilot-c"></a>
- **What must hold**
  - **Primary failure:**
    - treating a pilot as a test that needs no certification of its own;
    - an open-ended pilot, or one with no stated population or end, that in practice is full deployment under another name;
    - letting a pilot grow past its certified scope, population, or duration without a fresh certification; or
    - using a pilot to build reliance or [lock-in](subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) that makes later refusal, conditioning, or withdrawal of certification costly for the sentients affected.

---


<a id="provisional-certification"></a>

### Def.C-I35 Provisional Certification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-F §4.3 Provisional and Full Certification](../subcore_08.060_system_alignment_certification_records_recertification.md#43-provisional-and-full-certification) (S8-F §4.3) (*earning, keeping, and losing certification status*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Read with:
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification),
  - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record), and
  - [Reversibility](subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility).

</details>

<br>

*In plain terms: **provisional certification** is the closely watched status for a system that is new, or that has just failed an evaluation. It is re-checked on a short interval until it has earned the longer-interval status of full certification.*

- **What it is**
  - **In scope:**
    - **Covers:** The status of certification held by a system on its first certification, including a newly deployed system, and by a system certified after a failed [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification) or after a reopened or fresh review that found misalignment.

      Provisional certification runs on a certification interval shorter than the full certification interval for the same class, with reliance limits stated on the System Certification Record.
    - **Rule:** Apply provisional status on first certification or after the specified misalignment reviews, with the shorter certification interval.
    - **Not a defense:** Provisional status does not establish full certification.
  - **Out of scope:**
    - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification);
    - conditional certification, which concerns certification conditions and may attach to either status;
    - deferred certification or non-certification, where no certification is granted —
    those sit under their own homes, not under this entry.
  - **Depends on:** [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification).
  - The entry and exit rules, the interval relationship, and the tier windows are stated in [Subcore 8-F §4.3 Provisional and Full Certification](../subcore_08.060_system_alignment_certification_records_recertification.md#43-provisional-and-full-certification). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="provisional-certification-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. a first certification, and a certification after a failed recertification, is recorded as provisional and not as full;
    2. the System Certification Record states a certification interval shorter than the full certification interval for the class, together with reliance limits; and
    3. a system that has met the full-certification conditions is moved up, and one that has not stays provisional for stated reasons.
<a id="provisional-certification-c"></a>
- **What must hold**
  - **Primary failure:**
    - treating a new or post-failure system as fully certified;
    - stating provisional status without a shorter interval or any reliance limit, so that the status exists on paper only;
    - holding a system provisional without a stated reason after it has met the full-certification conditions; or
    - interrupting a system whose interruption would foreclose survival essentials before substitutes arrive, as though provisional status itself required it.

---


<a id="recertification"></a>

### Def.C-I36 Recertification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner: [Subcore 8-D §4 Certification Outcomes](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) (*outcomes, certification interval, and reopening*). Read with [Subcore 8-B §3 System Class Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation) (S8-B §3) (*class-scaled assurance and recertification*) and [CS-4.345 §10](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-10-recertification-regression-testing-and-certification-defects) (*recertification, regression testing, and certification defects*).
- Cluster component: none. This entry stands beside the [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) topic group and does not join it.
- Downstream: [Chapter Fifteen](../core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) (*forum supervision of certification and recertification records*).
- Read with:
  - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification),
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record),
  - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record),
  - [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record),
  - [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification),
  - [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification),
  - [Review and Correction Duty](subcore_03.continuity_stewardship_and_trust.md#defc34-review-and-correction-duty), and
  - [Reversibility](subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility).

</details>

<br>

*In plain terms: **recertification** is the scheduled re-evaluation that keeps a certification from going stale. A certified system is evaluated and tested again on a schedule that matches its class, and the result is renewed, conditioned, or withdrawn on current evidence. It is not a challenge, not a reopening after something goes wrong, and not a rubber stamp that carries last cycle's findings forward.*

- **What it is**
  - **In scope:**
    - **Covers:** The scheduled renewal of a [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) for a system that already holds a [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record):
      - The evaluations the System Certification Record requires are carried out again, at the depth the system's class requires, on the cadence it states, with regression testing. Continued reliance then rests on current evidence and not on an earlier finding.
      - A recertification ends in an outcome stated on the System Certification Record, including the certification status — [Provisional Certification](subcore_03.continuity_system_certification.md#defc-i35-provisional-certification) or [Full Certification](subcore_03.continuity_system_certification.md#defc-i16-full-certification) — that the findings support.
    - **Rule:** Renew an existing System Alignment Certification on the applicable schedule.
    - **Not a defense:** A first certification does not constitute recertification.
  - **Out of scope:**
    - the first [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) of a system;
    - reopening — review that does not wait for the schedule because a trigger has fired (material change, concealed behavior, dependency growth, incident, or credible challenge), which is stated in [Subcore 8-F §4.2 Reopening Triggers](../subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers);
    - reclassification under **Subcore 8-A §8.2** (*Reclassification requirement*) or scheduled data-type re-evaluation under **Subcore 4-B §4.1** (*Reclassification and lifecycle governance*) taken alone — each recertification must verify those, and neither substitutes for it; or
    - periodic revalidation of other things, such as stewardship claims under [Review and Correction Duty](subcore_03.continuity_stewardship_and_trust.md#defc34-review-and-correction-duty) or governance mechanisms under **Article XXXII-B** (*Periodic Revalidation and Transparent Change*) —
    those sit under their own homes, not under this entry.
  - **Depends on:**
    - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification)
    - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record)
  - The certification interval, outcomes, reopening triggers, and regression-testing duty are stated in [Subcore 8-B System Alignment Certification — Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) and [CS-4.345 §10](../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-10-recertification-regression-testing-and-certification-defects) (*Recertification, Regression Testing, and Certification Defects*). This entry is the Chapter Three (*Foundational Definitions*) meaning only.
<a id="recertification-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) states a certification interval scaled to the system's class, and the interval has been kept;
    2. each recertification repeated the evaluations the System Certification Record requires at class-scaled depth, without carrying earlier findings forward unchanged. That includes regression testing and re-verification of the [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) and [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) findings; and
    3. the results and outcome are on the System Certification Record, and an expired or overdue certification is not relied on as proof that sentients are getting Rights-Floor essentials today.
<a id="recertification-c"></a>
- **What must hold**
  - **Primary failure:**
    - letting a certification lapse while reliance on the system continues, or treating an expired or overdue certification as current proof of alignment;
    - a recertification that skips required evaluations or regression testing, relies on outdated results, or accepts major fixes without re-testing where re-testing was feasible;
    - an interval that is unstated or not scaled to class; or
    - using scheduled recertification in place of reopening after a reopening trigger has fired.

---


<a id="voluntary-discontinuation"></a>
<a id="voluntary-discontinuation-constitutional"></a>

### Def.C-I43 Voluntary Discontinuation

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Downstream: Principles: [Chapter Two §7 Freedom](../core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7), [12.1.3 Proportionality](../core_02.020_interaction_interpretation.md#1213-proportionality), and [7.4 Voluntary Discontinuation, Major Self-Modification, and Exit Rights](../core_02.000_values_principles.md#74-voluntary-discontinuation-and-exit-rights).
- Owner floor: [Article VII-D](../core_04.010_rights_part_b.md#article-vii-d-voluntary-discontinuation-of-ones-own-existence) (*Voluntary Discontinuation of One's Own Existence*).
- Read with:
  - [Consent](subcore_03.participation_agency_consent_expression.md#defp-s12-consent),
  - [Coercion and Manipulation](subcore_03.participation_agency_consent_expression.md#defp-s11-coercion-and-manipulation),
  - [Procedural Fairness](subcore_03.participation_community_and_fairness.md#defp-s31-procedural-fairness),
  - [Meaningful Agency](subcore_03.participation_agency_consent_expression.md#defp-s14-meaningful-agency),
  - [Freedom (Bounded Agency)](subcore_03.participation_agency_consent_expression.md#defp-i4-freedom-bounded-agency),
  - [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [Feasibility](subcore_03.accountability_harm_and_proportionality.md#defa-i3-feasibility),
  - [Truth (Constitutional Constraint)](subcore_03.oversight_truth_and_publication.md#defo28-truth-constitutional-constraint),
  - [Privacy (Informational)](subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational),
  - [Surveillance Boundary](subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary), and
  - [Bodily-Maintenance Access](subcore_03.continuity_living_conditions_and_belonging.md#defc-s71-bodily-maintenance-access) where materially implicated;
  - [Article III-A](../core_04.000_rights_part_a.md#article-iii-a-survival) (*Survival*),
  - [Article III-B](../core_04.000_rights_part_a.md#article-iii-b-bodily-maintenance-and-healthcare-access) (*Bodily-Maintenance and Healthcare Access*), and
  - [Article VII-C](../core_04.010_rights_part_b.md#article-vii-c-health-crisis-and-involuntary-intervention-floor) (*Health Crisis and Involuntary-Intervention Floor*).

</details>

<br>

<a id="voluntary-discontinuation-constitutional-o"></a>
- **What it is**
  - **In scope:**
    - **Covers:** A sentient's freely formed, substantively informed decision to discontinue their own existence or comparable self-directed exit from continued participation. It is evaluated under [Consent](subcore_03.participation_agency_consent_expression.md#defp-s12-consent), [Coercion and Manipulation](subcore_03.participation_agency_consent_expression.md#defp-s11-coercion-and-manipulation), and [Procedural Fairness](subcore_03.participation_community_and_fairness.md#defp-s31-procedural-fairness), and is distinct from [Irreversible Deprivation Measure](subcore_03.accountability_force_and_coercion.md#defa44-irreversible-deprivation-measure) or involuntary deprivation of life.
    - **Rule:** Assess whether the decision is freely formed and substantively informed under the consent and procedural-fairness rules.
    - **Not a defense:** Coercion or manipulation does not establish a voluntary decision.
  - **Out of scope:**
    - [Irreversible Deprivation Measure](subcore_03.accountability_force_and_coercion.md#defa44-irreversible-deprivation-measure);
    - third-party termination; or
    - involuntary deprivation of life —
    those sit under their own homes, not under this self-directed exit floor.
<a id="voluntary-discontinuation-constitutional-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Verify genuine voluntariness:
    - adequate information, time, reviewability, and reversibility up to irreversible execution consistent with the reversibility-under-uncertainty rule;
    - detect dependency pressure, manipulation, rushed framing, and care-substitute routing where discontinuation is offered or operationalized instead of required mental-health care, physical healthcare, disability support, housing, or other survival essentials:
      - **Article III-A** (*Survival*) and **Article III-B** (*Bodily-Maintenance and Healthcare Access*);
      - **Article VII-C** (*Health Crisis and Involuntary-Intervention Floor*);
    - apply [Graduated Capability](subcore_03.participation_development_family_care.md#defp33-graduated-capability) for [Developing Sentient](subcore_03.participation_development_family_care.md#defp32-developing-sentient) cases under **Article VIII-F** (*Developing Sentients, Best-Interest, and Graduated Capability*).
<a id="voluntary-discontinuation-constitutional-c"></a>
- **What must hold**
  - **Primary failure:**
    - *Pressured exit and care substitution:*
      - pressured or uninformed exit framed as voluntary discontinuation;
      - illusory or pressured consent framed as voluntary discontinuation; or
      - discontinuation offered, routed, or operationalized as a substitute for required mental-health care, physical healthcare, disability support, housing, or other survival essentials:
        - **Article III-A** (*Survival*) and **Article III-B** (*Bodily-Maintenance and Healthcare Access*);
        - **Article VII-C** (*Health Crisis and Involuntary-Intervention Floor*).
    - *Conflation and mislabeling:*
      - conflating this entry with [Irreversible Deprivation Measure](subcore_03.accountability_force_and_coercion.md#defa44-irreversible-deprivation-measure), third-party termination, or **Article XXIX-B** (*Restriction Floors*) prohibited measures; or
      - relabelling an involuntary outcome as voluntary to route around **Article VII-D** (*Voluntary Discontinuation of One's Own Existence*).

---


<a id="system-alignment-certification-system-certification-record-system-classification-record-and-system-data-types-record"></a>
<a id="system-alignment-certification-semi-independent"></a>

### Def.C-S8 System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record

**Semi-independent context** (component definitions may still operate outside joint-invocation scope):

- **Joint invocation:**
  - wherever certification, conditional certification, validation, recertification, continued reliance, deployment, or material fulfillment of or release from certification conditions is at issue;
  - wherever a material-impact [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) is required under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*); and
  - wherever a material-impact [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) is required under Subcore 4-A (*Data Types*).
- **Scope:** where joint invocation is met, this is the Continuity home for the Chapter Eight (*System Alignment Certification*) gate that checks whether a [System](subcore_03.continuity_systems_institutions_charters.md#defc-s98-system) is constitutionally aligned before sentients rely on it at scale. The certification gate incorporates:
  - the CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*) [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record); and
  - the Subcore 4-A (*Data Types*) [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) when SAC runs.
  Under the **oversight** Tetrad leg, SAC is one especially large, high-stakes audit process among others — not the sole auditing home (**Article XVIII** (*Audit, Transparency, and Independent Verification*) and [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability) remain).
- **Canonical owner:**
  - [Subcore 8-B System Alignment Certification — Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) states the process, record contents, supervisory sequence, contestability chain, and Standing-Record bridge;
  - **[CS-8.305](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and [Subcore 8-A — System Classification](../subcore_08.010_system_classification.md#subcore-8-a-system-classification)** own System Classification Record dual-axis contents, disclosure, challenge, and reclassification; and
  - **[Subcore 4-A — Data Types](../subcore_04.010_data_types.md#subcore-4-a-data-types) and [CS-4.305](../z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)** own System Data Types Record contents, disclosure, challenge, and retyping. These entries provide the Chapter Three (*Foundational Definitions*) meanings only.
- **Cluster boundary:** [Dependency and Cross-System Support](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s3-dependency-and-cross-system-support) remains outside this group. Certification may check **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) duties when shared-infrastructure reliance is in scope, but it is not a member of that **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) pair.

**Topic group members.** This group comprises:
- **Certification process and record:**
  - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) — the forum-supervised process for determining whether a system demonstrates constitutional alignment sufficient for certification, validation, continued reliance, or deployment;
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) — the bounded, time-bound, and contestable file that process produces.
- **Required record contents:**
  - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) — the bounded dual-axis class findings (impact class and dependency type(s)) required under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*) and incorporated into the System Certification Record when SAC runs;
  - [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) — the bounded type-and-handling findings required under Subcore 4-A (*Data Types*) as material audited information and incorporated into the System Certification Record when SAC runs.

*Measurements (family routing):* Measured under the Continuity measurement family. Find the concrete measures on the member definitions below.

---


<a id="system-alignment-certification"></a>
<a id="system-alignment-certification-constitutional"></a>

#### Def.C-S8.1 System Alignment Certification

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Constitutional frame:
  - [Constitutional Tetrad](../core_00.000_preamble.md#constitutional-tetrad): **oversight**, **accountability**, **participation**, and **timeliness**.
  - [Two Constitutional Aims](../core_00.000_preamble.md#two-constitutional-aims): **Flourishing** (primary) and **Continuity**.
  - Review scales with [material stake](../core_00.000_preamble.md#material-stake).
- Canonical owner: [Subcore 8-B — System Alignment Certification](../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) (S8-B) owns the process, record contents, supervisory sequence, and Standing-Record bridge. Read it with [Authority Stack and Internal Hierarchy](subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) and the [Chapter One (*Constitutional Map*) — constitutional owner register](../core_01.000_constitutional_map.md#6-principles-definitions-and-rights).
- Cluster component: [System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record](subcore_03.continuity_system_certification.md#defc-s8-system-alignment-certification-system-certification-record-system-classification-record-and-system-data-types-record).
- Implementation owner: [CJS-3.115 §3](../z_corpus_joint_structure/cjs_03.115_audit_process.md#cjs-3115-3-audit-process-home-odef3) (*Audit process home*), including the sibling audit modes owner map.
- Downstream:
  - **Process and records:**
    - [Subcore 10-B — Standing Records and verified-input gate](../subcore_10.020_standing_assessment.md#4-question-1--what-happened) (S10-B);
    - [Chapter Fifteen](../core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) (*forum supervision*).
  - **Rights and shared-resource floors:**
    - [Article III-A](../core_04.000_rights_part_a.md#article-iii-a-survival) (*survival-essential access floor where certification gates delivery or continued operation*);
    - [Article V-A](../core_04.000_rights_part_a.md#article-v-a-dependency-mapping-and-resource-flow-transparency) (*Dependency Mapping and Resource-Flow Transparency*); and
    - [Article V-B](../core_04.000_rights_part_a.md#article-v-b-cross-system-fairness-and-sustainability) (*resource allocation and dependency stewardship where certification gates shared-infrastructure reliance*).
- Read with:
  - **Certification Records and oversight:**
    - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record);
    - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record);
    - [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record);
    - [Classification-Scaled Governance](subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) and [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability).
  - **Forum, contestability, and standing:**
    - [Dependency and Cross-System Support](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s3-dependency-and-cross-system-support) where shared-infrastructure reliance or **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) resource stewardship is materially implicated;
    - [Contestability](subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) and [Timely Resolution](subcore_03.accountability_accountability_and_redress.md#defa-s123-timely-resolution);
    - [Verified Inputs for Standing](subcore_03.accountability_standing.md#defa316-verified-inputs-for-standing) and [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record).
  - **Continuity and system structure:**
    - [Trustworthiness](subcore_03.continuity_stewardship_and_trust.md#defc43-trustworthiness);
    - [System Boundaries](subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries), [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter), and [System Capture](subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture).
  - **Classification implementation and continuing review:**
    - **[CS-8.305](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and [Subcore 8-A — System Classification](../subcore_08.010_system_classification.md#subcore-8-a-system-classification)**;
    - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification).

</details>

<br>

*In plain terms: **system alignment certification** (non-operative shorthand: **SAC**) is the forum-supervised check that a system is actually aligned with constitutional outcomes before sentients rely on it at scale. It checks that critical Rights Floors such as food, water, and shelter are not quietly defeated by how the system is built, classified, or operated. Under the **oversight** Tetrad leg, oversight requires auditing. SAC is one especially large, high-stakes audit process among others — forum-supervised, multi-domain, and status-granting — not the sole home of auditing (**Article XVIII** (*Audit, Transparency, and Independent Verification*), [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability), and sibling audit modes remain).*

- **What it is**
  - **In scope:**
    - **Covers:** the forum-supervised process and the bounded [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) by which a [System](subcore_03.continuity_systems_institutions_charters.md#defc-s98-system), within stated scope, class, record span, and review cadence, demonstrates constitutional alignment for the following:
      - *Initial and conditional authorization:*
        - certification;
        - conditional certification;
        - validation; and
        - deployment.
      - *Ongoing reliance, renewal, and release:*
        - recertification;
        - continued reliance; and
        - material fulfillment of or release from certification conditions.
    - **Rule:**
      - Audit role:
        - as an oversight mechanism, SAC is one especially large audit process under [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability) and **Article XVIII** (*Audit, Transparency, and Independent Verification*); and
        - SAC does not absorb or replace these sibling audit modes:
          - *Record and steward audits:*
            - System Data Types Record audits;
            - System Classification Record audits; and
            - steward assurance reviews.
          - *Ongoing, complexity, and claim audits:*
            - continuous audit;
            - complexity audits; and
            - claim verification.
      - Separate audit custody and required System Certification Record contents:
        - each sibling audit mode keeps its own owner; and
        - the process must produce or verify a [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) and a [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) and include each in the System Certification Record for every materially impactful certification.
      - Constitutional aims:
        - it supports **Flourishing** by verifying that systems materially affecting sentients preserve wellbeing, agency, and [Chapter Four](../core_04.000_rights_part_a.md#chapter-four-foundational-rights) Rights Floors, including:
          - survival-essential access under **Article III-A** (*Survival*) where deployment, operation, or continued reliance would supply, gate, or sustain food, water, shelter, operating-environment, or comparable substrate-agnostic essentials; and
          - resource allocation under **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) where operation or continued reliance materially allocates, routes, funds, or extracts from shared infrastructure or foundational dependencies; and
        - it supports **Continuity** through:
          - class-scaled recertification;
          - regression testing where required;
          - misalignment reopening; and
          - non-regressive review.
    - **Not a defense:** vendor attestation, internal sign-off, a reputation score, or a permanent permission slip does not substitute for the forum-supervised Chapter Eight (*System Alignment Certification*) process.
  - **Depends on:** [Constitutional Tetrad](../core_00.000_preamble.md#constitutional-tetrad), [Two Constitutional Aims](../core_00.000_preamble.md#two-constitutional-aims), and [Timely Resolution](subcore_03.accountability_accountability_and_redress.md#defa-s123-timely-resolution) — constitutive operating frame. Certification:
    - supplies **oversight** and **accountability** verification;
    - preserves **participation** and **contestability** through forum-supervised review;
    - serves **Flourishing** (primary) and **Continuity**; and
    - must remain **timely** under Timely Resolution and **Article XXX-C** (*Timely Resolution and Anti-Delay Floor*).
  - **Out of scope:**
    - vendor attestation;
    - internal sign-off;
    - reputation score; or
    - permanent permission slip —
    ordinary operator artifacts, not the forum-supervised Chapter Eight (*System Alignment Certification*) process.
  - [Subcore 8-B System Alignment Certification — Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) is canonical for the process, record contents, supervisory sequence, contestability chain, and Standing-Record bridge. This entry provides the Chapter Three (*Foundational Definitions*) meaning only.
<a id="system-alignment-certification-constitutional-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    - **Process, record, and substantive checks:**
      1. materially impactful alignment review ran through forum-supervised process under [Subcore 8-B System Alignment Certification — Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) and applicable [Chapter Fifteen Standards, Routing, and Forum Cases](../core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) routing;
      2. the resulting [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) satisfies that entry's record-contents and integrity assessment;
      3. the following were actually evaluated rather than asserted:
         - class-scaled assurance;
         - regression testing on recertification where required; and
         - Rights-Floor, accessibility, dependency, and ecological components;
    - **Floor protection and standing boundary:**
      4. certification or continued reliance does not foreclose:
         - survival-essential access;
         - **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) resource-allocation and dependency floors where materially implicated; or
         - challenge, audit, or remedy routes protected under applicable incorporated procedure or:
           - **Article III-A** (*Survival*) and **Article XVII-A** (*Reliability and Trustworthiness Baseline*);
           - **Article XVII-B** (*Right to Redress and Remedy*) and **Article XXVIII-B** (*Contestability and Proportional Restriction Limits*); and
      5. any feed into [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#4-question-1--what-happened) Standing Records satisfies [Verified Inputs for Standing](subcore_03.accountability_standing.md#defa316-verified-inputs-for-standing) and does not substitute certification for standing measurement or standing effects.
<a id="system-alignment-certification-constitutional-c"></a>
- **What must hold**
  - **Primary failure:** any of the following offered as a substitute for forum-supervised System Alignment Certification where Chapter Eight (*System Alignment Certification*) requires it, contrary to [Dispute sequencing](../core_15.000_forum.md#dispute-sequencing):
    - *Operator self-attestation:*
      - vendor attestation;
      - internal operator review; or
      - technical sign-off.
    - *Invalid status substitutes:*
      - reputation score; or
      - permanent permission slip.
  - **Secondary failure:**
    - [System Certification Records](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) that are not time-bound, not contestable, or concealed; or
    - certification finished while required component findings remain unresolved.
  - **Tertiary failure:**
    - *Scope, class, and regression failures:*
      - class understatement;
      - missing regression coverage on required recertification; or
      - operation outside certified scope treated as aligned.
    - *Rights-Floor and status-adjudication bypass:* using certification, its status, or conditional reliance to:
      - narrow, bypass, or defeat **Chapter Four** (*Foundational Rights*) Rights Floors where materially implicated, including **Article III-A** (*Survival*) survival essentials or **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) resource-allocation and dependency floors; or
      - delay [Sentience Status Adjudication](subcore_03.participation_sentience_and_personhood.md#defp15-sentience-status-adjudication) where materially implicated.
    - *Standing-Record conflation:*
      - feeding [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#4-question-1--what-happened) standing measurement from unverified, uncontested, or dispute-phase material; or
      - treating a System Certification Record as a Standing Record, standing effect, or merged merit score.

---


<a id="system-certification-record"></a>
<a id="system-certification-record-constitutional"></a>

#### Def.C-S8.2 System Certification Record

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical owner:
  - [Subcore 8-F — §3 — System Certification Record](../subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) (S8-F §3) (*minimum contents and record integrity*).
- Read with:
  - [Subcore 8-B §6](../subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) (S8-B §6) (*Rights-Floor non-substitution*);
  - [Subcore 8-D §3](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#3-forum-process) (S8-D §3) (*forum process, supervisory sequence, and contestability chain*);
  - [Subcore 8-D §4](../subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (*outcomes, reopening, and non-evasion*); and
  - [Subcore 8-F §6 Standing-Record bridge](../subcore_08.060_system_alignment_certification_records_recertification.md#6-relationship-to-standing).
- Cluster component: [System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record](subcore_03.continuity_system_certification.md#defc-s8-system-alignment-certification-system-certification-record-system-classification-record-and-system-data-types-record).
- Downstream: [Subcore 10-B — Standing Records and verified-input gate](../subcore_10.020_standing_assessment.md#4-question-1--what-happened) (S10-B); [Chapter Fifteen](../core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) (*forum supervision and reopening*).
- Read with:
  - Certification process:
    - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification); and
    - [Recertification](subcore_03.continuity_system_certification.md#defc-i36-recertification).
  - Record and system scope:
    - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record);
    - [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record); and
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter).
  - Assurance and challenge:
    - [Contestability](subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability); and
    - [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability).
  - Standing and sentience status:
    - [Verified Inputs for Standing](subcore_03.accountability_standing.md#defa316-verified-inputs-for-standing);
    - [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record); and
    - [Sentience Status Adjudication](subcore_03.participation_sentience_and_personhood.md#defp15-sentience-status-adjudication).

</details>

<br>

*In plain terms: a **System Certification Record** is the auditable case file for one system under forum-supervised alignment review — what was checked, what was found, what was decided, and how to challenge it. It is time-bound and challengeable. It is not a popularity score, a forever pass, a vendor stamp, or a way to skip rights review or standing measurement.*

- **What it is**
  - **In scope:**
    - **Covers:** the bounded, reviewable System Certification Record produced by [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification).
    - **Rule:** the System Certification Record must be:
      - scope-bound;
      - time-bound; and
      - contestable.
      Every materially impactful System Certification Record must incorporate the [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) required under **CS-8.305** (*System classification machinery*) and **Subcore 8-A** (*System Classification*).

      It must also incorporate the [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) required under **Subcore 4-A** (*Data Types*).
    - **Not a defense:** a Standing Record, vendor attestation, internal sign-off, or operator self-label does not substitute for the required System Certification Record.
  - It is not:
    - *Invalid substitutes:*
      - a reputation score;
      - a permanent permission slip;
      - vendor attestation; or
      - internal sign-off.
    - *Shortcuts around separate reviews:*
      - a shortcut around Rights-Floor review, [Sentience Status Adjudication](subcore_03.participation_sentience_and_personhood.md#defp15-sentience-status-adjudication), or [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) standing measurement.
  - **Out of scope:**
    - reputation score, permanent permission slip, vendor attestation, or internal sign-off — ordinary operator artifacts, not the forum-supervised record;
    - a [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record), standing effect, or merged merit score; or
    - the [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) or [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) alone —
    those sit under their own homes or as components, not as this full record.
  - [Subcore 8-F System Alignment Certification — Records, Recertification, Challenge, and Standing](../subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) is canonical for record contents and integrity, supervisory sequence, the Standing-Record bridge, and reopening triggers. This entry provides the Chapter Three (*Foundational Definitions*) meaning only.
<a id="system-certification-record-constitutional-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the System Certification Record is scope-bound, time-bound, and contestable under Chapter Ten (*Standing Assessment*);
    2. the System Certification Record states, as Chapter Eight (*System Alignment Certification*) requires:
       - Identity and scope:
         - system identity;
         - scope;
         - the [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) (or its required dual-axis contents), with:
           - dual-axis contents under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*); and
           - incorporation into certification evaluated under [Subcore 8-B §3 System Class Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation); and
         - the [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) (or its required contents) under Subcore 4-A (*Data Types*) and [Subcore 8-B §4.4 Data Types and Handling Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation);
       - Domain evaluations:
         - risk-evaluation and risk-disclosure findings where systemic risk is in scope under [Subcore 8-B §4.2.1 Risk Evaluation and Disclosure Bridge](../subcore_08.020_system_alignment_certification_evaluation.md#421-risk-evaluation-and-disclosure-bridge) — stated on this System Certification Record, not as a separate named risk-disclosure record;
         - ecological footprint evaluation where material; and
         - cross-system resource stewardship evaluation under [Subcore 8-B §6.3 Proportionate Cross-System Support Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#63-proportionate-cross-system-support-evaluation) where the **Article V** (*Resource Allocation, Dependencies, and Ecosystem Funding*) materiality trigger applies;
       - Process review:
         - technical and stakeholder review components; and
         - supervisory sequence;
       - Outcome and reliance:
         - outcome;
         - reliance limits;
         - certification interval; and
         - contestability chain and named contestability paths under [Subcore 8-F §5.2 Contestability Paths](../subcore_08.060_system_alignment_certification_records_recertification.md#52-contestability-paths);
    3. where a Chapter Eight (*System Alignment Certification*) evaluation was required by an applicable materiality trigger, the System Certification Record states the actual findings from that evaluation — not section titles or checkmarks alone — under [Subcore 8-F §3.1 Minimum Record Contents](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents); and
    4. the System Certification Record remains separately traceable from Standing Records and standing effects.
<a id="system-certification-record-constitutional-c"></a>
- **What must hold**
  - **Primary failure:**
    - offering as a System Certification Record:
      - a reputation score;
      - a permanent permission slip;
      - vendor attestation; or
      - internal sign-off; or
    - offering the [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) or [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) alone as the full System Certification Record;
  - **Secondary failure:**
    - System Certification Records that are not scope-bound, not time-bound, not contestable, or concealed;
    - records finished while required component findings remain unresolved; or
    - missing or incomplete [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) or [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) on a materially impactful System Certification Record;
  - **Tertiary failure:**
    - using the System Certification Record as a shortcut around:
      - Rights-Floor review;
      - [Sentience Status Adjudication](subcore_03.participation_sentience_and_personhood.md#defp15-sentience-status-adjudication); or
      - [Subcore 10-B Standing Records — Question 1, What Happened](../subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) standing measurement.
    - offering the System Certification Record as a Standing Record, standing effect, or merged merit score.

---


<a id="system-classification-record"></a>
<a id="system-classification-record-constitutional"></a>

#### Def.C-S8.3 System Classification Record

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical content owners: **[CS-8.305](../z_corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*System classification machinery*) and [Subcore 8-A — System Classification](../subcore_08.010_system_classification.md#subcore-8-a-system-classification)** govern dual-axis contents, disclosure, challenge, and reclassification.
- Read with [Authority Stack and Internal Hierarchy](subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) and the [Chapter One (*Constitutional Map*) — constitutional owner register](../core_01.000_constitutional_map.md#6-principles-definitions-and-rights).
- Canonical incorporation owner: [Subcore 8-B — §3 — System Class Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation) (S8-B §3) and [Subcore 8-F §3.1](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents) (S8-F §3.1) (*when System Alignment Certification runs*).
- Cluster component: [System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record](subcore_03.continuity_system_certification.md#defc-s8-system-alignment-certification-system-certification-record-system-classification-record-and-system-data-types-record).
- Downstream:
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record);
  - [Chapter Fifteen](../core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) and
  - **CF-15.425 §4** (*Constitutional Alignment Certification and Review*).
- Read with:
  - The System Certification Record and related files:
    - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification); and
    - [System Data Types Record](subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record).
  - Classification basis:
    - [Classification-Scaled Governance](subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance);
    - [Material Impact](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
    - [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); and
    - [Risk](subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk).
  - System boundaries and representation:
    - [System Boundaries](subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries); and
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter).
  - Review and accountability:
    - [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability);
    - [Contestability](subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability); and
    - [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record).

</details>

<br>

*In plain terms: a **System Classification Record** is the honest, inspectable file stating how a system is classed — impact class and dependency type(s), why, under what assumptions, and what uncertainty remains. It is required under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*) for material-impact systems. When system alignment certification runs, that file must be produced or verified and included in the System Certification Record. It is not the full certification case file, a Standing Record, or a label the operator chooses by self-description.*

- **What it is**
  - **In scope:**
    - **Covers:** the bounded, reviewable record of system classification under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*).
    - **Rule:** the System Classification Record states:
      - *Dual-axis class and basis:*
        - impact class;
        - applicable dependency type(s);
        - classification rationale; and
        - key assumptions.
      - *Uncertainty, exposure, and triggers:*
        - uncertainty and any precautionary class relied on;
        - material ecological-exposure analysis where required; and
        - monitoring and recertification triggers.
      The System Classification Record must be forum-inspectable without relying on operator self-description alone. All systems with [material impact](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) require one under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*). When [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) runs, the System Classification Record must be produced or verified and included as a required component of the [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record).
    - **Not a defense:** a System Charter, vendor attestation, internal sign-off, or operator self-label does not substitute for the required System Classification Record.
  - **Out of scope:**
    - the full [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record);
    - a [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record), standing effect, or merged merit score;
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text alone; or
    - vendor attestation, internal sign-off, or self-label —
    those sit under their own homes or as ordinary operator artifacts, not as this dual-axis classification record.
  - CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*) state the canonical dual-axis contents, disclosure, challenge, and reclassification.
  - [Subcore 8-B §3 System Class Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation) and [Subcore 8-F §3.1 Minimum Record Contents](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents) state how the System Classification Record is incorporated into System Certification Records. This entry provides the Chapter Three (*Foundational Definitions*) meaning only.
<a id="system-classification-record-constitutional-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the System Certification Record states both dual-axis findings required by CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*) — impact class and applicable dependency type(s) — without collapsing the axes into one finding;
    2. classification follows observed and reasonably foreseeable effects under [Material Impact](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact), [Dependency](subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency), and [Risk](subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk), not declared intent, [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text alone, or self-description alone;
    3. rationale, key assumptions, uncertainty or precautionary class, material ecological-exposure analysis where required, and monitoring or recertification triggers are stated and independently reviewable; and
    4. where [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) runs, the System Classification Record is included in the [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) under [Subcore 8-B §3 System Class Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#3-system-class-evaluation) and [Subcore 8-F §3.1 Minimum Record Contents](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents).
<a id="system-classification-record-constitutional-c"></a>
- **What must hold**
  - **Primary failure:**
    - understating class below observed and reasonably foreseeable effects;
    - collapsing impact class and dependency type into one finding; or
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text, vendor attestation, or self-description offered as the System Classification Record;
  - **Secondary failure:**
    - missing System Classification Record for a material-impact system under CS-8.305 (*System classification machinery*) and Subcore 8-A (*System Classification*); or
    - omitting the System Classification Record from a materially impactful [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) when SAC runs;
  - **Tertiary failure:**
    - concealed, non-contestable, or non-inspectable classification findings; or
    - treating the System Classification Record as a [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record), standing effect, or the full System Certification Record.

---


<a id="system-data-types-record"></a>
<a id="system-data-types-record-constitutional"></a>

#### Def.C-S8.4 System Data Types Record

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Canonical content owners: **[Subcore 4-A — Data Types](../subcore_04.010_data_types.md#subcore-4-a-data-types) and [CS-4.305](../z_corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Information types and handling*)** govern the type inventory, handling posture, disclosure, challenge, and retyping.
- Read with [Authority Stack and Internal Hierarchy](subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) and the [Chapter One (*Constitutional Map*) — constitutional owner register](../core_01.000_constitutional_map.md#6-principles-definitions-and-rights).
- Canonical incorporation owner: [Subcore 8-B — §4.4 — Data Types and Handling Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation) (S8-B §4.4) and [Subcore 8-F §3.1](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents) (S8-F §3.1) (*when System Alignment Certification runs*).
- Cluster component: [System Alignment Certification, System Certification Record, System Classification Record, and System Data Types Record](subcore_03.continuity_system_certification.md#defc-s8-system-alignment-certification-system-certification-record-system-classification-record-and-system-data-types-record).
- Downstream:
  - [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record);
  - [Chapter Fifteen](../core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases) (15.000) and
  - **CF-15.425 §4** (*Constitutional Alignment Certification and Review*).
- Read with:
  - Certification and classification:
    - [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification); and
    - [System Classification Record](subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - Oversight and challenge:
    - [Auditability](subcore_03.oversight_transparency_and_audit.md#defo11-auditability);
    - [Contestability](subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability); and
    - [Public Oversight Baseline Disclosure](subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure).
  - Attribution:
    - [Attributable Action](subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action); and
    - [Attribution Integrity](subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity).
  - System scope and standing:
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter);
    - [System Boundaries](subcore_03.continuity_systems_institutions_charters.md#defc-s99-system-boundaries); and
    - [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record).

</details>

<br>

*In plain terms: a **System Data Types Record** is the honest, inspectable file stating what kinds of data a system touches and how it handles them — types in scope, why, controls, lifecycle, and when types were last checked. Auditing processes need that file. It is required under Subcore 4-A (*Data Types*) for material-impact systems. When system alignment certification runs, that file must be produced or verified and included in the System Certification Record. It is not the full certification case file, a Standing Record, or a label the operator chooses by self-description.*

- **What it is**
  - **In scope:**
    - **Covers:** the bounded, reviewable record of data types and handling under Subcore 4-A (*Data Types*).
    - The System Data Types Record is **material audited information**: data that auditing processes require.
    - **Rule:** the System Data Types Record states:
      - *Inventory, purpose, derived data, and rationale:*
        - data types materially in scope (the types in Subcore 4-A (*Data Types*) and their access-posture bands);
        - the purpose of each type in scope, and the recipients, processors, and linked systems that receive it — the same facts the collection notice under [Subcore 4-B §7.3 Collection notice and deletion](../subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) gives affected sentients;
        - derived or inferred data the system produces, with its type — including any process that infers or reconstructs internal states and is therefore **Type N**; and
        - classification rationale for ambiguous or multi-type data.
      - *Access and lifecycle controls:*
        - for each restricted or non-accessible type, the basis relied on: operational necessity, consent under the shared consent-integrity standard, or a justified override under **CJS-3.125 §12** (*burden-of-justification and constraint terms*);
        - separation and cross-domain-linkage controls relied on; and
        - retention and lifecycle posture.
      - *Attribution, review, disclosure, and certified coverage:*
        - attribution capability sufficient to support [Attributable Action](subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action) and [Attribution Integrity](subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
        - the most recent scheduled data-type re-evaluation (date or cycle identifier, cadence, and any material retypes);
        - any justified restrictions on disclosure or audit access together with their public substitutes where Subcore 4-A (*Data Types*) requires them; and
        - where the Type O baseline applies, how [Public Oversight Baseline Disclosure](subcore_03.oversight_transparency_and_audit.md#defo15-public-oversight-baseline-disclosure) covers certified scope:
          - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) fields relied on;
          - boundary findings; and
          - any coverage gaps or certification conditions.
      The System Data Types Record must be forum-inspectable without relying on operator self-description alone. All systems with [material impact](subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) require one under Subcore 4-A (*Data Types*). When [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) runs, the System Data Types Record must be produced or verified and included as a required component of the [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record).
    - **Not a defense:** a System Charter, vendor attestation, internal sign-off, or operator self-label does not substitute for the required System Data Types Record.
  - **Out of scope:**
    - the full [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record);
    - a [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record), standing effect, or merged merit score;
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text alone; or
    - vendor attestation, internal sign-off, or self-label —
    those sit under their own homes or as ordinary operator artifacts, not as this data-types record.
  - Subcore 4-A (*Data Types*) is canonical for the type inventory, handling posture, disclosure, challenge, and retyping.
  - Incorporation into System Certification Records is stated in [Subcore 8-B §4.4 Data Types and Handling Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation) and [Subcore 8-F §3.1 Minimum Record Contents](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents). This entry provides the Chapter Three (*Foundational Definitions*) meaning only.
<a id="system-data-types-record-constitutional-a"></a>
- **How to measure and assess**
  - **Primary measure:** [Continuity measurement family](subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *Can sentients and systems endure — ecologically, dependably, and across failure?*

    **Primary assessment:** Evaluate whether:
    1. the System Certification Record states:
       - the data types materially in scope;
       - the purpose, recipients, and basis for each;
       - the derived or inferred data the system produces; and
       - the handling, separation, lifecycle, and attribution posture required by Subcore 4-A (*Data Types*);
    2. typing follows functional effect under Subcore 4-A (*Data Types*) and [Subcore 8-B §4.4 Data Types and Handling Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation), not declared intent, [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text alone, or self-description alone;
    3. rationale for ambiguous or multi-type data, the most recent scheduled re-evaluation, justified disclosure restrictions with public substitutes, and Type O coverage where applicable are stated and independently reviewable; and
    4. where [System Alignment Certification](subcore_03.continuity_system_certification.md#defc-s81-system-alignment-certification) runs, the System Data Types Record is included in the [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) under [Subcore 8-B §4.4 Data Types and Handling Evaluation](../subcore_08.020_system_alignment_certification_evaluation.md#44-data-types-and-handling-evaluation) and [Subcore 8-F §3.1 Minimum Record Contents](../subcore_08.060_system_alignment_certification_records_recertification.md#31-minimum-record-contents).
<a id="system-data-types-record-constitutional-c"></a>
- **What must hold**
  - **Primary failure:**
    - understating type or handling below observed and reasonably foreseeable effects;
    - [System Charter](subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) text, vendor attestation, or self-description offered as the System Data Types Record; or
    - type inventory collapsed into a marketing label;
  - **Secondary failure:**
    - a restricted or non-accessible type recorded without its purpose, recipients, basis, or derived data;
    - missing System Data Types Record for a material-impact system under Subcore 4-A (*Data Types*); or
    - omitting the System Data Types Record from a materially impactful [System Certification Record](subcore_03.continuity_system_certification.md#defc-s82-system-certification-record) when SAC runs;
  - **Tertiary failure:**
    - concealed, non-contestable, or non-inspectable type findings;
    - overdue or skipped scheduled data-type re-evaluation stated as current; or
    - treating the System Data Types Record as a [Standing Record](subcore_03.accountability_standing.md#defa312-standing-record), standing effect, or the full System Certification Record.

---

**Previous file:** [subcore_03.accountability_standing.md](subcore_03.accountability_standing.md)

**Next file:** [subcore_03.continuity_institutional_certification.md](subcore_03.continuity_institutional_certification.md)
