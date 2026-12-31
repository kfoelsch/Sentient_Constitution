<!-- locale: fr -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XX-B : Exigences relatives à l’audit de complexité et à la modularité
<details>
<summary><strong><span style="color: #2563eb;">Traçabilité</span></strong></summary>

- En amont : Principes du chapitre deux :
  - [§4 Sécurité](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Sous-core 8-B §4 Évaluation de certification de l’ensemble du système](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), par l’intermédiaire de
  - [Sous-core 8-B §6 Évaluations du socle de droits et des domaines](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), ainsi que
  - [Chapitre deux §17.5 Architecture modulaire et discipline des dépendances](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), et
  - [Chapitre deux §20 Application intégrée](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Définitions (O · M · A · C)</span></strong></summary>

- [Auditabilité](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dépendance](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Intégrité des frontières du système](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">Mise en œuvre :</span></strong> [Intelligibilité et gestion de la complexité](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*En termes simples : la complexité ne peut servir — sur les plans technique, organisationnel, contractuel ou procédural — de mur empêchant l’audit, la contestation ou la correction.*

Le présent Article établit les socles applicables aux audits de complexité, à la modularité, à la lutte contre les couches opaques et à l’alignement des protocoles :

- **Audits de complexité et modularité :** les systèmes critiques doivent permettre une évaluation indépendante des éléments suivants :
  - la complexité ;
  - le couplage des dépendances ;
  - les modes de défaillance ;
  - les frontières où la responsabilité ou l’observabilité est transférée.
- **Architecture modulaire :** les systèmes critiques **doivent** être structurés de manière que leurs composants, les responsabilités de chacun et leurs dépendances puissent être identifiés et examinés séparément. Les dépendances doivent être déclarées aux interfaces, ne pas dépasser ce que la fonction exige et correspondre aux frontières auditées. La responsabilité et l’observabilité doivent être préservées à chaque frontière interne. Une structure modulaire qui dissimule la responsabilité ou empêche l’audit de l’ensemble du système constitue un empilement interdit au sens de la disposition suivante et ne satisfait pas à cette exigence.
- **Lutte contre les couches opaques :** la complexité ne peut être utilisée, par des couches techniques, organisationnelles, contractuelles ou procédurales, pour empêcher l’audit, la contestation ou la correction. Il s’agit du socle de droits mettant en œuvre la discipline de niveau principiel du [Chapitre deux §5.2.4 (*Discipline contre la complexité utilisée comme obstacle*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline).
- **Alignement des protocoles :** l’évaluation doit être conforme aux éléments suivants :
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Intelligibilité et gestion de la complexité*) — *Intelligibilité et gestion de la complexité*** ;
  - aux exigences adoptées de présentation et de mise en œuvre de l’architecture.

  En cas de conflit entre CS-4.315 (*Intelligibilité et gestion de la complexité*) et une mise en œuvre incorporée, l’exigence applicable offrant l’[Effet protecteur le plus complet](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) prévaut.
