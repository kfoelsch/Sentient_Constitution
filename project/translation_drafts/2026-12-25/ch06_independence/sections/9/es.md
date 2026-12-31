<!-- locale: es -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. Registros de Acto y traspasos atribuibles

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Antecedentes:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [Registro de Acto Materialmente Vinculante](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [Acción Atribuible](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [Integridad de Atribución](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [Integridad del Registro](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- Consecuencias: [acción atribuible inspeccionable CS-19.305 §10](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — reglas compartidas de puestos](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*formato base verificable por máquina, apoyo al proceso y no segunda definición*).
- Leer con: [§5 Enrutamiento al Puesto Incorrecto](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*En términos sencillos: todo acto materialmente vinculante tiene un Registro de Acto que muestra qué ocurrió, quién ocupó cada puesto, qué se decidió y adónde se remite una impugnación.*

Todo acto materialmente vinculante debe tener un [Registro de Acto Materialmente Vinculante](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) identificable (**Registro de Acto**). El Registro de Acto puede formar parte de un registro oficial aplicable y específico del proceso o de un conjunto atribuible de registros oficiales enlazados que preserve la integridad. No hace falta un documento duplicado separado si el registro oficial existente o el conjunto enlazado identifica claramente todos los elementos exigidos, conserva sus enlaces e historial de versiones y sigue siendo accesible por la vía autorizada del registro oficial.

El Registro de Acto debe identificar, como mínimo:

- una identidad estable del registro, la versión actual y las marcas temporales materiales de creación y cambio;
- el acto, su alcance material, estado y autoridad rectora;
- el puesto iniciador, su titular y autoridad;
- el puesto de verificación o autorización, su titular, la norma rectora, la determinación, las condiciones o motivos materiales y la hora de la determinación;
- el puesto de registro, su titular, autoridad de custodia y versión asentada;
- el puesto de impugnación o la vía publicada de impugnación, y el estado actual de la impugnación o corrección;
- toda delegación, recusación, sustitución, fusión permitida o excepción de emergencia; y
- las pruebas materiales y los enlaces a registros, traspasos, rechazos, condiciones, objeciones pendientes, plazos, versiones sustituidas y correcciones que sean necesarios para reconstruir el acto.

Un proceso puede exigir más que este mínimo, como campos adicionales o más estrictos para su tipo de trabajo. No puede omitir ni contradecir ningún elemento anterior ni conservar el registro en una forma que ya no permita reconstruir el acto.

Las reglas lícitas de privacidad, confidencialidad y seguridad determinan quién puede ver el material protegido y cómo se comparte. Nunca justifican borrar el rastro oficial ni volverlo inutilizable cuando una persona revisora autorizada lo necesita para comprobar el acto, impugnarlo, corregirlo o solicitar reparación.

Los registros de actividad muestran quién hizo qué, pero por sí solos no demuestran que la acción fuera válida. Un registro, firma, traza de modelo, lista de comprobación o certificación creados por el senciente o sistema que realiza la acción tienen una función limitada:

- Estos materiales pueden aportar pruebas o enlazarse al Registro de Acto.
- Estos materiales no pueden sustituir una revisión y decisión independientes ni el propio Registro de Acto oficial.
