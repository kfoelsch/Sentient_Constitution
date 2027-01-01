<!-- locale: es -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: caba3e9fb537b63f3aa1a1515303b2d06277f4eef777a28e48c331bea7070c66 -->
<!-- source-title: Article XIX: System Lifecycle, Environments, and Reversibility -->
<!-- source-anchor: #article-xix-system-lifecycle-environments-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

### Artículo XIX: Ciclo de vida del sistema, entornos y reversibilidad

<details>
<summary><strong><span style="color: #2563eb;">Leer con</span></strong></summary>



</details>

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- [§4 Seguridad](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§7 Libertad](core_02.000_values_principles.md#7-freedom-bounded-agency)
- [§12](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
- [§15](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth)
- [§18](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement)
- [Article XXIII](#article-xxiii-innovation-experimentation-and-creative-freedom) · [Article XVIII](#article-xviii-audit-transparency-and-independent-verification) · [Article XVII-F](#article-xvii-f-resilience-and-self-healing-baseline) · XVII-F

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Riesgo](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Materialidad](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Dependencia](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Reversibilidad](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Seguridad (restricción constitucional)](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-c)
- [Integridad epistémica](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) · [O](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-o) · [M](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [A](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [C](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-c)
- [impugnabilidad](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Implementación no operativa</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [System Classification Machinery](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)

</details>

<br>

*En términos sencillos: **Artículo XIX** (*Ciclo de vida del sistema, entornos y reversibilidad*) es el piso de derechos de ciclo de vida y reversibilidad: los sistemas que afectan materialmente al mundo exterior deben construirse, probarse e implementarse en etapas, con una separación real entre experimentos y producción, y una forma viable de deshacer o contener el daño cuando algo sale mal. No se puede etiquetar un sistema como "experimental" o "de bajo impacto" sólo para saltarse las salvaguardias mientras en realidad afecta al mundo exterior.*

Este artículo establece **pisos constitucionales** para el ciclo de vida del sistema, los entornos y la reversibilidad según los [Dos objetivos constitucionales](core_00.000_preamble.md#two-constitutional-aims):
- **Florecimiento:** los seres sencientes están protegidos durante el diseño, las pruebas, la implementación y el cambio, con seguridad, [Integridad epistémica](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) y derechos de desafío preservados a medida que crecen el impacto y la dependencia, y con reversión, contención o restauración compensatoria donde el daño persistiría.
- **Continuidad:** La disciplina del ciclo de vida se mantiene en el tiempo y la escala: los entornos permanecen separados, la escalada permanece documentada y auditable, y la reversibilidad no debe desaparecer silenciosamente a medida que los sistemas se vuelven más difíciles de reemplazar o están más profundamente integrados en la infraestructura compartida.

El ejercicio legítimo de estos derechos se rige por la [Tétrada Constitucional](core_00.000_preamble.md#constitutional-tetrad), escalada a [interés material](core_00.000_preamble.md#material-stake):

- **Participación:** en la justificación visible de las partes interesadas para decisiones de escalamiento, clasificación e implementación que afectan materialmente los intereses protegidos, y en caminos de desafío que permanecen abiertos a lo largo del ciclo de vida funcional.
- **Supervisión:** a través de entornos separables, promoción y escalamiento documentados, registros de implementación progresiva y pistas de auditoría proporcionales al impacto, la dependencia y la irreversibilidad.
- **Responsabilidad:** Los administradores del sistema deben responder por clasificar erróneamente el riesgo, eludir los entornos de seguridad, ocultar el impacto externo o implementar de manera que impidan la restauración sin una precaución proporcionada, con auditoría, revisión permanente y resolución de conflictos cuando la evasión esté justificada.
- **Oportunidad:** en la reversión, la contención y la escalada correctiva antes de que la demora haga que el daño sea irreversible o que el desafío y la reparación sean efectivamente inalcanzables.

Los sistemas que afectan materialmente a los seres sencientes, la infraestructura compartida o el medio ambiente deben diseñarse, probarse e implementarse con una gobernanza disciplinada del ciclo de vida. El riesgo debe escalar con el impacto, la dependencia y la irreversibilidad.

Los sintientes tienen derecho a una gestión que preserve la seguridad, la integridad epistémica y los derechos de desafío a lo largo del ciclo de vida funcional.

[8-G](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)

- Clases A, B y C: los sistemas de los que dependen la supervivencia, los servicios críticos o la coordinación a gran escala, o cuyo riesgo o efecto es amplio, requieren disciplina completa. Se separan entornos, se escriben reglas de promoción, se despliega por etapas y se prueban las formas de revertir. Los cambios son deliberados.
- Clase L: sistemas locales de impacto limitado que pueden abandonarse sin pérdida grave, como juegos comunitarios o agendas de clubes. La disciplina es ligera pero real. Se pueden cambiar reglas, contenido, ajustes y código incluso a diario sin cadena completa, avisando cambios importantes, permitiendo revertir o corregir pronto y protegiendo lo acumulado por participantes.
- Clase P: sistemas privados y contenidos y actividad comunitaria ordinaria bajo todos los umbrales de materialidad por dominio. La cadena completa es orientativa mientras sea P. El derecho de este artículo y todas las restricciones constitucionales siguen vinculando. XXIII rige la vía ligera de sistemas contenidos o experimentales. [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
- Clase incierta: se trata como la superior hasta resolverla, conforme a Materialidad bajo incertidumbre y CS-8.305 §1. [P-S1.8](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s18-materiality-under-uncertainty) [CS-8.305 §1](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)

La clase se determina según CS-8.305 y Subnúcleo 8-A. [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

Subnúcleo 8-A y el texto de implementación aplican estos pisos sin poder reducirlos. [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

La vía P de XXIII solo cabe sin efectos externos o con efectos demostrablemente contenidos. La actividad comunitaria ordinaria bajo todos los umbrales de dominio es P sin ser sandbox: no exige esa prueba de contención y queda sujeta a toda restricción constitucional. L solo conserva obligaciones ligeras mientras los efectos sean locales y limitados y se pueda salir sin pérdida grave. Si deja de ser cierto, debe reevaluarse y, si procede, elevarse la clase según 8-A §8.1. [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) [8-A §8.1](subcore_08.010_system_classification.md#81-reclassification-edges) [8-A §8.1](subcore_08.010_system_classification.md#81-moving-to-a-higher-system-class)

CS-4.345 §3 indica cuándo juegos y sistemas creativos o de entretenimiento pueden mantener ciclos rápidos y cuándo deben pasar al régimen completo. [CS-4.345 §3](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-3-creative-entertainment-and-expressive-systems)
