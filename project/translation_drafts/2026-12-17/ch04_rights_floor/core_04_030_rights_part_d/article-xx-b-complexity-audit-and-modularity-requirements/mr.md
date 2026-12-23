<!-- locale: mr -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: 4b29e77e34425fca46ed92267bcb8353c9c9c98b783213dd74b8d6f864a342cb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XX-B: जटिलता लेखापरीक्षण आणि मॉड्युलर रचनेच्या आवश्यकता
<details>
<summary><strong><span style="color: #2563eb;">अनुसरण</span></strong></summary>

- वरचे तत्त्व: अध्याय दोन
  - [§4 सुरक्षितता](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [उपकोर 8-B §4 संपूर्ण-प्रणाली प्रमाणन मूल्यमापन](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) मार्गे
  - [उपकोर 8-B §6 अधिकार-तळ आणि क्षेत्र मूल्यमापन](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), आणि
  - [अध्याय दोन §17.5 मॉड्युलर स्थापत्य आणि अवलंबित्व शिस्त](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), तसेच
  - [अध्याय दोन §20 एकात्मिक अनुप्रयोग](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या (O · M · A · C)</span></strong></summary>

- [लेखापरीक्षणक्षमता](definitions/transparency_and_audit.md#defo11-auditability) · [O](definitions/transparency_and_audit.md#defo11-auditability) · [M](definitions/transparency_and_audit.md#auditability-a) · [A](definitions/transparency_and_audit.md#auditability-a) · [C](definitions/transparency_and_audit.md#auditability-c)
- [अवलंबित्व](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/efficiency_capacity_dependency.md#dependency-a) · [A](definitions/efficiency_capacity_dependency.md#dependency-a) · [C](definitions/efficiency_capacity_dependency.md#dependency-c)
- [प्रणाली सीमा अखंडता](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">अंमलबजावणी:</span></strong> [समजण्यायोग्यता आणि जटिलता व्यवस्थापन](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*सोप्या शब्दांत: तांत्रिक, संघटनात्मक, करारात्मक किंवा प्रक्रियात्मक जटिलतेचा वापर लेखापरीक्षण, आक्षेप किंवा दुरुस्ती रोखणारी भिंत म्हणून करता येत नाही.*

हा अनुच्छेद जटिलता लेखापरीक्षण, मॉड्युलर रचना, थररचनेद्वारे अडथळा रोखणे आणि प्रोटोकॉल-सुसंगततेसाठी किमान आवश्यकता ठरवतो.

- **जटिलता लेखापरीक्षण आणि मॉड्युलर रचना:** महत्त्वाच्या प्रणालींनी पुढील बाबींचे स्वतंत्र मूल्यमापन शक्य केले पाहिजे:
  - जटिलता;
  - अवलंबित्वांचे परस्पर घट्ट जुळणे;
  - अपयशाचे प्रकार;
  - जबाबदारी किंवा निरीक्षणक्षमता हस्तांतरित होणाऱ्या सीमा.
- **मॉड्युलर स्थापत्य:** महत्त्वाच्या प्रणालींची रचना अशी **असलीच पाहिजे** की घटक, प्रत्येक घटकाची जबाबदारी आणि घटकांमधील अवलंबित्व ओळखता आणि स्वतंत्रपणे तपासता येतील. अवलंबित्वे इंटरफेसवर घोषित करावीत, कार्यासाठी आवश्यक तेवढ्यापुरतीच ठेवावीत आणि लेखापरीक्षण होणाऱ्या त्याच सीमांशी नकाशित करावीत. प्रत्येक अंतर्गत सीमेत जबाबदारी आणि निरीक्षणक्षमता टिकवली पाहिजे. जबाबदारी लपवणारी किंवा संपूर्ण-प्रणाली लेखापरीक्षण निष्फळ करणारी मॉड्युलर रचना पुढील तरतुदीतील थररचना-विरोधी नियम मोडते आणि ही आवश्यकता पूर्ण करत नाही.
- **थररचना-विरोध:** तांत्रिक, संघटनात्मक, करारात्मक किंवा प्रक्रियात्मक थररचनेद्वारे लेखापरीक्षण, आक्षेप किंवा दुरुस्ती निष्फळ करण्यासाठी जटिलतेचा वापर करता येत नाही. हे [अध्याय दोन §5.2.4 (*जटिलतेचा वापर अडथळा म्हणून करण्याविरुद्धची शिस्त*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline) या तत्त्व-स्तरीय शिस्तीचे अधिकार-तळ आहे.
- **प्रोटोकॉल-सुसंगतता:** मूल्यमापन पुढील बाबींशी सुसंगत असले पाहिजे:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*समजण्यायोग्यता आणि जटिलता व्यवस्थापन*) — *समजण्यायोग्यता आणि जटिलता व्यवस्थापन***;
  - स्वीकारलेल्या सादरीकरण आणि स्थापत्य अंमलबजावणी आवश्यकता.

  CS-4.315 (*समजण्यायोग्यता आणि जटिलता व्यवस्थापन*) आणि समाविष्ट अंमलबजावणी यांत संघर्ष असल्यास, [सर्वाधिक संरक्षणात्मक परिणाम](definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect) देणारी लागू आवश्यकता प्राधान्याने लागू होईल.
