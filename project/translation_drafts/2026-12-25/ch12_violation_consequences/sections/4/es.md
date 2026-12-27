<!-- locale: es -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. Diseño y aplicación de bloqueos

*En términos sencillos: cuando se necesita un bloqueo según [§3.2 Prevención — Bloqueos Generales de Estado](#32-prevention--general-standing-locks), esta sección indica cómo diseñarlo y aplicarlo: cómo especificarlo, calibrarlo, mantenerlo visible y revisable, qué bloqueos especiales son obligatorios y qué reglas especiales de infracción cambian el alcance o proceso. No reabre la medición del Capítulo Diez (Evaluación de la posición) ni permite que la contribución compense un bloqueo.*

Diseñe un bloqueo en este orden:

- **Especifique el bloqueo:**
  - Indique a qué se vincula ([§4.1 Definición y vinculación](#41-definition-and-attachment)).
  - No lo haga más amplio de lo que exige el riesgo ([§4.2 Proporcionalidad y calibración](#42-proportionality-and-calibration)).
  - Exponga los términos a la vista y mantenga una vía de revisión ([§4.3 Visibilidad del registro y escalamiento](#43-record-visibility-and-escalation)).
- **Aplique las reglas especiales:**
  - Aplique las reglas especiales de infracción que den forma a esa vinculación ([§4.4 Reglas especiales de infracción](#44-special-violation-rules)).
  - Aplique los bloqueos especiales obligatorios con los mismos campos de vinculación ([§4.5 Bloqueos especiales](#45-special-locks)).
- **Mantenga separada una suspensión provisional:**
  - Una suspensión provisional no es un bloqueo y debe mantenerse separada de todo esto ([§4.6 Suspensiones provisionales y bloqueos](#46-interim-holds-and-locks)).

**La contribución no compensa un bloqueo:**

- **Ayuda anterior:**
  - La ayuda anterior no cancela un daño verificado, omite reparación ni abre una vía condicionada bloqueada.
  - Esa regla de no compensación figura en [Subnúcleo 10-B §4.4 Registros de posición vinculados y puente sin compensación](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) y se aplica aquí.
  - La ayuda posterior a la infracción puede contar como restitución según [§3.1.2 Reparación](#312-remedy), y solo allí.
- **Dónde se trata la contribución:**
  - [§3 Infracción, Corrección y Prevención](#3-violation-correction-and-prevention) ya indica que la contribución no decide los bloqueos.
  - Lo que puede hacer la contribución se trata en [§3 Consecuencias de la contribución](core_11.000_contribution_consequences.md#3-contribution-consequences) y [§4 Restauración y Reevaluación](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment).
