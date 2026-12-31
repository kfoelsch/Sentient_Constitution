<!-- locale: es -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Clasificación como custodio

<details>
<summary><strong><span style="color: #2563eb;">Rastreo</span></strong></summary>

- Aguas arriba:
  - **Redacción y funciones:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Contrato de definición de dos capas (abstracción vinculante y detalle del titular)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*Prefacio de definición de funciones*);
    - [Custodio de sistemas críticos](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Función de custodia](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Clases:**
    - [Subnúcleo 8-A §6 Tipos de dependencia](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subnúcleo 8-A §4 Determinación de la clase del sistema](subcore_08.010_system_classification.md#4-finding-the-system-class).
- Aguas abajo: [§7 Niveles de criticidad de custodia](#7-stewardship-criticality-levels); [CS-19.305 §13 Relación con las clases de sistemas](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- Leer junto con:
  - [Subnúcleo 8-A §3.3 Líneas de tiempo de supervivencia](subcore_08.010_system_classification.md#33-survival-timeframes), [Subnúcleo 8-G §9.1 Fallo y resiliencia](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), y [Continuidad](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*integridad y divulgación de dependencias*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Niveles de custodia de sistemas críticos*).

</details>

<br>

*En términos sencillos: la condición de custodio sigue la clase del sistema que realmente opera, recupera o controla. La Clase A o B, o una dependencia Dep-A o Dep-B de una de ellas, lo convierte en Custodio de Sistemas Críticos. La Clase C solo si se ha convertido en un cuello de botella. Las cuatro pruebas siguientes demuestran esa relación y no constituyen un segundo esquema de clasificación.*

La función de [Custodio de sistemas críticos](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) determina quién cuenta como custodio. Esta sección añade las pruebas de nivel de sistemas que precisan esa función. [§7 Niveles de criticidad de custodia](#7-stewardship-criticality-levels) determina la exigencia de los deberes.

Las pruebas utilizan el [Registro de clasificación del sistema](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) del sistema afectado, su **clase de impacto** ([Subnúcleo 8-A §4 Determinación de la clase del sistema](subcore_08.010_system_classification.md#4-finding-the-system-class)) y sus **tipos de dependencia** ([Subnúcleo 8-A §6 Tipos de dependencia](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). No crean una escala de clases de sistemas separada. Las reglas de propiedad y cadena figuran en [CS-19.305 §13 Relación con las clases de sistemas](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

Una organización es **Custodio de Sistemas Críticos** si se cumple cualquiera de estas condiciones:

- **Custodia un sistema de Clase A o B:** custodiar un sistema significa operarlo, gobernarlo, recuperarlo o tener autoridad material sobre él.
- **Custodia una dependencia Dep-A o Dep-B de un sistema de Clase A o B:** incluye un componente concentrado, una capa de infraestructura o una vía de restauración sin la cual esos sistemas no pueden operar, recuperarse ni gobernarse. Véanse [Subnúcleo 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) y [Subnúcleo 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **Custodia un sistema o dependencia de Clase C y cumple al menos un indicador de relación:** este es el caso de «Clase C condicionada».
  - **Cuellos de botella:** la organización suele ser un cuello de botella para dependientes de Clase A o B, o para la coordinación de Clase C que los seres sintientes no pueden sustituir en el plazo requerido.
  - **Daño comparable:** también se aplica cuando el fallo o retirada de la organización dañaría a los dependientes tanto como un fallo de Clase B, impidiéndoles mantener la función básica incluso en modos degradados.

Otras reglas que se derivan:

- Un operador de Clase C que no cumple un indicador de relación sigue sujeto a los deberes ordinarios de su clase en [Subnúcleo 8-G Duties Obligaciones por clase de sistema](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class), sin la capa adicional de **CS-19.305** (*Custodia de sistemas críticos*).
- Si una capa de Clase C se ha vuelto indispensable para una función de Clase A o B, reclasifique el sistema conforme a [Subnúcleo 8-A §5.2 Clase B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) y aplique la presunción de Clase A o B.
- Las Clases L y P no convierten por sí solas a una organización en custodio.

**Indicadores de relación.** Cualquiera basta para mostrar la relación de Clase A/B o de Clase C condicionada. Ninguno sustituye la determinación de la clase del sistema:

- Tiene control exclusivo o muy concentrado sobre la operación, mantenimiento o componentes críticos.
- Posee conocimientos, acceso o autoridad que nadie más puede aportar para la continuidad o recuperación.
- Es un cuello de botella en vías de intervención, anulación o restauración que no pueden eludirse dentro del plazo requerido.
- Su fallo crearía un riesgo de nivel de sistema comparable al fallo parcial de la clase afectada.

**No todo proveedor.** Un proveedor de [Subnúcleo 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) o [Subnúcleo 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency), o cualquier otro colaborador limitado y sustituible, no se convierte en custodio solo por aparecer en una cadena de dependencia A/B.
