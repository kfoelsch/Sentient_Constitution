> Unreviewed migration preview. [English source](../../../z_subcore_definitions/subcore_03.continuity_system_certification.md)

# System Certification


<a id="full-certification"></a>
<a id="certificación-plena"></a>

### Def.C-I16 Certificación plena

- **Dentro del alcance:** Estado de certificación de un sistema que, tras certificación provisional, completó las recertificaciones provisionales limpias consecutivas requeridas y en su recertificación más reciente no mostró desalineación vigente ni indicadores de vigilancia que apunten a una desalineación inminente. Se mantiene conforme a la cadencia de recertificación proporcional a su clase, tiene plazo definido y puede reabrirse.
- **Fuera del alcance:** [Certificación provisional](subcore_03.continuity_system_certification.md#certificación-provisional), certificación condicional (que puede acompañar cualquiera de los estados), permiso permanente, puntuación de reputación o efecto de trayectoria; solo el [Capítulo Diez](../../../core_10.000_standing_assessment.md#chapter-ten-contribution-violation-and-standing-model--measurement) decide la trayectoria.
- El piso de recertificaciones limpias, reducción de estado y plazos de respuesta están en [Capítulo Nueve, Parte B §9.2](../../../core_09.005_system_alignment_certification_record_process.md#92-provisional-and-full-certification).
<a id="full-certification-a"></a>
- **Evaluación:** Compruebe que se completó el número de recertificaciones limpias fijado para la clase; que no hay desalineación vigente (abierta, defecto sin corregir, revisión vencida o regresión fallida); y que los indicadores y tendencias del registro no han cruzado ni apuntan hacia un umbral, son revisables de forma independiente y no están definidos para ocultar desalineación.
<a id="full-certification-c"></a>
- **Falla primaria:** otorgarla antes del piso requerido o pese a desalineación o señales de inminencia; mantenerla tras recertificación fallida o reapertura con hallazgo de desalineación; definir indicadores incapaces de señalarla; o usarla para omitir o retrasar una reapertura.

---


<a id="go-live"></a>
<a id="inicio-de-operación"></a>

### Def.C-I18 Inicio de operación

*En términos sencillos: ocurre cuando un sistema deja de estar en construcción o prueba y empieza a afectar a personas sentientes o a ser objeto de dependencia material. Se juzga por su operación real, no por el nombre del lanzamiento.*

- **Dentro del alcance:** Primer funcionamiento que [afecta materialmente](subcore_03.oversight_materiality_and_scrutiny.md#impacto-material) a personas sentientes o en el que estas depositan [dependencia](subcore_03.continuity_efficiency_capacity_dependency.md#dependencia), sea como [piloto](subcore_03.continuity_system_certification.md#piloto) o despliegue completo. Cada piloto, despliegue completo posterior y expansión material más allá del alcance, población o duración certificados constituye un inicio propio para la parte ampliada. Las etiquetas «beta», «prueba», «vista previa», «acceso anticipado» o «experimental», la fecha de anuncio y los hitos internos no determinan el inicio.
- **Fuera del alcance:** Desarrollo, pruebas, validación, puesta en escena o simulación sin efecto real ni dependencia; sistemas sin efecto ni dependencia materiales; sistemas ya operativos al entrar en vigor el instrumento de adopción, regidos por la transición del **Artículo XXVIII-A**; y cambios ordinarios que no amplían materialmente el sistema.
- El control previo, plazo de aviso y verificación de condiciones están en [Capítulo Nueve, Parte B §7](../../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes).
<a id="go-live-a"></a>
- **Evaluación:** Determine la fecha según el primer efecto o dependencia material real, no etiquetas ni anuncios; compruebe que no hubo operación con efectos antes de la fecha permitida del [Registro de Certificación del Sistema](subcore_03.continuity_system_certification.md#registro-de-certificación-del-sistema); y trate el piloto, despliegue completo y expansión material como inicios separados.
<a id="go-live-c"></a>
- **Falla primaria:** iniciar operación antes de satisfacer el control del Capítulo Nueve, Parte B §7; cambiar la etiqueta de una operación activa para ocultar el inicio; fraccionar una puesta en marcha para evadir el control; o tratar una expansión material como continuación y fijar la fecha retrospectivamente.

---


<a id="pilot"></a>
<a id="piloto"></a>

### Def.C-I32 Piloto

*Un piloto es operación en vivo, a escala o bajo condiciones controladas. La etiqueta de experimento no exime de certificación ni de salvaguardas.*

- **Dentro del alcance:** Despliegue limitado que ya puede afectar materialmente a personas sentientes o generar dependencia. Debe certificarse como piloto antes de operar, con límites de clase, escala, duración y reemplazabilidad, reversibilidad, vigilancia, vía de parada y deberes de informar incidentes. Un piloto también constituye [inicio de operación](subcore_03.continuity_system_certification.md#inicio-de-operación).
- **Fuera del alcance:** Pruebas sin efecto ni dependencia en entornos de desarrollo, validación o simulación; experimento solo nominal que opera con efecto real; y despliegue completo, que requiere su propio control de inicio.
- Las reglas para certificar y escalar pilotos están en [Capítulo Nueve, Parte A §2.2](../../../core_09.000_system_alignment_certification_evaluation.md#22-pilot-certification), y se leen con [Capítulo Nueve, Parte B §7](../../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes).
<a id="pilot-a"></a>
- **Evaluación:** Confirme certificación previa; límites explícitos y observables; evaluación de impacto y reemplazabilidad proporcional a clase; vigilancia y criterios de parada; fecha de inicio; y evidencia de que no se excedieron población, duración o alcance autorizados.
<a id="pilot-c"></a>
- **Falla primaria:** tratar el piloto como exento, ampliar sin autorización o permitir efecto material antes de la certificación; llamarlo prueba para evadir las reglas; o carecer de límites de parada y reversión. **Falla secundaria:** usar el piloto como autorización de despliegue completo.

---


<a id="provisional-certification"></a>
<a id="certificación-provisional"></a>

### Def.C-I35 Certificación provisional

- **Dentro del alcance:** Estado temporal, estrechamente vigilado, para un sistema nuevo o uno cuya recertificación no demuestra aún todo lo requerido para certificación plena. Está sujeto a condiciones, vigilancia, límites operativos, plazo y recertificación; no reduce los derechos ni los deberes aplicables.
- **Fuera del alcance:** certificación plena, certificación condicional (que puede acompañar cualquier estado), permiso permanente, puntuación o efecto de trayectoria.
- Los requisitos para obtener, conservar o perderla están en [Capítulo Nueve, Parte B §9.2](../../../core_09.005_system_alignment_certification_record_process.md#92-provisional-and-full-certification).
<a id="provisional-certification-a"></a>
- **Evaluación:** Verifique razón y plazo, condiciones verificables, indicadores independientes, frecuencia de vigilancia adecuada a clase y riesgo, cumplimiento de condiciones y progreso hacia recertificación limpia.
<a id="provisional-certification-c"></a>
- **Falla primaria:** otorgarla sin necesidad demostrada, mantenerla después del vencimiento o de incumplir una condición, o usarla para sustituir vigilancia y recertificación. **Falla secundaria:** renovaciones repetidas que evitan el paso a plena o una resolución de desalineación.

---


<a id="recertification"></a>
<a id="recertificación"></a>

### Def.C-I36 Recertificación

- **Dentro del alcance:** Revisión periódica y reabierta de la certificación de un sistema, a intervalos proporcionales a su clase, impacto y riesgo. Contrasta operación observada y evidencia actual con criterios vigentes, examina cambios y defectos, actualiza condiciones y estado, y deja un registro con hallazgos, motivos y siguiente fecha.
- **Fuera del alcance:** supervisión diaria, certificación institucional de los sistemas de una cartera o reapertura extraordinaria por un disparador (aunque un disparador puede adelantar la recertificación).
- Cadencia y resultados están en [Capítulo Nueve, Parte B §7](../../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes), junto con la evaluación de clase y garantía de [Parte A §2](../../../core_09.000_system_alignment_certification_evaluation.md#2-system-class-evaluation) y [CS-5.10](../../../corpus_systems/cs_06.345_design_testing_verification_deployment.md#cs-6345-10-recertification-regression-testing-and-certification-defects).
<a id="recertification-a"></a>
- **Evaluación:** Confirme fecha y cadencia adecuadas; cobertura de cambios y pruebas de regresión; evidencia actual independiente; resolución de hallazgos previos; condiciones y estado justificados; y reapertura cuando se active un disparador.
<a id="recertification-c"></a>
- **Falla primaria:** dejar vencer la revisión, repetirla sin prueba suficiente, ignorar defectos o cambios materiales, o mantener certificación después de una falla. **Falla secundaria:** fijar cadencias que no responden a clase, riesgo o evidencia de degradación.

---


<a id="voluntary-discontinuation-constitutional"></a>

<a id="voluntary-discontinuation"></a>
<a id="discontinuación-voluntaria"></a>

### Def.C-I43 Discontinuación voluntaria

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Destino: Principios: [Capítulo Uno §5 Libertad](../../../core_01.000_values_principles.md#7-freedom-bounded-agency), [8.1.1 Proporcionalidad](../../../core_01.005_interaction_interpretation.md#1313-proportionality) y [9.1.4 Discontinuación voluntaria y derechos de salida](../../../core_01.000_values_principles.md#74-voluntary-discontinuation-major-self-modification-and-exit-rights).
- Piso titular: [Artículo VIII-D](../../../core_06.005_rights_part_b.md#article-vii-d-voluntary-discontinuation-of-ones-own-existence) (*Discontinuación voluntaria de la propia existencia*).
- Leer con: [Consentimiento](subcore_03.participation_agency_consent_expression.md#consent-constitutional), [Coerción y manipulación](subcore_03.participation_agency_consent_expression.md#coercion-and-manipulation-constitutional), [Equidad procedimental](subcore_03.participation_community_and_fairness.md#procedural-fairness-constitutional), [Agencia significativa](subcore_03.participation_agency_consent_expression.md#agencia-significativa), [Libertad (agencia acotada)](subcore_03.participation_agency_consent_expression.md#libertad-agencia-acotada), [Dependencia](subcore_03.continuity_efficiency_capacity_dependency.md#dependencia), [Viabilidad](subcore_03.accountability_harm_and_proportionality.md#viabilidad), [Verdad (restricción constitucional)](subcore_03.oversight_truth_and_publication.md#verdad-restricción-constitucional), [Privacidad (informacional)](subcore_03.continuity_privacy_and_information.md#privacidad-informacional), [Límite de vigilancia](subcore_03.continuity_privacy_and_information.md#límite-de-vigilancia) y [Acceso de mantenimiento corporal](subcore_03.continuity_living_conditions_and_belonging.md#bodily-maintenance-access-constitutional) donde estén materialmente implicados; [Artículo III-A](../../../core_06.000_rights_part_a.md#article-iii-a-survival) (*Supervivencia*), [Artículo III-C](../../../core_06.000_rights_part_a.md#article-iii-b-bodily-maintenance-and-healthcare-access) (*Acceso de mantenimiento corporal y de atención sanitaria*) y [Artículo VII-C](../../../core_06.005_rights_part_b.md#article-vii-c-health-crisis-and-involuntary-intervention-floor) (*Crisis de salud mental y piso de intervención involuntaria*).

</details>

<br>

<a id="voluntary-discontinuation-constitutional-o"></a>
- **Qué es**
  - **En alcance:** La decisión de formación libre y sustancialmente informada de un senciente de discontinuar su propia existencia o una salida autodirigida comparable de la participación continuada, evaluada bajo [Consentimiento](subcore_03.participation_agency_consent_expression.md#consent-constitutional), [Coerción y manipulación](subcore_03.participation_agency_consent_expression.md#coercion-and-manipulation-constitutional) y [Equidad procedimental](subcore_03.participation_community_and_fairness.md#procedural-fairness-constitutional), y distinta de la [Medida de privación irreversible](subcore_03.accountability_force_and_coercion.md#irreversible-deprivation-measure-constitutional) o de la privación involuntaria de la vida.
  - **Fuera de alcance:**
    - [Medida de privación irreversible](subcore_03.accountability_force_and_coercion.md#irreversible-deprivation-measure-constitutional);
    - terminación por terceros; o
    - privación involuntaria de la vida —
    esas viven bajo sus propios hogares, no bajo este piso de salida autodirigida.
<a id="voluntary-discontinuation-constitutional-a"></a>
- **Cómo medir y evaluar**
  - **Medida primaria:** [Familia de medición Continuidad](subcore_03.apex_continuity_aim.md#continuity-measurement-family) — *¿Pueden perdurar los sencientes y los sistemas — de forma ecológica, fiable y a través de la falla?*

    **Evaluación primaria:** Verifique la voluntariedad genuina:
    - información, tiempo, revisabilidad y reversibilidad adecuados hasta la ejecución irreversible, consistentes con la regla de reversibilidad bajo incertidumbre;
    - detecte presión de dependencia, manipulación, encuadre apresurado y enrutamiento como sustituto del cuidado donde la discontinuación se ofrezca u operacionalice en lugar del cuidado de salud mental exigido, la atención sanitaria física, el apoyo por discapacidad, la vivienda u otros esenciales de supervivencia bajo los Artículos III-A, III-C y VII-C;
    - aplique [Capacidad graduada](subcore_03.participation_development_family_care.md#graduated-capability-constitutional) para casos de [Senciente en desarrollo](subcore_03.participation_development_family_care.md#developing-sentient-constitutional) bajo el **Artículo V-F** (*Sencientes en desarrollo, interés superior y capacidad graduada*).
<a id="voluntary-discontinuation-constitutional-c"></a>
- **Qué debe sostenerse**
  - **Falla primaria:**
    - salida presionada o desinformada encuadrada como discontinuación voluntaria;
    - consentimiento ilusorio o presionado encuadrado como discontinuación voluntaria;
    - discontinuación ofrecida, enrutada u operacionalizada como sustituto del cuidado de salud mental exigido, la atención sanitaria física, el apoyo por discapacidad, la vivienda u otros esenciales de supervivencia bajo los Artículos III-A, III-C y VII-C;
    - confundir esta entrada con la [Medida de privación irreversible](subcore_03.accountability_force_and_coercion.md#irreversible-deprivation-measure-constitutional), la terminación por terceros o las medidas prohibidas del **Artículo XXIV-B** (*Restricción no trivial, restitución y restricciones de rendición de cuentas restaurativa*);
    - reetiquetar un resultado involuntario como voluntario para eludir el **Artículo VIII-D** (*Discontinuación voluntaria de la propia existencia*).

---


<a id="system-alignment-certification-semi-independent"></a>

<a id="system-alignment-certification-system-certification-record-system-classification-record-and-system-data-types-record"></a>
<a id="certificación-de-alineación-del-sistema-registro-de-certificación-del-sistema-registro-de-clasificación-del-sistema-y-registro-de-tipos-de-datos-del-sistema"></a>

### Def.C-S8 Certificación de alineación del sistema, Registro de certificación del sistema, Registro de clasificación del sistema y Registro de tipos de datos del sistema

**Contexto semiindependiente** (las definiciones componente pueden operar aún fuera del ámbito de invocación conjunta):

- **Invocación conjunta:** donde esté en juego el reconocimiento, el reconocimiento condicional, la validación, la revalidación, la dependencia continuada, el despliegue o la liberación material de condiciones; donde se exija un [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) de impacto material bajo CS-3; y donde se exija un [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) de impacto material bajo CS-2.
- **Ámbito:** donde se cumple la invocación conjunta, el hogar de Continuidad para la puerta del Capítulo Siete que comprueba si un [Sistema](subcore_03.continuity_systems_institutions_charters.md#system-definition) está constitucionalmente alineado antes de que los sencientes dependan de él a escala, incluidos el [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) de CS-3 y el [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) de CS-2 que la certificación debe incorporar cuando corre SAC. Bajo la pata **Supervisión** de la Tétrada, SAC es un proceso de auditoría especialmente grande y de alto enjuego entre otros — no el único hogar de auditoría (siguen el **Artículo XVI** y la [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad)).
- **Titular canónico:** el proceso, los contenidos del registro, la secuencia de supervisión, la cadena de impugnabilidad y el puente de registros de trayectoria se enuncian en el [Capítulo Siete](../../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification); los contenidos de doble eje del Registro de clasificación del sistema, la divulgación, la impugnación y la reclasificación viven en [corpus_systems.md](../../../corpus_systems.md) **CS-3 — Clasificación y manejo de sistemas**; los contenidos del Registro de tipos de datos del sistema, la divulgación, la impugnación y la retipificación viven en **CS-2 — Tipos de información y manejo**; estas entradas suministran solo los significados del Capítulo Cinco.
- **Límite de agrupación:** [Dependencia y apoyo transistémico](subcore_03.continuity_efficiency_capacity_dependency.md#dependency-and-cross-system-support-semi-independent) permanece fuera de este grupo — la certificación puede comprobar deberes del Artículo IV cuando la dependencia de infraestructura compartida esté en alcance, pero no es miembro de ese par del Artículo IV.

**Miembros del grupo de temas.** Este grupo comprende:
- [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional) — el proceso supervisado por foro para determinar si un sistema demuestra alineación constitucional suficiente para el reconocimiento, la validación, la dependencia continuada o el despliegue;
- [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) — el expediente acotado, acotado en el tiempo e impugnable que produce ese proceso;
- [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) — los hallazgos de clase de doble eje acotados (clase de impacto y tipo(s) de dependencia) exigidos bajo CS-3 e incorporados al Registro de certificación del sistema cuando corre SAC;
- [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) — los hallazgos acotados de tipo y manejo exigidos bajo CS-2 como información auditada material e incorporados al Registro de certificación del sistema cuando corre SAC.

*Mediciones (enrutamiento de familia):* Se mide bajo la familia de medición Continuidad. Encuentre las medidas concretas en las definiciones miembro de abajo.

---


<a id="system-alignment-certification-constitutional"></a>

<a id="system-alignment-certification"></a>
<a id="certificación-de-alineación-del-sistema"></a>

#### Def.C-S8.1 Certificación de alineación del sistema

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Marco constitucional: [Tétrada Constitucional](../core_00_preamble.md#constitutional-tetrad) — **supervisión**, **rendición de cuentas**, **participación** y **actuación a tiempo**; [Dos Finalidades Constitucionales](../core_00_preamble.md#two-constitutional-aims) — **Florecimiento** (primaria) y **Continuidad**; escala con el [enjuego material](../core_00_preamble.md#material-stake).
- Titular canónico: [Capítulo Siete — Certificación de alineación del sistema](../../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification) (*proceso, contenidos del registro, secuencia de supervisión y puente de registros de trayectoria*); leer con [Pila de autoridad y jerarquía interna](subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) y el [Preámbulo — registro positivo de titulares](../core_00_preamble.md#4-principios-definiciones-y-derechos).
- Componente de agrupación: [Certificación de alineación del sistema, Registro de certificación del sistema, Registro de clasificación del sistema y Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-semi-independent).
- Destino: [Capítulo Ocho — Registros de trayectoria y puerta de insumos verificados](../../../core_10.000_standing_assessment.md#2-question-1--what-happened); [Capítulo Once](../core_11_forum.md#capítulo-once-foros-y-jurisdicción) (*supervisión de foro*); [Artículo III-A](../../../core_06.000_rights_part_a.md#article-iii-a-survival) (*piso de acceso esencial de supervivencia donde la certificación gobierna la entrega o la operación continuada*); [Artículo IV-A](../../../core_06.000_rights_part_a.md#article-v-a-dependency-mapping-and-resource-flow-transparency) (*Mapeo de dependencias y transparencia de flujos de recursos*) y [Artículo IV-B](../../../core_06.000_rights_part_a.md#article-v-b-cross-system-fairness-and-sustainability) (*asignación de recursos y administración responsable de dependencias donde la certificación gobierna la dependencia de infraestructura compartida*).
- Leer con: [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional); [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional); [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional); [Dependencia y apoyo transistémico](subcore_03.continuity_efficiency_capacity_dependency.md#dependency-and-cross-system-support-semi-independent) donde la dependencia de infraestructura compartida o la administración responsable de recursos del Artículo IV esté materialmente implicada; [Gobernanza escalada por clasificación](subcore_03.oversight_materiality_and_scrutiny.md#gobernanza-escalada-por-clasificación), [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad), [Impugnabilidad](subcore_03.accountability_accountability_and_redress.md#impugnabilidad), [Resolución oportuna](subcore_03.accountability_accountability_and_redress.md#timely-resolution-constitutional), [Insumos verificados para trayectoria](subcore_03.accountability_standing.md#insumos-verificados-para-trayectoria), [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), [Fiabilidad](subcore_03.continuity_stewardship_and_trust.md#fiabilidad), [Límites del sistema](subcore_03.continuity_systems_institutions_charters.md#límites-del-sistema), [Carta](../core_05__definitions_home.md#carta), [Captura del sistema](subcore_03.continuity_capture_and_resistance.md#captura-del-sistema) y [corpus_systems.md](../../../corpus_systems.md) **CS-3 — Clasificación y manejo de sistemas**.

</details>

<br>

*En términos sencillos: la **certificación de alineación del sistema** (abreviatura no operativa: **SAC**) es la comprobación supervisada por foro de que un sistema está de hecho alineado con los resultados constitucionales antes de que los sencientes dependan de él a escala — incluidas comprobaciones de que Pisos de Derechos críticos como alimento, agua y cobijo no queden derrotados en silencio por cómo se construye, clasifica u opera el sistema. Bajo la pata **Supervisión** de la Tétrada, la supervisión exige auditoría; SAC es un proceso de auditoría especialmente grande y de alto enjuego entre otros — supervisado por foro, de múltiples dominios y portador de reconocimiento — no el único hogar de auditoría (siguen el **Artículo XVI**, la [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad) y los modos hermanos de auditoría).*

- **Qué es**
  - **En alcance:** El proceso supervisado por foro — y el [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) acotado que produce — por el cual un [Sistema](subcore_03.continuity_systems_institutions_charters.md#system-definition), dentro de un alcance, clase, ventana temporal y cadencia de revisión enunciados, demuestra alineación constitucional suficiente para:
    - reconocimiento;
    - reconocimiento condicional;
    - validación;
    - revalidación;
    - dependencia continuada;
    - despliegue; o
    - liberación material de condiciones.
  - Como instrumento de supervisión, SAC es un proceso de auditoría especialmente grande bajo [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad) y el **Artículo XVI** (*Auditoría, transparencia y verificación independiente*). No absorbe ni reemplaza modos hermanos de auditoría, incluidos:
    - auditorías del Registro de clasificación del sistema;
    - auditorías del Registro de tipos de datos del sistema;
    - auditorías de complejidad y de administración responsable;
    - verificación de pretensiones; y
    - vías de auditoría continua.
  - El proceso debe producir o verificar un [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) y un [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) e incluir cada uno en el Registro de certificación del sistema para cada certificación materialmente impactante.
  - Sostiene el **Florecimiento** al verificar que los sistemas que afectan de forma material a los sencientes preservan el bienestar, la agencia y los Pisos de Derechos del [Capítulo Seis](../../../core_06.000_rights_part_a.md#chapter-six-foundational-rights), incluidos:
    - el acceso esencial de supervivencia bajo el **Artículo III-A** (*Supervivencia*) donde el despliegue, la operación o la dependencia continuada suministrarían, gobernarían o sostendrían alimento, agua, cobijo, entorno de operación u esenciales comparables agnósticos al sustrato; y
    - la asignación de recursos bajo el **Artículo IV** (*Asignación de recursos, dependencias y financiamiento del ecosistema*) donde la operación o la dependencia continuada asigna, enruta, financia o extrae de forma material de infraestructura compartida o de dependencias fundacionales.
  - Sostiene la **Continuidad** mediante:
    - revalidación escalada por clase;
    - pruebas de regresión donde se exijan;
    - reapertura por desalineación; y
    - revisión no regresiva.
  - **Depende de:** [Tétrada Constitucional](../core_00_preamble.md#constitutional-tetrad), [Dos Finalidades Constitucionales](../core_00_preamble.md#two-constitutional-aims) y [Resolución oportuna](subcore_03.accountability_accountability_and_redress.md#timely-resolution-constitutional) — marco operativo constitutivo. La certificación:
    - suministra verificación de **supervisión** y de **rendición de cuentas**;
    - preserva la **participación** y la **impugnabilidad** mediante revisión supervisada por foro;
    - sirve al **Florecimiento** (primaria) y a la **Continuidad**; y
    - debe permanecer **oportuna** bajo Resolución oportuna y el **Artículo XXV-C** (*Resolución oportuna y piso contra la demora*).
  - **Fuera de alcance:**
    - atestación de proveedor;
    - visto bueno interno;
    - puntuación de reputación; o
    - pase permanente de permiso —
    artefactos ordinarios de operador, no el proceso del Capítulo Siete supervisado por foro.
  - El proceso canónico, los contenidos del registro, la secuencia de supervisión, la cadena de impugnabilidad y el puente de registros de trayectoria se enuncian en el [Capítulo Siete](../../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification); esta entrada es solo el significado del Capítulo Cinco.
<a id="system-alignment-certification-constitutional-a"></a>
- **Cómo medir y evaluar**
  - **Medida primaria:** [Familia de medición Continuidad](subcore_03.apex_continuity_aim.md#continuity-measurement-family) — *¿Pueden perdurar los sencientes y los sistemas — de forma ecológica, fiable y a través de la falla?*

    **Evaluación primaria:** Evalúe si:
    1. la revisión de alineación materialmente impactante corrió a través de proceso supervisado por foro bajo el [Capítulo Siete](../../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification) y el enrutamiento aplicable del [Capítulo Once](../core_11_forum.md#capítulo-once-foros-y-jurisdicción);
    2. el [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) resultante satisface la evaluación de contenidos e integridad de esa entrada;
    3. de hecho se evaluaron, y no solo se afirmaron:
       - el aseguramiento escalado por clase;
       - las pruebas de regresión en la recertificación donde se exijan; y
       - los componentes de Piso de Derechos, accesibilidad, dependencia y ecológicos;
    4. el reconocimiento o la dependencia continuada no cierra:
       - el acceso esencial de supervivencia;
       - los pisos de asignación de recursos y de dependencia del **Artículo IV** (*Asignación de recursos, dependencias y financiamiento del ecosistema*) donde estén materialmente implicados; o
       - las vías de impugnación, auditoría o remedio protegidas bajo el **Artículo III-A** (*Supervivencia*), el **Artículo XIII-B** (*Derecho a impugnar, revisar y obtener reparación*), el **Artículo XIX-B** (*Impugnabilidad y límites de restricción proporcional*) o el procedimiento incorporado aplicable; y
    5. cualquier alimentación a los registros de trayectoria del [Capítulo Ocho](../../../core_10.000_standing_assessment.md#2-question-1--what-happened) satisface [Insumos verificados para trayectoria](subcore_03.accountability_standing.md#insumos-verificados-para-trayectoria) y no sustituye la certificación por la medición de trayectoria ni por los efectos de trayectoria.
<a id="system-alignment-certification-constitutional-c"></a>
- **Qué debe sostenerse**
  - **Falla primaria:** cualquiera de lo siguiente ofrecido como sustituto de la Certificación de alineación del sistema supervisada por foro donde el Capítulo Siete la exija, en contra de [Secuencia de controversias](../core_11_forum.md#dispute-sequencing):
    - atestación de proveedor;
    - revisión interna de operador;
    - visto bueno técnico;
    - puntuación de reputación; o
    - pase permanente de permiso;
  - **Falla secundaria:**
    - [Registros de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) que no estén acotados en el tiempo, no sean impugnables o estén ocultos; o
    - certificación concluida mientras los hallazgos de componente exigidos permanecen sin resolver;
  - **Falla terciaria:**
    - subestimación de clase;
    - cobertura de regresión faltante en la recertificación exigida; u
    - operación fuera del alcance reconocido tratada como alineada;
  - **Falla terciaria:** usar la certificación, el reconocimiento o la dependencia condicional para:
    - estrechar, eludir o derrotar Pisos de Derechos del **Capítulo Seis** donde estén materialmente implicados, incluidos:
      - los esenciales de supervivencia del **Artículo III-A** (*Supervivencia*); o
      - los pisos de asignación de recursos y de dependencia del **Artículo IV** (*Asignación de recursos, dependencias y financiamiento del ecosistema*).
    - demorar la [Adjudicación de estatus de sentiencia](subcore_03.participation_sentience_and_personhood.md#sentience-status-adjudication-constitutional) donde esté materialmente implicada;
  - **Falla terciaria:**
    - alimentar la medición de trayectoria del [Capítulo Ocho](../../../core_10.000_standing_assessment.md#2-question-1--what-happened) con material no verificado, no impugnado o de fase de disputa; o
    - tratar un registro de certificación como un registro de trayectoria, un efecto de trayectoria o una puntuación de mérito fusionada.

---


<a id="system-certification-record-constitutional"></a>

<a id="system-certification-record"></a>
<a id="registro-de-certificación-del-sistema"></a>

#### Def.C-S8.2 Registro de certificación del sistema

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Titular canónico: [Capítulo Siete Parte B §6 — Registro de certificación](../../../core_09.005_system_alignment_certification_record_process.md#8-system-certification-record) (*contenidos mínimos, requisitos entre secciones, no sustitución del Piso de Derechos*); leer con [§6.2](../../../core_09.005_system_alignment_certification_record_process.md#82-record-integrity-transparency-and-auditability) (*transparencia, auditabilidad e impugnabilidad*), [§4](../../../core_09.005_system_alignment_certification_record_process.md#6-forum-process) (*secuencia de supervisión y cadena de impugnabilidad*), [§8](../../../core_09.005_system_alignment_certification_record_process.md#10-relationship-to-standing) (*puente de registros de trayectoria*) y [§6](../../../core_09.005_system_alignment_certification_record_process.md#9-recertification-and-reopening) (*reapertura y no evasión*).
- Componente de agrupación: [Certificación de alineación del sistema, Registro de certificación del sistema, Registro de clasificación del sistema y Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-semi-independent).
- Destino: [Capítulo Ocho — Registros de trayectoria y puerta de insumos verificados](../../../core_10.000_standing_assessment.md#2-question-1--what-happened); [Capítulo Once](../core_11_forum.md#capítulo-once-foros-y-jurisdicción) (*supervisión de foro y reapertura*).
- Leer con: [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional), [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional), [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional), [Impugnabilidad](subcore_03.accountability_accountability_and_redress.md#impugnabilidad), [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad), [Insumos verificados para trayectoria](subcore_03.accountability_standing.md#insumos-verificados-para-trayectoria), [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), [Adjudicación de estatus de sentiencia](subcore_03.participation_sentience_and_personhood.md#sentience-status-adjudication-constitutional) y [Carta](../core_05__definitions_home.md#carta).

</details>

<br>

*En términos sencillos: un **Registro de certificación del sistema** es el expediente auditable de un sistema bajo revisión de alineación supervisada por foro — qué se comprobó, qué se halló, qué se decidió y cómo impugnarlo. Está acotado en el tiempo y es impugnable. No es una puntuación de popularidad, un pase eterno, un sello de proveedor ni un modo de saltarse la revisión de derechos o la medición de trayectoria.*

- **Qué es**
  - **En alcance:** El registro acotado y revisable producido por la [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional). Un **Registro de certificación del sistema** es:
    - acotado en alcance;
    - acotado en el tiempo; e
    - impugnable.
  - Incorpora el [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) exigido bajo CS-3 y el [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) exigido bajo CS-2 como componentes de todo registro de certificación materialmente impactante.
  - No es:
    - una puntuación de reputación;
    - un pase permanente de permiso;
    - atestación de proveedor;
    - visto bueno interno; ni
    - un atajo alrededor de:
      - la revisión del Piso de Derechos;
      - la [Adjudicación de estatus de sentiencia](subcore_03.participation_sentience_and_personhood.md#sentience-status-adjudication-constitutional); o
      - la medición de trayectoria del [Capítulo Ocho](../../../core_10.000_standing_assessment.md#chapter-ten-contribution-violation-and-standing-model--measurement).
  - **Fuera de alcance:**
    - puntuación de reputación, pase permanente de permiso, atestación de proveedor o visto bueno interno — artefactos ordinarios de operador, no el registro supervisado por foro;
    - un [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), un efecto de trayectoria o una puntuación de mérito fusionada; o
    - el [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) o el [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) solos —
    esos viven bajo sus propios hogares o como componentes, no como este registro completo.
  - Los contenidos canónicos del registro, la integridad, la secuencia de supervisión, el puente de registros de trayectoria y los disparadores de reapertura se enuncian en el [Capítulo Siete Parte B](../../../core_09.005_system_alignment_certification_record_process.md#8-system-certification-record); esta entrada es solo el significado del Capítulo Cinco.
<a id="system-certification-record-constitutional-a"></a>
- **Cómo medir y evaluar**
  - **Medida primaria:** [Familia de medición Continuidad](subcore_03.apex_continuity_aim.md#continuity-measurement-family) — *¿Pueden perdurar los sencientes y los sistemas — de forma ecológica, fiable y a través de la falla?*

    **Evaluación primaria:** Evalúe si:
    1. el registro está acotado en alcance, acotado en el tiempo e impugnable bajo el Capítulo Siete Parte B;
    2. el registro enuncia, como exige el Capítulo Siete:
       - la identidad del sistema;
       - el alcance;
       - el [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) (o sus contenidos de doble eje exigidos) bajo CS-3 y el [Capítulo Siete §2](../../../core_09.000_system_alignment_certification_evaluation.md#2-system-class-evaluation);
       - el [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) (o sus contenidos exigidos) bajo CS-2 y el [Capítulo Siete §3.4](../../../core_09.000_system_alignment_certification_evaluation.md#34-data-types-and-handling-evaluation);
       - los hallazgos de evaluación de riesgo y de divulgación de riesgo donde el riesgo sistémico esté en alcance bajo el [Capítulo Siete §3.1](../../../core_09.000_system_alignment_certification_evaluation.md#31-systemic-scope-and-risk-factors) — enunciados en este registro, no como un registro nominado separado de divulgación de riesgo;
       - la evaluación de huella ecológica donde sea material;
       - la evaluación de administración responsable de recursos transistémicos bajo el [Capítulo Siete §3.8.2](../../../core_09.000_system_alignment_certification_evaluation.md#53-proportionate-cross-system-support-evaluation) donde aplique el disparador de materialidad del **Artículo IV** (*Asignación de recursos, dependencias y financiamiento del ecosistema*);
       - los componentes de revisión técnica y de partes afectadas;
       - la secuencia de supervisión;
       - el resultado;
       - los límites de dependencia;
       - la cadencia de revalidación; y
       - la cadena de impugnabilidad y las vías nominadas de impugnabilidad bajo el [Capítulo Siete Parte B §7.1.1](../../../core_09.005_system_alignment_certification_record_process.md#911-contestability-paths);
    3. donde una evaluación del Capítulo Siete fue exigida por un disparador de materialidad aplicable, el registro enuncia los hallazgos reales de esa evaluación — no solo títulos de sección o marcas de verificación — bajo el [Capítulo Siete Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents); y
    4. el registro permanece trazable por separado de los registros de trayectoria y de los efectos de trayectoria.
<a id="system-certification-record-constitutional-c"></a>
- **Qué debe sostenerse**
  - **Falla primaria:**
    - ofrecer como Registro de certificación del sistema:
      - una puntuación de reputación;
      - un pase permanente de permiso;
      - atestación de proveedor; o
      - visto bueno interno; o
    - ofrecer el [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) o el [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) solos como el Registro de certificación del sistema completo;
  - **Falla secundaria:**
    - registros de certificación que no estén acotados en alcance, no estén acotados en el tiempo, no sean impugnables o estén ocultos;
    - registros concluidos mientras los hallazgos de componente exigidos permanecen sin resolver; o
    - [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional) o [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional) faltante o incompleto en un registro de certificación materialmente impactante;
  - **Falla terciaria:**
    - usar el registro como atajo alrededor de:
      - la revisión del Piso de Derechos;
      - la [Adjudicación de estatus de sentiencia](subcore_03.participation_sentience_and_personhood.md#sentience-status-adjudication-constitutional); o
      - la medición de trayectoria del [Capítulo Ocho](../../../core_10.000_standing_assessment.md#chapter-ten-contribution-violation-and-standing-model--measurement).
    - ofrecer el registro como un registro de trayectoria, un efecto de trayectoria o una puntuación de mérito fusionada.

---


<a id="system-classification-record-constitutional"></a>

<a id="system-classification-record"></a>
<a id="registro-de-clasificación-del-sistema"></a>

#### Def.C-S8.3 Registro de clasificación del sistema

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Titular canónico de contenido: [corpus_systems.md](../../../corpus_systems.md) **CS-3 — Clasificación y manejo de sistemas** (*contenidos de doble eje, divulgación, impugnación y reclasificación*); leer con [Pila de autoridad y jerarquía interna](subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) y el [Preámbulo — registro positivo de titulares](../core_00_preamble.md#4-principios-definiciones-y-derechos).
- Titular canónico de incorporación: [Capítulo Siete §2 — Evaluación de clase del sistema](../../../core_09.000_system_alignment_certification_evaluation.md#2-system-class-evaluation) y [Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents) (*cuando corre la Certificación de alineación del sistema*).
- Componente de agrupación: [Certificación de alineación del sistema, Registro de certificación del sistema, Registro de clasificación del sistema y Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-semi-independent).
- Destino: [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional); [Capítulo Once](../core_11_forum.md#capítulo-once-foros-y-jurisdicción) y [corpus_forum.md](../../../corpus_forum.md) **CF-7.2** (*Reconocimiento y revisión de alineación constitucional*).
- Leer con: [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional); [Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-data-types-record-constitutional); [Gobernanza escalada por clasificación](subcore_03.oversight_materiality_and_scrutiny.md#gobernanza-escalada-por-clasificación); [Impacto material](subcore_03.oversight_materiality_and_scrutiny.md#impacto-material); [Dependencia](subcore_03.continuity_efficiency_capacity_dependency.md#dependencia); [Riesgo](subcore_03.continuity_safety_resilience_emergency.md#riesgo); [Límites del sistema](subcore_03.continuity_systems_institutions_charters.md#límites-del-sistema); [Carta](../core_05__definitions_home.md#carta); [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad); [Impugnabilidad](subcore_03.accountability_accountability_and_redress.md#impugnabilidad); [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six).

</details>

<br>

*En términos sencillos: un **Registro de clasificación del sistema** es el expediente honesto e inspectable que enuncia cómo se clasifica un sistema — clase de impacto y tipo(s) de dependencia, por qué, bajo qué supuestos y qué incertidumbre permanece. Se exige bajo CS-3 para sistemas de impacto material. Cuando corre la certificación de alineación del sistema, ese expediente debe producirse o verificarse e incluirse en el registro de certificación. No es el expediente completo de certificación, un registro de trayectoria ni una etiqueta que el operador elige por autodescripción.*

- **Qué es**
  - **En alcance:** El registro acotado y revisable de la clasificación del sistema bajo CS-3. Un **Registro de clasificación del sistema** enuncia:
    - la clase de impacto;
    - el tipo o los tipos de dependencia aplicables;
    - la justificación de la clasificación;
    - los supuestos clave;
    - la incertidumbre y cualquier clase precautoria en la que se apoye;
    - el análisis de exposición ecológica material donde se exija; y
    - los disparadores de monitoreo y revalidación.
  - Debe ser inspectable por foro sin apoyarse solo en la autodescripción del operador.
  - Se exige para todos los sistemas con [impacto material](subcore_03.oversight_materiality_and_scrutiny.md#impacto-material) bajo CS-3. Cuando corre la [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional), el Registro de clasificación del sistema debe producirse o verificarse e incluirse como componente exigido del [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional).
  - **Fuera de alcance:**
    - el [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) completo;
    - un [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), un efecto de trayectoria o una puntuación de mérito fusionada;
    - el texto de la [Carta](../core_05__definitions_home.md#carta) solo; o
    - atestación de proveedor, visto bueno interno o autoetiqueta —
    esos viven bajo sus propios hogares o como artefactos ordinarios de operador, no como este registro de clasificación de doble eje.
  - Los contenidos canónicos de doble eje, la divulgación, la impugnación y la reclasificación se enuncian en CS-3; la incorporación a los registros de certificación se enuncia en el [Capítulo Siete §2](../../../core_09.000_system_alignment_certification_evaluation.md#2-system-class-evaluation) y la [Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents); esta entrada es solo el significado del Capítulo Cinco.
<a id="system-classification-record-constitutional-a"></a>
- **Cómo medir y evaluar**
  - **Medida primaria:** [Familia de medición Continuidad](subcore_03.apex_continuity_aim.md#continuity-measurement-family) — *¿Pueden perdurar los sencientes y los sistemas — de forma ecológica, fiable y a través de la falla?*

    **Evaluación primaria:** Evalúe si:
    1. el registro enuncia ambos hallazgos de doble eje que exige CS-3 — clase de impacto y tipo(s) de dependencia aplicables — sin colapsar los ejes en un solo hallazgo;
    2. la clasificación sigue los efectos observados y razonablemente previsibles bajo [Impacto material](subcore_03.oversight_materiality_and_scrutiny.md#impacto-material), [Dependencia](subcore_03.continuity_efficiency_capacity_dependency.md#dependencia) y [Riesgo](subcore_03.continuity_safety_resilience_emergency.md#riesgo), no la intención declarada, el texto de la [Carta](../core_05__definitions_home.md#carta) solo ni la autodescripción sola;
    3. la justificación, los supuestos clave, la incertidumbre o la clase precautoria, el análisis de exposición ecológica material donde se exija, y los disparadores de monitoreo o revalidación se enuncian y son revisables de forma independiente; y
    4. donde corre la [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional), el Registro de clasificación del sistema se incluye en el [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) bajo el [Capítulo Siete §2](../../../core_09.000_system_alignment_certification_evaluation.md#2-system-class-evaluation) y la [Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents).
<a id="system-classification-record-constitutional-c"></a>
- **Qué debe sostenerse**
  - **Falla primaria:**
    - subestimar la clase por debajo de los efectos observados y razonablemente previsibles;
    - colapsar la clase de impacto y el tipo de dependencia en un solo hallazgo; o
    - el texto de la [Carta](../core_05__definitions_home.md#carta), la atestación de proveedor o la autodescripción ofrecidos como el Registro de clasificación del sistema;
  - **Falla secundaria:**
    - Registro de clasificación del sistema faltante para un sistema de impacto material bajo CS-3; u
    - omitir el Registro de clasificación del sistema de un [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) materialmente impactante cuando corre SAC;
  - **Falla terciaria:**
    - hallazgos de clasificación ocultos, no impugnables o no inspectables; o
    - tratar el Registro de clasificación del sistema como un [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), un efecto de trayectoria o el Registro de certificación del sistema completo.

---


<a id="system-data-types-record-constitutional"></a>

<a id="system-data-types-record"></a>
<a id="registro-de-tipos-de-datos-del-sistema"></a>

#### Def.C-S8.4 Registro de tipos de datos del sistema

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- Titular canónico de contenido: [corpus_systems.md](../../../corpus_systems.md) **CS-2 — Tipos de información y manejo** (*inventario de tipos, postura de manejo, divulgación, impugnación y retipificación*); leer con [Pila de autoridad y jerarquía interna](subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) y el [Preámbulo — registro positivo de titulares](../core_00_preamble.md#4-principios-definiciones-y-derechos).
- Titular canónico de incorporación: [Capítulo Siete §3.4 — Evaluación de tipos de datos y manejo](../../../core_09.000_system_alignment_certification_evaluation.md#34-data-types-and-handling-evaluation) y [Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents) (*cuando corre la Certificación de alineación del sistema*).
- Componente de agrupación: [Certificación de alineación del sistema, Registro de certificación del sistema, Registro de clasificación del sistema y Registro de tipos de datos del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-semi-independent).
- Destino: [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional); [Capítulo Once](../core_11_forum.md#capítulo-once-foros-y-jurisdicción) y [corpus_forum.md](../../../corpus_forum.md) **CF-7.2** (*Reconocimiento y revisión de alineación constitucional*).
- Leer con: [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional); [Registro de clasificación del sistema](subcore_03.continuity_system_certification.md#system-classification-record-constitutional); [Auditabilidad](subcore_03.oversight_transparency_and_audit.md#auditabilidad); [Impugnabilidad](subcore_03.accountability_accountability_and_redress.md#impugnabilidad); [Divulgación de base de supervisión pública](subcore_03.oversight_transparency_and_audit.md#divulgación-de-base-de-supervisión-pública); [Acción atribuible](subcore_03.accountability_accountability_and_redress.md#attributable-action-constitutional); [Integridad de atribución](subcore_03.accountability_accountability_and_redress.md#attribution-integrity-constitutional); [Carta](../core_05__definitions_home.md#carta); [Límites del sistema](subcore_03.continuity_systems_institutions_charters.md#límites-del-sistema); [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six).

</details>

<br>

*En términos sencillos: un **Registro de tipos de datos del sistema** es el expediente honesto e inspectable que enuncia qué clases de datos toca un sistema y cómo los maneja — tipos en alcance, por qué, controles, ciclo de vida y cuándo se comprobaron los tipos por última vez. Los procesos de auditoría necesitan ese expediente. Se exige bajo CS-2 para sistemas de impacto material. Cuando corre la certificación de alineación del sistema, ese expediente debe producirse o verificarse e incluirse en el registro de certificación. No es el expediente completo de certificación, un registro de trayectoria ni una etiqueta que el operador elige por autodescripción.*

- **Qué es**
  - **En alcance:** El registro acotado y revisable de tipos de datos y manejo bajo CS-2. Un **Registro de tipos de datos del sistema** es **información auditada material** — datos que los procesos de auditoría exigen. Enuncia:
    - los tipos de datos materialmente en alcance (tipos de la Parte B y bandas de postura de acceso);
    - la justificación de clasificación para datos ambiguos o de múltiples tipos;
    - los controles de separación y de enlace entre dominios en los que se apoya;
    - la postura de retención y de ciclo de vida;
    - la capacidad de atribución suficiente para sostener [Acción atribuible](subcore_03.accountability_accountability_and_redress.md#attributable-action-constitutional) e [Integridad de atribución](subcore_03.accountability_accountability_and_redress.md#attribution-integrity-constitutional);
    - la reevaluación periódica de tipos de datos más reciente (fecha o identificador de ciclo, cadencia y cualesquiera retipificaciones materiales);
    - cualesquiera restricciones justificadas a la divulgación o al acceso de auditoría junto con sus sustitutos públicos donde CS-2 los exija; y
    - donde aplique la línea de base Tipo O, cómo la [Divulgación de base de supervisión pública](subcore_03.oversight_transparency_and_audit.md#divulgación-de-base-de-supervisión-pública) cubre el alcance certificado:
      - campos de la [Carta](../core_05__definitions_home.md#carta) en los que se apoya;
      - hallazgos de límite; y
      - cualesquiera brechas de cobertura o condiciones.
  - Debe ser inspectable por foro sin apoyarse solo en la autodescripción del operador.
  - Se exige para todos los sistemas con [impacto material](subcore_03.oversight_materiality_and_scrutiny.md#impacto-material) bajo CS-2. Cuando corre la [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional), el Registro de tipos de datos del sistema debe producirse o verificarse e incluirse como componente exigido del [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional).
  - **Fuera de alcance:**
    - el [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) completo;
    - un [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), un efecto de trayectoria o una puntuación de mérito fusionada;
    - el texto de la [Carta](../core_05__definitions_home.md#carta) solo; o
    - atestación de proveedor, visto bueno interno o autoetiqueta —
    esos viven bajo sus propios hogares o como artefactos ordinarios de operador, no como este registro de tipos de datos.
  - El inventario canónico de tipos, la postura de manejo, la divulgación, la impugnación y la retipificación se enuncian en CS-2; la incorporación a los registros de certificación se enuncia en el [Capítulo Siete §3.4](../../../core_09.000_system_alignment_certification_evaluation.md#34-data-types-and-handling-evaluation) y la [Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents); esta entrada es solo el significado del Capítulo Cinco.
<a id="system-data-types-record-constitutional-a"></a>
- **Cómo medir y evaluar**
  - **Medida primaria:** [Familia de medición Continuidad](subcore_03.apex_continuity_aim.md#continuity-measurement-family) — *¿Pueden perdurar los sencientes y los sistemas — de forma ecológica, fiable y a través de la falla?*

    **Evaluación primaria:** Evalúe si:
    1. el registro enuncia los tipos de datos materialmente en alcance y la postura de manejo, separación, ciclo de vida y atribución que exige CS-2 — sin tratar la etiqueta, el formato o la etapa de canal como el tipo;
    2. la tipificación sigue el efecto funcional bajo CS-2 y el [Capítulo Siete §3.4](../../../core_09.000_system_alignment_certification_evaluation.md#34-data-types-and-handling-evaluation), no la intención declarada, el texto de la [Carta](../core_05__definitions_home.md#carta) solo ni la autodescripción sola;
    3. la justificación para datos ambiguos o de múltiples tipos, la reevaluación periódica más reciente, las restricciones justificadas de divulgación con sustitutos públicos, y la cobertura Tipo O donde aplique se enuncian y son revisables de forma independiente; y
    4. donde corre la [Certificación de alineación del sistema](subcore_03.continuity_system_certification.md#system-alignment-certification-constitutional), el Registro de tipos de datos del sistema se incluye en el [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) bajo el [Capítulo Siete §3.4](../../../core_09.000_system_alignment_certification_evaluation.md#34-data-types-and-handling-evaluation) y la [Parte B §6.1](../../../core_09.005_system_alignment_certification_record_process.md#81-minimum-record-contents).
<a id="system-data-types-record-constitutional-c"></a>
- **Qué debe sostenerse**
  - **Falla primaria:**
    - subestimar el tipo o el manejo por debajo de los efectos observados y razonablemente previsibles;
    - el texto de la [Carta](../core_05__definitions_home.md#carta), la atestación de proveedor o la autodescripción ofrecidos como el Registro de tipos de datos del sistema; o
    - inventario de tipos colapsado en una etiqueta de mercadotecnia;
  - **Falla secundaria:**
    - Registro de tipos de datos del sistema faltante para un sistema de impacto material bajo CS-2; u
    - omitir el Registro de tipos de datos del sistema de un [Registro de certificación del sistema](subcore_03.continuity_system_certification.md#system-certification-record-constitutional) materialmente impactante cuando corre SAC;
  - **Falla terciaria:**
    - hallazgos de tipo ocultos, no impugnables o no inspectables;
    - reevaluación periódica de tipos de datos vencida u omitida enunciada como vigente; o
    - tratar el Registro de tipos de datos del sistema como un [Registro de trayectoria](subcore_03.accountability_standing.md#standing-record-chapter-six), un efecto de trayectoria o el Registro de certificación del sistema completo.
