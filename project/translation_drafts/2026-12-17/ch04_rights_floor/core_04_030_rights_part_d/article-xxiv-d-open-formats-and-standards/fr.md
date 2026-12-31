<!-- locale: fr -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XXIV-D : Formats ouverts et normes

<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont : Principes : [Chapitre deux §15.3 Aspiration à l’ouverture](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration) (2.040 §15.3), [Chapitre deux §7 Liberté](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7) et [§11 Structure du marché](core_02.010_values_principles_continuity_aim.md#11-market-structure).
- À lire avec :
  - [Article XX](#article-xx-comprehensibility-and-complexity-stewardship) (*Compréhensibilité et gestion de la complexité*) ;
  - [Article XXIV-A](#article-xxiv-a-portability-rights) (*Droits à la portabilité*) ;
  - [Article XXIV-B](#article-xxiv-b-reciprocal-interoperability-boundaries) (*Limites réciproques d’interopérabilité*) ;
  - [Article XXIV-C](#article-xxiv-c-anti-lock-in-rule) (*Règle contre le verrouillage*) ;
  - **[Subcore 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types) (*Types de données*) et [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Types et traitement de l’information*)** ;
  - **CJS-3.130 §17** (*termes relatifs à l’interopérabilité, à la portabilité et à l’intégrité de sortie*).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Définitions (O · M · A · C)</span></strong></summary>

- [Verrouillage systémique](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [Dépendance](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Proportionnalité](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

*En termes simples : les systèmes devraient utiliser des formats, interfaces et protocoles ouverts — accessibles à tous sans permission ni frais — sauf si aucune option ouverte ne répond au besoin. Toute voie de sortie doit proposer un format ouvert lorsqu’il convient. Cette règle lie les systèmes, pas les personnes qui choisissent des formats pour leurs propres œuvres ; un format ouvert ne signifie jamais un contenu ouvert.*

Le présent Article établit le plancher relatif aux formats ouverts pour les systèmes :

- **Préférence pour l’ouverture :** Les systèmes devraient utiliser des formats, interfaces et protocoles ouverts. Cette obligation se renforce avec l’impact matériel et la dépendance.
- **Définition de l’ouverture :** Un format, une interface ou un protocole est ouvert lorsque :
  - sa spécification complète est publique ;
  - chacun peut le mettre en œuvre sans permission, frais ni redevances ; et
  - aucune partie ne peut le modifier unilatéralement, ou d’autres peuvent librement le bifurquer et le maintenir si cette partie cesse son soutien.

  Les formats documentés qui échouent à l’un de ces tests sont fermés aux fins du présent sous-article, même s’ils restent préférables aux formats non documentés.
- **Obligations par couche :**
  - **Sortie :** Les voies d’exportation et de migration prévues par l’**Article XXIV-A** (*Droits à la portabilité*) doivent proposer au moins un format ouvert lorsque celui-ci peut transporter les données sans perte matérielle de structure, métadonnées, relations ou fidélité.
  - **Interopérabilité :** Les limites d’intégration de l’**Article XXIV-B** (*Limites réciproques d’interopérabilité*) doivent utiliser par défaut des normes et protocoles ouverts ; les solutions fermées ne sont admises que si elles sont justifiées selon le présent sous-article.
  - **Formats internes et natifs :** Les systèmes devraient privilégier les formats ouverts pour le stockage et le travail natif. Un format fermé exige une justification d’autant plus forte que l’impact matériel et la dépendance sont élevés.
  - **Données destinées au public :** Les données publiées pour l’accès public — y compris les types O, E et W selon **[Subcore 4-A — Types de données](subcore_04.010_data_types.md#subcore-4-a-data-types) et [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Types et traitement de l’information*)** — doivent par défaut être publiées dans des formats ouverts.
- **Formats fermés justifiés :** Un format, une interface ou un protocole fermé n’est justifié que si aucune solution ouverte ne satisfait une exigence matérielle, telle que la fidélité, la performance, la sécurité, l’accessibilité ou une fonction spécialisée. En cas d’utilisation, le système doit :
  - consigner la justification sous une forme vérifiable ;
  - proposer tout de même la meilleure exportation ouverte disponible et divulguer les pertes de cette exportation ;
  - documenter suffisamment le format fermé pour permettre la migration, ou déposer cette documentation auprès d’un séquestre indépendant ; et
  - réexaminer périodiquement ce choix, ainsi qu’à chaque certification ou revalidation ayant un impact matériel, à mesure que les solutions ouvertes mûrissent.

  La commodité, les économies de coûts d’exploitation ou l’avantage des acteurs en place ne justifient pas à eux seuls un format fermé. Un format fermé dont l’effet principal est d’empêcher la sortie ou le changement contrevient à l’**Article XXIV-C** (*Règle contre le verrouillage*).
- **Transition d’adoption :** Un système déjà exploité lorsque le présent sous-article commence à s’appliquer doit divulguer un plan de migration et satisfaire aux obligations d’interopérabilité, de formats internes et de données publiques par défaut dans un délai d’**un an**.
  - Les adoptants peuvent fixer une autre période de transition d’adoption pour certaines classes de systèmes, avec une justification publiée, par l’incorporation prévue au [Chapitre vingt-trois](core_22.000_incorporation.md).
  - Une prolongation n’est possible en circonstances exceptionnelles qu’avec une justification documentée, révisable et limitée dans le temps selon les exigences applicables de justification.
  - L’obligation de sortie n’est pas soumise à la transition d’adoption.
- **Portée et limites :**
  - Le présent sous-article lie les systèmes. Il ne dicte pas aux personnes les formats à employer pour leurs propres œuvres, même si elles sont encouragées à privilégier les formats ouverts. Les systèmes ne doivent pas obliger les personnes à utiliser des formats fermés lorsqu’un format ouvert répond à leurs besoins.
  - Les formats ouverts ne signifient pas contenu ouvert. La confidentialité, le chiffrement et les protections de traitement applicables à chaque type de données du Subcore 4-A (*Types de données*) restent intacts.
  - L’ouverture ne prime pas la **Sécurité**, la **Vérité**, la confidentialité justifiée ni les contraintes de sécurité, conformément au **Chapitre deux §15.3** (*Aspiration à l’ouverture*).

**Fichier précédent :** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**Fichier suivant :** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
