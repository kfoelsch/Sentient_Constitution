<a id="chapter-nine-institutional-alignment-certification"></a>
# CHAPTER NINE: INSTITUTIONAL ALIGNMENT CERTIFICATION

<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution** and is **binding only together** with the rest of the core, read as one text. It states the institutional alignment certification process. The detailed rules in Subcores 9-A through 9-F bind with this chapter.

</details>

<br>

Chapter Nine (*Institutional Alignment Certification*) is the constitutional owner of **institutional alignment certification**: institutional classification, evaluation, forum review, outcomes, records, continuing review, and new material authority.

### 1. Purpose, Role, and Scope

**Purpose:** Assess an institution under the applicable institutional tests and state the limits of its certification outcome.

**Role:** This chapter governs institutional alignment certification, together with its equally binding detail subcores.

**Chapter scope:** **An institution may form and continue operating without certification.** System certification has its own go-live rules; an institutional outcome does not replace them. Institutional classification and evaluation items are in [Subcore 9-A Institution Class and Evaluation Items](subcore_09.010_institution_class_evaluation_items.md) and [Subcore 9-B Institutional Alignment Certification — Evaluation](subcore_09.020_institutional_alignment_certification_evaluation.md).

### 2. Why Institutional Review Has Its Own Tests and Limits

**Grounded in:**
- The process follows the same broad order as system certification while applying institution-specific tests.
- The applicable case depends on whether the institution operates one system, several systems, or no system.
- Institutional outcomes have defined limits and interact with system findings under the detail rules.

Forum seats, roles, and sequence are in [Subcore 9-C Institutional Certification Seats, Sequence, and Readiness](subcore_09.030_institutional_certification_seats_sequence_readiness.md); forum process and outcomes are in [Subcore 9-D Institutional Alignment Certification — Forum Process and Outcomes](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md).

### 3. Certification Sequence

```mermaid
flowchart TB
  subgraph Inst["Institution (may form and operate without certification)"]
    direction TB
    I1["1. Classify institution<br/>and list its systems"]
    I2["2. Assess risk and<br/>plan safeguards"]
    I3["3. Operate within certified limits<br/>and report material changes"]
  end
  subgraph Con["Constitutional Forums and Oversight"]
    direction TB
    C1["A. Verify class and<br/>independent risk assessment"]
    C2["B. Evaluate requirements and<br/>verify risk disclosure"]
    C3["C. Independent forum review<br/>and stakeholder objections"]
    C4["D. Record outcome and publish<br/>Institutional Certification Record"]
    C5["E. Review new authority<br/>or material changes"]
    C6["F. Reopen affected system<br/>certification when required"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Certified scope| I3 --> C5 --> C6
  C4 -.->|Not certified:<br/>correct and resubmit| I2
  C6 -.->|Reopen review| I2
```

The institution's status, the scope of any certified authority, and the interaction with system certification follow the specific outcome rules; this chapter does not make institutional certification a precondition to formation or continued operation.

### 4. Records, Reopening, and New Authority

The Institutional Certification Record and continuing review follow [Subcore 9-E New Material Authority and Reopening the Institution's Systems](subcore_09.050_new_material_authority_system_reopening.md) and [Subcore 9-F Institutional Alignment Certification — Records, Recertification, Challenge, and Standing](subcore_09.060_institutional_alignment_certification_records_recertification.md). New material authority is governed by its defined wait and qualifications, and may require the affected systems to be reopened under the detailed rules.

At certification and recertification, the reviewing forum must check the Institution’s compliance with [Subcore 2-B — Root-Cause Analysis and Corrective Action](subcore_02.020_root_cause_analysis_and_corrective_action.md#subcore-2-b-root-cause-analysis-and-corrective-action) where it applies. The Institutional Certification Record must show which corrections proved effective, the evidence for that conclusion, and what remains open for follow-up.

### 5. Relationship to System Certification

Institutional findings do not certify a system or displace a system's own go-live gate. Where an institutional event affects a system, the applicable system review and reopening rules remain controlling.

---

**Previous file:** [subcore_08.070_duties_by_system_class.md](subcore_08.070_duties_by_system_class.md)

**Next file:** [subcore_09.010_institution_class_evaluation_items.md](subcore_09.010_institution_class_evaluation_items.md)
