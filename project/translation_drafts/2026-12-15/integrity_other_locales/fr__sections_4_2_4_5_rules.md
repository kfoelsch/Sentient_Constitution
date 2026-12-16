<!-- Unreviewed current-source §4.2–4.5 operative rules. SHA-256 a4b820260669457dbaafa24f265bded64b18f6fc23c0edc44cad60be2131974f.
Historical opening excerpts remain separate. Plain-language introductions, headings,
Trace, and precise source list layout require assembly and fluent review. -->

#### 4.2 Contrainte d’intégrité de portée inter-composantes

*Les quatre parties doivent être satisfaites sur le même système, dans les mêmes conditions et au même moment. Réussir chaque partie sur un périmètre différent ne suffit pas.*

Cette contrainte applique le principe anti-segmentation aux composantes. 3-A §4.1 exige leur satisfaction conjointe sur le même système, dans les mêmes conditions et le même cadre temporel.

Le désalignement des composantes est à la fois contournement et non-conformité, notamment

- Appliquer la composante ontologique à une portée plus large ou différente de celle de conformité.
- mesurer d’autres portées, conditions ou périodes que celles des composantes soutenues.
- évaluer en conditions idéales limitées tout en affirmant la conformité en pleine activité.
- démontrer les composantes à des moments, instances ou états différents.

[Anti-Segmentation Principle](../../../../core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle) · [3-A §4.1](../../../../subcore_03.010_definition_structure.md#41-core-integrity-conditions)

#### 4.3 Contrainte d’intégrité d’interaction inter-systèmes

*Un système est évalué avec ceux dont il dépend et qu’il affecte. Reporter un préjudice sur un autre système ne le fait pas disparaître.*

Évaluer le système dans le système fonctionnel plus large, avec les dépendances amont, effets aval et voies d’interaction matériellement pertinents. Les définitions s’appliquent entre systèmes en interaction lorsque celle-ci affecte matériellement les résultats régis par la définition.

- Le comportement combiné viole une définition applicable.
- les effets sont reportés sur d’autres systèmes, populations ou milieux pour préserver la conformité locale.
- les frontières excluent des interactions importantes.

#### 4.4 Contrainte d’intégrité temporelle et de continuité

*La conformité doit durer. Réussir une fois ou à une seule étape de la vie du système ne suffit pas.*

Toutes les composantes doivent être satisfaites continuellement en pleine fonctionnalité durant le cycle de vie, y compris mises à jour, versions, réentraînement, reconfiguration et changements du contexte de déploiement.

Le système est non conforme lorsque

- Montrer la conformité à un seul instant ou sous observation limitée.
- dégrader ou invalider des composantes par changement.
- fragmenter la conformité entre étapes sans jamais satisfaire toutes les composantes en pleine condition.

#### 4.5 Contrainte d’intégrité de l’incertitude et de non-exploitation

*L’incertitude n’est jamais une excuse. Si la conformité ne peut être démontrée avec certitude, le système doit prendre des précautions proportionnées au préjudice possible.*

En cas d’incertitude préserver les portées sémantique, de mesure, d’évaluation et de conformité, dans des conditions proportionnées au préjudice, à la dépendance et au risque potentiels. Ne pas utiliser l’incertitude pour affaiblir, retarder ou éviter l’application.

Le système est non conforme s’il

- Invoquer l’incertitude pour différer ou éviter l’évaluation.
- l’appliquer asymétriquement en faveur de la conformité.
- amplifier l’ambiguïté pour affaiblir la rigueur ou les résultats.
- exiger une certitude inaccessible pour reconnaître la non-conformité.

Si l’incertitude empêche une démonstration définitive pour des composantes importantes, une charge de précaution proportionnée au préjudice potentiel s’impose. Son défaut est non conforme et échoue à la charge de preuve de 3-C §7.

[3-C §7](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)
