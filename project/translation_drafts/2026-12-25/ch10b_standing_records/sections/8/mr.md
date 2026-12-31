<!-- locale: mr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. स्थान नोंदीची हाताळणी

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- पूर्वस्रोत:
  - **ही फाइल:**
    - [§7](#7-record-custody-and-opening-authority) (*प्रत्येक आसन कोण धारण करतो आणि कोण वगळलेले असते*);
    - [§4.2](#42-silence-is-the-default) (*पडताळलेला ट्रिगर; विषयाला सूचना*);
    - [§6.1](#61-minimum-record-contents) (*किमान मजकूर; पुनरावलोकन स्थिती*);
    - [§6.4](#64-versioning) (*आवृत्तीकरण*);
  - **पुरावे:**
    - [पुरावा जतन](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*पुराव्याची अभिरक्षा-साखळी*).
- चतुष्काचे पाय: **उत्तरदायित्व** (प्रत्येक नोंदीसाठी नामित कर्ता उत्तर देतो); **देखरेख** (कोणताही पक्ष स्वतःचा दावा पडताळत नाही). प्राथमिक उद्दिष्टे: **समुन्नती** आणि **सातत्य**.
- सोबत वाचा:
  - **पुरावे व सद्भावना:**
    - [उपप्रकरण 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*नोंदकर्ता व पक्षांच्या विधानांना सत्यापन स्थान लावते ते पुरावा मानक*)
    - [सद्भावना](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*प्रामाणिकपणाचे अनुमान, अचूकतेचे नव्हे*);
  - **आव्हान:**
    - [आव्हानयोग्यता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) आणि
    - [अनुच्छेद XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*नोंदीवर उपस्थित आव्हान कोणत्याही अर्जाआधी नोंदवून पाठवले जाते*)
    - [पंधरावे प्रकरण §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*मंचाकडे पोहोचलेल्या नोंदींची आव्हाने*)
  - **वेळ व प्रती:**
    - [सोळावे प्रकरण §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*ताब्यामुळे न वाढणारे स्तर कालावधी*) व
    - [अनुच्छेद XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*आंतरकार्यक्षमता, हस्तांतरणक्षमता व निर्गमन अखंडता*) (*स्वतःच्या नोंदीच्या प्रतीतून काय वगळता येते*)
    - [अनुच्छेद XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*वेळेत निराकरण व विलंबविरोधी किमान मर्यादा*); आणि
    - [उपप्रकरण 15-D §4 जतन वर्ग व भौतिक पर्याय](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*आवश्यक नोंदी व त्यांचे भौतिक पर्याय कोठे आहेत*)
- पुढील संदर्भ: [उपप्रकरण 10-D §3 प्रश्न २ फक्त §7 व या विभागानुसार नोंदलेल्या नोंदी मोजतो](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [उपप्रकरण 10-F स्थान एकत्रीकरण](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*प्रश्न ३ चे परिणाम श्रेय दिलेल्या नोंदीपर्यंत मागोवा घेतात*).

</details>

<br>

*सोप्या भाषेत, ताबा निश्चित झाल्यावर स्थान नोंद धारण करणारे जीव व कार्यालये पाच नियमांनुसार ती हाताळतात. पूर्वीच्या नोंदकर्त्याचे म्हणणे वजन ठरवण्यासाठी पुरावा आहे ([§8.1 नोंदकर्त्याची विधाने इनपुट आहेत](#81-recorder-statements-are-inputs)). प्रत्येक बदल कोणी, कोणत्या अधिकाराने व कोणाच्या विनंतीवर केला ते सांगतो ([§8.2 श्रेय दिलेली नोंद](#82-attributed-entry)). आव्हान त्याच दिवशी नोंदवून पाठवले जाते ([§8.3 स्थान नोंदीवर प्राप्त आव्हान](#83-challenge-received-on-the-standing-record)). ताब्याचा प्रश्न प्रतीक्षेचे कारण नाही आणि ताबा म्हणजे मालकी नाही ([§8.4 ताबा म्हणजे विलंब किंवा मालकी नाही](#84-custody-is-not-delay-and-custody-is-not-ownership)). सर्वोच्च स्थानांच्या नोंदींच्या भौतिक प्रती एकापेक्षा अधिक प्रदेशांत असतात; कोणताही संवेदनशील जीव स्वतःच्या नोंदीची प्रमाणित भौतिक प्रत खर्चावर मागू शकतो ([§8.5 भौतिक पर्यायी प्रत व प्रमाणित प्रती](#85-physical-backup-and-certified-copies)).*

