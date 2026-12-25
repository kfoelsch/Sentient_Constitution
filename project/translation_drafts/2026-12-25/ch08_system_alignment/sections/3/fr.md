<!-- locale: fr -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Séquence de certification

```mermaid
flowchart TB
  subgraph Sys["Système et opérateur"]
    direction TB
    S1["1. Classer le système<br/>et soumettre les preuves"]
    S2["2. Évaluer le risque et<br/>prévoir les garanties"]
    S3["3. Achever la notification et<br/>les prérequis de mise en service"]
    S4["4. Exploiter, suivre<br/>et répondre aux incidents"]
  end
  subgraph Con["Forums constitutionnels et supervision"]
    direction TB
    C1["A. Vérifier la classe et<br/>l’évaluation indépendante du risque"]
    C2["B. Évaluer les domaines et<br/>vérifier la divulgation des risques"]
    C3["C. Examen indépendant du forum<br/>et objections des parties prenantes"]
    C4["D. Rendre la décision et fixer<br/>les conditions de certification"]
    C5["E. Vérifier les prérequis et<br/>publier le Registre de certification"]
    C6["F. Entendre les contestations,<br/>recertifier ou rouvrir"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Chapitre Dix : Registres de statut<br/>(données vérifiées uniquement)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Certifié| S3 --> C5 --> S4 --> C6
  C4 -.->|Non certifié :<br/>suspendre la mise en service et corriger| S2
  C6 -.->|Recertifier ou rouvrir| S2
  C5 -.->|Données vérifiées uniquement| ST
```

La décision peut être une certification complète, provisoire ou une absence de certification selon les normes applicables. Les conditions de certification requises avant la mise en service doivent être remplies et vérifiées indépendamment. La procédure du forum, les résultats et les règles de mise en service figurent au [Sous-cœur 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md).
