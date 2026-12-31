<!-- locale: hi -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. प्रणाली श्रेणी का निर्धारण

<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- **विषय का मार्गदर्शन:**
  - [§3](#3-how-to-classify-a-system) (*प्रणाली का वर्गीकरण कैसे करें* — अर्थ अध्याय तीन (*मूलभूत परिभाषाएँ*) में तय होते हैं और यह उपखंड उन्हें लागू करता है)।
  - [§6](#6-dependency-types-dep-ap) (*निर्भरता के प्रकार* — इस सूची के साथ दोहरे आयाम में)।
- **आगे के परिणाम:**
  - **हर प्रणाली श्रेणी के नियम:** [§5 प्रणाली श्रेणियों की जाँच](#5-the-system-class-tests)।
  - **प्रणाली श्रेणी से निकलने वाले कर्तव्य:** [§7 प्रत्येक प्रणाली श्रेणी के कर्तव्य](#7-duties-for-each-system-class); [§8 पुनर्वर्गीकरण](#8-reclassification)।
- **इसके साथ पढ़ें:**
  - **परिभाषाएँ:**
    - [महत्त्वपूर्ण प्रभाव](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [महत्त्व](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [वर्गीकरण के अनुरूप शासन](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **कार्यान्वयन के शब्द:**
      - [जोखिम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [निर्भरता](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [शृंखलाबद्ध विफलता](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [अस्तित्वगत जोखिम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [प्रणालीगत](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [प्रणालीगत महत्त्व](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [प्रणाली वर्गीकरण अभिलेख](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **संबंधित खंड:**
    - [अध्याय सोलह §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*मंच की महत्त्व श्रेणियाँ A/B/C/L/P — केवल अक्षरों की समानता*)।
    - [उपखंड 9-A §6 न्यासी के रूप में वर्गीकरण](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS प्रभाव श्रेणी और Dep-A / Dep-B का अनुसरण करता है; श्रेणी C सशर्त है)।

</details>

<br>

*सरल शब्दों में: यह प्रणाली के वर्गीकरण का चरण 2 है। जोखिम के परिणाम से शुरू करें, प्रणाली की तुलना हर श्रेणी से करें और लागू होने वाली सबसे ऊँची श्रेणी चुनें।*

यह खंड [§3 किसी प्रणाली का वर्गीकरण कैसे करें](#3-how-to-classify-a-system) के अंतर्गत आकलित जोखिम, प्रभाव और निर्भरता से प्रणाली की **प्रभाव श्रेणी** निर्धारित करता है, यानी उसके प्रभाव कितने गंभीर और संरचनात्मक हैं तथा उसके कौन से साझा, श्रेणी के अनुरूप कर्तव्य हैं। इस क्रम में आगे बढ़ें:

1. **पहले जोखिम जाँचें:** वार्षिक जोखिमग्रस्त LEQU प्रणाली की न्यूनतम संभव श्रेणी तय करते हैं ([§4.1 जोखिम रेखा](#41-risk-line))।
2. **अन्य जाँचें लागू करें:** श्रेणी A ([§5.1 श्रेणी A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) से शुरू करके श्रेणी P ([§5.5 श्रेणी P](#55-class-p-personal-private-use-isolated-and-experimental-systems)) तक नीचे जाएँ।
3. **लागू होने वाली सर्वोच्च श्रेणी चुनें:** जहाँ एक से अधिक श्रेणियाँ लागू हो सकती हैं, वहाँ **सर्वोच्च लागू** श्रेणी मान्य होती है। इसे वहाँ लागू करें जहाँ विश्वसनीय जोखिम इनमें से किसी से जुड़ता है:
   - **अस्तित्व के लिए अत्यावश्यक** प्रणालियाँ
   - **मूलभूत** अवसंरचना
   - संवेदनशील प्राणियों का **बड़े पैमाने पर** कल्याण
4. **जहाँ अनिश्चितता हो:** समाधान होने तक सर्वोच्च संभावित प्रणाली श्रेणी के अनुसार शासन करें ([CS-8.305 §1.2 वर्गीकरण और अस्तित्वगत जोखिम](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk))।
