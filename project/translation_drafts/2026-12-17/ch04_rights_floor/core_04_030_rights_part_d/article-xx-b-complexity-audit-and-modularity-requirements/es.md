<!-- locale: es -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artículo XX-B: Auditoría de complejidad y requisitos de modularidad
<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Fundamento: Principios del Capítulo Dos
  - [§4 Seguridad](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Evaluación de certificación de todo el sistema](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), mediante
  - [Subcore 8-B §6 Evaluaciones del piso de derechos y de dominios](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), y
  - [Capítulo Dos §17.5 Arquitectura modular y disciplina de dependencias](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), y
  - [Capítulo Dos §20 Aplicación integrada](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Auditabilidad](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dependencia](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Integridad de los límites del sistema](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">Implementación:</span></strong> [Comprensibilidad y gestión de la complejidad](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*En términos sencillos: la complejidad no puede utilizarse —técnica, organizativa, contractual ni procesalmente— como barrera contra la auditoría, la impugnación o la corrección.*

Este Artículo establece los pisos para las auditorías de complejidad, la modularidad, la prevención de capas evasivas y la alineación de protocolos:

- **Auditorías de complejidad y modularidad:** Los sistemas críticos deben permitir una evaluación independiente de:
  - la complejidad;
  - el acoplamiento de dependencias;
  - los modos de fallo;
  - los límites en los que se transfiere la responsabilidad o la observabilidad.
- **Arquitectura modular:** Los sistemas críticos **deben** estructurarse de modo que sus componentes, las responsabilidades de cada uno y las dependencias entre ellos puedan identificarse y examinarse de forma independiente. Las dependencias deben declararse en las interfaces, no ser más amplias de lo que exige su función y corresponder a los mismos límites que se auditan. La responsabilidad y la observabilidad deben preservarse en cada límite interno. Una estructura modular que oculte responsabilidades o impida la auditoría de todo el sistema constituye una evasión mediante capas según la disposición siguiente y no cumple este requisito.
- **Prevención de capas evasivas:** La complejidad no puede utilizarse —mediante capas técnicas, organizativas, contractuales o procesales— para impedir la auditoría, la impugnación o la corrección. Este es el Piso de Derechos que aplica la disciplina de nivel de principios de [Capítulo Dos §5.2.4 (*Disciplina contra el uso de la complejidad para frustrar derechos*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline).
- **Alineación de protocolos:** La evaluación debe ser coherente con:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Comprensibilidad y gestión de la complejidad*) — *Comprensibilidad y gestión de la complejidad***;
  - los requisitos adoptados de implementación de presentaciones y arquitectura.

  Cuando CS-4.315 (*Comprensibilidad y gestión de la complejidad*) y una implementación incorporada entren en conflicto, rige el requisito que produzca el [Efecto protector más completo](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect).
