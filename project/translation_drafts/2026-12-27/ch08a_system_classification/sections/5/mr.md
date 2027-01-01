<!-- locale: mr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. प्रणाली वर्गाच्या चाचण्या

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- **विषयाचे मार्गदर्शन:**
  - [§3](#3-how-to-classify-a-system) (*प्रणालीचे वर्गीकरण कसे करावे*).
  - [§6](#6-dependency-types-dep-ap) (*अवलंबित्वाचे प्रकार* — अनेकदा प्रणाली वर्गाशी जुळतात).
  - [§3.3 जगण्यासाठीच्या कालमर्यादा](#33-survival-timeframes), [उपप्रकरण 8-G §9.1 अपयश आणि लवचिकता](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) आणि [उपप्रकरण 8-G §9.2 सातत्य](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*वर्गीकरण शासन, प्रकटीकरण आणि आव्हान*).
- **यासोबत वाचा:**
  - **अंमलबजावणीतील संज्ञा:**
    - **बोधगम्यता आणि प्रकटीकरण:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*बोधगम्यता आणि गुंतागुंतीचे विश्वस्तत्व*); **अनुच्छेद XX** (*बोधगम्यता आणि गुंतागुंतीचे विश्वस्तत्व*);
      - **CJS-3.120 §8** (*सहभाग: बोधगम्यता आणि संज्ञानात्मक प्रवेशयोग्यतेच्या संज्ञा*)–
      - **CJS-3.120 §10** (*सहभाग: प्रकटीकरणाची पर्याप्तता आणि निरीक्षणक्षमतेच्या संज्ञा*),
    - **पडताळणी (वर्ग C):** **CJS-3.110 §5** (*देखरेख: स्वतंत्र पडताळणी आणि दाव्यांच्या अखंडतेच्या संज्ञा*);
    - **सातत्य:**
      - **CJS-3.130 §16** (*सातत्य: अवलंबित्वाची अखंडता आणि प्रकटीकरणाच्या संज्ञा*),
      - **CJS-3.130 §19** (*सातत्य: क्रमिक ऱ्हास आणि अपयश प्रकारांच्या अखंडतेच्या संज्ञा*),
      - **CJS-3.130 §21** (*सातत्य: विरोधाविरुद्ध मजबुती आणि गैरवापर प्रतिकाराच्या संज्ञा*).
  - [CS-19.305 §11 एकात्मिक जोखीम शासन (वर्ग A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*महत्त्वपूर्ण वर्गीकरण नोंदीचा प्रामाणिकपणा*).
  - [अस्तित्वाची जोखीम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [साखळी अपयश](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 स्थानिक “प्रणालीगत”](#cs-local-systemic-classification-language).

</details>

<br>

*सोप्या शब्दांत: ही वर्ग A पासून वर्ग P पर्यंत प्रत्येक प्रणाली वर्गाची संपूर्ण चाचणी आहे. मागील विभागातील तुलना सारणी ही तिची संक्षिप्त आवृत्ती आहे.*

हा विभाग कोणता प्रणाली वर्ग लागू होतो तेवढेच ठरवतो. पुढील सारण्या A ते P प्रत्येक वर्गासाठी नंतर काय येते ते सांगतात:

- [§6 अवलंबित्वाचे प्रकार (Dep-A–P)](#6-dependency-types-dep-ap): प्रणाली वर्गाशेजारी नोंदवायचा दुसरा निष्कर्ष
- [उपप्रकरण 8-G प्रणाली वर्गानुसार कर्तव्ये](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): प्रत्येक वर्गातील प्रणालीसाठी संचालक पक्षाने पूर्ण करायची कर्तव्ये आणि त्यांची कडकपणा पातळी
- [§8 पुनर्वर्गीकरण](#8-reclassification): प्रणालीची पुन्हा चाचणी कधी करावी आणि ती उच्च वर्गात कशी जाते
