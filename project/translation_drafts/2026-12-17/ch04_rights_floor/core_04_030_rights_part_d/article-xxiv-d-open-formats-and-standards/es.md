<!-- locale: es -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artículo XXIV-D: Formatos y estándares abiertos

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Antecedentes: Principios: [Capítulo Dos §15.3 Aspiración de apertura](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration) (2.040 §15.3), [Capítulo Dos §7 Libertad](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7) y [§11 Estructura del mercado](core_02.010_values_principles_continuity_aim.md#11-market-structure).
- Leer junto con:
  - [Artículo XX](#article-xx-comprehensibility-and-complexity-stewardship) (*Comprensibilidad y gestión de la complejidad*);
  - [Artículo XXIV-A](#article-xxiv-a-portability-rights) (*Derechos de portabilidad*);
  - [Artículo XXIV-B](#article-xxiv-b-reciprocal-interoperability-boundaries) (*Límites recíprocos de interoperabilidad*);
  - [Artículo XXIV-C](#article-xxiv-c-anti-lock-in-rule) (*Regla contra el bloqueo de salida*);
  - **[Subcore 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types) (*Tipos de datos*) y [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Tipos de información y tratamiento*) — Tipos de información y tratamiento**;
  - **CJS-3.130 §17** (*términos de interoperabilidad, portabilidad e integridad de salida*).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Bloqueo sistémico](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [Dependencia](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Proporcionalidad](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

<br>

*En términos sencillos: los sistemas deben utilizar formatos y estándares abiertos, que cualquiera pueda leer y desarrollar sin permiso ni tarifas, salvo que ninguna opción abierta cumpla la función. La vía de salida debe incluir siempre un formato abierto cuando sea adecuado. Esto obliga a los sistemas, no a las personas que eligen formatos para su propio trabajo; los formatos abiertos nunca implican contenido abierto.*

Este Artículo establece el mínimo exigible de formatos abiertos para los sistemas:

- **Preferencia por lo abierto:** Los sistemas deberían utilizar formatos, interfaces y protocolos abiertos. La obligación se hace más estricta cuanto mayores sean el impacto material y la dependencia.
- **Qué se considera abierto:** Un formato, interfaz o protocolo es abierto cuando:
  - su especificación completa está disponible públicamente;
  - cualquiera puede implementarlo sin permiso, tarifas ni regalías; y
  - ninguna parte puede modificarlo unilateralmente, o bien otras personas pueden bifurcarlo y mantenerlo libremente si esa parte deja de darle soporte.

  Los formatos documentados que no cumplan cualquiera de estas pruebas se consideran cerrados a efectos de este subartículo, aunque siguen siendo preferibles a los no documentados.
- **Obligaciones por capa:**
  - **Salida:** Las vías de exportación y migración previstas en el **Artículo XXIV-A** (*Derechos de portabilidad*) deben ofrecer al menos un formato abierto siempre que este pueda transportar los datos sin pérdida material de estructura, metadatos, relaciones o fidelidad.
  - **Interoperabilidad:** Los límites de integración del **Artículo XXIV-B** (*Límites recíprocos de interoperabilidad*) deben utilizar por defecto estándares y protocolos abiertos, y solo podrán utilizar los cerrados cuando estén justificados conforme a este subartículo.
  - **Formatos internos y nativos:** Los sistemas deberían preferir formatos abiertos para el almacenamiento y el trabajo nativo. La justificación necesaria para un formato cerrado aumenta con el impacto material y la dependencia.
  - **Datos de acceso público:** Los datos publicados para acceso público —incluidos los tipos O, E y W conforme a **[Subcore 4-A — Tipos de datos](subcore_04.010_data_types.md#subcore-4-a-data-types) y [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Tipos de información y tratamiento*)**— deben publicarse por defecto en formatos abiertos.
- **Formatos cerrados justificados:** Un formato, interfaz o protocolo cerrado solo se justifica cuando ninguna alternativa abierta satisface un requisito material, como fidelidad, rendimiento, seguridad, protección, accesibilidad o una función especializada. Cuando se utilice uno, el sistema debe:
  - registrar la justificación de forma auditable;
  - ofrecer aun así la mejor exportación abierta disponible e informar de lo que se pierde en ella;
  - documentar suficientemente el formato cerrado para permitir la migración, o depositar esa documentación en custodia independiente; y
  - revisar la elección periódicamente y en cada certificación o revalidación de impacto material, a medida que maduren las alternativas abiertas.

  La conveniencia, el ahorro de costos para operadores o la posición dominante no justifican por sí solos un formato cerrado. Un formato cerrado cuyo efecto principal sea impedir la salida o el cambio de proveedor infringe el **Artículo XXIV-C** (*Regla contra el bloqueo de salida*).
- **Transición de adopción:** Un sistema que ya esté en funcionamiento cuando este subartículo se le aplique por primera vez debe divulgar un plan de migración y cumplir las obligaciones de interoperabilidad, formatos internos y datos públicos en el plazo predeterminado de **un año**.
  - Quienes adopten la norma pueden fijar, mediante incorporación conforme al [Capítulo Veintitrés](core_22.000_incorporation.md), un período distinto de Transición de adopción para clases de sistemas, con justificación publicada.
  - Solo podrá concederse una prórroga por circunstancias atenuantes mediante una justificación documentada, revisable y limitada en el tiempo, conforme a los requisitos aplicables de carga de la justificación.
  - La obligación de salida no está sujeta a la Transición de adopción.
- **Alcance y límites:**
  - Este subartículo obliga a los sistemas. No indica a cada persona sentiente qué formatos utilizar en sus obras, aunque se recomienda preferir los abiertos. Los sistemas no deben exigir formatos cerrados a las personas cuando un formato abierto satisfaga sus necesidades.
  - Los formatos abiertos no significan contenido abierto. No se alteran la confidencialidad, el cifrado ni las protecciones de tratamiento aplicables a cada tipo de datos del Subcore 4-A (*Tipos de datos*).
  - La apertura no prevalece sobre **Seguridad**, **Verdad**, la confidencialidad justificada ni las restricciones de seguridad, de conformidad con **Capítulo Dos §15.3** (*Aspiración de apertura*).

**Archivo anterior:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**Archivo siguiente:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
