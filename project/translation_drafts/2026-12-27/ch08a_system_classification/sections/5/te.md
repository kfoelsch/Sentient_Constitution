<!-- locale: te -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. వ్యవస్థ తరగతి పరీక్షలు

<details>
<summary><strong><span style="color: #2563eb;">సంబంధాలు</span></strong></summary>

- **అంశాల మార్గం**
  - [§3](#3-how-to-classify-a-system) (*వ్యవస్థను ఎలా వర్గీకరించాలి*).
  - [§6](#6-dependency-types-dep-ap) (*ఆధారపడే రకాలు* — తరచూ వ్యవస్థ తరగతితో సరిపోతాయి).
  - [§3.3 మనుగడ కాలవ్యవధులు](#33-survival-timeframes), [Subcore 8-G §9.1 వైఫల్యం, తట్టుకునే సామర్థ్యం](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), [Subcore 8-G §9.2 కొనసాగింపు](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*వర్గీకరణ పాలన, వెల్లడింపు, సవాలు*).
- **దీనితో చదవాలి**
  - **అమలు పదాలు**
    - **గ్రహించగలగడం, వెల్లడింపు:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*గ్రహించగలగడం, సంక్లిష్టత సంరక్షణ*); **ఆర్టికల్ XX** (*గ్రహించగలగడం, సంక్లిష్టత సంరక్షణ*);
      - **CJS-3.120 §8** (*పాల్గొనడం: గ్రహించగలగడం, జ్ఞాన సంబంధ సౌలభ్య పదాలు*)–
      - **CJS-3.120 §10** (*పాల్గొనడం: తగిన వెల్లడింపు, గమనించగలగడం సంబంధిత పదాలు*),
    - **ధృవీకరణ (Class C):** **CJS-3.110 §5** (*పర్యవేక్షణ: స్వతంత్ర ధృవీకరణ, ప్రకటన సమగ్రత పదాలు*);
    - **కొనసాగింపు:**
      - **CJS-3.130 §16** (*కొనసాగింపు: ఆధారపడే సమగ్రత, వెల్లడింపు పదాలు*),
      - **CJS-3.130 §19** (*కొనసాగింపు: క్రమంగా సామర్థ్యం తగ్గడం, వైఫల్య రకాల సమగ్రత పదాలు*),
      - **CJS-3.130 §21** (*కొనసాగింపు: ప్రతికూల వినియోగాన్ని తట్టుకోవడం, దుర్వినియోగ నిరోధకత పదాలు*).
  - [CS-19.305 §11 సమగ్ర ప్రమాద పాలన (Class A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*గణనీయ వర్గీకరణ రికార్డు నిజాయితీ*).
  - [అస్తిత్వ ప్రమాదం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [శ్రేణీబద్ధ వైఫల్యం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 స్థానిక “వ్యవస్థాగత” అర్థం](#cs-local-systemic-classification-language).

</details>

<br>

*సరళంగా చెప్పాలంటే, ఇది Class A నుంచి Class P వరకు ప్రతి వ్యవస్థ తరగతికి పూర్తి పరీక్ష. ముందరి విభాగంలోని పోలిక పట్టిక దీని సంక్షిప్త రూపం.*

ఈ విభాగం ఏ వ్యవస్థ తరగతి సరిపోతుందో మాత్రమే నిర్ణయిస్తుంది. తరువాతి పట్టికలు Class A నుంచి Class P వరకు ప్రతి వ్యవస్థ తరగతికి తరువాత ఏమి వర్తిస్తుందో చెబుతాయి.

- [§6 ఆధారపడే రకాలు (Dep-A–P)](#6-dependency-types-dep-ap): వ్యవస్థ తరగతి పక్కన నమోదు చేయాల్సిన రెండవ నిర్ధారణ
- [Subcore 8-G వ్యవస్థ తరగతి ప్రకారం బాధ్యతలు](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): ప్రతి వ్యవస్థ తరగతిలో నిర్వాహక పక్షం నెరవేర్చాల్సిన బాధ్యతలు, అవి ఎంత కఠినమైనవి
- [§8 పునర్వర్గీకరణ](#8-reclassification): వ్యవస్థను ఎప్పుడు మళ్లీ పరీక్షించాలి, ఉన్నత తరగతికి ఎలా మారుతుంది
