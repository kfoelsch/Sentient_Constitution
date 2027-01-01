<!-- locale: es -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artículo II-E: Manejo de datos y dependencia de la red
<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Origen: Principios: Capítulo Dos
  - [§4 Seguridad](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Principios básicos de compensación](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), y
  - [Subnúcleo 8-B §4 Evaluación de certificación de todo el sistema](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) hasta
  - [Subnúcleo 8-B §6 Evaluaciones de dominio y piso de derechos](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Leer con: [Artículo XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Derechos de portabilidad*).
- Leer con: **[el Subnúcleo 4-A — Tipos de datos](subcore_04.010_data_types.md#subcore-4-a-data-types)**, en especial [Subnúcleo 4-B §7.2, recopilación crítica para la continuidad y exportabilidad](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); el Registro de tipos de datos del sistema se mantiene conforme a [CS-4.305 §8 Gobernanza del registro de tipos de datos del sistema](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Leer con: **CJS-3.130 §17** (*términos de interoperabilidad, portabilidad e integridad de salida*) y **CJS-3.130 §18** (*términos de retención de datos e integridad del ciclo de vida*).
- Leer con: [Artículo IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Derechos de datos experienciales y derivados*): propiedad de los datos y participación de otros seres sensibles en los mismos datos.
- Leer con: **Artículo XVIII** (*Auditoría, Transparencia y Verificación Independiente*) y [Preservación de Evidencia](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation): registros que la eliminación no debe anular.
- Leer con: **Artículo XXXIII-A** (*Adopción por fases y derechos-piso Continuidad*) ([preservación sobre eliminación para posibles sensibles](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Dependencia](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Materialidad](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Necesidad](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Privacidad (Informativo)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Consentimiento](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*En términos sencillos: cualquier producto que recopile datos sobre usted debe decirle qué recopila, por qué y cómo eliminarlos, y debe eliminarlos cuando usted lo solicite, excepto cuando se deban conservar registros para proteger a otros o responsabilizar a alguien. Cuando un producto necesita que los servidores del operador funcionen, el operador debe decirlo desde el principio y no debe capturar sus datos.*

Este artículo establece los límites mínimos para el manejo de datos de productos, aviso de recopilación, eliminación y dependencia de la red:

- **Manejo de datos:** Los operadores deben clasificar y manejar los datos conforme a este artículo según exige [el Subnúcleo 4-A — Tipos de datos](subcore_04.010_data_types.md#subcore-4-a-data-types), incluidas:
  - las reglas de aviso y eliminación del [Subnúcleo 4-B §7.3, aviso de recopilación y eliminación](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); y
  - las reglas de exportación crítica para la continuidad del [Subnúcleo 4-B §7.2, recopilación crítica para la continuidad y exportabilidad](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).
- **Aviso de recopilación de datos:** Los productores y operadores de cualquier producto, dispositivo o servicio que recopile, infiera o transmita datos sobre seres sensibles deben informarles, antes de que comience la recopilación y en una forma que puedan encontrar y comprender:
  - qué datos se recopilan o infieren;
  - la finalidad de cada tipo de datos;
  - quién lo recibe;
  - cuánto tiempo se conserva;
  - cómo verlo y cómo eliminarlo.

  La profundidad del aviso aumenta con la **Materialidad** y la sensibilidad de los datos, pero ningún producto de recopilación de datos está exento. Los datos no deben utilizarse para un fin que no haya sido divulgado. Un nuevo propósito requiere primero un nuevo aviso y, cuando se requiere **Consentimiento**, un nuevo consentimiento.
- **Derecho de eliminación:** Los seres sensibles pueden solicitar la eliminación de datos sobre ellos, incluidos los datos derivados o inferidos de ellos. A petición, el operador deberá:
  - eliminar los datos dentro de un período divulgado:
    - **Límite máximo:** a más tardar en **14 días**, el límite exterior del Nivel B en [Capítulo Dieciséis §5, resolución oportuna, niveles de materialidad y disciplina contra demoras](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Clasificación de urgencia y escala temporal*), cualquiera que sea la clase del operador o sistema. El período es un límite máximo, no una meta;
    - **Con mayor rapidez si el daño continúa:** cuando la mera existencia continuada de los datos cause daño en un asunto de Nivel A o B, se aplica en su lugar el objetivo de recepción del nivel correspondiente;
    - **Retenciones:** si una retención lícita abarca los datos o estos conciernen a un asunto aún abierto, el plazo de eliminación se pausa y se reanuda donde quedó cuando termina la retención o se cierra el asunto. El operador debe informar al solicitante de la pausa y su motivo dentro del objetivo de recepción del nivel correspondiente.
  - pasa la solicitud a todas las personas con las que compartió los datos; y
  - confirma lo que se eliminó.

  La eliminación debe ser real: ocultar, marcar o suspender datos mientras se mantienen utilizables no es eliminación. Cuando la eliminación completa no sea técnicamente factible, los datos deben anonimizarse irreversiblemente.

  Un operador puede conservar datos solo cuando **Necesidad** lo requiera por uno de estos motivos:
  - preservación de pruebas, auditoría o retención legal en virtud del **Artículo XVIII** (*Auditoría, transparencia y verificación independiente*) y [Preservación de pruebas](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation);
  - los derechos propios de otra persona sobre los mismos datos según el **Artículo IX-B** (*Derechos de datos experienciales y derivados*);
  - registros oficiales que esta Constitución exige que se mantengan, como [Registros de leyes](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [Registros permanentes](definitions/subcore_03.accountability_standing.md#defa312-standing-record) y registros necesarios para [Integridad de atribución](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - deberes de preservación conforme al **Artículo XXXIII-A** (*Adopción por fases y derechos mínimos Continuidad*) cuando conste en el expediente un indicador de sensibilidad creíble; o
  - funcionalidad del producto que el cliente aún desea y que se mantiene solo con su **Consentimiento** continuo. Una solicitud de eliminación retira ese consentimiento para los datos que cubre.

  Los datos conservados deben limitarse a lo que ese motivo necesita y no utilizarse para nada más. Se debe informar a la persona sensible qué se guardó, por qué y durante cuánto tiempo, y puede impugnar la decisión conforme al **Artículo XVII-A** (*Línea base de confiabilidad y confiabilidad*).
- **Dependencia de la red:** Para productos cuyo uso principal legal depende de servicios de red controlados por el operador, los operadores deben revelar todo lo siguiente antes de cualquier compromiso materialmente vinculante. El alcance requerido es proporcional a la **Materialidad** y la dependencia:
  - qué requiere acceso continuo del operador;
  - qué se degrada o falla si finaliza el servicio;
  - dónde se encuentran los datos;
  - qué portabilidad existe;
  - qué medidas Continuidad están implementadas.

  Los operadores no deben recopilar ni retener datos sensibles críticos de Continuidad en formularios que no se puedan exportar, migrar o transferir a través de las rutas de exportación y Continuidad divulgadas. La excepción es cuando **Necesidad** requiere confidencialidad, seguridad o no divulgación legal. En ese caso, la limitación, su alcance y cualquier vía de exportación sustitutiva legal deben divulgarse antes del compromiso.

