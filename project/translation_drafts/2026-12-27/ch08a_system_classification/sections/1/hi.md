<!-- locale: hi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. उद्देश्य, भूमिका और दायरा

<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- पूर्ववर्ती: [अध्याय आठ प्रणाली संरेखण प्रमाणन](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [उपखंड 8-B प्रणाली संरेखण प्रमाणन मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)।
- इसके साथ पढ़ें:
  - [जोखिम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [महत्त्वपूर्ण प्रभाव](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [निर्भरता](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); और
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*प्रणाली वर्गीकरण की व्यवस्था*)।

</details>

<br>

*सरल शब्दों में: यह फ़ाइल बताती है कि किसी प्रणाली से कितना कुछ जुड़ा है। वास्तविक प्रभावों के आधार पर हर प्रणाली को एक प्रभाव श्रेणी और निर्भरता का एक प्रकार मिलता है। उसकी श्रेणी पूरे संविधान में उसकी जाँच, कर्तव्यों और न्यास संबंधी देखभाल का स्तर तय करती है।*

**उद्देश्य:** उपखंड 8-A वास्तविक जोखिम, प्रभाव और निर्भरता के आधार पर प्रणालियों के वर्गीकरण का एक संवैधानिक मानक तय करता है, ताकि कर्तव्य, निगरानी और न्यास संबंधी देखभाल दाँव पर लगी चीज़ों के अनुरूप हों।

**भूमिका:** इसका स्थान:

- [अध्याय आठ प्रणाली संरेखण प्रमाणन](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) और [उपखंड 8-B — प्रणाली संरेखण प्रमाणन — मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) प्रमाणन और समीक्षा में प्रणाली वर्गीकरण लागू करते हैं।
- [अध्याय तीन की मूलभूत परिभाषाएँ](core_03.000_definitions_home.md#chapter-three-foundational-definitions) *जोखिम*, *महत्त्वपूर्ण प्रभाव* और *निर्भरता* की प्रामाणिक परिभाषाएँ निर्धारित करता है। यह उपखंड उन अर्थों का उपयोग करके प्रणालियों का वर्गीकरण तय करता है।
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*प्रणाली वर्गीकरण की व्यवस्था*) वर्गीकरण दर्ज करने, प्रकट करने, लेखापरीक्षा करने और उसे चुनौती देने की प्रक्रियाएँ तय करता है। §9 (*वर्गीकरण को चुनौती देने की सरल प्रक्रिया*) बताता है कि [क्षेत्र-विशिष्ट महत्त्व](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) संबंधी चुनौती इस मार्ग पर कैसे चलती है।
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*अत्यावश्यक प्रणालियों का न्यास*) न्यासियों के दायित्व तय करता है। [उपखंड 9-A §6 न्यासी के रूप में वर्गीकरण](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) तय करता है कि न्यासी कौन है।

**उपखंड का दायरा:** इसमें शामिल हैं:

- **किसी प्रणाली का वर्गीकरण:**
  - [§3 किसी प्रणाली का वर्गीकरण कैसे करें](#3-how-to-classify-a-system) चरण, प्रणाली की सीमाएँ, मुख्य आयाम (जोखिम, प्रभाव, निर्भरता और समग्र प्रभाव), जीवित रहने की समयावधियाँ, संचालन की निर्णायकता तथा कालिक और विरोधी गतिशीलता तय करता है;
  - [§4 प्रणाली श्रेणी का निर्धारण](#4-finding-the-system-class) जाँचों का क्रम, सर्वोच्च लागू श्रेणी का नियम और जोखिम रेखा तय करता है तथा पाँच प्रभाव श्रेणियों की जोखिम, प्रभाव और निर्भरता के आधार पर तुलना करता है;
  - [§5 प्रणाली श्रेणियों की जाँच](#5-the-system-class-tests) **श्रेणी A**, **श्रेणी B**, **श्रेणी C**, **श्रेणी L** और **श्रेणी P** की पूरी जाँच बताता है;
  - [§6 निर्भरता के प्रकार (Dep-A–P)](#6-dependency-types-dep-ap) भरोसे की मानकीकृत श्रेणियाँ (**Dep-A** से **Dep-P**) परिभाषित करता है;
- **कर्तव्य और पुनर्वर्गीकरण:**
  - [§7 प्रत्येक प्रणाली श्रेणी के कर्तव्य](#7-duties-for-each-system-class) श्रेणी के अनुरूप कर्तव्यों की ओर संकेत करता है, जिन्हें [उपखंड 8-G प्रणाली श्रेणी के अनुसार कर्तव्य](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) तय करता है;
  - [§8 पुनर्वर्गीकरण](#8-reclassification) तय करता है कि प्रणाली का पुनः आकलन कब होगा, आकलन कितना गहरा होगा, क्या उसे ऊँची श्रेणी में ले जाएगा और भीतर के लोग सीमा पार होने की सूचना कैसे देंगे;
- **चुनौतियाँ और उदाहरण:**
  - [§9 वर्गीकरण को चुनौती देने की सरल प्रक्रिया](#9-light-classification-challenge-procedure) बताता है कि किसी को बंद किए बिना वर्गीकरण को कैसे चुनौती दी जाए; और
  - [§10 सामान्य अनुप्रयोग के उदाहरण](#10-ordinary-application-examples) दिखाता है कि जाँचें बाज़ारों, मंचों और अन्य मध्यस्थों पर कैसे लागू होती हैं।
