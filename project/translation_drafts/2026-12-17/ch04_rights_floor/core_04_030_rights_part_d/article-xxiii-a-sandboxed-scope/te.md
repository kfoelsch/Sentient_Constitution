<!-- locale: te -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: e8ceb463e0f6bf9558917ae2e88aa73453faffa2f48b8c1e697b12203385afcd -->
<!-- source-title: Article XXIII-A: Sandboxed Scope -->
<!-- source-anchor: #article-xxiii-a-sandboxed-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ఆర్టికల్ XXIII-A: శాండ్‌బాక్స్ పరిధి
<details><summary><strong><span style="color: #2563eb;">సంబంధం</span></strong></summary>
- పైస్థాయి: అధ్యాయం రెండు సూత్రాలు [§4 భద్రత](core_02.000_values_principles.md#4-safety-harm-constraint), [అధ్యాయం రెండు §7 స్వేచ్ఛ](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7), మరియు [సబ్‌కోర్ 8-B §4 మొత్తం-వ్యవస్థ ధృవీకరణ మూల్యాంకనం](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) ద్వారా [సబ్‌కోర్ 8-B §6 హక్కుల-కనీసం మరియు రంగ మూల్యాంకనాలు](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>
<details><summary><strong><span style="color: #2563eb;">నిర్వచనాలు (O · M · A · C)</span></strong></summary>
- [వర్గీకరణ-ఆధారిత పాలన](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ప్రమాదం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [భౌతిక ప్రభావం](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-c)
</details>
<strong><span style="color: #2563eb;">అమలు:</span></strong> [వ్యవస్థ జీవనచక్రం](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle).
*సరళంగా చెప్పాలంటే: నిజమైన బాహ్య ప్రభావం లేనప్పుడు లేదా అది నియంత్రితమైందని నిరూపించినప్పుడు మాత్రమే ప్రయోగాలు, సృజనాత్మక పని తేలికైన నియమాల కింద నడవవచ్చు. “శాండ్‌బాక్స్” అనే ముద్ర ఒక్కటే సరిపోదు.*
ఈ ఆర్టికల్ ఆవిష్కరణ, ప్రయోగ హక్కును మరియు శాండ్‌బాక్స్ విధానం ఎప్పుడు వర్తిస్తుందో వివరిస్తుంది:
- **ఆవిష్కరణ మరియు ప్రయోగ హక్కు:** భౌతిక బాహ్య ప్రభావం లేనప్పుడు లేదా అది నియంత్రితమైందని నిరూపించినప్పుడు, తగ్గించిన నిర్మాణ అవసరాలతో పనిచేసే వ్యవస్థల ద్వారా ఆవిష్కరించడానికి, ప్రయోగించడానికి, స్వీయవ్యక్తీకరణకు సెంటియెంట్లకు హక్కు ఉంది.
- **శాండ్‌బాక్స్ అర్హత:** వర్తించే చోట చెల్లుబాటు అయ్యే **Class P** వర్గీకరణతో సహా **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*వ్యవస్థ వర్గీకరణ యంత్రాంగం*) మరియు [సబ్‌కోర్ 8-A — వ్యవస్థ వర్గీకరణ](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, శాండ్‌బాక్స్ విధానం వీటిపై ఆధారపడుతుంది:
  - వాస్తవ నియంత్రణ;
  - తిరోగమన సాధ్యత;
  - భాగస్వామ్య వ్యవస్థలతో పరిమిత అనుసంధానం.
  కేవలం పేరుతో దీనిని కోరలేరు.
- **నియంత్రణల సడలింపు లేదు:** శాండ్‌బాక్స్ విధానం నిర్మాణం, ప్రక్రియను తగ్గిస్తుంది. రాజ్యాంగ పరిమితిని మాత్రం ఎప్పుడూ తగ్గించదు: భద్రత, సత్యం, హక్కుల కనీస ప్రమాణం శాండ్‌బాక్స్ వ్యవస్థకూ పూర్తిగా వర్తిస్తాయి.
