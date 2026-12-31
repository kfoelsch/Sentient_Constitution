# Def.C-S10.3 - hi

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 प्रणालीगत

<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- समूह घटक: [प्रणालीगत प्रभाव और कब्ज़ा](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- साथ पढ़ें:
  - [प्रणालीगत महत्त्व](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [निर्भरता](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [जोखिम](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [श्रृंखलाबद्ध विफलता](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [महत्त्व](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*सरल शब्दों में, वे प्रभाव जो प्रणालियों की परस्पर क्रिया और निर्भरता से आते हैं, किसी एक भाग को अकेले देखने से नहीं।*

- **यह क्या है**
  - **दायरे में:**
    - **प्रणाली की अंतःक्रियाओं और निर्भरता संबंधों के प्रभाव, जिनमें ये शामिल हैं [निर्भरता](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - दो या अधिक घटकों की अंतःक्रिया;
      - निर्भरता से जुड़ा प्रणालियों के बीच प्रसार;
      - घटकों और उनकी निर्भरताओं के बीच प्रतिपुष्टि;
      - अलग-अलग सीमा से नीचे के प्रभावों का संचय.
    - नियम: प्रणालियों की अंतःक्रियाओं और निर्भरता संबंधों से आए प्रभावों का मूल्यांकन करें।
    - बचाव नहीं: अकेला प्रभाव प्रणालीगत अंतःक्रिया सिद्ध नहीं करता।
  - **दायरे से बाहर:**
    - बिना अंतःक्रिया के एक घटक के प्रभाव;
    - निर्भरता से जुड़े अंतर-प्रणाली प्रसार के बिना प्रभाव.
<a id="systemic-a"></a>
- **मापन और मूल्यांकन**
  - **प्राथमिक माप:** [निरंतरता मापन परिवार](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *क्या संवेदनशील सत्ताएँ और प्रणालियाँ पारिस्थितिक रूप से, भरोसेमंद ढंग से और विफलताओं के बीच टिक सकती हैं?*

    **प्राथमिक मूल्यांकन: इनके बीच अंतःक्रिया प्रभाव का पता लगाएँ**
    - घटक;
    - निर्भरता संबंध [निर्भरता](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - उनके बीच प्रतिपुष्टि चक्र.

    जहाँ अलग विश्लेषण निम्न के लिए महत्त्वपूर्ण अंतःक्रिया मार्गों को कम आँके, वहाँ अनुसरण लागू करें:
    - [महत्त्व](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [जोखिम](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [प्रणालीगत महत्त्व](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - द्वितीयक माप: ऐसे सहायक माप जो एक घटक के विश्लेषण से छूटे अंतःक्रिया प्रभाव दिखाते हैं:
    - [प्रणालीगत महत्त्व](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [निर्भरता](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [श्रृंखलाबद्ध विफलता](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [महत्त्व](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    द्वितीयक मूल्यांकन: प्राथमिक निष्कर्ष जाँचते समय हर प्रासंगिक माप का उपयोग करें और अंतःक्रिया तथा प्रसार के निष्कर्ष महत्त्व और जोखिम समीक्षा में जोड़ें। हर भाग अलग से ठीक दिखे तो भी न रुकें।
<a id="systemic-c"></a>
- **क्या कायम रहे**
  - प्राथमिक विफलता: केवल इसलिए प्रणालीगत पैटर्न को बाहर करना कि कोई तत्व सीमा नहीं पार करता, जैसे:
    - अंतःक्रिया जाँचे बिना घटकवार मूल्यांकन;
    - निर्भरता से जुड़े प्रसार को बिना जाँचे छोड़ना;
    - संचय महत्त्वपूर्ण हो तो सीमा से नीचे के प्रभावों को केवल अलग-अलग जाँचना.
  - द्वितीयक विफलता: जहाँ [प्रणालीगत महत्त्व](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) या संयुक्त समूह अनुशासन अंतःक्रिया और प्रसार का मूल्यांकन माँगता है, वहाँ एकल तत्व विश्लेषण पर मूल्यांकन समाप्त करना।

---
