<a id="public-archives-office"></a>
# Public Archives Office
<details>
<summary><strong><span style="color: #2563eb;">Corpus placement (non-operative): file structure and reading rules</span></strong></summary>

> This file is **part of the Sentient Constitution**: a [subcore](../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#subcore) file attached to [Chapter Seven Independent Offices and Forums](../core_07.000_independent_bodies.md#chapter-seven-independent-offices-and-forums). It has the same force as that chapter, binding only together with the core and the rest of the subcore, read as one text. It is **Public Archives Office**, which follows Public Registry and Licensing Office. It was added on 2026-12-26.
>
> **Upstream:** [Chapter Seven §8.3 The Offices](../core_07.000_independent_bodies.md#83-the-offices) (7.000 §8.3) (*Public Archives Office*); [Article XVIII-A](../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence) (*Auditability and Observable Evidence*).
> **Read with:** [Chapter Six §9 Act Records and Attributable Handoffs](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs) (6.000 §9), [Public Information Office](subcore_07.records_information.md#public-information-office), and [Public Data Protection Office](subcore_07.records_data_protection.md#public-data-protection-office).
> **Downstream:** adopted implementation text that sets archival ingestion schedules, cryptographic preservation formats, multi-site replication minimums, and declassification-review intervals.

</details>

<br>

Public Archives Office is the constitutional owner of **permanent public-record preservation**, **tamper-evident official archives**, and **scheduled release of delayed public transcripts**.

---

<a id="1-purpose-role-and-scope"></a>
### 1. Purpose, Role, and Scope

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Chapter Seven §8.3 The Offices](../core_07.000_independent_bodies.md#83-the-offices) (7.000 §8.3).
- Read with: [Article XVIII-A](../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence) (*Auditability and Observable Evidence*); [Subcore 7-A §7.5 Open Decisions](../subcore_07.010_independent_body_requirements.md#75-open-decisions) (Subcore 7-A §7.5).

</details>

<br>

*In plain terms: a government that can delete old laws, bury awkward audits, or quietly rewrite past transcripts can erase its own mistakes. One independent office preserves every official public document in open, tamper-evident storage across generations so history stays verifiable.*

**Purpose:** The Public Archives Office preserves official public acts, enacted laws, treaties, forum rulings, transcripts, audit reports, and historical public datasets in durable, tamper-evident, open formats accessible to every sentient across generations.

**Role:** Where it sits:

- **Active registries vs. permanent archives:** offices such as Disclosure (`Public Disclosure Office`), Consular and Treaty (`Public Consular and Treaty Office`), Creation and Invention (`Public Creation and Invention Office`), and Registry and Licensing (`Public Registry and Licensing Office`) run live operational registries.

  This office ingests immutable archival snapshots and permanent public records automatically so nothing disappears when an office reorganizes or a website shuts down.
- **Official statistics:** the [Public Information Office](subcore_07.records_information.md#public-information-office) produces live official statistics and runs the census. This office preserves published historical statistical releases and methods without ever holding raw personal census inputs.
- **Privacy and non-access walls:** the [Public Data Protection Office](subcore_07.records_data_protection.md#public-data-protection-office) audits data-type boundaries. This office preserves **Type O** public records and scheduled declassifications while strictly excluding **Type N** data and respecting personal-data retention limits.
- **Open technical formats:** the [Public Standards Office](subcore_07.technical_standards.md#public-standards-office) writes open, vendor-neutral preservation and cryptographic-checksum standards that keep archives readable decades later.

**Subcore scope:** The office:

- **Its work:**
  - [§4 Mandatory Archival Ingestion and Tamper-Evident Custody](#4-mandatory-archival-ingestion-and-tamper-evident-custody): ingests official acts, laws, rulings, transcripts, and audits automatically with cryptographic integrity proofs and multi-site replication;
  - [§5 Open Public Access and Durable Formats](#5-open-public-access-and-durable-formats): serves the public archive free of charge in open, accessible, machine-readable formats with full revision history; and
  - [§6 Scheduled Release of Delayed Records](#6-scheduled-release-of-delayed-records): tracks every delayed transcript or security-exception withholding and releases it automatically when its lawful delay ends; and
- **Its bounds:**
  - [§7 Working with the Other Offices](#7-working-with-the-other-offices): coordinates with standards, data protection, information, stewardship, and forum custody offices;
  - [§8 Records, Audit, and Challenge](#8-records-audit-and-challenge): publishes ingestion logs, missing-record notices, and integrity audits, and answers challenges; and
  - [§9 Statistical Process Control](#9-statistical-process-control): watches its own ingestion latency, bit-rot checks, and capacity under Subcore 2-A.

**Out of scope:** The office preserves and serves permanent public archives. It does not:

- **Rewrite or censor history:** alter, silently replace, or delete an archived official act. Corrections and retractions are appended alongside the unchanged original;
- **Hold Type N or unlawful personal data:** collect **Type N** (*Non-Accessible*) data or retain personal data beyond lawful retention rules;
- **Classify or withhold on its own:** invent secrecy classifications. Withholding requires a published lawful basis from the originating body or forum; or
- **Adjudicate disputes:** decide whether an originating body unlawfully destroyed an official public act, which belongs to an Integrity Forum.

**Guarantees to every sentient:** The office guarantees every sentient that:

- **The public record cannot be memory-holed:**
  - every enacted law, constitutional amendment, treaty, forum ruling, audit report, and official Independent Office or Forum decision is preserved permanently with verifiable integrity proofs; and
  - any sentient can search, read, and copy the public archive free of charge in open formats without registration or tracking; and
- **Delayed releases actually arrive:**
  - every delayed transcript or security-withheld item has a tracked release date and is published automatically when that date arrives unless a forum lawfully extends it; and
  - any missing, altered, or unlawfully destroyed official record is flagged in public and referred to an Integrity Forum.

<a id="2-why-the-public-archives-office-exists"></a>
### 2. Why the Public Archives Office Exists

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Article XVIII-A](../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence) (*Auditability and Observable Evidence*).
- Read with: [Chapter Six §9 Act Records and Attributable Handoffs](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs) (6.000 §9).

</details>

<br>

*In plain terms: accountability across decades only works if tomorrow's sentients can still read what today's officials promised, voted for, and signed — and if no official can quietly delete embarrassing files.*

Institutional memory is easily lost to both political convenience and ordinary technical decay. Placing permanent archival custody in an Independent Office solves three structural failures:

- **Political erasure:** governing authorities tempted to hide past policy failures, broken promises, or unlawful acts cannot instruct an Independent Office to purge or bury archived files.
- **Link rot and proprietary lock-in:** agency websites change and commercial file formats become unreadable. Open, multi-site, checksum-verified archiving keeps public records usable across generations.
- **Forgotten secrecy holds:** without an independent custodian tracking delayed transcripts and security exceptions, temporary withholdings quietly become permanent secrecy.

**Grounded in:**

- Preamble:
  - [Constitutional Tetrad](../core_00.000_preamble.md#constitutional-tetrad): [Accountability](../z_subcore_definitions/subcore_03.apex_accountability_leg.md#accountability) and [Oversight](../z_subcore_definitions/subcore_03.apex_oversight_leg.md#oversight), because lasting evidence makes long-horizon accountability possible; and
  - [Two Constitutional Aims](../core_00.000_preamble.md#two-constitutional-aims): [Continuity](../core_00.000_preamble.md#continuity), because institutional memory preserves constitutional lessons across generations.
- Principles:
  - [Chapter Two §5 Truth (Epistemic Integrity Constraint)](../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint); and
  - [Chapter Two §17.3 Separation of Duties](../core_02.050_governance_incentive_application.md#173-separation-of-duties).
- Chapter Four Articles:
  - [Article XVIII-A](../core_04.030_rights_part_d.md#article-xviii-a-auditability-and-observable-evidence) (*Auditability and Observable Evidence*);
  - [Article XVIII-C](../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility) (*Verification Accessibility*); and
  - [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*).

<a id="3-independence-and-placement"></a>
### 3. Independence and Placement

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Chapter Seven §3 What Makes an Office or Forum Independent](../core_07.000_independent_bodies.md#3-what-makes-an-office-or-forum-independent) (7.000 §3).
- Read with: [Subcore 7-A §3.4 Equal and Separate Offices and Forums](../subcore_07.010_independent_body_requirements.md#34-equal-and-separate-offices-and-forums) (Subcore 7-A §3.4).

</details>

<br>

*In plain terms: the office meets every rule for independent offices, cannot be ordered to delete or hide an archived item, and keeps geographically distributed copies so no single failure or actor can destroy the archive.*

The Public Archives Office is an Independent Office and meets [Chapter Seven §3 What Makes an Office or Forum Independent](../core_07.000_independent_bodies.md#3-what-makes-an-office-or-forum-independent) in full. In addition:

- **Competency gate:** the competency gate covers archival science, digital preservation, cryptographic integrity verification, open-format engineering, privacy-redaction review, and public-records law.
- **Named parties:** commercial archival-storage vendors, proprietary document-format providers, and any public office seeking to alter, withhold, or withdraw an official public document.
- **Append-only integrity:** no decision-maker or staff member may silently overwrite or delete a committed archival item. Lawful redactions or forum-ordered personal-data removals leave a signed, public audit entry explaining the lawful basis.
- **Geographic and institutional replication:** the office maintains geographically separated, verifiable mirror copies — including with consenting cross-adopter public archives where appropriate — so no local disaster or capture attempt can erase the archive.

<a id="4-mandatory-archival-ingestion-and-tamper-evident-custody"></a>
### 4. Mandatory Archival Ingestion and Tamper-Evident Custody

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Chapter Six §9 Act Records and Attributable Handoffs](../core_06.000_functional_independence_separation_of_duties.md#9-act-records-and-attributable-handoffs) (6.000 §9).
- Read with: [Subcore 7-A §7.2.1 Feeds, Requests, and Response Times](../subcore_07.010_independent_body_requirements.md#721-feeds-requests-and-response-times) (Subcore 7-A §7.2.1).

</details>

<br>

*In plain terms: official acts, laws, rulings, and audits flow into the archive automatically as they are published, locked with tamper-evident hashes so any later alteration is immediately detectable.*

The office preserves public institutional output through automated ingestion:

- **Standing archival feeds:** every assembly, executive body, forum family, and Independent Office pushes its published **Type O** acts, enacted texts, votes, minutes, rulings, audits, and official releases to the archive automatically upon publication.
- **Tamper-evident proofs:** each ingested item receives a cryptographic digest anchored in an open append-only log, verified continuously against bit-rot and unauthorized modification.
- **Missing-record alerts:** If a required feed stops or an originating body fails to deposit required archival items, the office publishes a missing-record notice. It refers persistent non-delivery to an Integrity Forum as potential obstruction under [Subcore 7-A §7.2.2 Refusal and Delay](../subcore_07.010_independent_body_requirements.md#722-refusal-and-delay).

<a id="5-open-public-access-and-durable-formats"></a>
### 5. Open Public Access and Durable Formats

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Article XVIII-C](../core_04.030_rights_part_d.md#article-xviii-c-verification-accessibility) (*Verification Accessibility*); [Article XXIV-D](../core_04.030_rights_part_d.md#article-xxiv-d-open-formats-and-standards) (*Open Formats and Standards*).
- Read with: [Public Standards Office](subcore_07.technical_standards.md#public-standards-office).

</details>

<br>

*In plain terms: anyone can read, search, and bulk-download the public archive for free in open formats that will still open generations from now.*

The archive is built for universal, enduring access:

- **Free, anonymous access:** every public archival item is searchable and downloadable free of charge without accounts, fees, or reader tracking, and accessible to screen readers and offline community libraries.
- **Format migration:** the office migrates archived files proactively into open, non-proprietary formats specified with the [Public Standards Office](subcore_07.technical_standards.md#public-standards-office), keeping original bitstreams alongside migrated copies.

<a id="6-scheduled-release-of-delayed-records"></a>
### 6. Scheduled Release of Delayed Records

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 7-A §7.5 Open Decisions](../subcore_07.010_independent_body_requirements.md#75-open-decisions) (Subcore 7-A §7.5).
- Read with: [Public Data Protection Office](subcore_07.records_data_protection.md#public-data-protection-office).

</details>

<br>

*In plain terms: verbatim transcripts and temporary security withholdings are held in escrow with a visible countdown clock and released automatically when the clock runs out.*

The office holds delayed official records in independent archival escrow:

- **Automatic release:** verbatim transcripts held for the transcript delay of [Subcore 7-A §7.5 Open Decisions](../subcore_07.010_independent_body_requirements.md#75-open-decisions) and items withheld under the security exception are deposited at creation with their scheduled release date.

  When that date arrives, the office removes personal data under [Subcore 7-A §7.1 Information Handling and Privacy](../subcore_07.010_independent_body_requirements.md#71-information-handling-and-privacy) and publishes the item automatically unless a forum orders a bounded extension.
- **No silent extensions:** every extension order and its expiry date are logged publicly.

<a id="7-working-with-the-other-offices"></a>
### 7. Working with the Other Offices

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 7-A §3.4 Equal and Separate Offices and Forums](../subcore_07.010_independent_body_requirements.md#34-equal-and-separate-offices-and-forums) (Subcore 7-A §3.4).
- Read with: [Chapter Seven §8.3 The Offices](../core_07.000_independent_bodies.md#83-the-offices) (7.000 §8.3).

</details>

<br>

*In plain terms: every office feeds its published work into this archive, the Standards Office helps keep formats readable over decades, and the Data Protection Office verifies that personal data stays redacted.*

No other office directs archival custody, integrity verification, or scheduled releases.

<a id="71-standards-data-protection-and-information-offices"></a>
#### 7.1 Standards, Data Protection, and Information Offices

These offices shape durable formats, verify privacy redactions, or supply historical statistical releases:

- **Public Standards Office:** [Public Standards Office](subcore_07.technical_standards.md#public-standards-office) publishes the open file-format and cryptographic-preservation standards used by the archive.
- **Public Data Protection Office:** [Public Data Protection Office](subcore_07.records_data_protection.md#public-data-protection-office) audits personal-data redaction before scheduled transcript releases and verifies that **Type N** data never enters the archive.
- **Public Information Office:** [Public Information Office](subcore_07.records_information.md#public-information-office) deposits published statistical releases and methodology manuals for permanent preservation.

<a id="72-stewardship-and-all-originating-bodies"></a>
#### 7.2 Stewardship and All Originating Bodies

These institutions rely on or feed the permanent historical record:

- **Public Stewardship Office:** [Public Stewardship Office](subcore_07.planning_stewardship.md#public-stewardship-office) uses the multi-decade archive to evaluate long-term outcomes and keep institutional memory alive for future generations.
- **All public bodies and forums:** every Independent Office, assembly, executive body, and forum family deposits its official public acts automatically, and [Subcore 16-D Forum Record Retention and Custody](../subcore_16.040_forum_record_retention_custody.md#subcore-16-d-forum-record-retention-and-custody) governs the handoff of permanent Forum Case Records.
- **Electoral Office:** the archive holds the sealed results of every membership draw, every pool draw, and every public draw that fills a seat, and opens them together in public, under [Subcore 19-D §13.3 Keeping the Two Groups Apart](../subcore_19.040_sortition_integrity.md#133-keeping-the-two-groups-apart).

<a id="73-steward-of-the-standing-network"></a>
#### 7.3 Steward of the Standing Network

The office is steward of a shared record network, [Subcore 10-B §7.11 The Standing Network](../subcore_10.020_standing_assessment.md#711-the-standing-network), under [Subcore 4-B §8.4 Someone Answers for It](../subcore_04.020_data_governance_and_control.md#84-someone-answers-for-it). It keeps the network secure and running, and cannot read, enter, or change what the network keeps. Nothing on that network enters the public archive because of this role.

<a id="8-records-audit-and-challenge"></a>
### 8. Records, Audit, and Challenge

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 7-A §7.3 Open Work and Corrections](../subcore_07.010_independent_body_requirements.md#73-open-work-and-corrections) (Subcore 7-A §7.3); [Subcore 7-A §7.4 Audit and Challenge](../subcore_07.010_independent_body_requirements.md#74-audit-and-challenge) (Subcore 7-A §7.4).
- Read with: [Subcore 19-A §3.1 Public Institutions: Yearly Report and Reporting Section](../subcore_19.010_governance_disclosure.md#31-public-institutions-yearly-report-and-reporting-section).

</details>

<br>

*In plain terms: anyone can verify the archive's integrity logs, missing-record alerts, and release calendar, and anyone can challenge an unlawful withholding or personal-data leak.*

These apply in full:

- [Subcore 7-A §7.3 Open Work and Corrections](../subcore_07.010_independent_body_requirements.md#73-open-work-and-corrections), including its *Track record*;
- [Subcore 7-A §7.4 Audit and Challenge](../subcore_07.010_independent_body_requirements.md#74-audit-and-challenge) and [Subcore 7-A §7.5 Open Decisions](../subcore_07.010_independent_body_requirements.md#75-open-decisions);
- [Subcore 7-A §3.8 Scaling and Shared Offices and Forums](../subcore_07.010_independent_body_requirements.md#38-scaling-and-shared-offices-and-forums); and
- the yearly report of [Subcore 19-A §3.1 Public Institutions: Yearly Report and Reporting Section](../subcore_19.010_governance_disclosure.md#31-public-institutions-yearly-report-and-reporting-section).

For this office:

- **Public trail:** cryptographic integrity logs, mirror-replication verification results, missing-record notices, scheduled release calendars, and lawful redaction audit entries.
- **Yearly report:** archival items ingested, broken feeds and missing-record referrals, scheduled releases completed on time or delayed, format migrations verified, and integrity-check outcomes.
- **Challenge:** any sentient who finds a delayed archival item held past its release date, an unredacted personal-data exposure in a release, or a missing official act may challenge the act before an Integrity Forum.

<a id="9-statistical-process-control"></a>
### 9. Statistical Process Control

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [Subcore 2-A — Process Monitoring and Statistical Process Control](../subcore_02.010_process_monitoring_statistical_process_control.md#subcore-2-a-process-monitoring-and-statistical-process-control).
- Read with: [Public Audit Office §4 What It Verifies](subcore_07.oversight_audit.md#4-what-it-verifies).

</details>

<br>

*In plain terms: the office tracks ingestion delays, checksum failures, mirror sync health, and on-time release of delayed transcripts so archival decay is caught immediately.*

The office applies [Subcore 2-A — Process Monitoring and Statistical Process Control](../subcore_02.010_process_monitoring_statistical_process_control.md#subcore-2-a-process-monitoring-and-statistical-process-control) to its own work, at the monitoring class each of its processes earns under [Subcore 2-A §4 Monitoring Class](../subcore_02.010_process_monitoring_statistical_process_control.md#4-monitoring-class).

<a id="91-processes-it-watches"></a>
#### 9.1 Processes It Watches

The office watches at least these processes:

- **Ingestion and release timeliness:** latency from originating publication to archived proof, and share of delayed transcripts released on or before their scheduled date.
- **Storage integrity:** bit-rot detection rates, mirror-replication lag, and format-migration verification pass rates.
- **Feed completeness:** rate of broken archival feeds or missing official records across public bodies.

<a id="92-capacity"></a>
#### 9.2 Capacity

The office publishes its capacity figures, its [capacity threshold](../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-i44-capacity-threshold), and its lower alert threshold under [Subcore 7-A §6.1 Capacity Figures and Thresholds](../subcore_07.010_independent_body_requirements.md#61-capacity-figures-and-thresholds). It charts those figures under *Capacity of public institutions* in [Subcore 2-A §5 What Each Class Requires](../subcore_02.010_process_monitoring_statistical_process_control.md#5-what-each-class-requires), at Class B or higher whatever the class of its other processes.

<a id="93-security-incidents"></a>
#### 9.3 Security Incidents

The office also watches these incidents, counting near misses beside incidents:

- **Tampering attempts:** any unauthorized attempt to alter, backdate, or delete a committed archival item or integrity log;
- **Premature or leaked escrow:** unauthorized access to delayed transcripts or security-withheld escrow items before their release date; and
- **Redaction misses:** any scheduled release that inadvertently exposed protected personal data.

**Security details:** details that would help someone use a weakness found in a review wait only as *Security weaknesses* in [Chapter Two §5.1 Science-Informed Inquiry and Decision Support](../core_02.000_values_principles.md#51-science-informed-inquiry-and-decision-support) allows, and are then published.

<a id="94-learning-from-patterns"></a>
#### 9.4 Learning from Patterns

A signal goes to the offices that can act on it, under [Subcore 2-A §6 Reading the Measures](../subcore_02.010_process_monitoring_statistical_process_control.md#6-reading-the-measures). A pattern that no one can explain or fix becomes a research request under [Subcore 2-A §9 Turning Patterns into Research](../subcore_02.010_process_monitoring_statistical_process_control.md#9-turning-patterns-into-research). For this office, questions worth asking include which digital media formats suffer the earliest silent degradation, and why specific agencies repeatedly lag in depositing official acts.

---

**Previous file:** [subcore_07.planning_stewardship.md](subcore_07.planning_stewardship.md)

**Next file:** [subcore_07.records_creation_and_invention.md](subcore_07.records_creation_and_invention.md)
