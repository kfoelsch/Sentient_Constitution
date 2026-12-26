<!-- locale: fr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Question 1 — Que s’est-il passé ?

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont: [§3](#3-the-three-questions) (*cadre des trois questions*); [Sous-noyaux 3-A à 3-C](subcore_03.010_definition_structure.md) (*registre, vérification et traçabilité des définitions aux résultats*).
- Éléments de la Tétrade : **participation** ; **surveillance** (possibilité de contestation et voies de recours). Finalités principales : **Épanouissement** et **Continuité** (registres traçables préservant les constats distincts pour la mesure ultérieure).
- En aval:
  - [§4.2](#42-silence-is-the-default) à [§4.7](#47-forum-boundary) (*règles de la Question 1*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) à [§8](#8-handling-a-standing-record) (*types d’événements, exigences, garde et traitement*);
  - [Sous-noyau 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) à [Sous-noyau 10-D §8 mesure de Question 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); et
  - [Sous-noyau 10-F Intégration du statut](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Question 3*).

</details>

<br>

*En termes simples : la Question 1 établit un récit circonscrit et contestable des faits. Elle identifie sujet, événement ou schéma, période, faits vérifiés et état du registre avant toute note ou conséquence. Aide et violations vérifiées utilisent des Registres distincts pour que l’une n’efface pas l’autre. Ce ne sont ni scores de popularité ni étiquettes vagues.*

Un **Registre de statut** est le registre circonscrit utilisé pour un sujet, une portée fonctionnelle, une période, un état d’examen et un contexte de décision précis. Avant la mesure, il doit établir :

- **Sujet et temps :**
  - qui ou quoi le Registre concerne ;
  - s’il concerne un événement circonscrit ou un schéma défini ;
  - quand et où la conduite et les effets ont eu lieu ;
- **Faits et état :**
  - quels faits sont vérifiés ou restent contestés ;
  - quelles preuves, attribution et voie de contestation étayent les constats ; et
  - l’état actuel d’examen, correction et remplacement du Registre.

Le schéma suit un événement pour voir s’il déclenche un Registre et ce que celui-ci contient ; les sous-sections énoncent chaque règle. La branche « non » part à droite du chemin principal.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Événement<br/><br/>Un événement circonscrit ou schéma défini<br/>de conduite répétée"])
    D{"§4.3, §4.5, §6<br/>Déclencheur vérifié ?"}
    O["§7 Ouvrir le registre<br/><br/>L’autorité nommée approuve.<br/>Un gardien distinct inscrit.<br/>§4.2 Le sujet est informé"]
    C["§4 Ce qu’indique chaque registre<br/><br/>Sujet, portée et période<br/>Un événement ou schéma défini<br/>Faits vérifiés et contestés<br/>Preuves, attribution et recours<br/>État d’examen, correction et remplacement"]
    subgraph K["§4.1 Deux types de registre, jamais fusionnés en score net"]
        Con["§4.1 Registre de contribution<br/><br/>Aide vérifiée<br/>Sous-noyau 10-D §4.2 Mesurée sur l’axe Contribution"]
        Vio["§4.1 Registre de violation<br/><br/>Préjudice vérifié, y compris défauts de responsabilité<br/>Sous-noyau 10-D §4.2 Mesuré sur l’axe Violation"]
        Con ~~~ Vio
    end
    L["§4.4 Registres liés<br/><br/>Un sujet peut avoir plusieurs registres au fil du temps.<br/>Ils se renvoient sans se compenser"]
    X[["Sous-noyau 10-F — Question 3<br/><br/>Hors de ce fichier<br/><br/>Les conséquences découlent des registres<br/>sans jamais les réécrire"]]
    N["§4.3 Ne déclenchent pas<br/><br/>Accusation, popularité<br/>ou dissidence protégée"]
    S(["§4.2 Le silence est la règle par défaut<br/><br/>Aucun registre. C’est l’état ordinaire<br/>et ne dit rien de personne"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Oui| O
    D -->|Non| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — toute conséquence<br/>doit renvoyer à un registre"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

