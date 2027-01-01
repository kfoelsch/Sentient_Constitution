<!-- locale: hi -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 54be406a480ddd0b9b61e8b50a16d7a0367b9be658c2f4f344efcbcb250a40bb -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 भौतिक बैकअप और प्रमाणित प्रतियाँ

प्रस्थिति अभिलेख उसे पहले रखने वाले सिस्टम से अधिक समय तक रहता है और जिस सेंटिएंट के बारे में है, उसके लिए उसे रख पाना महत्वपूर्ण है।

- **उच्च स्लॉट के अभिलेख आवश्यक अभिलेख हैं:** योगदान या उल्लंघन अक्ष पर स्लॉट 5 या ऊपर का अभिलेख ([Subcore 10-D §6.1 Table 1 — Slot Display Labels](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) एक [Essential Record](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record) है।
  - **कब:** इसका अभिरक्षक प्रत्येक उस संस्करण का भौतिक बैकअप व्यवस्थित करता है जिसमें स्लॉट 5 या ऊपर है, पहली बार स्लॉट देने वाले संस्करण से ([§6.4 संस्करण प्रबंधन](#64-versioning))। सिस्टम यह नियम से करता है, अलग अनुरोध आवश्यक नहीं।
  - **कहाँ:** भौतिक बैकअप [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) के तहत आवश्यक अभिलेख के बैकअप के रूप में अलग क्षेत्रों में कम से कम तीन अलग स्थानों पर अलग अभिरक्षकों के पास रखे जाते हैं। रिकॉर्ड अभिरक्षक या विषय अथवा अभिरक्षक की [Material Control Line](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) में कोई इन्हें नहीं रखता ([§7.4 स्वयं अभिरक्षा निषिद्ध](#74-no-self-custody))।
  - **क्या वही रहता है:** अभिरक्षक [§7.3 अभिलेख अभिरक्षक](#73-record-custodian) के तहत कार्यरत अभिलेख रखता है। केवल बैकअप कहीं और रखा जाता है।
- **अनुरोध पर प्रमाणित प्रति:** कोई भी सेंटिएंट किसी भी स्लॉट पर अपने बारे में हर अभिलेख की प्रमाणित भौतिक प्रति अभिरक्षक से माँग सकता है।
  - **प्रति और उसकी लागत:**
    - **क्या है:** वर्तमान संस्करण की कागज या अन्य टिकाऊ भौतिक माध्यम पर सत्य प्रति, जिसमें संस्करण, तिथि और हैश हों तथा अभिरक्षक उसे सत्य प्रति प्रमाणित करे।
    - **वास्तविक लागत पर:** अभिरक्षक केवल बनाने, प्रमाणित करने और पहुँचाने की वास्तविक लागत ले सकता है, और कुछ नहीं। लागत से अनुरोध को हतोत्साहित, विलंबित या किसी अन्य बात पर निर्भर नहीं किया जा सकता।
    - **छूट:** जो सेंटिएंट भुगतान न कर सकने की बात कहे, अभिरक्षक उसकी लागत माफ करता है। उसका कथन पर्याप्त है। साधनों का प्रमाण, सुनवाई या पुनर्भुगतान की शर्त नहीं है। अभिलेख रखने वाला निकाय लागत उठाता है और उसे सेंटिएंट से वसूल नहीं सकता।
  - **गति, सामग्री और प्रभाव:**
    - **समय:** प्रति का अनुरोध सिस्टम या संस्था का चरण नहीं है और उसकी अपनी समय-सीमा नहीं दी गई, इसलिए सामान्य सीमा लागू है ([Chapter Two §15.6 Default Window](core_02.040_stewardship_capacity_principles.md#156-default-window))। अभिरक्षक Tier C की प्रवेश लक्ष्य-सीमा में उत्तर देता, छूट तय करता और प्रति बनाना शुरू करता है तथा Tier C की अधिकतम सीमा में भेजता है ([Chapter Sixteen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Subcore 15-B §3 Stage Targets and Outer Bounds](subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds))।
    - **क्या छोड़ा जा सकता है:** अन्य सेंटिएंट का डेटा और प्रतिबंधित सूचना [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) और **CF-15.415 §10** के तहत रोकी या संपादित की जाती है। जहाँ स्वयं कथन से महत्वपूर्ण जोखिम न हो, प्रति बताती है कि कहाँ और किस आधार पर अंश रोका गया।
    - **चुनौती नहीं:** प्रति का अनुरोध चुनौती नहीं है, कुछ नहीं रोकता और कारण बताने की जरूरत नहीं है।
- **इनकार दुरुपयोग है:** प्रमाणित प्रति के अनुरोध से इनकार, विलंब या अधिक शुल्क लेना [§8.4 अभिरक्षा विलंब या स्वामित्व नहीं है](#84-custody-is-not-delay-and-custody-is-not-ownership) के तहत अभिरक्षा का दुरुपयोग है।

**आगे।** प्रश्न 2 का मापन [Subcore 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it) में जारी है, जिसका आरंभ [Subcore 10-D — section 3 — Question 2: how good or bad was it?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) से होता है।

