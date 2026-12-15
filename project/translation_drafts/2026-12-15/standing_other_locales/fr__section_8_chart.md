<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["Utiliser le tableau 2 après les trois étapes seulement"]
        direction LR
        P1["Question 1 : confirmer les faits"]
        P2["§3–§5, §6.2 Question 2 : mesurer le bénéfice ou la perte<br/>vérifiés"]
        P3["§7 Sources constitutionnelles : identifier les sources<br/>requises"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensions : profondeur, étendue des êtres sensibles,<br/>vulnérabilité, durée, durabilité ou irréversibilité,<br/>portée et criticité constitutionnelle"]
    K["Évaluer pleinement les conséquences vérifiées par les<br/>dimensions. Blessure physique, traumatisme psychologique,<br/>coercition, privation ou danger pour la liberté, préjudice<br/>cumulatif et autres bénéfices ou pertes reconnus"]
    E["Appliquer la proportionnalité pour estimer l’impact LEQU<br/>intégré. Les dimensions façonnent l’estimation sans bonus<br/>indépendants"]
    A["Attribuer un niveau selon l’estimation intégrée avec le<br/>tableau 2. Expliquer l’effet de chaque dimension<br/>importante et pourquoi les dimensions omises ne<br/>déterminent pas"]
    M["Toute attribution doit être traçable, auditable,<br/>contestable et respecter le socle des droits. La<br/>contribution doit aussi éviter l’externalisation et être<br/>conforme à la Constitution"]
    D["Consigner le caractère de la conduite dans des<br/>descripteurs séparément traçables. Ils peuvent régir<br/>attribution, intensité du contrôle, garanties, réparation<br/>ou désignation du chapitre Treize"]
    G["Ne pas changer le niveau pour seul motif de devoir,<br/>négligence, intention, dissimulation, répétition,<br/>aggravation, coercition, violence, danger pour la liberté,<br/>corrigibilité ou conséquence préférée. Ne pas déduire le<br/>caractère de l’ampleur ni le substituer à l’ampleur<br/>vérifiée"]
    Q{"Les conséquences vérifiées changent-elles l’impact LEQU<br/>intégré ?"}
    Y(["Le niveau change seulement selon la variation de l’estimation"])
    N(["Le caractère ne change pas le niveau"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Oui| Y
    Q -->|Non| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```
