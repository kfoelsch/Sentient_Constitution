<!-- locale: fr -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article II-E : Gestion des données et dépendance du réseau
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Amont : Principes : Chapitre Deux
  - [§4 Sécurité](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Principes de base des compromis](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), et
  - [Sous-core 8-B §4 Évaluation de la certification de l'ensemble du système](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) à
  - [Sous-core 8-B §6 Évaluations des droits d'étage et des domaines](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Lire avec : [Article XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Droits de portabilité*).
- Lire avec : **[Sous-core 4-A — Types de données](subcore_04.010_data_types.md#subcore-4-a-data-types)**, en particulier [Sous-core 4-B §7.2, collecte essentielle à la continuité et exportabilité](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); le registre des types de données du système est tenu selon [CS-4.305 §8 Gouvernance du registre des types de données du système](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Lire avec : **CJS-3.130 §17** (*termes d'interopérabilité, de portabilité et d'intégrité de sortie*) et **CJS-3.130 §18** (*termes de conservation des données et d'intégrité du cycle de vie*).
- Lire avec : [Article IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Droits sur les données expérientielles et dérivées*) — propriété des données et parts d'autres sensibles dans les mêmes données.
- À lire avec : **Article XVIII** (*Audit, transparence et vérification indépendante*) et [Préservation des preuves](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — enregistrements que la suppression ne doit pas détruire.
- Lire avec : **Article XXXIII-A** (*Adoption progressive et plancher de droits Continuité*) ([préservation plutôt que suppression pour d'éventuels sensibles](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Définitions (O · M · A · C)</span></strong></summary>

- [Dépendance](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Matérialité](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Nécessité](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Confidentialité (informative)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Consentement](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*En termes simples : tout produit qui collecte des données vous concernant doit vous indiquer ce qu'il collecte, pourquoi et comment les supprimer - et doit les supprimer lorsque vous le demandez, sauf lorsque des enregistrements doivent être conservés pour protéger autrui ou demander des comptes à quelqu'un. Lorsqu'un produit a besoin des serveurs de l'opérateur pour fonctionner, celui-ci doit le dire dès le départ et ne doit pas piéger vos données.*

Cet article définit les étapes de traitement des données produit, d'avis de collecte, de suppression et de dépendance au réseau :

- **Traitement des données :** Les opérateurs doivent classer et traiter les données selon le présent article comme l’exige le [Sous-core 4-A — Types de données](subcore_04.010_data_types.md#subcore-4-a-data-types), notamment :
  - les règles de notification et de suppression du [Sous-core 4-B §7.3, notification de collecte et suppression](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) ; et
  - les règles d’exportation essentielles à la continuité du [Sous-core 4-B §7.2, collecte essentielle à la continuité et exportabilité](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).
- **Avis de collecte de données :** Les producteurs et opérateurs de tout produit, appareil ou service qui collecte, déduit ou transmet des données sur les sensibles doivent leur informer, avant le début de la collecte et sous une forme qu'ils peuvent trouver et comprendre :
  - quelles données sont collectées ou déduites ;
  - la finalité de chaque type de données ;
  - qui le reçoit ;
  - combien de temps il est conservé ;
  - comment le voir et comment le supprimer.

  La profondeur de l'avis dépend de **l'importance relative** et de la sensibilité des données, mais aucun produit de collecte de données n'est exempté. Les données ne doivent pas être utilisées dans un but non divulgué. Une nouvelle finalité nécessite d'abord un nouvel avis et, lorsqu'un **consentement** est requis, un nouveau consentement.
- **Droit à la suppression :** Les sensibles peuvent exiger la suppression des données les concernant, y compris les données dérivées ou déduites de celles-ci. Sur demande, l'opérateur doit :
  - supprimer les données dans un délai annoncé :
    - **Plafond :** au plus tard sous **14 jours**, limite externe du niveau B dans le [Chapitre Seize §5, résolution en temps utile, niveaux de matérialité et discipline contre les retards](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Classification de l’urgence et échelle temporelle*), quelle que soit la classe de l’opérateur ou du système. Ce délai est un plafond, pas un objectif ;
    - **Plus vite si le préjudice continue :** lorsque l’existence même des données cause un préjudice dans une affaire de niveau A ou B, l’objectif de réception du niveau correspondant s’applique ;
    - **Conservations :** si une mesure légale de conservation couvre les données, ou si elles concernent une affaire encore ouverte, le délai de suppression est suspendu et reprend là où il en était à la fin de la mesure ou à la clôture de l’affaire. L’opérateur doit informer le demandeur de la suspension et de sa raison dans le délai de réception du niveau correspondant.
  - transmettre la demande à toutes les personnes avec lesquelles elle a partagé les données ; et
  - confirmez ce qui a été supprimé.

  La suppression doit être réelle : masquer, signaler ou suspendre des données tout en les gardant utilisables ne constitue pas une suppression. Lorsque la suppression complète n’est pas techniquement réalisable, les données doivent être anonymisées de manière irréversible.

  Un opérateur peut conserver des données uniquement lorsque la **nécessité** l'exige pour l'une des raisons suivantes :
  - préservation des preuves, audit ou détention légale en vertu de l'**Article XVIII** (*Audit, transparence et vérification indépendante*) et [Conservation des preuves](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) ;
  - les droits d'un autre sensible sur les mêmes données en vertu de l'**Article IX-B** (*Droits sur les données expérientielles et dérivées*) ;
  - les documents officiels que cette Constitution exige d'être conservés, tels que les [Documents de la Loi](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), les [Documents permanents](definitions/subcore_03.accountability_standing.md#defa312-standing-record) et les documents nécessaires à l'[Intégrité de l'attribution](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) ;
  - obligations de préservation en vertu de l'**article XXXIII-A** (*Adoption progressive et plancher des droits Continuité*) lorsqu'un indicateur de sensibilité crédible figure dans le dossier ; ou
  - fonctionnalité du produit que le sensible souhaite toujours, conservée uniquement avec son **consentement** continu. Une demande de suppression retire ce consentement pour les données qu'elle couvre.

  Les données conservées doivent être limitées à ce dont cette raison a besoin et utilisées à aucune autre fin. Le sensible doit être informé de ce qui a été conservé, pourquoi et pendant combien de temps, et peut contester la décision en vertu de l'**Article XVII-A** (*Base de référence en matière de fiabilité et de fiabilité*).
- **Dépendance au réseau :** Pour les produits dont l'utilisation principale légale dépend de services réseau contrôlés par l'opérateur, les opérateurs doivent divulguer tous les éléments suivants avant tout engagement matériellement contraignant. Le périmètre requis est proportionné à l'**importance relative** et à la dépendance :
  - ce qui nécessite un accès continu de l'opérateur ;
  - ce qui se dégrade ou échoue si le service prend fin ;
  - où se trouvent les données ;
  - quelle portabilité existe ;
  - – quelles mesures Continuité sont en place.

  ne doivent pas collecter ou conserver les données sensibles critiques Continuité dans des formulaires qui ne peuvent pas être exportés, migrés ou transférés via les chemins d'exportation et Continuité divulgués. L'exception concerne les cas où la **nécessité** requiert la confidentialité, la sécurité ou la non-divulgation légale. Dans ce cas, la limitation, sa portée et toute voie d'exportation de substitution légale doivent être divulguées avant l'engagement.

