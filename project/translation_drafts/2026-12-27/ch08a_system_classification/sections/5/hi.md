<!-- locale: hi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. प्रणाली श्रेणियों की जाँच

<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- **विषय का मार्गदर्शन:**
  - [§3](#3-how-to-classify-a-system) (*प्रणाली का वर्गीकरण कैसे करें*)।
  - [§6](#6-dependency-types-dep-ap) (*निर्भरता के प्रकार* — अक्सर प्रणाली श्रेणी से मेल खाते हैं)।
  - [§3.3 जीवित रहने की समयावधियाँ](#33-survival-timeframes), [उपखंड 8-G §9.1 विफलता और प्रत्यास्थता](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) और [उपखंड 8-G §9.2 निरंतरता](subcore_08.070_duties_by_system_class.md#92-continuity)।
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*वर्गीकरण शासन, प्रकटीकरण और चुनौती*)।
- **इसके साथ पढ़ें:**
  - **कार्यान्वयन के शब्द:**
    - **बोधगम्यता और प्रकटीकरण:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*बोधगम्यता और जटिलता का न्यास*); **अनुच्छेद XX** (*बोधगम्यता और जटिलता का न्यास*);
      - **CJS-3.120 §8** (*भागीदारी: बोधगम्यता और संज्ञानात्मक पहुँच की शर्तें*)–
      - **CJS-3.120 §10** (*भागीदारी: पर्याप्त प्रकटीकरण और अवलोकनीयता की शर्तें*),
    - **सत्यापन (श्रेणी C):** **CJS-3.110 §5** (*निगरानी: स्वतंत्र सत्यापन और दावों की सत्यनिष्ठा की शर्तें*);
    - **निरंतरता:**
      - **CJS-3.130 §16** (*निरंतरता: निर्भरता की सत्यनिष्ठा और प्रकटीकरण की शर्तें*),
      - **CJS-3.130 §19** (*निरंतरता: क्रमिक गिरावट और विफलता प्रकारों की सत्यनिष्ठा की शर्तें*),
      - **CJS-3.130 §21** (*निरंतरता: विरोध के प्रति मजबूती और दुरुपयोग प्रतिरोध की शर्तें*).
  - [CS-19.305 §11 एकीकृत जोखिम शासन (श्रेणी A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*महत्त्वपूर्ण वर्गीकरण अभिलेख की ईमानदारी*)।
  - [अस्तित्वगत जोखिम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [शृंखलाबद्ध विफलता](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 स्थानीय “प्रणालीगत”](#cs-local-systemic-classification-language)।

</details>

<br>

*सरल शब्दों में: यह श्रेणी A से P तक हर प्रणाली श्रेणी की पूरी जाँच है। पिछले खंड की तुलना तालिका इसका संक्षिप्त रूप है।*

यह खंड केवल तय करता है कि कौन सी प्रणाली श्रेणी लागू है। बाद की तालिकाएँ बताती हैं कि A से P तक हर श्रेणी के लिए आगे क्या होता है:

- [§6 निर्भरता के प्रकार (Dep-A–P)](#6-dependency-types-dep-ap): प्रणाली श्रेणी के साथ दर्ज किया जाने वाला दूसरा निष्कर्ष
- [उपखंड 8-G प्रणाली श्रेणी के अनुसार कर्तव्य](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): हर श्रेणी की प्रणाली के लिए संचालक पक्ष के कर्तव्य और उनकी कठोरता
- [§8 पुनर्वर्गीकरण](#8-reclassification): प्रणाली की जाँच फिर कब करनी है और वह ऊँची श्रेणी में कैसे जाती है
