<!-- locale: hi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XIX-B: क्रमिक परिनियोजन और प्रत्यावर्तनीयता
<details><summary><strong><span style="color: #2563eb;">स्रोत-संदर्भ</span></strong></summary>
- उच्चतर आधार: सिद्धांत: अध्याय दो [§4 सुरक्षा](core_02.000_values_principles.md#4-safety-harm-constraint), [§12.1 मूल व्यापार-बंद सिद्धांत](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), और [सबकोर 8-B §4 संपूर्ण-प्रणाली प्रमाणन मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) के माध्यम से [सबकोर 8-B §6 अधिकार-न्यूनतम और क्षेत्रीय मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)।
</details>
<details><summary><strong><span style="color: #2563eb;">परिभाषाएँ (O · M · A · C)</span></strong></summary>
- [प्रत्यावर्तनीयता](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/safety_resilience_emergency.md#reversibility-constitutional-c)
- [जोखिम](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [आनुपातिकता](definitions/harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/harm_and_proportionality.md#proportionality-a) · [A](definitions/harm_and_proportionality.md#proportionality-a) · [C](definitions/harm_and_proportionality.md#proportionality-c)
</details>
<br>
*सरल शब्दों में: महत्वपूर्ण प्रणालियों में बदलाव चरणों में लागू किए जाने चाहिए, हर चरण दर्ज होना चाहिए और उसे वापस लेने का उपाय होना चाहिए। छोटी स्थानीय प्रणालियाँ बार-बार और एक साथ बदल सकती हैं, बशर्ते प्रतिभागियों को बताया जाए, खराब बदलाव शीघ्र पलटा जा सके, और प्रतिभागियों ने जो बनाया या अर्जित किया है वह बिना चेतावनी न छीना जाए। जहाँ पूरा पलटना संभव न हो, वहाँ हानि सीमित करने या उसकी भरपाई की योजना होनी चाहिए।*

**Class A, Class B और Class C** प्रणालियों में ऐसा बदलाव जो प्रणाली का प्रभाव बढ़ाता है या उस पर निर्भरता बढ़ाता है, दर्ज किए गए चरणों में आगे बढ़ना चाहिए। हर चरण का औचित्य और अभिलेख होना चाहिए, **[CS-4.345 — प्रणाली जीवनचक्र](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** का पालन होना चाहिए, और जहाँ संभव हो बदलाव वापस लेने तथा सीमित करने का उपाय होना चाहिए।
- **बार-बार बदलाव (Class L):** Class L प्रणाली बार-बार — यहाँ तक कि प्रतिदिन — बदलाव जारी कर सकती है और उन्हें चरणों में लागू करना आवश्यक नहीं है, यदि:
  - प्रतिभागियों पर वास्तविक प्रभाव डालने वाले बदलाव — वे क्या कर सकते हैं, उनके पास क्या है, या जिन नियमों के अधीन वे खेलते या काम करते हैं — प्रभावी होने के समय तक बताए जाएँ (आम तौर पर सार्वजनिक परिवर्तन-लॉग पर्याप्त होता है);
  - खराब बदलाव जल्दी पलटा या ठीक किया जा सके;
  - बदलाव प्रतिभागियों की अर्जित या बनाई हुई चीज़ — जैसे प्रगति, दर्जा, मूल्यवान वस्तुएँ या प्रतिष्ठा — सूचना और विवाद उठाने के उपाय के बिना न छीने; और
  - जो बदलाव प्रणाली को उसकी सीमित सीमा से बाहर ले जाए या प्रतिभागियों को ऐसी निर्भरता में डाले जिससे निकलना कठिन हो, वह **CS-8.305** (*प्रणाली वर्गीकरण व्यवस्था*) और **सबकोर 8-A** (*प्रणाली वर्गीकरण*) के अंतर्गत वर्ग की पुनर्समीक्षा शुरू करे। समीक्षा पूरी होने तक बदलाव उच्चतर वर्ग के नियम मानेगा।
- **वापस लेने के उपाय (सभी वर्ग):** प्रणालियों में संभावित हानि के अनुपात में नुकसान पलटने के उपाय होने चाहिए: बदलाव वापस लेना; हानि सीमित करना; और यदि पूरा पलटना संभव न हो, तो खोई चीज़ बहाल करना या क्षतिपूर्ति करना। Class L प्रणाली के लिए पिछला संस्करण या बहाल किया जा सकने वाला बैकअप रखना अक्सर पर्याप्त है।
- **जब रिलीज़ से सुधार असंभव हो सकता है (सभी वर्ग):** यदि रिलीज़ से [अपरिवर्तनीय हानि](definitions/harm_and_proportionality.md#defa16-irreversible-harm) हो सकती है या अधिकार-न्यूनतम अथवा किसी अन्य संवैधानिक आवश्यकता को बहाल करना स्थायी रूप से रोका जा सकता है, तो बढ़ी हुई पूर्व-रिलीज़ सावधानियों के बिना इसे जारी नहीं किया जा सकता — आवश्यकता दिखाना, यह बताना कि कोई प्रत्यावर्तनीय विकल्प क्यों काम नहीं करता, जोखिम सीमित करने वाले सुरक्षा उपाय बताना — और प्रभावित हितधारकों को रिलीज़ से पहले लिखित कारण बताना होगा, [अध्याय दो §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*मूल व्यापार-बंद सिद्धांत*) और अध्याय तीन की [प्रत्यावर्तनीयता](definitions/safety_resilience_emergency.md#defc-s64-reversibility) के अनुसार।
