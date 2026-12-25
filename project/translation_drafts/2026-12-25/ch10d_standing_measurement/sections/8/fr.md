<!-- locale: fr -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. Échelle LEQU proportionnelle unifiée — Axes de contribution et de violation

<details>
<summary><strong><span style="color: #2563eb;">Guide de lecture (non opératoire) — progression par cinq</span></strong></summary>

> L’échelle suit une progression par cinq ancrée à `s` = 7 = une LEQU. Pour chaque axe, la magnitude minimale du niveau `s` est `5^(s−7)` LEQU pour les niveaux 2 à 9. Le niveau 1 commence à zéro. La mise en œuvre adoptée peut publier les seuils numériques et des exemples d’étalonnage. Le niveau 1 comprend une référence constitutionnelle vérifiée sur l’axe de contribution et une perte vérifiée sous le premier seuil positif sur l’axe de violation. L’absence de contribution ou de violation ne constitue pas en soi un registre `s` = 1.
>
> **Repère lisible.** Avec une vie humaine de 80 ans comme exemple d’étalonnage, lire la colonne centrale vers le haut comme bénéfice équivalant à une vie entière, temps utilisable ou ressources et capacité conformes aux droits ajoutés. La lire vers le bas comme perte, privation, gaspillage ou fermeture de possibilités équivalents. La quantité de ressources seule ne compte pas. Le résultat constitutionnel produit ou empêché est déterminant.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont: [§6 Grammaire des créneaux et mise à l’échelle commune](#6-slot-grammar-and-shared-scaling).
- Lire avec: [§7 Données constitutionnelles pour l’attribution d’axe](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*En termes simples, le **Tableau 2** place contribution et violation vérifiées sur la même échelle d’impact proportionnel. Les niveaux supérieurs indiquent un bénéfice ou une perte constitutionnels intégrés plus grands. Registres et axes restent distincts. L’échelle compare les magnitudes, sans mesurer la valeur morale ni permettre à l’aide d’annuler le préjudice.*

Le schéma suit une attribution du début à la fin. Il montre l’ordre des étapes, différent de celui de la liste ci-dessous qui énonce chaque règle.

```mermaid
flowchart TB
    subgraph PRE["Utiliser le Tableau 2 après ces trois étapes seulement"]
        direction LR
        P1["Question 1<br/><br/>Confirme les faits"]
        P2["§3–§5, §6.2 Question 2<br/><br/>Mesure le bénéfice ou la perte vérifiés"]
        P3["§7 Sources constitutionnelles<br/><br/>Sources requises identifiées"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensions d’échelle<br/><br/>Profondeur, portée sur les êtres sensibles,<br/>vulnérabilité, durée,<br/>durabilité ou irréversibilité,<br/>portée et importance constitutionnelle"]
    K["Conséquences vérifiées<br/><br/>Évaluées pleinement selon les dimensions d’échelle<br/>Blessure physique, traumatisme psychologique, coercition, privation ou danger pour la liberté, préjudice cumulatif et autres bénéfices ou pertes reconnus"]
    E["Appliquer la Proportionnalité<br/><br/>Estimer l’impact LEQU intégré<br/>Les dimensions guident l’estimation sans bonus indépendants"]
    A["Attribuer un niveau<br/><br/>Selon l’estimation intégrée et le Tableau 2<br/>Expliquer l’effet de chaque dimension pertinente et pourquoi les autres n’ont pas déterminé le résultat"]
    M["Toute attribution doit satisfaire<br/><br/>Traçabilité, auditabilité, contestabilité et socle des droits applicable<br/>Une contribution exige aussi non-externalisation et alignement constitutionnel"]
    D["Consigner le caractère de conduite<br/><br/>Comme descripteurs traçables séparément<br/>Ils peuvent déterminer attribution, intensité du contrôle, garanties, réparation ou désignation du Chapitre Treize"]
    G["Ne pas monter ni descendre le niveau<br/><br/>Au seul motif de devoir, négligence, intention, dissimulation, répétition, aggravation, coercition, violence, danger pour la liberté, correction possible ou conséquence préférée<br/>Ne pas déduire le caractère de la magnitude ni le substituer à la magnitude vérifiée"]
    Q{"Les conséquences vérifiées changent-elles l’impact LEQU intégré ?"}
    Y(["Le niveau ne bouge que selon la nouvelle estimation"])
    N(["Le caractère de conduite ne change pas le niveau"])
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

Appliquez la **proportionnalité** afin d’estimer l’impact LEQU intégré selon la profondeur, la portée sentiente, la vulnérabilité, la durée, la durabilité ou l’irréversibilité, l’étendue et la criticité constitutionnelle. Ces dimensions façonnent l’estimation LEQU ; elles ne donnent pas chacune droit à un bonus indépendant de position.

- **Ordre et niveau :**
  - Utiliser le **Tableau 2** après que la Question 1 a confirmé les faits, que la Question 2 a mesuré le bénéfice ou la perte vérifiés, que les **sections 3–5 et 6.2** ont été appliquées et que les sources requises par la **section 7** ont été identifiées.
  - Attribuez une position à partir de l’estimation LEQU intégrée.
    - Expliquez comment chaque dimension matérielle de mise à l’échelle a influé sur l’estimation et pourquoi les dimensions omises ne l’ont pas déterminée.
    - Toute attribution doit satisfaire aux exigences suivantes :
      - traçabilité ;
      - auditabilité ;
      - contestabilité ; et
      - Plancher des droits applicable.
    - Une contribution doit aussi respecter la non-externalisation et l’alignement constitutionnel.
- **Caractère et conséquences :**
  - Consigner les faits relatifs au caractère de conduite comme descripteurs traçables séparément, jamais comme changements de niveau. La règle figure dans [§4.2.2 Consignation de la manière dont un préjudice est causé](#422-how-the-way-a-harm-was-caused-is-recorded).
  - Évaluez intégralement les conséquences vérifiées de l’action ou de la conduite au regard des dimensions matérielles de mise à l’échelle, y compris :
    - **Corps et esprit :**
      - les atteintes physiques ;
      - les traumatismes psychologiques ;
    - **Coercition et liberté :**
      - les effets coercitifs ;
      - la privation de liberté ou le danger qui la menace ;
    - **Cumulatif et autres :**
      - les préjudices cumulatifs ; et
      - tout autre bénéfice ou perte reconnu par la Constitution.
  - Ne pas déduire le caractère de la conduite de l’ampleur ni substituer ce caractère à l’ampleur vérifiée.

Le **Tableau 2** énumère les neuf niveaux dans l’ordre. Chaque ligne indique le numéro `s`, le bénéfice ajouté ou la perte imposée atteignant ce niveau (avec une vie humaine de 80 ans comme exemple d’étalonnage), et le nom sur chaque axe. Les seuils sont communs, mais les noms restent distincts. Les niveaux de contribution et de violation sont des registres différents et ne se compensent jamais.

| `s` | Étalonnage sur 80 ans de vie humaine — bénéfice ajouté / perte imposée | Axe de contribution | Axe de violation |
| ---: | --- | --- | --- |
| 1 | Moins d’environ **9 jours** | **Contribution de base mineure** — respect vérifié du seuil constitutionnel pour le périmètre évalué ; toute amélioration mesurable reste sous `s` = 2. | **Impact constitutionnel mineur** — perte ou altération opérationnelle vérifiée sous `s` = 2, y compris un défaut formel sans préjudice substantiel démontré. |
| 2 | Environ **9–47 jours** | **Contribution de base limitée** — performance fiable et circonscrite au-dessus du seuil minimal à ce niveau d’impact. | **Impact constitutionnel limité** — perte vérifiée et circonscrite à ce niveau d’impact. |
| 3 | Environ **47 jours à 8 mois** | **Contribution positive substantielle** — bénéfice démontrable dépassant la référence à ce niveau d’impact. | **Impact constitutionnel substantiel** — perte substantielle vérifiée à ce niveau d’impact. |
| 4 | Environ **8 mois à 3,2 ans** | **Contribution positive importante** — bénéfice vérifié plus profond, durable, répété, adapté à la vulnérabilité ou plus étendu. | **Impact constitutionnel important** — perte constitutionnelle importante vérifiée. |
| 5 | Environ **3,2–16 ans** | **Contribution sérieuse à l’administration responsable** — administration responsable durable, coordination, maintenance, réparation ou bénéfice soutenu comparable. | **Impact constitutionnel sérieux** — perte constitutionnelle sérieuse vérifiée. |
| 6 | Environ **16–80 ans** | **Contribution majeure à l’administration responsable** — bénéfice majeur vérifié approchant un LEQU. | **Impact constitutionnel majeur** — perte majeure vérifiée approchant un LEQU. |
| 7 | Environ **1–5 vies** (**80–400 ans**) | **Champion reconnu** — au moins un LEQU de bénéfice vérifié et conforme à la Constitution. | **Impact constitutionnel grave** — au moins un LEQU de perte constitutionnelle vérifiée. |
| 8 | Environ **5–25 vies** (**400–2 000 ans**) | **Champion distingué** — bénéfice vérifié dépassant matériellement `s` = 7. | **Impact constitutionnel très grave** — perte vérifiée dépassant matériellement `s` = 7. |
| 9 | Au moins **25 vies** (**2 000 ans et plus**) | **Champion exemplaire** — bénéfice vérifié dépassant matériellement `s` = 8. | **Impact constitutionnel catastrophique** — perte vérifiée dépassant matériellement `s` = 8. |

<details>
<summary><strong><span style="color: #2563eb;">Note d’interopérabilité de mise en œuvre</span></strong></summary>

> Cet outil contient des éléments d’interopérabilité destinés à la mise en œuvre. Il soutient les catégories opératoires du fichier sans créer de système parallèle.

Les champs lisibles par machine pour l’affichage des positions (`sub_tier`, `sub_tier_display` et les champs d’affichage associés) sont définis dans [CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md) et [ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json). La carte des quatre bandes utilisée dans la mise en œuvre demeure une aide à l’interopérabilité et n’ajoute pas de colonne de bande principale au **Tableau 2** opérationnel.

Une méthode de référence et des attributions détaillées, notamment pour les êtres sensibles pondérés, les points de sauvegarde et sans mortalité fixe, figurent dans [LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md). Ces calculs ne remplacent pas les seuils et la règle proportionnelle de la **section 8**, n’attribuent pas de registre actif et ne décident pas qui compte.

La mise en œuvre adoptée peut publier des estimations LEQU et des libellés indexés. Ces aides ne doivent pas remplacer les seuils et la règle proportionnelle de la **section 8** ni les garanties de désignation du Chapitre Quatorze, sauf modification d’un **document conforme**.

</details>
