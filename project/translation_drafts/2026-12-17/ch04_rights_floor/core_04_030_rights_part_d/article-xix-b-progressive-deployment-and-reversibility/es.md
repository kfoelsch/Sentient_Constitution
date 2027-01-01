<!-- locale: es -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artículo XIX-B: Despliegue progresivo y reversibilidad
<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Principios de origen: Capítulo Dos
  - [§4 Seguridad](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Principios fundamentales de ponderación entre intereses](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), y
  - [Subcore 8-B §4 Evaluación de certificación de todo el sistema](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), mediante
  - [Subcore 8-B §6 Evaluaciones del piso de derechos y de los ámbitos](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Reversibilidad](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Riesgo](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Proporcionalidad](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*En términos sencillos: los sistemas importantes deben introducir cambios por etapas, documentar cada paso y conservar una forma de deshacerlos. Los sistemas locales pequeños pueden cambiar con frecuencia y de una vez, siempre que se informe a los participantes, los cambios perjudiciales puedan revertirse rápidamente y nadie pierda sin aviso lo que ha acumulado. Cuando no sea posible deshacerlo todo, debe existir un plan para contener el daño o compensarlo.*

Para los sistemas de **Clase A, Clase B y Clase C**, un cambio que amplíe el impacto de un sistema o haga que más personas dependan de él debe avanzar en etapas documentadas. Cada paso debe justificarse y registrarse, seguir **[CS-4.345 — Ciclo de vida del sistema](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** e incluir, cuando sea viable, una forma de revertir y contener el cambio.

- **Cambios frecuentes (Clase L):** Un sistema de Clase L puede publicar cambios con frecuencia —incluso a diario— y no necesita desplegarlos por etapas, siempre que:
  - se informe a los participantes de los cambios que les afecten materialmente —a lo que pueden hacer, lo que poseen o las reglas bajo las que juegan o trabajan— a más tardar cuando el cambio entre en vigor (por lo general, basta un registro público de cambios);
  - un cambio perjudicial pueda revertirse o corregirse rápidamente;
  - un cambio no quite a los participantes algo que hayan ganado o acumulado —como progreso, posición, objetos de valor o reputación— sin aviso y una vía para plantear una disputa; y
  - un cambio que pueda llevar los efectos del sistema más allá de su alcance limitado, o hacer que los participantes dependan de él de formas difíciles de abandonar, active una reevaluación de su clase conforme a **CS-8.305** (*Maquinaria de clasificación de sistemas*) y **Subcore 8-A** (*Clasificación de sistemas*). Hasta que concluya esa revisión, el cambio debe seguir las reglas de la clase superior.
- **Formas de deshacer (todas las clases):** Los sistemas deben contar con formas de deshacer el daño, proporcionales al daño que podrían causar. Estas incluyen:
  - revertir;
  - contener; y
  - restaurar o compensar lo perdido cuando no sea viable una reversión completa.

  Para un sistema de Clase L, a menudo basta con conservar la versión anterior o una copia de seguridad que pueda restaurarse.
- **Cuando una publicación pueda hacer imposible la reparación (todas las clases):** Si una publicación pudiera causar [Daño Irreversible](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) o impedir permanentemente la restauración de un Piso de Derechos u otro requisito constitucional, no podrá realizarse sin precauciones reforzadas previas a la publicación —demostrar la necesidad, explicar por qué no sirve ninguna opción reversible y qué salvaguardas contienen el riesgo— y sin comunicar por escrito las razones a las partes interesadas afectadas antes de la publicación, conforme al [Capítulo Dos §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*Principios fundamentales de ponderación entre intereses*) y a [Reversibilidad](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) en el Capítulo Tres.
