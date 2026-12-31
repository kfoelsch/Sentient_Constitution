<!-- locale: fr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. Garde du registre et autorité d’ouverture

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont :
  - **Principes :**
    - [Chapitre Six §3 Exigence constitutionnelle des quatre sièges](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*exigence de principe appliquée aux Registres, impossible à restreindre ici*) ;
    - [Chapitre Deux §19.3 Détection et examen pluriels](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3) ;
  - **Ce fichier :**
    - [§4.2](#42-silence-is-the-default) (*déclencheur vérifié ; notification du sujet*) ;
    - [§6.1](#61-minimum-record-contents) (*contenu minimal*) ;
    - [§6.4](#64-versioning) (*versions*) ;
    - [§4.7](#47-forum-boundary) (*les forums peuvent ouvrir, actualiser, corriger ou écarter*) ;
  - **Définitions et preuves :**
    - [Sous-noyaux 3-A à 3-C](subcore_03.010_definition_structure.md) (*registre, vérification et traçabilité*) ;
    - [Préservation des preuves](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*chaîne de garde des preuves*).
- Éléments de la Tétrade : **responsabilité** (un acteur nommé répond de chaque entrée) ; **surveillance** (nul ne vérifie sa propre demande). Finalités : **Épanouissement** et **Continuité**.
- Lire avec :
  - **Chartes des systèmes et institutions :**
    - [*Charte de Système*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) et
    - [*Charte institutionnelle*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*documents de portée publiés dont la carte des rôles nomme l’autorité et le gardien*) ;
    - [Chapitre Cinq §6 Carte des rôles de la Charte et garde des Registres](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6) ;
    - **CI-6.205 §6** (*Contenu, examen et modèle de formation des Chartes*) — champ de garde des Registres.
  - **Sièges et cartes des rôles :**
    - [Sous-noyau 6-A — **Sous-noyau 6-A §3** *Placement des sièges et séparation fonctionnelle*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*placement requis sur la carte des rôles ; séparation des devoirs*) ;
    - **CI-6.205 §2** (*Séparation fonctionnelle et placement institutionnel*) ;
    - **CI-6.205 §3** (*chaîne d’autorité et contrôles de délégation*) ;
    - [Sous-noyau 6-A §7 Catalogue des sièges — archétypes de rôles et limites opérationnelles](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — les quatre sièges du registre comme types 1–4, avec règle du mauvais siège.
  - **Enquête et secours :**
    - [Sous-noyau 6-A §9 Aucune auto-enquête](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) et
    - **CF-15.435 §9** (*Registres, renvois et voies de secours*) pour transmettre les constats vérifiés ;
    - [Sous-noyau 15-A — §6 Limites de compétence initiale par défaut](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*secours contre l’auto-jugement*) ;
  - **Intendance :**
    - [CS-19.305 §10 Action attribuable inspectable](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*qui a autorisé ; le journal n’est pas le Registre de statut*) ;
    - [Chapitre Deux §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*arrêter, refuser, documenter, transmettre*).
- En aval : [§8](#8-handling-a-standing-record) (*travail des titulaires une fois la garde réglée*) ; [Sous-noyau 10-D §3 Question 2 mesure seulement les Registres inscrits selon cette section et §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) ; [Sous-noyau 10-F Intégration du statut](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*effets de Question 3 traçables à un registre attribué*).

</details>

<br>

*En termes simples : cette section applique aux Registres la règle des quatre sièges de [Chapitre Six §3 Exigence constitutionnelle des quatre sièges](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement). Demander, vérifier, inscrire et garder, puis entendre une contestation sont des fonctions distinctes. Le bureau qui vérifie n’inscrit jamais et n’entend pas la contestation ([§7.1 Séparation des devoirs](#71-separation-of-duties)). La Charte du système ou institutionnelle nomme chacun via la carte des rôles de [Chapitre Cinq §6 Carte des rôles de la Charte et garde des Registres](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody). La section précise l’exclusion du sujet ([§7.4 Pas d’autogarde](#74-no-self-custody)), les cas d’opérateurs et parties prenantes ([§7.5 Deux types de Registre selon le sujet](#75-two-kinds-of-standing-record-by-subject)), du gardien en conflit sur un seul Registre ([§7.6 Gardien en conflit sur un seul Registre](#76-conflicted-custodian-on-a-single-standing-record)), de siège non nommé ([§7.7 Quand une Charte ne nomme pas un siège](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) ou sans Charte applicable ([§7.8 Solution sans Charte applicable au Registre](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)), l’adaptation aux petits travaux informels ([§7.9 Registres informels et de petite portée](#79-informal-and-small-scope-records)) et les tests des titulaires ([§7.10 Qui peut tenir un siège de Registre](#710-who-may-hold-a-standing-record-seat)). [§8 Traitement d’un Registre](#8-handling-a-standing-record) indique leur travail après la garde.*

