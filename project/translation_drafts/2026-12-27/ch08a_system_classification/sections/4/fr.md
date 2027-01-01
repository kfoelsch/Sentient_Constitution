<!-- locale: fr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. Détermination de la classe du système

<details>
<summary><strong><span style="color: #2563eb;">Références</span></strong></summary>

- **Orientation thématique :**
  - [§3](#3-how-to-classify-a-system) (*Comment classer un système* — Chapitre Trois (*Définitions fondamentales*) porte les définitions ; ce Sous-noyau les applique).
  - [§6](#6-dependency-types-dep-ap) (*Types de dépendance* — axe double avec ce catalogue).
- **En aval :**
  - **Règles pour chaque classe de système :** [§5 Les tests de classe du système](#5-the-system-class-tests).
  - **Ce qui découle d’une classe de système :** [§7 Devoirs de chaque classe de système](#7-duties-for-each-system-class); [§8 Reclassification](#8-reclassification).
- **À lire avec :**
  - **Définitions :**
    - [Impact matériel](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [Matérialité](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [Gouvernance proportionnée à la classification](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Termes de mise en œuvre :**
      - [Risque](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [Dépendance](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Défaillance en cascade](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Risque existentiel](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Systémique](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [Matérialité systémique](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [Registre de classification du système](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **Sections connexes :**
    - [Chapitre Seize §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*niveaux de matérialité du forum A/B/C/L/P — correspondance alphabétique seulement*).
    - [Sous-corpus 9-A §6 Classification comme intendant](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS suit la classe d’impact et Dep-A / Dep-B ; la classe C est soumise à condition).

</details>

<br>

*En termes simples : voici l’étape 2 de la classification. Partez du résultat du risque, comparez le système à chaque classe et retenez la plus élevée qui convient.*

Cette section reprend le risque, l’impact et la dépendance évalués dans [§3 Comment classer un système](#3-how-to-classify-a-system) et détermine la **classe d’impact**: la gravité et le caractère structurel de ses effets et les devoirs partagés proportionnés qu’elle porte. Suivez cet ordre :

1. **Testez d’abord le risque :** le LEQU annuel à risque fixe la classe minimale du système ([§4.1 Ligne de risque](#41-risk-line)).
2. **Appliquez les autres tests :** commencez par la classe A ([§5.1 Classe A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) et descendez jusqu’à la classe P ([§5.5 Classe P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **Retenez la plus élevée qui convient :** si plusieurs classes peuvent convenir, la **classe applicable la plus élevée** prévaut. Utilisez-la lorsqu’un risque crédible touche l’un des éléments suivants :
   - **systèmes** critiques pour la survie
   - **infrastructure** fondamentale
   - **bien-être des êtres sensibles** à grande échelle
4. **En cas d’incertitude :** appliquez la classe plausible la plus élevée jusqu’à résolution ([CS-8.305 §1.2 Classification et risque existentiel](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
