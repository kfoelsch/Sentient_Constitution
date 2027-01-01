# Def.C-S10.3 - es

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 Sistémico

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Componente del grupo: [Efectos sistémicos y captura](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- Leer con:
  - [Materialidad sistémica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [Dependencia](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [Riesgo](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [Fallo en cascada](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [Materialidad](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*En términos sencillos: efectos que surgen de cómo interactúan y dependen unos de otros los sistemas, no de una parte aislada.*

- **Qué es**
  - **Dentro del alcance:**
    - **Cubre: efectos que surgen de interacciones de sistemas y relaciones de Dependencia, incluidos los derivados de [Dependencia](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - interacción entre dos o más componentes;
      - propagación entre sistemas ligada a dependencias;
      - retroalimentación entre componentes y sus dependencias;
      - acumulación de efectos individuales por debajo del umbral.
    - Regla: evaluar los efectos de las interacciones y relaciones de dependencia entre sistemas.
    - No es defensa: un efecto aislado no establece una interacción sistémica.
  - **Fuera del alcance:**
    - efectos de un componente sin interacción;
    - efectos sin propagación entre sistemas ligada a dependencias.
<a id="systemic-a"></a>
- **Cómo medir y evaluar**
  - **Medida primaria:** [Familia de medición de Continuidad](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *¿Pueden los seres sintientes y los sistemas perdurar ecológicamente, de forma fiable y a través de fallos?*

    **Evaluación primaria: rastrear los efectos de interacción entre**
    - componentes;
    - relaciones de Dependencia [Dependencia](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - bucles de retroalimentación entre ellos.

    Aplicar el rastreo cuando aislar elementos subestime las vías de interacción material para:
    - [Materialidad](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [Riesgo](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [Materialidad sistémica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - Medida secundaria: medidas complementarias que revelan efectos de interacción omitidos por el análisis de un solo componente:
    - [Materialidad sistémica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [Dependencia](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [Fallo en cascada](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [Materialidad](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    Evaluación secundaria: al comprobar los hallazgos primarios, usar cada medida relacionada cuando importe al caso e incorporar los hallazgos sobre interacción y propagación a la revisión de materialidad y riesgo. No detenerse cuando cada parte parezca correcta por separado.
<a id="systemic-c"></a>
- **Qué debe cumplirse**
  - Fallo primario: dejar fuera patrones sistémicos solo porque ningún elemento cruza un umbral, incluido:
    - evaluar componente por componente sin evaluar interacción;
    - dejar sin evaluar la propagación ligada a dependencias;
    - evaluar aisladamente efectos individuales bajo el umbral cuando su acumulación es material.
  - Fallo secundario: cerrar la evaluación sobre elementos aislados cuando [Materialidad sistémica](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) o la disciplina del grupo conjunto exige evaluar interacción y propagación.

---
