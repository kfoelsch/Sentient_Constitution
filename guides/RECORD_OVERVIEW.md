# How Constitutional Records Hold Action Accountable

<details>
<summary><strong><span style="color: #2563eb;">Reader guidance (non-operative): how to use this overview</span></strong></summary>

> **Reader orientation · `SC-Corpus-2026.11.25` · pre-release.** This map is reader-oriented process support. It introduces relationships between record families; it adds no record type, definition, duty, or sequence and cannot narrow the numbered core text. Reading it is not adoption.

</details>

The Constitution uses records to make consequential action traceable, contestable, and correctable. A record is not simply a database entry or a log: different records carry different constitutional work. This overview helps a reader ask four questions:

1. **What does this record carry?** A claim, a classification, a certification finding, a dispute, a verified account of what happened, or a gated-pathway-specific effect?
2. **What can it not decide?** A case file is not a Standing Record; a classification is not a certification; an integration record does not rewrite its sources; a record is not a general reputation score.
3. **Who may touch it?** The Four-Seat Requirement separates initiation, verification or authorization, record custody, and challenge review for a [materially binding act](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s33-materially-binding-act).
4. **How can it be checked and changed?** Official records retain attributable versions, evidence links, correction and challenge routes, and continuity when ordinary systems fail.

*The map shows selected relationships. It is not a universal workflow: not every matter has every record, and arrows identify possible source-grounded links rather than automatic permission or a required sequence.*

## The Basic Distinction: Input, Record, and Effect

```mermaid
flowchart TB
    I["Inputs<br/><br/>evidence · attestations · logs · claims"]
    A["Act Record<br/><br/>official trail for a materially binding act"]
    C["Context records<br/><br/>system classification · data types"]
    S["System Certification Record<br/><br/>bounded review of a system"]
    F["Forum Case Record<br/><br/>the file for a dispute"]
    R["Standing Records<br/><br/>separate contribution and violation records"]
    G["Integration Record<br/><br/>linked, gated-pathway-specific standing decision"]
    E["Standing effect<br/><br/>State whether a specific role, authority, or access<br/>is open, limited, or blocked—and the verified reason"]

    I -->|may support or be linked from| A
    C -->|required component when certification runs| S
    S -.->|may supply verified input, subject to its bridge| R
    F -.->|may yield a qualifying verified finding| R
    R -->|source records and versions are cross-referenced| G
    G -->|states| E

    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style A fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#16a34a,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#9333ea,color:#ffffff
```

Inputs can be important evidence, but they are not automatically official determinations. An [Act Record](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs) supplies the attributable, versioned trail for a materially binding act. It can be carried by one applicable official record or by an integrity-preserving linked set; it does not require a duplicate parallel document. A log, signature, model trace, checklist, attestation, or unverified claim may support that trail, but does not by itself establish that the act was valid.

