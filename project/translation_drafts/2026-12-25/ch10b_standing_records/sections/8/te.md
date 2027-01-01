<!-- locale: te -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. స్థితి రికార్డు నిర్వహణ

<details>
<summary><strong><span style="color: #2563eb;">సూచన మార్గం</span></strong></summary>

- ఎగువ సూచనలు:
  - **ఈ ఫైల్:**
    - [§7](#7-record-custody-and-opening-authority) (*ప్రతి స్థానం ఎవరి వద్ద, ఎవరు మినహాయించబడ్డారు*);
    - [§4.2](#42-silence-is-the-default) (*ధ్రువీకృత ప్రేరకం, విషయానికి సమాచారం*);
    - [§6.1](#61-minimum-record-contents) (*కనీస విషయం, సమీక్ష స్థితి*);
    - [§6.4](#64-versioning) (*సంచికల నిర్వహణ*);
  - **సాక్ష్యం:**
    - [Evidence Preservation](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*సాక్ష్య సంరక్షణ శ్రేణి*).
- చతుష్టయం అంశాలు: **జవాబుదారీతనం** (ప్రతి నమోదుకు పేర్కొన్న బాధ్యుడు), **పర్యవేక్షణ** (ఎవరూ తమ వాదనను తామే ధ్రువీకరించరు). ప్రధాన లక్ష్యాలు **సమృద్ధి**, **కొనసాగింపు**.
- కలిసి చదవాలి:
  - **సాక్ష్యం, సద్భావం:**
    - [Subcore 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*రికార్డర్, పక్షం ప్రకటనలకు ధ్రువీకరణ స్థానం వర్తింపజేసే సాక్ష్య ప్రమాణం*);
    - [Good Faith](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*నిజాయితీగా చెప్పారనే భావన, ఖచ్చితత్వం కాదు*);
  - **సవాలు:**
    - [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) మరియు
    - [Article XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*స్థితి రికార్డుపై సవాలు దాఖలుకు ముందే నమోదు చేసి పంపాలి*);
    - [Chapter Fifteen §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*వేదిక చేరిన తర్వాత స్థితి రికార్డు వివాదాలు*);
  - **కాలం, ప్రతులు:**
    - [Chapter Sixteen §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (*సంరక్షణ పొడిగించలేని స్థాయి గడువులు*), అలాగే
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*పరస్పర కార్యాచరణ, బదిలీ సామర్థ్యం, నిష్క్రమణ సమగ్రత*) (*వ్యక్తి స్వంత రికార్డు ప్రతిలో వదలగలవి*);
    - [Article XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*సకాల పరిష్కారం, ఆలస్య నిరోధ కనీసం*), అలాగే
    - [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*ఆవశ్యక రికార్డులు, భౌతిక బ్యాకప్‌ల స్థలాలు*).
- దిగువ సూచనలు: [Subcore 10-D §3 Question 2 measures only Standing Records entered under §7 and this section](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*ప్రశ్న 3 ప్రభావాల జాడ సంబంధిత రికార్డు వరకు తెలుస్తుంది*).

</details>

<br>

*సరళంగా చెప్పాలంటే, సంరక్షణ నిర్ణయించిన తర్వాత స్థితి రికార్డును ఉంచే సంవేదనగల వ్యక్తులు, కార్యాలయాలు దాన్ని ఎలా నిర్వహించాలో ఐదు నియమాలు చెబుతాయి. మునుపటి రికార్డర్ మాట తూచిచూడాల్సిన సాక్ష్యం, తీర్పు కాదు ([§8.1 రికార్డర్ల ప్రకటనలు ఇన్‌పుట్‌లు](#81-recorder-statements-are-inputs)). ప్రతి మార్పులో చేసినవారు, అధికారం, అభ్యర్థించినవారు నమోదవుతారు ([§8.2 చేసినవారిని తెలిపే నమోదు](#82-attributed-entry)). సవాలు వచ్చిన రోజే నమోదు చేసి పంపాలి ([§8.3 స్థితి రికార్డుపై అందిన సవాలు](#83-challenge-received-on-the-standing-record)). సంరక్షణ ప్రశ్న వేచి ఉండటానికి కారణం కాదు, సంరక్షణ యాజమాన్యం కాదు ([§8.4 సంరక్షణ ఆలస్యం లేదా యాజమాన్యం కాదు](#84-custody-is-not-delay-and-custody-is-not-ownership)). ఉన్నత స్లాట్ రికార్డులకు పలు ప్రాంతాల్లో భౌతిక బ్యాకప్‌లు ఉంటాయి, ఎవరైనా తమ రికార్డు ధ్రువీకరించిన భౌతిక ప్రతిని ఖర్చుతో అడగవచ్చు ([§8.5 భౌతిక బ్యాకప్, ధ్రువీకృత ప్రతులు](#85-physical-backup-and-certified-copies)).*

