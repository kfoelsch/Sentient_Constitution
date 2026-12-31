<!-- locale: mr -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### अनुच्छेद XVII-F: लवचिकता आणि स्व-उपचाराचा आधार

<details>
<summary><strong><span style="color: #2563eb;">मागोवा</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">अंमलबजावणी (अबंधनकारक)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*सोप्या भाषेत: काही बिघडल्यास प्रणालीने ते ओळखले पाहिजे, हानी पसरू नये म्हणून थांबवली पाहिजे आणि पुनर्प्राप्ती केली पाहिजे. पण “स्वतःला दुरुस्त करणे” म्हणजे काय चुकले हे लपवणे, कोणाचे हक्क गुपचूप काढून घेणे किंवा बिघाडाचे कारण शोधणे टाळणे कधीही असू शकत नाही. दुरुस्ती चालेल की नाही याची खात्री नसेल, तर अंदाज बांधण्याऐवजी प्रणालीने सुरक्षितपणे थांबले पाहिजे.*

शोधापासून मूळ-कारण बंद करेपर्यंतचा पुनर्प्राप्तीचा आधार हा अनुच्छेद ठरवतो:

- **काय आवश्यक आहे:** या अनुच्छेदाच्या कक्षेतील प्रत्येक प्रणाली अपयशातून पुनर्प्राप्त होण्यास सक्षम असली पाहिजे. प्रणालीचा परिणाम, इतरांचे तिच्यावरील अवलंबित्व आणि जोखीम जितकी मोठी, तितकी पुनर्प्राप्तीची क्षमता अधिक मजबूत असली पाहिजे. हे **II** मधील [**10 लवचिकता व स्व-उपचार रचना**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) आणि **III** मधील [**स्व-उपचार**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) यांचे अनुसरण करते.
- **वेळेत समस्या ओळखा:** त्रुटी, मंदावणे, अंशतः बिघाड आणि संवैधानिक मर्यादांचे उल्लंघन प्रणालीने पुरेशा वेगाने व स्पष्टपणे ओळखले पाहिजे, जेणेकरून **अनुच्छेद XVIII-A** (*लेखापरीक्षणयोग्यता आणि निरीक्षणयोग्य पुरावा*) मधील नोंद-मानक पाळता येईल ([लेखापरीक्षणयोग्यता](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). हे केवळ सामान्य कार्यालाच नव्हे, पुनर्प्राप्ती प्रक्रियेलाही लागू आहे.
- **हानी मर्यादित ठेवा:** अपयश किती दूर पसरते हे पुनर्प्राप्तीने मर्यादित केले पाहिजे. पुनर्प्राप्तीदरम्यान प्रणालीने पुढील गोष्टी करू नयेत:
  - अपयश इतर भागांत किंवा इतर प्रणालींमध्ये पसरवणे (पाहा [साखळीबद्ध अपयश](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - संज्ञा, संचालक किंवा इतर प्रणालींचा संग्रहित डेटा, ओळख-पत्रे, दायित्वे किंवा सेटिंग्ज ती बिघडलेला व दुरुस्तीखालील भाग म्हणून घोषित केलेल्या क्षेत्राच्या **बाहेर** बदलणे;
    - एकमेव अपवाद म्हणजे **अनुच्छेद XVIII-A** (*लेखापरीक्षणयोग्यता आणि निरीक्षणयोग्य पुरावा*) अंतर्गत नोंदवलेला व बदल करणाऱ्यापर्यंत मागोवा घेता येणारा बदल ([लेखापरीक्षणयोग्यता](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)); आणि इतरांवर लक्षणीय परिणाम होत असल्यास **IV**शी सुसंगत प्रमाणानुरूप सूचना, परवानगी किंवा त्यांना आव्हान देता येणारे हस्तांतरण असले पाहिजे;
  - अपयशापूर्वीच्या अधिकारापलीकडे स्वतःचे अधिकार — परवानग्या, प्रवेश किंवा करता येणाऱ्या कृतींची व्याप्ती — वाढवणे.
- **अनिश्चितता असल्यास सुरक्षितपणे थांबा:** स्वयंचलित दुरुस्ती चालेल की नाही हे स्पष्ट नसल्यास, अंदाजाधारित दुरुस्ती करण्याऐवजी प्रणालीने सुरक्षितपणे थांबावे, समस्या अलग ठेवावी (क्वारंटाइन) किंवा नियंत्रण व्यवस्थित हस्तांतरित करावे. अन्यथा पर्याय समान असतील, तर पूर्ववत करणे सर्वात सोपे असलेला पर्याय **अनुच्छेद XXI-B** (*लेखापरीक्षणयोग्यता, आव्हान आणि उलटवता येण्याची क्षमता प्राधान्य*) मधील [उलटवता येण्याच्या](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) प्राधान्यानुसार निवडावा.
- **लपवाछपवी नाही:** स्वयंचलित पुनर्प्राप्तीने **अनुच्छेद XXI** (*मूळ-कारण विश्लेषण आणि अनुकूली प्रतिसाद*) अंतर्गत अपयशाचे कारण शोधण्यासाठी आवश्यक पुरावा लपवता, पुसता किंवा उशिरा उपलब्ध करता कामा नये.
  - प्रत्येक पुनर्प्राप्ती कृती, प्रत्येक प्रयत्न आणि रोखून धरलेला किंवा अडवलेला प्रत्येक प्रयत्न **अनुच्छेद XVIII-A** (*लेखापरीक्षणयोग्यता आणि निरीक्षणयोग्य पुरावा*) अंतर्गत नोंदवला पाहिजे आणि प्रत्येकाला आव्हान देता आले पाहिजे (पाहा [आव्हानक्षमता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **कमी क्षमतेच्या स्थितीतही हक्क सुरक्षित:** प्रणाली कमी क्षमता किंवा बॅकअप स्थितीत चालत असतानाही तिने **IV** मधील हक्क-तळ सुरक्षित ठेवला पाहिजे. ते शक्य नसल्यास संरक्षण गुपचूप कमी करण्याऐवजी समस्या उघडपणे उच्च स्तरावर पाठवली पाहिजे.
  - “स्व-उपचाराच्या” नावाखाली हक्क-तळाचे संरक्षण गुपचूप कमकुवत करणे हे या संविधानाचे उल्लंघन आहे. अशी प्रकरणे **अनुच्छेद XVII-C** (*खोट्या विश्वासास आणि दिशाभूल करणाऱ्या अवलंबित्वास मनाई*) आणि **अनुच्छेद XXXIII** (*संक्रमण शासन, सातत्य आणि पुन्हा-मूलाधार ठरवणे*) अंतर्गत येतात.
- **स्वतः कृती करणाऱ्या प्रणालींवरील मर्यादा:** उच्च-स्वायत्त प्रणाली स्वतःची दुरुस्ती करत असल्यास, **अनुच्छेद XVII-E** (*उच्च-स्वायत्त प्रणाली आणि साधन-मध्यस्थ प्रक्रियेची अखंडता*) लागू होतो.
  - पुनर्प्राप्तीचा अधिकार कोणाचाही आव्हानाचा हक्क (पाहा [आव्हानक्षमता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), **अनुच्छेद XVII-A** (*विश्वसनीयतेचा आधार*) अंतर्गत आव्हाने किंवा **अनुच्छेद XVIII** (*लेखापरीक्षण, पारदर्शकता आणि स्वतंत्र पडताळणी*) अंतर्गत स्वतंत्र तपासणी चुकवण्यासाठी वापरता येणार नाही.
- **तात्पुरता उपाय म्हणजे दुरुस्ती नाही:** स्वयंचलित पुनर्प्राप्तीने प्रणाली पुन्हा चालू झाली, पण ज्ञात दोष कायम असल्यास, प्रणालीची स्थिती अंतिम नसून तात्पुरती असते. तिने पुढील गोष्टी कायम ठेवल्या पाहिजेत:
  - **अनुच्छेद XXI** (*मूळ-कारण विश्लेषण आणि अनुकूली प्रतिसाद*) अंतर्गत मूळ कारण शोधण्याचे खुले दायित्व;
  - **अनुच्छेद XVIII-A** (*लेखापरीक्षणयोग्यता आणि निरीक्षणयोग्य पुरावा*) अंतर्गत दोष कधी दुरुस्त होणे अपेक्षित आहे याची जाहीर कालरेषा.
- **अंतहीन विलंब नाही:** संचालकांवरील कामाचा भार कमी ठेवणे (पाहा [टाळता येणारे ओझे](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) आणि [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) हे सुरक्षेवर किंवा हक्क-तळावर लक्षणीय परिणाम करणारे दोष अनिश्चित काळ दुरुस्त न करण्याचे कारण होऊ शकत नाही.
