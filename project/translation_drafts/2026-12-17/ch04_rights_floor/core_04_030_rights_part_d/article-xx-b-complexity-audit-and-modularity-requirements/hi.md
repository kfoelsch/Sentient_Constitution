<!-- locale: hi -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XX-B: जटिलता लेखापरीक्षा और मॉड्यूलरता संबंधी आवश्यकताएँ
<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- मूल आधार: अध्याय दो के सिद्धांत
  - [§4 सुरक्षा](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [उप-कोर 8-B §4 संपूर्ण-प्रणाली प्रमाणन मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), जिसके माध्यम से
  - [उप-कोर 8-B §6 अधिकार-न्यूनतम और क्षेत्रीय मूल्यांकन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), और
  - [अध्याय दो §17.5 मॉड्यूलर संरचना और निर्भरता अनुशासन](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), तथा
  - [अध्याय दो §20 एकीकृत अनुप्रयोग](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20)।
</details>

<details>
<summary><strong><span style="color: #2563eb;">परिभाषाएँ (O · M · A · C)</span></strong></summary>

- [लेखापरीक्षण-योग्यता](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [निर्भरता](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [प्रणाली-सीमा अखंडता](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">कार्यान्वयन:</span></strong> [बोधगम्यता और जटिलता का प्रबंधन](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship)।

*सरल शब्दों में: तकनीकी, संगठनात्मक, संविदात्मक या प्रक्रियात्मक जटिलता को लेखापरीक्षा, चुनौती या सुधार के विरुद्ध दीवार की तरह इस्तेमाल नहीं किया जा सकता।*

यह अनुच्छेद जटिलता लेखापरीक्षा, मॉड्यूलरता, परतों के दुरुपयोग को रोकने और प्रोटोकॉल-संरेखण के न्यूनतम मानक तय करता है:

- **जटिलता लेखापरीक्षा और मॉड्यूलरता:** महत्वपूर्ण प्रणालियों को निम्नलिखित का स्वतंत्र मूल्यांकन संभव बनाना होगा:
  - जटिलता;
  - निर्भरताओं का परस्पर जुड़ाव;
  - विफलता के तरीके;
  - वे सीमाएँ जहाँ जिम्मेदारी या निगरानी-योग्यता आगे सौंपी जाती है।
- **मॉड्यूलर संरचना:** महत्वपूर्ण प्रणालियों को इस प्रकार बनाया **जाना चाहिए** कि उनके घटकों, प्रत्येक की जिम्मेदारियों और उनके बीच की निर्भरताओं की अलग-अलग पहचान और जाँच हो सके। निर्भरताएँ इंटरफेस पर घोषित हों, कार्य की आवश्यकता से अधिक व्यापक न हों, और उन्हीं सीमाओं से जुड़ी हों जिनकी लेखापरीक्षा होती है। हर आंतरिक सीमा पर जिम्मेदारी और निगरानी-योग्यता कायम रहनी चाहिए। ऐसी मॉड्यूलर संरचना जो जिम्मेदारी छिपाती है या पूरी प्रणाली की लेखापरीक्षा को विफल करती है, अगले प्रावधान के तहत निषिद्ध परतबंदी है और इस आवश्यकता को पूरा नहीं करती।
- **परतबंदी रोकना:** तकनीकी, संगठनात्मक, संविदात्मक या प्रक्रियात्मक परतों के जरिए जटिलता का उपयोग लेखापरीक्षा, चुनौती या सुधार को विफल करने के लिए नहीं किया जा सकता। यह सिद्धांत-स्तर के [अध्याय दो §5.2.4 (*पराजित करने के साधन के रूप में जटिलता का अनुशासन*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline) को लागू करने वाला अधिकार-न्यूनतम है।
- **प्रोटोकॉल-संरेखण:** मूल्यांकन निम्नलिखित के अनुरूप होना चाहिए:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*बोधगम्यता और जटिलता का प्रबंधन*) — *बोधगम्यता और जटिलता का प्रबंधन***;
  - अपनाई गई प्रस्तुति और संरचना-कार्यान्वयन आवश्यकताएँ।

  जहाँ CS-4.315 (*बोधगम्यता और जटिलता का प्रबंधन*) और शामिल किया गया कार्यान्वयन परस्पर टकराएँ, वहाँ [सबसे पूर्ण सुरक्षात्मक प्रभाव](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) देने वाली लागू आवश्यकता प्रभावी होगी।
