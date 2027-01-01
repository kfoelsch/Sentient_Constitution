<!-- locale: es -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artículo XIX-A: Gobernanza del ciclo de vida y separación de entornos
<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Principios de origen: Capítulo Dos
  - [§4 Seguridad](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Evaluación de certificación del sistema completo](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), mediante
  - [Subcore 8-B §6 Evaluaciones del Piso de Derechos y por Dominio](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), y
  - [Capítulo Dos §20 Aplicación integrada](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Gobernanza escalada según la clasificación](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Riesgo](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Rendición de cuentas](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*En términos sencillos: cuanto más importa un sistema, más estrictamente deben mantenerse separados las versiones que se construyen, prueban y usan en condiciones reales. Para los sistemas más importantes, eso significa una cadena completa de entornos separados. Para los sistemas locales pequeños, significa suficiente separación para que un cambio perjudicial no arruine lo que los participantes tienen en el sistema. En cualquier caso, no se puede usar nada que funcione fuera de la versión activa para eludir sus salvaguardas.*

Este Artículo establece el piso de integridad de los entornos:

- **Sistemas de Clase A, Clase B y Clase C — separación completa:** Estos sistemas, clasificados conforme a **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Maquinaria de clasificación de sistemas*) y [Subcore 8-A — Clasificación de sistemas](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, deben funcionar en entornos separados; por ejemplo:
  - desarrollo;
  - pruebas;
  - preparación;
  - uso activo («producción»); y
  - pilotos, cuando corresponda.

  Esos entornos deben contar con:
  - reglas escritas para pasar un cambio de un entorno al siguiente;
  - aislamiento real entre entornos; y
  - controles que impidan que algo que funcione fuera del entorno activo eluda las salvaguardas de ese entorno.
- **Sistemas de Clase L — separación proporcional:** Un sistema de Clase L no necesita una cadena completa de entornos separados. Sus operadores pueden construirlo, probarlo y cambiarlo en el mismo lugar, incluidos cambios frecuentes de reglas, contenido, configuración y código. Sin embargo, deben:
  - comprobar cada cambio lo suficiente, antes de activarlo o al activarlo, para detectar daños previsibles de manera razonable para los participantes;
  - mantener a salvo de daños causados por cambios defectuosos o experimentales los datos, identidades y objetos de valor que los participantes tengan en el sistema; por ejemplo, mediante copias de seguridad que puedan restaurarse; y
  - no usar una versión de prueba o experimental para eludir las salvaguardas aplicables al sistema activo.
- **Sistemas de Clase P:** Los sistemas válidamente clasificados como **Clase P** siguen el **Artículo XXIII** (*Innovación, experimentación y libertad creativa*) mientras permanezcan contenidos.
