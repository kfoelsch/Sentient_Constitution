<!-- locale: te -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ఆర్టికల్ XIX-B: దశలవారీ అమలు మరియు తిరోగమన సామర్థ్యం
<details>
<summary><strong><span style="color: #2563eb;">అనుసరణ</span></strong></summary>

- పైస్థాయి: రెండవ అధ్యాయం సూత్రాలు:
  - [§4 భద్రత](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 ప్రధాన సమతుల్య సూత్రాలు](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), మరియు
  - [సబ్‌కోర్ 8-B §4 సమగ్ర వ్యవస్థ ధృవీకరణ మూల్యాంకనం](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ద్వారా
  - [సబ్‌కోర్ 8-B §6 హక్కుల కనిష్ఠ ప్రమాణం మరియు రంగాల మూల్యాంకనాలు](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">నిర్వచనాలు (O · M · A · C)</span></strong></summary>

- [తిరోగమన సామర్థ్యం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [ప్రమాదం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [అనుపాతబద్ధత](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*సులభంగా చెప్పాలంటే: ముఖ్యమైన వ్యవస్థలు మార్పులను దశలవారీగా విడుదల చేయాలి, ప్రతి దశను నమోదు చేయాలి, వాటిని వెనక్కి తిప్పే మార్గాన్ని ఉంచాలి. చిన్న స్థానిక వ్యవస్థలు తరచుగా, ఒకేసారి మార్పులు చేయవచ్చు; అయితే పాల్గొనేవారికి సమాచారం ఇవ్వాలి, చెడు మార్పులను త్వరగా వెనక్కి తిప్పగలగాలి, వారు నిర్మించుకున్నదాన్ని హెచ్చరిక లేకుండా కోల్పోకూడదు. పూర్తి వెనుకడుగు సాధ్యం కానప్పుడు, హానిని పరిమితం చేయడానికి లేదా నష్టపరిహారం ఇవ్వడానికి ప్రణాళిక ఉండాలి.*

**తరగతి A, తరగతి B, మరియు తరగతి C** వ్యవస్థలలో, వ్యవస్థ ప్రభావాన్ని విస్తరించే లేదా మరింతమంది దానిపై ఆధారపడేలా చేసే మార్పు, నమోదు చేసిన దశల ద్వారా ముందుకు సాగాలి. ప్రతి దశకు సమర్థన ఉండాలి, లిఖితపూర్వకంగా నమోదు చేయాలి, **[CS-4.345 — వ్యవస్థ జీవచక్రం](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**ను అనుసరించాలి, సాధ్యమైనచోట మార్పును వెనక్కి తిప్పి పరిమితం చేసే మార్గాన్ని కలిగి ఉండాలి.

- **తరచు మార్పులు (తరగతి L):** తరగతి L వ్యవస్థ తరచుగా—రోజూ కూడా—మార్పులను విడుదల చేయవచ్చు; దశలవారీ అమలు అవసరం లేదు, అయితే:
  - పాల్గొనేవారిని గణనీయంగా ప్రభావితం చేసే మార్పుల గురించి—వారు ఏమి చేయగలరు, ఏమి కలిగి ఉంటారు, లేదా వారు ఆడే/పనిచేసే నియమాలు—మార్పు అమలులోకి వచ్చే సమయానికి లేదా అంతకుముందు తెలియజేయాలి (బహిరంగ మార్పుల నమోదు సాధారణంగా సరిపోతుంది);
  - చెడు మార్పును త్వరగా వెనక్కి తిప్పగలగాలి లేదా సరిచేయగలగాలి;
  - పాల్గొనేవారు సంపాదించిన లేదా నిర్మించుకున్న పురోగతి, స్థానం, విలువైన వస్తువులు, లేదా ప్రతిష్ఠను ముందస్తు సమాచారం మరియు వివాదం లేవనెత్తే మార్గం లేకుండా తొలగించకూడదు; మరియు
  - వ్యవస్థ ప్రభావాలను దాని పరిమిత పరిధి దాటి విస్తరించే, లేదా విడిచి వెళ్లడం కష్టమైన ఆధారపడటాన్ని కలిగించే మార్పు, **CS-8.305** (*వ్యవస్థ వర్గీకరణ యంత్రాంగం*) మరియు **సబ్‌కోర్ 8-A** (*వ్యవస్థ వర్గీకరణ*) ప్రకారం వర్గాన్ని తిరిగి మూల్యాంకనం చేయాలి. ఆ సమీక్ష పూర్తయ్యే వరకు, ఉన్నత వర్గ నియమాలు వర్తిస్తాయి.
- **వెనక్కి తిప్పే మార్గాలు (అన్ని వర్గాలు):** కలిగే అవకాశమున్న హానికి అనుపాతంగా, హానిని వెనక్కి తిప్పే మార్గాలు వ్యవస్థలకు ఉండాలి. వీటిలో:
  - పూర్వస్థితికి మళ్లించడం;
  - పరిమితం చేయడం; మరియు
  - పూర్తి వెనుకడుగు సాధ్యం కానప్పుడు కోల్పోయినదాన్ని పునరుద్ధరించడం లేదా నష్టపరిహారం ఇవ్వడం.

  తరగతి L వ్యవస్థకు, మునుపటి సంస్కరణను లేదా పునరుద్ధరించగల బ్యాకప్‌ను ఉంచడం చాలాసార్లు సరిపోతుంది.
- **విడుదల మరమ్మత్తును అసాధ్యం చేయగలిగినప్పుడు (అన్ని వర్గాలు):** విడుదల [తిరుగులేని హాని](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) కలిగించగలిగితే లేదా హక్కుల కనిష్ఠ ప్రమాణం/ఇతర రాజ్యాంగ అవసరాన్ని పునరుద్ధరించడాన్ని శాశ్వతంగా నిరోధించగలిగితే, విడుదలకు ముందరి ఉన్నత స్థాయి జాగ్రత్తలు లేకుండా అది ముందుకు సాగకూడదు—అవసరాన్ని చూపడం, తిరోగమన మార్గం ఎందుకు పనిచేయదో వివరించడం, ప్రమాదాన్ని పరిమితం చేసే రక్షణలను చూపడం—మరియు విడుదలకు ముందే ప్రభావిత భాగస్వాములకు లిఖిత కారణాలను తెలియజేయాలి; [రెండవ అధ్యాయం §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*ప్రధాన సమతుల్య సూత్రాలు*) మరియు మూడవ అధ్యాయంలోని [తిరోగమన సామర్థ్యం](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) ప్రకారం.
