<!-- locale: te -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 వివాదాల క్రమం

<a id="dispute-sequencing"></a>
ఇప్పటికే అధికారం పొందిన వ్యవస్థ, సంస్థ లేదా నిర్ణయ పరిధిలో సాధారణ వివాదం రెండు దశల్లో సాగుతుంది.

- ముందుగా సవాలు, తగిన ప్రక్రియకు ప్రకటిత [వ్యవస్థలో భాగస్వాముల భాగస్వామ్యం](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) మార్గాన్ని ఉపయోగిస్తుంది.
- కింది పరిస్థితుల్లో **4వ విభాగం** ప్రకారం ప్రధాన అంశానికి తగిన వేదికకు ఈ అధ్యాయం విషయాన్ని పంపుతుంది.
  - ఫలితం ఇంకా వివాదంలో ఉంది;
  - మార్గం లేదు;
  - అది స్వాధీనమైంది; లేదా
  - అవసరమైన పరిహారాన్ని చట్టబద్ధంగా ఇవ్వలేదు.

మూడు నియమాలు ఈ క్రమం ఆలస్య సాధనంగా మారకుండా చూస్తాయి.

- **సమగ్రత**, **సాంకేతిక వేదిక రంగాలు**, **పర్యావరణం**, **రాజ్యాంగ** వేదికలు తమ రంగం ప్రధాన అంశమైనప్పుడు సాధారణంగా నాయకత్వం వహిస్తాయి. ఇదే సాధారణ క్రమం.
- అసంపూర్ణ అంతర్గత ప్రక్రియ, "వినియోగం ముగిసింది" అనే గుర్తు లేదా అంతర్గత సమీక్ష అసంపూర్తి అన్న వాదన ఈ నాయకత్వాలను ఆలస్యం చేయకూడదు, గుణదోష నిర్ణయాన్ని తొలగించకూడదు, **XXX-C అధికరణం** (*సకాల పరిష్కారం, ఆలస్య నిరోధ కనీస ప్రమాణం*) గడువులను ఖర్చు చేయకూడదు.
- నిరీక్షణ హక్కులు, సాక్ష్యాలు, స్వాతంత్ర్యం లేదా నష్టాన్ని పునరుద్ధరించే ఆచరణాత్మక మార్గాన్ని గణనీయంగా ప్రమాదంలో పడేస్తే ప్రత్యక్ష ప్రాప్యత తెరిచి ఉంటుంది.

```mermaid
flowchart TB
  dispute[ఇప్పటికే అనుమతించిన వ్యవస్థలో సాధారణ వివాదం]
  challengePath[["ప్రచురిత భాగస్వాముల వ్యవస్థ భాగస్వామ్య సవాలు మార్గం<br/><br/>ఈ అధ్యాయం వెలుపల"]]
  stillOpen["ఇంకా వివాదంలో, లేనిది, స్వాధీనమైనది లేదా ఉపశమనం ఇవ్వలేనిది"]
  route[15వ అధ్యాయం ప్రధాన ప్రయోజనం ప్రకారం పంపుతుంది]
  lead["ప్రధాన కుటుంబం: సచేతన, సాంకేతిక, సంస్థాగత, పర్యావరణ, సమగ్రత లేదా రాజ్యాంగ"]
  direct["ఆలస్యం హక్కులు, ఆధారాలు, స్వాతంత్ర్యం లేదా పునరుద్ధరణకు ముప్పైతే ప్రత్యక్ష ప్రవేశం"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