An **effect** is likewise not its source record. A later standing effect must trace to the relevant records, but it does not become part of a Standing Record merely because it relies on one ([Subcore 10-B §4](../subcore_10.020_standing_assessment.md#4-question-1--what-happened)).

## The Record Families

### 1. The Common Official Trail: Act Records

Every materially binding act has an identifiable Act Record. It identifies the act and governing authority, the required seats, determination, custody, material handoffs, current challenge route and status, and the links needed to reconstruct it. A process-specific record—such as a Certification Record, Standing Record, or forum case record—may satisfy this role for the act it records if those elements remain attributable, linked, versioned, preserved, and accessible ([Chapter Six §9](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs)).

Think of an Act Record as the **accountability spine**, not as a separate record family that must duplicate every other file.

### 2. System Context and Certification Records

Two context records describe a materially impactful system before or alongside certification:

- The [System Classification Record](../z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) records impact class, dependency type, rationale, assumptions, uncertainty, and recertification triggers. It is not the full certification file or a Standing Record.
- The [System Data Types Record](../z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s84-system-data-types-record) records material data types and handling posture, including relevant separation, lifecycle, attribution, disclosure, and re-evaluation information. It too is not a certification case file or Standing Record.

The [System Certification Record](../subcore_08.060_system_alignment_certification_records_recertification.md#3-system-certification-record) is the bounded, reviewable case file for a system, version, operator, scope, record span, material-impact profile, and decision context. It reflects the applicable evaluation outputs and includes the classification and data-type records when certification runs. Certification is not a one-line approval, and it does not replace the later rules for standing measurement or effects.

### 3. Forum Case Records

A [Forum Case Record](../core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) is the file a forum keeps for a dispute: claims, evidence, routing, temporary orders, certified questions, and final findings in that case. It documents supervision and review while the dispute is being handled.

Its boundary is crucial. Filing a case, choosing a forum, making intake notes, issuing a temporary order, recording an unresolved allegation, discussing settlement, or applying a provisional routing label does **not** by itself create a Standing Record or change standing, role eligibility, trust status, recognition, or a final standing effect. A forum outcome can feed a Standing Record only through the applicable verified, bounded, traceable, and contestable route.

### 4. Standing Records: A Bounded Account of What Happened

Subcore 10-B uses a [Standing Record](../subcore_10.020_standing_assessment.md#4-question-1--what-happened) to establish a bounded and contestable account before rating or consequence: subject, event or pattern, time and place, verified and disputed facts, evidence and attribution, challenge path, and current review/correction/supersession status.

There are two distinct tracks:

- **Contribution Standing Records** concern verified help.
- **Violation Standing Records** concern verified adverse findings.

They are not combined into a reputation score, dignity rank, permanent status, general worth label, or merged scorecard. Related records can cross-reference, but verified help does not erase verified harm, and harm does not erase verified help. A Standing Record opens only on its applicable verified trigger; [silence is the default](../subcore_10.020_standing_assessment.md#42-silence-is-the-default), and the absence of a record is not evidence of risk or low contribution.

### 5. Integration Records and Gated-Pathway-Specific Effects

When an applicable verified Standing Record is opened, updated, corrected, or superseded, Subcore 10-F requires a distinct [integration record](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity). It cross-references current source records, measurements, applicable correction/remedy/safeguard information, gated pathways, review routes, and reassessment triggers.

Its two central limits keep the architecture intelligible:

- It **cross-references but does not alter** its source records; a substantive error belongs in the relevant source correction or supersession process.
- It keeps contribution and violation records separate; it does not create a running balance or lifetime score.

The integration record states the final standing effect for each gated pathway. That effect remains bounded by the Rights Floor, which standing decisions cannot change ([Subcore 10-F](../subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows)).

## How Records Remain Answerable

### Four Distinct Seats

For a materially binding act, Chapter Six separates four functions:

```mermaid
flowchart TB
    I["Initiating seat<br/><br/>raises or begins the matter"]
    V["Verify-or-authorize seat<br/><br/>tests facts or makes the authorized determination"]
    R["Record seat<br/><br/>enters and holds the official version"]
    C["Contest seat<br/><br/>hears the challenge"]
    I --> V --> R --> C
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
```

These are functions for a particular act, not permanent job titles. The point is independence: the actor or its material control line cannot supply the supposedly independent check, control the official record of that check, and decide the challenge to it. The [Four-Seat Requirement](../core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) scales proportionately, but a missing, conflicted, or wrong seat is routed and documented rather than silently assumed.

For Standing Records, the [custody and opening rules](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority) apply that floor specifically: a request is distinct from verification; the record-opening authority is distinct from the custodian; and the contest seat hears a challenge. A challenge received on a record is logged and routed before any forum filing is required ([handling a Standing Record](../subcore_10.020_standing_assessment.md#8-handling-a-standing-record)).

### Version, Correction, Preservation, and Continuity

The official trail must let an affected party and an authorized reviewer reconstruct what was relied on, what changed, why it changed, who acted under what authority, and where a challenge goes. This includes material evidence links, handoffs, refusals, clocks, superseded versions, and corrections—not simply the latest result ([Chapter Six §9](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs)).

Correction and contest are not afterthoughts. A forum reviewing a Standing Record may confirm it, require correction, order a new version, limit or pause reliance, or route the underlying issue; the record remains a bounded matter rather than a general reputation trial ([Chapter Fifteen §5](../core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests)). For integration, an outage does not permit silent overwrite: manual continuity preserves the applicable fields, evidence custody, review rights, time limits, and both audit trails when electronic operation returns ([Subcore 10-F §4](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity)).

## The Boundaries Worth Remembering

- **Evidence, logs, and attestations are inputs, not automatically official records or valid determinations** ([Act Record](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)).
- **An Act Record is an accountability trail, not a substitute for a process-specific record’s independent requirements** ([Chapter Six §9](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs)).
- **A system classification or data-types record is not the full certification file, a Standing Record, or an operator’s self-label** ([System Classification Record](../z_subcore_definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record)).
- **A Forum Case Record is not a Standing Record and does not by itself create a standing effect** ([Chapter Fifteen §5](../core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests)).
- **Contribution and violation records remain separately auditable** ([Subcore 10-B §4](../subcore_10.020_standing_assessment.md#4-question-1--what-happened)).
- **An integration record links its source records and states gated-pathway-specific effects; it does not silently reclassify or rewrite them** ([Subcore 10-F §4](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity)).
- **No record route may be used to diminish the Rights Floor, evade challenge, or treat ordinary life as conditional on a standing file** ([silence is the default](../subcore_10.020_standing_assessment.md#42-silence-is-the-default); [Subcore 10-F](../subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows)).

For a case-specific question, this overview is only a reading aid. Start with the relevant numbered source and its required read-with material; source binds, while this map only helps locate it.
