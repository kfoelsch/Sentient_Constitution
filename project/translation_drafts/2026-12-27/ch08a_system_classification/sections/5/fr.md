<!-- locale: fr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Tests des classes de système

<details>
<summary><strong><span style="color: #2563eb;">Références</span></strong></summary>

- **Orientation thématique :**
  - [§3](#3-how-to-classify-a-system) (*Comment classer un système*).
  - [§6](#6-dependency-types-dep-ap) (*Types de dépendance* — coïncident souvent avec la classe du système).
  - [§3.3 Délais de survie](#33-survival-timeframes), [Sous-noyau 8-G §9.1 Défaillance et résilience](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), et [Sous-noyau 8-G §9.2 Continuité](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Gouvernance, divulgation et contestation de la classification*).
- **À lire avec :**
  - **Termes de mise en œuvre :**
    - **Compréhensibilité et divulgation :**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Gestion responsable de la compréhensibilité et de la complexité*); **Article XX** (*Gestion responsable de la compréhensibilité et de la complexité*);
      - **CJS-3.120 §8** (*Participation : termes de compréhensibilité et d’accessibilité cognitive*)–
      - **CJS-3.120 §10** (*Participation : termes de suffisance de divulgation et d’observabilité*),
    - **Vérification (Classe C) :** **CJS-3.110 §5** (*Contrôle : termes de vérification indépendante et d’intégrité des affirmations*);
    - **Continuité :**
      - **CJS-3.130 §16** (*Continuité : termes d’intégrité et de divulgation des dépendances*),
      - **CJS-3.130 §19** (*Continuité : termes de dégradation maîtrisée et d’intégrité des modes de défaillance*),
      - **CJS-3.130 §21** (*Continuité : termes de robustesse face aux adversaires et de résistance aux abus*).
  - [CS-19.305 §11 Gouvernance intégrée des risques (Classe A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*honnêteté substantielle du dossier de classification*).
  - [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Défaillance en cascade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 « systémique » local](#cs-local-systemic-classification-language).

</details>

<br>

*En termes simples : voici le test complet de chaque classe de système, de A à P. Le tableau comparatif de la section précédente en est la version courte.*

Cette section détermine seulement la classe applicable. Les tableaux suivants indiquent la suite pour chaque classe, de A à P :

- [§6 Types de dépendance (Dep-A–P)](#6-dependency-types-dep-ap) : le second résultat à consigner avec la classe du système
- [Sous-noyau 8-G Devoirs par classe de système](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) : les devoirs qu’une Partie opératrice doit remplir pour un système de chaque classe, et leur degré de rigueur
- [§8 Reclassement](#8-reclassification) : quand tester à nouveau un système et comment il passe à une classe supérieure
