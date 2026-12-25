<!-- locale: fr -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Séquence de certification

```mermaid
flowchart TB
  subgraph Inst["Institution (peut se constituer et fonctionner sans certification)"]
    direction TB
    I1["1. Classer l’institution<br/>et dresser la liste de ses systèmes"]
    I2["2. Évaluer le risque et<br/>planifier les mesures de protection"]
    I3["3. Fonctionner dans les limites certifiées<br/>et signaler les changements matériels"]
  end
  subgraph Con["Forums constitutionnels et supervision"]
    direction TB
    C1["A. Vérifier la classe et<br/>l’évaluation indépendante du risque"]
    C2["B. Évaluer les exigences et<br/>vérifier la divulgation du risque"]
    C3["C. Examen indépendant du forum<br/>et objections des parties prenantes"]
    C4["D. Consigner le résultat et publier<br/>le Registre de certification institutionnelle"]
    C5["E. Examiner la nouvelle autorité<br/>ou les changements matériels"]
    C6["F. Rouvrir la certification du système<br/>concerné si nécessaire"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Portée certifiée| I3 --> C5 --> C6
  C4 -.->|Non certifié :<br/>corriger et soumettre à nouveau| I2
  C6 -.->|Rouvrir l’examen| I2
```

Le statut de l’institution, la portée de toute autorité certifiée et l’interaction avec la certification des systèmes suivent les règles propres aux résultats. Ce chapitre ne fait pas de la certification institutionnelle une condition préalable à la constitution ou à la poursuite du fonctionnement.
