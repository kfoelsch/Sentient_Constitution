<!-- locale: te -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ఆర్టికల్ XIX-A: జీవితచక్ర పాలన మరియు వాతావరణాల విభజన
<details>
<summary><strong><span style="color: #2563eb;">సంబంధం</span></strong></summary>

- పైస్థాయి: సూత్రాలు: అధ్యాయం రెండు
  - [§4 భద్రత](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [సబ్‌కోర్ 8-B §4 మొత్తం-వ్యవస్థ ధృవీకరణ మూల్యాంకనం](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ద్వారా
  - [సబ్‌కోర్ 8-B §6 హక్కుల కనీసస్థాయి మరియు రంగ మూల్యాంకనాలు](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), మరియు
  - [అధ్యాయం రెండు §20 సమగ్ర అన్వయం](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">నిర్వచనాలు (O · M · A · C)</span></strong></summary>

- [వర్గీకరణ-ఆధారిత పాలన](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ప్రమాదం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [జవాబుదారీతనం](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*సరళంగా చెప్పాలంటే: వ్యవస్థ ఎంత ముఖ్యమైతే, నిర్మాణం, పరీక్ష, నిజ వినియోగం కోసం ఉన్న సంస్కరణలను అంత కఠినంగా వేరుచేయాలి. అత్యంత ముఖ్యమైన వ్యవస్థలకు పూర్తిగా వేర్వేరు వాతావరణాల శ్రేణి అవసరం. చిన్న స్థానిక వ్యవస్థలకు, చెడు మార్పు పాల్గొనేవారి వ్యవస్థలోని విషయాలను నాశనం చేయకుండా సరిపడే విభజన అవసరం. ఏ సందర్భంలోనూ, ప్రత్యక్ష సంస్కరణ వెలుపల నడుస్తున్నదాన్ని దాని రక్షణలను తప్పించడానికి ఉపయోగించరాదు.*

ఈ ఆర్టికల్ వాతావరణ సమగ్రతకు కనీస ప్రమాణాన్ని నిర్దేశిస్తుంది:

- **తరగతి A, తరగతి B, తరగతి C వ్యవస్థలు — పూర్తి విభజన:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*వ్యవస్థ వర్గీకరణ యంత్రాంగం*) మరియు [సబ్‌కోర్ 8-A — వ్యవస్థ వర్గీకరణ](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** కింద వర్గీకరించిన ఈ వ్యవస్థలు వేర్వేరు వాతావరణాల్లో నడవాలి — ఉదాహరణకు:
  - అభివృద్ధి;
  - పరీక్ష;
  - స్టేజింగ్;
  - ప్రత్యక్ష వినియోగం ("ప్రొడక్షన్"); మరియు
  - అవసరమైనప్పుడు పైలట్లు.

  ఆ వాతావరణాలకు ఇవి ఉండాలి:
  - ఒక వాతావరణం నుంచి తదుపరిదానికి మార్పు ఎలా జరుగుతుందో తెలిపే లిఖిత నియమాలు;
  - వాతావరణాల మధ్య నిజమైన వేరుచేయడం; మరియు
  - ప్రత్యక్ష వాతావరణం వెలుపల నడుస్తున్నది ప్రత్యక్ష వాతావరణ రక్షణలను తప్పించకుండా చేసే నియంత్రణలు.
- **తరగతి L వ్యవస్థలు — తగిన నిష్పత్తిలో విభజన:** తరగతి L వ్యవస్థకు వేర్వేరు వాతావరణాల పూర్తి శ్రేణి అవసరం లేదు. నిర్వాహకులు నియమాలు, కంటెంట్, సెట్టింగ్‌లు, కోడ్‌లో తరచు మార్పులతో సహా అదే చోట నిర్మించవచ్చు, పరీక్షించవచ్చు, మార్చవచ్చు. అయితే వారు:
  - మార్పు ప్రత్యక్షమయ్యే ముందు లేదా అదే సమయంలో, సహేతుకంగా ముందుగా ఊహించగల పాల్గొనేవారి హానిని గుర్తించడానికి దాన్ని తగినంతగా తనిఖీ చేయాలి;
  - చెడు లేదా ప్రయోగాత్మక మార్పు వల్ల వ్యవస్థలోని పాల్గొనేవారి డేటా, గుర్తింపులు, విలువైన వస్తువులు దెబ్బతినకుండా కాపాడాలి — పునరుద్ధరించగల బ్యాకప్‌లు ఉంచడం వంటి విధంగా; మరియు
  - ప్రత్యక్ష వ్యవస్థకు వర్తించే రక్షణలను తప్పించడానికి పరీక్ష లేదా ప్రయోగాత్మక సంస్కరణను ఉపయోగించరాదు.
- **తరగతి P వ్యవస్థలు:** చెల్లుబాటు అయ్యే **తరగతి P** వ్యవస్థలు నియంత్రణలో ఉన్నంతకాలం **ఆర్టికల్ XXIII** (*పరిశోధన, ప్రయోగం మరియు సృజనాత్మక స్వేచ్ఛ*)ను అనుసరిస్తాయి.
