<!-- locale: mr -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>

### 6. पालक म्हणून वर्गीकरण

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- पूर्वसंदर्भ:
  - **मसुदा आणि भूमिका:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*मसुदा आणि भूमिका*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*मसुदा आणि भूमिका*);
    - [महत्त्वपूर्ण प्रणालीची पालक](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [पालकत्वाची भूमिका](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **वर्ग:**
    - [उपप्रकरण 8-A §6 अवलंबित्वाचे प्रकार](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [उपप्रकरण 8-A §4 प्रणाली वर्ग ठरवणे](subcore_08.010_system_classification.md#4-finding-the-system-class).
- पुढील संदर्भ: [§7 पालकत्वाच्या महत्त्वाच्या पातळ्या](#7-stewardship-criticality-levels); [प्रणाली वर्गांशी संबंध](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- सोबत वाचा:
  - [उपप्रकरण 8-A §3.3 अस्तित्वाच्या कालमर्यादा](subcore_08.010_system_classification.md#33-survival-timeframes), [उपप्रकरण 8-G §9.1 अपयश आणि लवचिकता](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience)، आणि [उपप्रकरण 8-G §9.2 सातत्य](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*वर्ग*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*पालकत्वाच्या महत्त्वाच्या पातळ्या*).

</details>

<br>

*सोप्या शब्दांत: पालकाचा दर्जा प्रत्यक्ष चालवलेल्या, पुनर्प्राप्त केलेल्या किंवा प्रवेश नियंत्रित केलेल्या प्रणालीच्या वर्गावर ठरतो. वर्ग A किंवा B अथवा त्यांचे Dep-A किंवा Dep-B अवलंबित्व तुम्हाला महत्त्वपूर्ण प्रणालीचे पालक बनवते. वर्ग C फक्त तुम्ही अडथळ्याचा निर्णायक बिंदू झाल्यास लागू होतो. खालील चार चाचण्या हा संबंध सिद्ध करतात, वेगळी वर्गीकरण योजना बनवत नाहीत.*

[महत्त्वपूर्ण प्रणालीची पालक](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) ही भूमिका कोण पालक ठरते ते ठरवते. हा विभाग त्या भूमिकेसाठी प्रणालीस्तरीय चाचण्या जोडतो. कर्तव्यांची कठीणता [पालकत्वाच्या महत्त्वाच्या पातळ्या](#7-stewardship-criticality-levels) मध्ये ठरते.

चाचण्या प्रभावित प्रणालीची [प्रणाली वर्गीकरण नोंद](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) वापरतात, म्हणजे तिचा **परिणाम वर्ग** ([प्रणाली वर्ग ठरवणे](subcore_08.010_system_classification.md#4-finding-the-system-class)) व **अवलंबित्वाचे प्रकार** ([अवलंबित्वाचे प्रकार](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). त्या स्वतंत्र प्रणाली वर्ग मापन तयार करत नाहीत. मालकी व साखळीचे नियम [प्रणाली वर्गांशी संबंध](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes) मध्ये आहेत.

पुढीलपैकी कोणतीही बाब खरी असल्यास संघटना **महत्त्वपूर्ण प्रणालीची पालक** आहे:

- **ती वर्ग A किंवा B प्रणालीची पालक आहे:** पालक असणे म्हणजे प्रणाली चालवणे, नियंत्रित करणे, पुनर्प्राप्त करणे किंवा तिच्यावर महत्त्वपूर्ण अधिकार असणे.
- **ती वर्ग A किंवा B प्रणालीच्या Dep-A किंवा Dep-B अवलंबित्वाची पालक आहे:** यात केंद्रित घटक, पायाभूत स्तर किंवा पुनर्स्थापना मार्ग येतो, ज्याशिवाय त्या प्रणाली चालू शकत नाहीत, पुनर्प्राप्त होऊ शकत नाहीत किंवा त्यांचे शासन होऊ शकत नाही. [Dep-A अवलंबित्व](subcore_08.010_system_classification.md#dep-a-absolute-dependency) व [Dep-B अवलंबित्व](subcore_08.010_system_classification.md#dep-b-operational-dependency) पाहा.
- **ती वर्ग C प्रणाली किंवा अवलंबित्वाची पालक असून खालीलपैकी किमान एक संबंध संकेत पूर्ण करते:** हे अटीवर लागू होणारे वर्ग C प्रकरण आहे.
  - **अडथळ्याचे बिंदू:** संघटना सामान्यतः वर्ग A किंवा B वर अवलंबून असणाऱ्यांसाठी अथवा सचेतन घटक आवश्यक वेळेत प्रत्यक्ष बदलू शकत नाहीत अशा वर्ग C समन्वयासाठी निर्णायक अडथळा असते.
  - **तुलनीय हानी:** संघटनेचे अपयश किंवा माघार अवलंबितांना वर्ग B च्या अपयशाइतकी हानी करते आणि ते कमी क्षमतेतही मुख्य कार्य चालवू शकत नाहीत तेव्हाही हे लागू होते.

यातून येणारे इतर नियम:

- संबंध संकेत पूर्ण न करणारा वर्ग C चालक [प्रणाली वर्गानुसार कर्तव्ये](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) मधील सामान्य कर्तव्यांखाली राहतो. त्यावर **CS-19.305** (*महत्त्वपूर्ण प्रणालीचे पालकत्व*) अतिरिक्तपणे लागू होत नाही.
- वर्ग A किंवा B चे कार्य वर्ग C स्तराशिवाय चालू शकत नसल्यास [वर्ग B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) नुसार प्रणालीचे पुनर्वर्गीकरण करून वर्ग A किंवा B चे गृहीतक लागू करा.
- वर्ग L व P स्वतःहून संघटनेला पालक बनवत नाहीत.

**संबंध संकेत.** वर्ग A/B किंवा अटीवर लागू वर्ग C संबंध दाखवण्यासाठी यांपैकी एक पुरेसा आहे. कोणताही प्रणाली वर्गाच्या निष्कर्षाची जागा घेत नाही:

- कामकाज, देखभाल किंवा महत्त्वपूर्ण घटकांवर तिचे अनन्य किंवा अत्यंत केंद्रित नियंत्रण आहे.
- सातत्य किंवा पुनर्प्राप्तीसाठी इतर कोणी पुरवू शकत नाही असे कौशल्य, प्रवेश किंवा अधिकार तिच्याकडे आहेत.
- हस्तक्षेप, अधिलंघन किंवा पुनर्स्थापना मार्गांत ती असा अडथळा आहे की आवश्यक वेळेत त्याला वळसा घालता येत नाही.
- तिच्या अपयशाने प्रभावित प्रणाली वर्गाच्या आंशिक अपयशाइतकी प्रणालीस्तरीय जोखीम निर्माण होईल.

**प्रत्येक पुरवठादार नव्हे.** [Dep-L अवलंबित्व](subcore_08.010_system_classification.md#dep-l-limited-dependency) किंवा [Dep-P अवलंबित्व](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) पुरवठादार किंवा इतर मर्यादित, बदलता येणारा योगदानकर्ता केवळ A/B अवलंबित्व साखळीत दिसतो म्हणून पालक होत नाही.
