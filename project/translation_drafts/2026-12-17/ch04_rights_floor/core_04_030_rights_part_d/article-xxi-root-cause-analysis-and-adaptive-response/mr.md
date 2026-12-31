<!-- locale: mr -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### अनुच्छेद XXI: मूळ-कारण विश्लेषण आणि अनुकूल प्रतिसाद

<details>
<summary><strong><span style="color: #2563eb;">संदर्भ</span></strong></summary>

- **पुरावा आणि आव्हान:** **अनुच्छेद XVIII** (*लेखापरीक्षण, पारदर्शकता आणि स्वतंत्र पडताळणी*) आणि **अनुच्छेद XVII-A** (*विश्वसनीयता आणि विश्वासार्हतेचा आधार*) — मूळ-कारण नोंदी या तळांना संकुचित न करता लेखापरीक्षण व आव्हानासाठी खुल्या राहाव्यात.
- **जीवनचक्र आणि पुनर्प्राप्ती:** **अनुच्छेद XIX** (*प्रणाली जीवनचक्र, वातावरणे आणि उलटवण्याची क्षमता*) — स्वयंचलित पुनर्प्राप्तीने मूळ-कारण विश्लेषणासाठी आवश्यक पुरावा दडपू नये; हे या अनुच्छेदाच्या उलटवण्याच्या क्षमतेच्या प्राधान्याशी सुसंगत आहे.
- **CS-4.325 / CS-4.345** — **corpus_systems.md**, **CS-8** (*अनुकूल शाश्वतता आणि परिसंस्था लवचिकता*) आणि CS-4.345 (*प्रणालीचे जीवनचक्र, पर्यावरणे आणि उलटवता येण्याची क्षमता*) — येथे नमूद हक्क-तळांची जागा न घेता अनुकूल प्रतिसादाची अंमलबजावणी.
</details>

<details>
<summary><strong><span style="color: #2563eb;">संदर्भ</span></strong></summary>

- [§4 सुरक्षितता](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 सत्य](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [घटनात्मक चतुष्टय](core_00.000_preamble.md#constitutional-tetrad) · [दोन घटनात्मक उद्दिष्टे](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [उलटवण्याची क्षमता](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [धोका](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [प्रणाली-कब्जा](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या · मूल्यमापन · अनुपालन</span></strong></summary>

- [भौतिकता](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [प्रणाली-कब्जा](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [कब्जाविरोध](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [लेखापरीक्षणक्षमता](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [आव्हानयोग्यता](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">व्याख्या · मूल्यमापन · अनुपालन</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*सोप्या भाषेत: **अनुच्छेद XXI** (*मूळ-कारण विश्लेषण आणि अनुकूल प्रतिसाद*) हा खरी समस्या शोधून योग्य दुरुस्ती करण्याचा तळ आहे. काही बिघडले, खालावले किंवा वारंवार अपयशी झाले तर केवळ प्रसिद्धीपत्रक किंवा तात्पुरती मलमपट्टी पुरेशी नाही. हानीचे खरे कारण काय हे प्रणालींनी शोधले पाहिजे — उशिरा दिसणारी किंवा कालांतराने साचणारी कारणेही — शक्य असेल तेथे त्यावर उपाय केला पाहिजे आणि इतरांना तपासता व आव्हान देता येईल अशी नोंद ठेवली पाहिजे. त्वरित प्रतिबंध अनुमत आहे; प्रामाणिक निदानाशिवाय कायमस्वरूपी दुरुस्ती अनुमत नाही.*

खालावणे, अस्थिरता किंवा प्रणालीगत धोका आढळल्यावर संवेदनशील अस्तित्वांना व प्रणालींना **प्रत्यक्ष कठोर निदानाचा** हक्क आहे — प्रतीकात्मक प्रतिसादाचा नाही. त्यासाठी प्राथमिक व योगदान देणारी कारणे (भौतिकदृष्ट्या महत्त्वाची असल्यास थेट, अप्रत्यक्ष, विलंबित किंवा संचयी कारणांसह) वेळेत ओळखून दस्तऐवजीकरण करणे; दावे व कब्जाच्या धोक्यानुसार बहुलतावादी किंवा स्वतंत्र मूल्यमापन; आणि केवळ लक्षणांऐवजी कारणांवर लक्ष देणारे सुधारात्मक प्रयत्न, आवश्यक असल्यास अंतरिम प्रतिबंध व देखरेख आवश्यक आहे.

हा अनुच्छेद [दोन घटनात्मक उद्दिष्टां](core_00.000_preamble.md#two-constitutional-aims) अंतर्गत मूळ-कारण विश्लेषण आणि अनुकूल प्रतिसादाचे **घटनात्मक तळ** सांगतो:

- **समृद्धी:** अपयशाने प्रभावित संवेदनशील अस्तित्वांना काय चुकले हे कळावे, परिणामाच्या प्रमाणात निदानात सहभागी होता यावे आणि खऱ्या कारणांवर लक्ष देणारी सुधारात्मक कृती मिळावी — केवळ प्रतीकात्मक प्रतिसाद, दोष ढकलणे किंवा मूळ समस्या कायम ठेवणारी लक्षणापुरती मलमपट्टी नव्हे.
- **सातत्य:** प्रमाण व अवलंबित्व वाढल्यावर पुनरावृत्ती रोखणाऱ्या रीतीने प्रणाली खालावणे व धोक्याशी जुळवून घेतात — दुरुस्तीची चाचणी व सुधारणा करताना लवचिकता, पुरावा आणि उलटवण्याची क्षमता जपून.

वैध प्रयत्न [घटनात्मक चतुष्टया](core_00.000_preamble.md#constitutional-tetrad)तून, [भौतिक दाव्यानुसार](core_00.000_preamble.md#material-stake) प्रमाणित होतात:

- **सहभाग:** परिणाम व अवलंबित्वाच्या प्रमाणात अपयश नोंदवणे, पुरावा देणे आणि वरवरच्या, कब्जाग्रस्त किंवा अपुऱ्या निदानाला आव्हान देणे.
- **देखरेख:** दस्तऐवजीकृत कारणविश्लेषण, कब्जाचा धोका किंवा दावे आवश्यक करतात तेथे बहुलतावादी अथवा स्वतंत्र मूल्यमापन, आणि स्वयंचलित पुनर्प्राप्तीने पुसू नये अशा पुरावा-नोंदी जपणे.
- **उत्तरदायित्व:** केवळ लक्षणांवर उपाय करणे, मूळ-कारण चौकशी दडपणे, खात्री अतिशयोक्तीने सांगणे किंवा कारणे कळल्यावर प्रमाणबद्ध दुरुस्ती न करणे यासाठी प्रतिसादकर्ते जबाबदार असतील.
- **वेळेवरता:** निदान सुरू करणे, अंतरिम प्रतिबंध, देखरेख आणि सुधारात्मक काम हानी पसरणे, पुरावा खालावणे किंवा तेच अपयश पुन्हा होणे विलंबामुळे शक्य होण्यापूर्वी केले पाहिजे.

कठोर निदान लेखापरीक्षणयोग्य व आव्हानयोग्य राहिले पाहिजे. ते [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*अनुकूल शाश्वतता आणि परिसंस्था लवचिकता*), तसेच [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*प्रणालीचे जीवनचक्र, पर्यावरणे आणि उलटवता येण्याची क्षमता*) अंतर्गत चाचणी व पडताळणी वातावरणे आणि **अनुच्छेद XVIII-A** (*लेखापरीक्षणक्षमता आणि निरीक्षणयोग्य पुरावा*) यांच्याशी सुसंगत असावे.
