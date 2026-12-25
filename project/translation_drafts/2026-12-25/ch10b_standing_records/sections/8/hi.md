<!-- locale: hi -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 60c7491a897a97b7bfdc274b8c25e086ab5ccb7522ce3afd34dadf53b21feae5 -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. प्रस्थिति अभिलेख का संचालन

<details>
<summary><strong><span style="color: #2563eb;">संदर्भ मार्ग</span></strong></summary>

- पूर्ववर्ती:
  - **यह फ़ाइल:**
    - [§7](#7-record-custody-and-opening-authority) (*हर सीट कौन रखता है और कौन अपवर्जित है*);
    - [§4.2](#42-silence-is-the-default) (*सत्यापित प्रेरक; विषय को सूचना*);
    - [§6.1](#61-minimum-record-contents) (*न्यूनतम सामग्री; समीक्षा स्थिति*);
    - [§6.4](#64-versioning) (*संस्करण प्रबंधन*);
  - **साक्ष्य:**
    - [Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation) (*साक्ष्य की अभिरक्षा शृंखला*).
- चतुष्टय के अंग: **जवाबदेही** (हर प्रविष्टि का नामित उत्तरदायी); **निगरानी** (कोई पक्ष अपना दावा सत्यापित नहीं करता)। मुख्य लक्ष्य: **समृद्धि** और **निरंतरता**।
- साथ पढ़ें:
  - **साक्ष्य और सद्भाव:**
    - [Subcore 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*अभिलेखक और पक्ष के कथनों पर सत्यापन सीट का साक्ष्य मानक*);
    - [Good Faith](definitions/truth_and_publication.md#defa-i4-good-faith) (*स्पष्टवादिता की धारणा, सटीकता की नहीं*);
  - **चुनौती:**
    - [Contestability](definitions/accountability_and_redress.md#defa-s17-contestability) और
    - [Article XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*प्रस्थिति अभिलेख पर उठी चुनौती किसी दाखिले से पहले दर्ज और प्रेषित होती है*);
    - [Chapter Sixteen §5](core_16.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (16.000 §5) (*मंच पहुँचने पर प्रस्थिति अभिलेखों के विवाद*);
  - **समय और प्रतियाँ:**
    - [Chapter Seventeen §5](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (*स्तर समय-सीमाएँ जिन्हें अभिरक्षा बढ़ा नहीं सकती*) और
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*परिवर्तनीयता, पोर्टेबिलिटी और निकास की अखंडता*) (*किसी सेंटिएंट के अपने अभिलेख की प्रति क्या छोड़ सकती है*);
    - [Article XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*समयबद्ध समाधान और विलंब-विरोधी न्यूनतम*) और
    - [Subcore 17-D §4 Retention Classes and Physical Backup](subcore_17.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*आवश्यक अभिलेख और उनके भौतिक बैकअप के स्थान*).
- परवर्ती: [Subcore 10-D §3 Question 2 measures only Standing Records entered under §7 and this section](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*प्रश्न 3 के प्रभाव नामित अभिलेख तक पता लगाने योग्य हैं*)।

</details>

<br>

*सरल शब्दों में: अभिरक्षा तय होने पर पाँच नियम निर्धारित करते हैं कि प्रस्थिति अभिलेख रखने वाले सेंटिएंट और कार्यालय उसे कैसे संभालते हैं। पिछले अभिलेखक का कथन तौला जाने वाला साक्ष्य है, निर्णय नहीं ([§8.1 अभिलेखकों के कथन इनपुट हैं](#81-recorder-statements-are-inputs))। हर बदलाव बताता है कि उसे किसने, किस अधिकार से और किसके अनुरोध पर किया ([§8.2 परिवर्तन का श्रेययुक्त दर्जा](#82-attributed-entry))। चुनौती आते ही दर्ज और प्रेषित होती है ([§8.3 प्रस्थिति अभिलेख पर प्राप्त चुनौती](#83-challenge-received-on-the-standing-record))। अभिरक्षा का प्रश्न प्रतीक्षा का कारण नहीं है और अभिरक्षा स्वामित्व नहीं है ([§8.4 अभिरक्षा विलंब या स्वामित्व नहीं है](#84-custody-is-not-delay-and-custody-is-not-ownership))। अंत में उच्च स्लॉट वाले अभिलेखों का एक से अधिक क्षेत्रों में भौतिक बैकअप होता है और कोई भी सेंटिएंट अपने अभिलेख की प्रमाणित भौतिक प्रति लागत पर माँग सकता है ([§8.5 भौतिक बैकअप और प्रमाणित प्रतियाँ](#85-physical-backup-and-certified-copies))।*

