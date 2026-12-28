<a id="chapter-eight-system-alignment-certification"></a>
# CHAPTER EIGHT: SYSTEM ALIGNMENT CERTIFICATION

<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution** and is **binding only together** with the rest of the core, read as one text. It states the system alignment certification process. The detailed rules in Subcores 8-A through 8-F bind with this chapter.

</details>

<br>

Chapter Eight (*System Alignment Certification*) is the constitutional owner of **system alignment certification**: classification, evaluation, forum review, outcomes, go-live conditions, records, challenge, monitoring, recertification, and reopening.

### 1. Purpose, Role, and Scope

**Purpose:** Determine whether a materially impactful system is aligned before operation and while it remains in use.

**Role:** This chapter governs system alignment certification, together with its equally binding detail subcores.

**Chapter scope:** Certification depth, record burden, review intervals, stakeholder review, and contest paths scale with material stake. A system's impact class sets the depth of assurance; it does not waive a required evaluation. Classification is in [Subcore 8-A System Classification](subcore_08.010_system_classification.md#subcore-8-a-system-classification), and evaluation is in [Subcore 8-B System Alignment Certification — Evaluation](subcore_08.020_system_alignment_certification_evaluation.md).

The duties that certification tests for each system class are in [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class).

### 2. Why Certification Uses Independent, Scaled Review

**Grounded in:**
- The certification is a forum-supervised, multi-domain audit and status process.
- It tests observed and reasonably foreseeable impact, dependency, risk, Rights-Floor protections, and applicable domains.
- It requires a reasoned disposition and a System Certification Record.

The detailed certification rules live in the attached subcores:

- [Subcore 8-B System Alignment Certification — Evaluation](subcore_08.020_system_alignment_certification_evaluation.md): detailed evaluation and domain tests;
- [Subcore 8-C Certification Seats, Forum Roles, and Default Sequence](subcore_08.030_certification_seats_forum_roles_sequence.md): forum seats and sequence; and
- [Subcore 8-D System Alignment Certification — Forum Process and Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md): forum process and outcomes.

### 3. Certification Sequence

```mermaid
flowchart TB
  subgraph Sys["System and Operator"]
    direction TB
    S1["1. Classify system<br/>and submit evidence"]
    S2["2. Assess risk and<br/>plan safeguards"]
    S3["3. Complete notice and<br/>go-live prerequisites"]
    S4["4. Operate, monitor,<br/>and respond to incidents"]
  end
  subgraph Con["Constitutional Forums and Oversight"]
    direction TB
    C1["A. Verify class and<br/>independent risk assessment"]
    C2["B. Evaluate domains and<br/>verify risk disclosure"]
    C3["C. Independent forum review<br/>and stakeholder objections"]
    C4["D. Issue disposition and<br/>certification conditions"]
    C5["E. Verify prerequisites and<br/>publish Certification Record"]
    C6["F. Hear challenges,<br/>recertify, or reopen"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Chapter Ten: Standing Records<br/>(verified inputs only)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Certified| S3 --> C5 --> S4 --> C6
  C4 -.->|Not certified:<br/>hold go-live and fix| S2
  C6 -.->|Recertify or reopen| S2
  C5 -.->|Verified inputs only| ST
```

The disposition may be full, provisional, or not certified under the applicable standards. Certification conditions required before go-live must be completed and independently verified. The forum procedure, outcomes, and go-live rules are in [Subcore 8-D System Alignment Certification — Forum Process and Outcomes](subcore_08.040_system_alignment_certification_forum_process_outcomes.md).

### 4. Records and Continuing Review

The System Certification Record carries the classification, evaluation, disposition, conditions, and review material required by the detailed rules. Its contents are in [Subcore 8-E System Certification Record Contents](subcore_08.050_system_certification_record_contents.md). Publication, monitoring, challenge, recertification, and reopening are governed by [Subcore 8-F System Alignment Certification — Records, Recertification, Challenge, and Standing](subcore_08.060_system_alignment_certification_records_recertification.md). Worked illustrations are in [CS-8.320 — System Alignment Certification Illustrations](z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md#cs-8320-system-alignment-certification-illustrations).

At certification and recertification, the reviewing forum must check the System’s compliance with [Subcore 2-B — Root-Cause Analysis and Corrective Action](subcore_02.020_root_cause_analysis_and_corrective_action.md#subcore-2-b-root-cause-analysis-and-corrective-action) where it applies. The System Certification Record must show which corrections proved effective, the evidence for that conclusion, and what remains open for follow-up.

### 5. Relationship to Standing

Certification findings and system operation may supply facts to Standing Records only through the verified-input rules. Certification does not replace the separate standing questions in Chapter Ten (*Standing Assessment*).

---

**Previous file:** [subcore_07.390_public_essentials_supply_office.md](z_subcore_offices/subcore_07.390_public_essentials_supply_office.md)

**Next file:** [subcore_08.010_system_classification.md](subcore_08.010_system_classification.md)
