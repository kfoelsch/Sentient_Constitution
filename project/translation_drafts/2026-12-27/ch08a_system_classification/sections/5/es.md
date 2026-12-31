<!-- locale: es -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Pruebas de las clases de sistema

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- **Rutas temáticas:**
  - [§3](#3-how-to-classify-a-system) (*Cómo clasificar un sistema*).
  - [§6](#6-dependency-types-dep-ap) (*Tipos de dependencia* — a menudo coinciden con la clase del sistema).
  - [§3.3 Plazos de supervivencia](#33-survival-timeframes), [Subnúcleo 8-G §9.1 Fallo y resiliencia](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), y [Subnúcleo 8-G §9.2 Continuidad](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Gobernanza, divulgación e impugnación de la clasificación*).
- **Leer junto con:**
  - **Términos de implementación:**
    - **Comprensibilidad y divulgación:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Custodia de la comprensibilidad y la complejidad*); **Artículo XX** (*Custodia de la comprensibilidad y la complejidad*);
      - **CJS-3.120 §8** (*Participación: términos de comprensibilidad y accesibilidad cognitiva*)–
      - **CJS-3.120 §10** (*Participación: términos de suficiencia de divulgación y observabilidad*),
    - **Verificación (Clase C):** **CJS-3.110 §5** (*Supervisión: términos de verificación independiente e integridad de afirmaciones*);
    - **Continuidad:**
      - **CJS-3.130 §16** (*Continuidad: términos de integridad y divulgación de dependencias*),
      - **CJS-3.130 §19** (*Continuidad: términos de degradación gradual e integridad de modos de fallo*),
      - **CJS-3.130 §21** (*Continuidad: términos de robustez adversarial y resistencia al abuso*).
  - [CS-19.305 §11 Gobernanza integrada del riesgo (Clase A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*honestidad material del registro de clasificación*).
  - [Riesgo existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Fallo en cascada](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 «sistémico» local](#cs-local-systemic-classification-language).

</details>

<br>

*En términos sencillos: esta es la prueba completa de cada clase de sistema, desde la Clase A hasta la Clase P. La tabla de comparación de la sección anterior es la versión breve.*

Esta sección solo determina qué clase de sistema corresponde. Las tablas posteriores indican qué sigue para cada clase, de la Clase A a la Clase P:

- [§6 Tipos de dependencia (Dep-A–P)](#6-dependency-types-dep-ap): el segundo resultado que se registra junto a la clase del sistema
- [Subnúcleo 8-G Deberes por clase de sistema](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): los deberes que una Parte Operadora debe cumplir para un sistema de cada clase y su grado de exigencia
- [§8 Reclasificación](#8-reclassification): cuándo debe probarse de nuevo un sistema y cómo pasa a una clase superior
