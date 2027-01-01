<!-- locale: fr -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Classification comme responsable de la gestion

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- En amont:
  - **Rédaction et rôles:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Contrat de définition à deux niveaux (abstraction contraignante et détail du responsable)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*Préface de définition des rôles*);
    - [Responsable de système critique](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Rôle de gestion responsable](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Classes:**
    - [Sous-noyau 8-A §6 Types de dépendance](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Sous-noyau 8-A §4 Détermination de la classe du système](subcore_08.010_system_classification.md#4-finding-the-system-class).
- En aval: [§7 Niveaux de criticité de gestion responsable](#7-stewardship-criticality-levels); [CS-19.305 §13 Rapport aux classes de systèmes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- À lire avec:
  - [Sous-noyau 8-A §3.3 Délais de survie](subcore_08.010_system_classification.md#33-survival-timeframes), [Sous-noyau 8-G §9.1 Défaillance et résilience](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), et [Continuité](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*intégrité et divulgation des dépendances*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Niveaux de gestion des systèmes critiques*).

</details>

<br>

*En termes simples : le statut de responsable suit la classe du système que vous exploitez, restaurez ou contrôlez réellement. La classe A ou B, ou une dépendance Dep-A ou Dep-B de l’une d’elles, fait de vous un Responsable de système critique. La classe C ne compte que si vous êtes devenu un point de blocage. Les quatre tests ci-dessous établissent cette relation sans constituer un second classement.*

Le rôle de [Responsable de système critique](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) détermine qui est responsable. Cette section ajoute les tests au niveau des systèmes qui précisent ce rôle. [§7 Niveaux de criticité de gestion responsable](#7-stewardship-criticality-levels) fixe l’exigence des obligations.

Les tests utilisent le [Registre de classification du système](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) du système concerné, sa **classe d’impact** ([Sous-noyau 8-A §4 Détermination de la classe du système](subcore_08.010_system_classification.md#4-finding-the-system-class)) et ses **types de dépendance** ([Sous-noyau 8-A §6 Types de dépendance](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). Ils ne créent pas une échelle distincte de classes de systèmes. Les règles de propriété et de chaîne figurent dans [CS-19.305 §13 Rapport aux classes de systèmes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

Une organisation est un **Responsable de système critique** si l’une des conditions suivantes est vraie :

- **Elle assure la gestion d’un système de classe A ou B :** cela signifie l’exploiter, le gouverner, le restaurer ou détenir une autorité matérielle sur lui.
- **Elle gère une dépendance Dep-A ou Dep-B d’un système de classe A ou B :** cela comprend un composant concentré, une couche d’infrastructure ou une voie de restauration sans laquelle ces systèmes ne peuvent fonctionner, être restaurés ou gouvernés. Voir [Sous-noyau 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) et [Sous-noyau 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **Elle gère un système ou une dépendance de classe C et satisfait au moins un indicateur de relation :** c’est le cas de la « classe C conditionnelle ».
  - **Points de blocage :** l’organisation est généralement un point de blocage pour les dépendants de classe A ou B, ou pour une coordination de classe C que les sentients ne peuvent remplacer dans le délai requis.
  - **Préjudice comparable :** cela s’applique aussi lorsque la défaillance ou le retrait de l’organisation nuirait aux dépendants autant qu’une défaillance de classe B, au point qu’ils ne pourraient maintenir la fonction essentielle même en mode dégradé.

Autres règles qui en découlent :

- Un opérateur de classe C ne satisfaisant aucun indicateur reste soumis aux obligations ordinaires de sa classe dans [Sous-noyau 8-G Duties Obligations par classe de système](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class), sans les obligations supplémentaires de **CS-19.305** (*Gestion responsable des systèmes critiques*).
- Si une couche de classe C est devenue indispensable à une fonction de classe A ou B, reclasser le système selon [Sous-noyau 8-A §5.2 Classe B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) et appliquer la présomption de classe A ou B.
- Les classes L et P ne font pas à elles seules d’une organisation un responsable.

**Indicateurs de relation.** Un seul suffit à établir la relation de classe A/B ou de classe C conditionnelle. Aucun ne remplace la détermination de la classe du système :

- Elle détient un contrôle exclusif ou très concentré sur l’exploitation, la maintenance ou des composants critiques.
- Elle détient une expertise, un accès ou une autorité que personne d’autre ne peut fournir pour la continuité ou la restauration.
- Elle constitue un point de blocage dans les voies d’intervention, de contournement ou de restauration qui ne peuvent être évitées dans le délai requis.
- Sa défaillance créerait un risque systémique comparable à une défaillance partielle de la classe concernée.

**Pas tout fournisseur.** Un fournisseur de [Sous-noyau 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) ou [Sous-noyau 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency), ou tout autre contributeur limité et remplaçable, ne devient pas responsable du seul fait de figurer dans une chaîne de dépendance A/B.
