<!-- locale: fr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 Comparaison des classes de systèmes

*En termes simples : partez de la classe A et arrêtez-vous à la première classe dont un test est satisfait. Si aucun ne l’est, le système relève de la classe P. Lisez ensuite son test complet.*

Ce tableau résume les tests par dimension. Les tests complets de [§5 Tests des classes de système](#5-the-system-class-tests) font foi :

| Classe du système | Risque | Impact | Dépendance |
|--------------|------|--------|------------|
| **Classe A** | Au moins 25 LEQU par an, ou [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) crédible que le système pourrait provoquer seul ou que rien d’indépendant de lui ne pourrait arrêter à temps | La défaillance cause directement la perte des conditions de survie (compte uniquement avec le test de dépendance) | Aucun substitut viable dans les délais pertinents pour la survie (compte uniquement avec le test d’impact) |
| **Classe B** | Au moins 5 LEQU par an, ou une contribution substantielle à un [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) crédible qui exige aussi une autre défaillance indépendante et qu’une garantie indépendante peut arrêter à temps | La défaillance arrête la fonction essentielle des dépendants, sans causer seule la perte immédiate des conditions de survie (compte uniquement avec le test de dépendance) | Nécessaire au fonctionnement normal des dépendants, bien qu’un remplacement reste possible dans les délais pertinents pour la survie (compte uniquement avec le test d’impact) |
| **Classe C** | Au moins 1 LEQU par an, ou capacité de [Défaillance en cascade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre domaines | Façonne substantiellement la coordination entre populations ou institutions, ou a des effets substantiels touchant de nombreuses communautés | Dépendance étendue, durable et difficile à remplacer parmi de plus grandes populations, organisations ou systèmes |
| **Classe L** | Au moins 1/5 LEQU par an | Effets substantiels au-delà d’une unité privée, mais locaux et maîtrisables | Dépendance externe significative, mais limitée et remplaçable |
| **Classe P** (les trois conditions sont requises) | Moins de 1/5 LEQU par an | Les effets restent privés ou sous toute ligne de [Matérialité propre au domaine](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | Aucune dépendance externe significative |

<a id="cs-local-systemic-classification-language"></a>
**« Systémique » local (posture de classification) :** Dans ce catalogue, **« systémique »** désigne la capacité de [Défaillance en cascade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre domaines chez les dépendants, au-delà d’un simple impact massif ou répandu. Ce langage est **distinct de** deux autres notions :

- Continuité [Systémique](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) et [Matérialité systémique](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), qui expriment l’interaction et l’amplification ;
- les délais de contestation des **niveaux A/B/C/L/P** dans [Chapitre Seize §5 Résolution en temps utile, niveaux de matérialité et discipline anti-retard](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), qui ne reprennent que les lettres.
