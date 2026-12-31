<!-- locale: hi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XIX-A: जीवन-चक्र शासन और परिवेशों का पृथक्करण
<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- उच्चतर आधार: सिद्धांत: अध्याय दो
  - [§4 सुरक्षा](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [उपकोर 8-B §4 संपूर्ण-प्रणाली प्रमाणन मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) के माध्यम से
  - [उपकोर 8-B §6 अधिकार-आधार और क्षेत्र मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), और
  - [अध्याय दो §20 एकीकृत अनुप्रयोग](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20)।
</details>

<details>
<summary><strong><span style="color: #2563eb;">परिभाषाएँ (O · M · A · C)</span></strong></summary>

- [वर्गीकरण-अनुपाती शासन](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [जोखिम](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [जवाबदेही](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*सरल शब्दों में: प्रणाली जितनी अधिक महत्वपूर्ण होती है, उसके निर्माण, परीक्षण और वास्तविक उपयोग वाले संस्करणों को उतनी ही सख्ती से अलग रखना चाहिए। सबसे महत्वपूर्ण प्रणालियों के लिए अलग परिवेशों की पूरी श्रृंखला चाहिए। छोटी स्थानीय प्रणालियों में इतना पृथक्करण होना चाहिए कि कोई खराब बदलाव प्रतिभागियों को नुकसान न पहुँचा सके। हर स्थिति में, सक्रिय संस्करण के बाहर चल रही किसी चीज़ से उसकी सुरक्षा-व्यवस्थाओं को दरकिनार नहीं किया जा सकता।*

यह अनुच्छेद परिवेश की अखंडता के लिए न्यूनतम आधार तय करता है:

- **वर्ग A, वर्ग B और वर्ग C प्रणालियाँ — पूर्ण पृथक्करण:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*प्रणाली वर्गीकरण तंत्र*) और [उपकोर 8-A — प्रणाली वर्गीकरण](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** के अंतर्गत वर्गीकृत इन प्रणालियों को अलग-अलग परिवेशों में चलना होगा, जैसे:
  - विकास;
  - परीक्षण;
  - स्टेजिंग;
  - वास्तविक उपयोग («प्रोडक्शन»); और
  - जहाँ उचित हो, पायलट।

  इन परिवेशों के लिए आवश्यक हैं:
  - किसी बदलाव को एक परिवेश से अगले तक ले जाने के लिखित नियम;
  - परिवेशों के बीच वास्तविक अलगाव; और
  - ऐसे नियंत्रण जो वास्तविक परिवेश के बाहर चल रही किसी चीज़ को उसकी सुरक्षा-व्यवस्थाओं से बचकर निकलने से रोकें।
- **वर्ग L प्रणालियाँ — अनुपातिक पृथक्करण:** वर्ग L प्रणाली के लिए अलग परिवेशों की पूरी श्रृंखला आवश्यक नहीं है। संचालक उसी स्थान पर उसे बना, जाँच और बदल सकते हैं, जिसमें नियमों, सामग्री, सेटिंग और कोड में बार-बार बदलाव भी शामिल हैं। फिर भी उन्हें:
  - हर बदलाव को लागू होने से पहले या लागू होते समय इतना जाँचना होगा कि प्रतिभागियों को होने वाली यथोचित रूप से अनुमानित हानि पकड़ी जा सके;
  - खराब या प्रायोगिक बदलाव से प्रणाली में मौजूद प्रतिभागियों के डेटा, पहचान और मूल्यवान वस्तुओं को क्षति से सुरक्षित रखना होगा — उदाहरण के लिए, बहाल की जा सकने वाली बैकअप प्रतियाँ रखकर; और
  - सक्रिय प्रणाली पर लागू सुरक्षा-व्यवस्थाओं को दरकिनार करने के लिए परीक्षण या प्रायोगिक संस्करण का उपयोग नहीं करना होगा।
- **वर्ग P प्रणालियाँ:** वैध वर्ग P प्रणालियाँ, जब तक वे सीमित दायरे में रहती हैं, **अनुच्छेद XXIII** (*नवाचार, प्रयोग और रचनात्मक स्वतंत्रता*) का पालन करती हैं।
