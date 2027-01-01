<!-- locale: fr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. Objet, rôle et portée

<details>
<summary><strong><span style="color: #2563eb;">Références</span></strong></summary>

- En amont : [Chapitre Huit Certification de l’alignement des systèmes](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [Évaluation de certification de l’alignement du système du Sous-noyau 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- À lire avec :
  - [Risque](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [Impact matériel](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [Dépendance](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); et
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Mécanisme de classification des systèmes*).

</details>

<br>

*En termes simples : ce fichier indique l’importance des enjeux d’un système. Chaque système reçoit une classe d’impact et un type de dépendance selon ses effets réels, et cette classe détermine le contrôle, les devoirs et les soins de gestion requis dans toute la Constitution.*

**Objet :** Le Sous-noyau 8-A établit une norme constitutionnelle unique pour classer les systèmes selon le risque, l’impact et la dépendance réels, afin que les devoirs, le contrôle et la gestion responsable soient proportionnés aux enjeux.

**Rôle :** Sa place :

- [Chapitre Huit Certification de l’alignement des systèmes](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) et [Sous-noyau 8-B — Certification de l’alignement du système — Évaluation](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) appliquent la classification des systèmes à la certification et à l’examen.
- [Chapitre Trois Définitions fondamentales](core_03.000_definitions_home.md#chapter-three-foundational-definitions) contient les définitions canoniques de *Risque*, *Impact matériel*, et *Dépendance*; ce Sous-noyau définit comment classer les systèmes selon ces sens.
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Mécanisme de classification des systèmes*) définit les procédures d’enregistrement, de divulgation, d’audit et de contestation d’une classification. §9 (*Procédure légère de contestation de classification*) définit comment une contestation relative à [Matérialité propre au domaine](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) suit cette voie.
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Gestion responsable des systèmes critiques*) définit les obligations du responsable. [Sous-noyau 9-A §6 Classification comme responsable](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) détermine qui est responsable.

**Portée du Sous-noyau :** Ce Sous-noyau couvre :

- **Classification d’un système :**
  - [§3 Comment classer un système](#3-how-to-classify-a-system) définit les étapes, les limites du système, les dimensions centrales (risque, impact, dépendance et effets agrégés), les délais de survie, la criticité opérationnelle et les dynamiques temporelles et adversariales;
  - [§4 Détermination de la classe du système](#4-finding-the-system-class) définit l’ordre des tests, la règle de la classe applicable la plus élevée et la ligne de risque, et compare les cinq classes d’impact selon le risque, l’impact et la dépendance;
  - [§5 Tests des classes de système](#5-the-system-class-tests) énonce le test complet pour **Classe A**, **Classe B**, **Classe C**, **Classe L**, et **Classe P**;
  - [§6 Types de dépendance (Dep-A–P)](#6-dependency-types-dep-ap) définit les catégories normalisées de dépendance (**Dep-A** à **Dep-P**);
- **Devoirs et reclassement :**
  - [§7 Devoirs de chaque classe de système](#7-duties-for-each-system-class) renvoie aux devoirs proportionnés, que [Sous-noyau 8-G Devoirs par classe de système](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) définit;
  - [§8 Reclassement](#8-reclassification) définit quand un système est réévalué, la profondeur de l’évaluation, ce qui le fait passer à une classe supérieure et comment les personnes internes signalent le franchissement d’une ligne;
- **Contestations et exemples :**
  - [§9 Procédure légère de contestation de classification](#9-light-classification-challenge-procedure) définit comment contester une classification sans arrêter quiconque; et
  - [§10 Exemples d’application ordinaire](#10-ordinary-application-examples) montre comment les tests s’appliquent aux marchés, plateformes et autres intermédiaires.
