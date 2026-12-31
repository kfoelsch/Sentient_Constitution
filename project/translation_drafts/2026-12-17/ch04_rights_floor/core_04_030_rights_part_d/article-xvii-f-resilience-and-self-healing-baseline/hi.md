<!-- locale: hi -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XVII-F: लचीलापन और स्व-उपचार का आधार-स्तर

<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">परिभाषाएँ (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">कार्यान्वयन (गैर-प्रवर्तनीय)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*सरल शब्दों में: जब कुछ गलत हो, तो प्रणाली को उसे पहचानना, हानि को फैलने से रोकना और उससे उबरना होगा। लेकिन “खुद को ठीक करना” कभी यह छिपाने का तरीका नहीं हो सकता कि क्या गलत हुआ, चुपचाप किसी के अधिकार छीनने या यह पता लगाने से बचने का कि विफलता क्यों हुई। यदि प्रणाली को यह भरोसा न हो कि सुधार काम करेगा, तो उसे अनुमान लगाने के बजाय सुरक्षित रूप से रुकना चाहिए।*

यह अनुच्छेद पहचान से लेकर मूल-कारण के समाधान तक, पुनर्प्राप्ति का आधार-स्तर निर्धारित करता है:

- **क्या अपेक्षित है:** इस अनुच्छेद के अंतर्गत आने वाली हर प्रणाली को विफलताओं से उबरने में सक्षम होना चाहिए। प्रणाली का प्रभाव, उस पर दूसरों की निर्भरता और उसका जोखिम जितना अधिक हो, उसकी पुनर्प्राप्ति क्षमता उतनी ही मजबूत होनी चाहिए। यह **II** के [**10 लचीलापन और स्व-उपचार डिज़ाइन**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) और **III** के [**स्व-उपचार**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) के अनुरूप है।
- **समय रहते समस्याएँ पहचानें:** प्रणाली को दोष, मंदी, आंशिक टूट-फूट और संवैधानिक सीमाओं के उल्लंघन इतनी जल्दी और स्पष्ट रूप से पहचानने होंगे कि **अनुच्छेद XVIII-A** (*लेखापरीक्षा-योग्यता और अवलोकनीय साक्ष्य*) ([लेखापरीक्षा-योग्यता](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) का अभिलेख-रखरखाव मानक पूरा हो। यह अपेक्षा सामान्य संचालन के साथ-साथ पुनर्प्राप्ति प्रक्रिया पर भी लागू होती है।
- **हानि को सीमित रखें:** पुनर्प्राप्ति से विफलता का फैलाव सीमित होना चाहिए। पुनर्प्राप्ति के दौरान प्रणाली को यह नहीं करना चाहिए:
  - विफलता को अन्य हिस्सों या प्रणालियों तक पहुँचाना (देखें [श्रृंखलाबद्ध विफलता](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - संज्ञों, संचालकों या अन्य प्रणालियों के डेटा, प्रमाण-पत्र, दायित्व या सेटिंग बदलना, यदि वे उस क्षेत्र **से बाहर** हों जिसे प्रणाली ने टूटा हुआ और मरम्मताधीन घोषित किया है;
    - एकमात्र अपवाद वह बदलाव है जो **अनुच्छेद XVIII-A** (*लेखापरीक्षा-योग्यता और अवलोकनीय साक्ष्य*) ([लेखापरीक्षा-योग्यता](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) के अंतर्गत दर्ज हो और जिसका पता बदलाव करने वाले तक लगाया जा सके; तथा जहाँ अन्य लोग ठोस रूप से प्रभावित हों, वहाँ अध्याय छह के अनुरूप उन्हें अनुपातिक सूचना, अनुमति या ऐसा हस्तांतरण मिले जिसे वे चुनौती दे सकें;
  - अपना अधिकार — अपनी अनुमतियाँ, पहुँच या की जा सकने वाली कार्रवाइयों की सीमा — विफलता से पहले के स्तर से आगे बढ़ाना।
- **अनिश्चितता में सुरक्षित रूप से विफल हों:** यदि यह स्पष्ट न हो कि स्वचालित मरम्मत काम करेगी, तो प्रणाली को अनुमान-आधारित मरम्मत की कोशिश करने के बजाय सुरक्षित रूप से रुकना, समस्या को अलग करना (अलगाव में रखना) या व्यवस्थित रूप से नियंत्रण सौंपना होगा। अन्य विकल्प बराबर हों तो **अनुच्छेद XXI-B** (*लेखापरीक्षा-योग्यता, चुनौती और पलटनीयता प्राथमिकता*) के [पलटनीयता](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) वरीयता के अनुसार सबसे आसानी से पलट सकने वाला विकल्प चुना जाएगा।
- **छिपाना नहीं:** स्वचालित पुनर्प्राप्ति को **अनुच्छेद XXI** (*मूल-कारण विश्लेषण और अनुकूली प्रतिक्रिया*) के अंतर्गत यह पता लगाने के लिए आवश्यक साक्ष्य छिपाने, मिटाने या विलंबित करने की अनुमति नहीं है कि विफलता क्यों हुई।
  - हर पुनर्प्राप्ति कार्रवाई, हर पुनर्प्राप्ति प्रयास और हर रोके गए या अवरुद्ध पुनर्प्राप्ति प्रयास को **अनुच्छेद XVIII-A** (*लेखापरीक्षा-योग्यता और अवलोकनीय साक्ष्य*) के अंतर्गत दर्ज करना होगा, और हर एक को चुनौती दी जा सकती है (देखें [चुनौती-योग्यता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability))।
- **कम क्षमता वाले मोड में भी अधिकार सुरक्षित रहें:** जब प्रणाली कम क्षमता या बैकअप मोड में चल रही हो, तब भी उसे **IV** का अधिकार-तल सुरक्षित रखना होगा। यदि वह ऐसा नहीं कर सकती, तो उसे इन संरक्षणों को चुपचाप घटाने के बजाय समस्या को खुलकर उच्च स्तर पर भेजना होगा।
  - “स्व-उपचार” के नाम पर अधिकार-तल के संरक्षणों को चुपचाप कमज़ोर करना इस संविधान का उल्लंघन है। ऐसे मामले **अनुच्छेद XVII-C** (*झूठे भरोसे और भ्रामक निर्भरता का निषेध*) (झूठे भरोसे का निषेध) और **अनुच्छेद XXXIII** (*संक्रमण शासन, निरंतरता और पुनः-आधार निर्धारण*) (संक्रमण शासन) के अंतर्गत आते हैं।
- **अपने आप कार्रवाई करने वाली प्रणालियों पर सीमाएँ:** जब उच्च-स्वायत्तता प्रणाली स्वयं की मरम्मत करती है, तब **अनुच्छेद XVII-E** (*उच्च-स्वायत्तता प्रणालियाँ और उपकरण-मध्यस्थित प्रक्रिया-अखंडता*) लागू होता है।
  - पुनर्प्राप्ति की शक्ति का उपयोग किसी के चुनौती देने के अधिकार से बच निकलने के लिए कभी नहीं किया जा सकता (देखें [चुनौती-योग्यता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), न ही **अनुच्छेद XVII-A** (*विश्वसनीयता और भरोसेमंदता का आधार-स्तर*) के अंतर्गत चुनौतियों या **अनुच्छेद XVIII** (*लेखापरीक्षा, पारदर्शिता और स्वतंत्र सत्यापन*) के अंतर्गत स्वतंत्र जाँच से बचने के लिए।
- **अस्थायी उपाय ही अंतिम सुधार नहीं:** यदि स्वचालित पुनर्प्राप्ति प्रणाली को फिर से चलने योग्य बना दे, लेकिन ज्ञात दोष बना रहे, तो प्रणाली की स्थिति अंतिम नहीं बल्कि अनंतिम होगी। उसे साथ रखना होगा:
  - **अनुच्छेद XXI** (*मूल-कारण विश्लेषण और अनुकूली प्रतिक्रिया*) के अंतर्गत मूल कारण खोजने का खुला दायित्व;
  - दोष ठीक होने की अपेक्षित समय-सीमा, जिसका प्रकटीकरण **अनुच्छेद XVIII-A** (*लेखापरीक्षा-योग्यता और अवलोकनीय साक्ष्य*) के अंतर्गत हो।
- **अनंत विलंब नहीं:** संचालकों का कार्यभार कम करना (देखें [टाली जा सकने वाली बाध्यता](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) और [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) उन दोषों को अनिश्चितकाल तक टालने का कारण नहीं बन सकता जो सुरक्षा या अधिकार-तल को ठोस रूप से प्रभावित करते हैं।
