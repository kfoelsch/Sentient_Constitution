<!-- locale: es -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 Clase B: Sistemas críticos, de alta dependencia y de importancia sistémica

*En términos sencillos: los dependientes no pueden mantener su función esencial sin este sistema, pero si falla no pierden de inmediato las condiciones de supervivencia y aún es posible sustituirlo en un plazo pertinente. Los deberes siguen siendo estrictos y se validan continuamente. También corresponde aquí un sistema que contribuya a un peligro existencial si el desastre requiere otro fallo separado y una salvaguarda independiente puede detenerlo a tiempo.*

Los sistemas de Clase B suelen ser infraestructura, capas de control o encaminamiento, o puertas de acceso de las que otros dependen en una sociedad, nación o varios dominios. Pueden regular el acceso a infraestructura crítica o servicios esenciales, sin determinar por sí solos la disponibilidad de recursos críticos para la supervivencia. Sus fallos pueden propagarse y aun así contenerse o recuperarse en plazos pertinentes para la supervivencia, aunque los fallos sin mitigar o combinados pueden llegar a tener efectos críticos. Un sistema también puede ser de Clase B solo por su riesgo, aunque nadie dependa de él.

**Clase B — umbral** (al menos Clase B por cualquiera de las vías)
- **Vía del riesgo:** el LEQU anual en riesgo alcanza la banda de Clase B de [§4.1 Línea de riesgo](#41-risk-line)
- **Vía del riesgo existencial:** el sistema contribuye materialmente a [Riesgo existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) **creíble**, por improbable que sea el resultado (para el estrés ambiental, véase [§4.1 Línea de riesgo](#41-risk-line)). Se mantiene en Clase B, y fuera de Clase A, solo mientras se cumplan todas estas condiciones para cada vía causal:
  - **Se necesita otro fallo:** el resultado también requiere al menos un fallo independiente del sistema que no se derivaría de su propio fallo
  - **Una salvaguarda independiente puede detenerlo:** se ha demostrado que una salvaguarda ajena al control de la Parte Operadora puede detener el resultado antes de que el daño sea irreversible. Si se pierde o ya no puede demostrarse que funcione, el sistema es de Clase A
  - **Evaluación conjunta:** ambos puntos siguen siendo válidos al evaluar como uno los sistemas bajo control común o que podrían fallar por la misma causa
  - **La Parte Operadora debe demostrarlo:** le corresponde demostrar todo lo anterior y, en caso de duda, el sistema es de Clase A
- **Vía de dependencia** (deben cumplirse todas):
  - Es necesario operativamente para el funcionamiento **normal** de los dependientes
  - El fallo **no** causa por sí solo una pérdida **inmediata** de condiciones de supervivencia
  - Puede mitigarse, eludirse, recuperarse o sustituirse en plazos pertinentes para la supervivencia ante contingencias, incluso con perturbación, degradación o coste significativos
  - Los dependientes **no pueden** mantener la **función esencial** (ni siquiera degradada) sin él

Patrones típicos de los sistemas de Clase B:

- **Su función:**
  - habilitan, median o apoyan sistemas críticos para la supervivencia u otros de infraestructura sin constituir una ruta de urgencia crítica cuyo fallo cause por sí solo la pérdida inmediata de vidas sintientes
  - son **necesarios operativamente** en condiciones normales para la operación, coordinación o accesibilidad eficaz de sistemas críticos
- **Su fallo:**
  - los fallos **se propagan indirectamente** por cadenas de dependencia
  - los dependientes **no pueden** mantener la función esencial, ni en modos degradados o menos eficientes; esto incluye el deterioro operativo en todo el sistema que altera la coordinación, funcionalidad o fiabilidad de múltiples sistemas o dominios

**No es Clase B cuando:**

- el resultado de riesgo está por debajo de Clase B, los dependientes pueden continuar en configuraciones degradadas o alternativas y el sistema no contribuye materialmente al [Riesgo existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) creíble → **C**
- ruta crítica para la supervivencia sin sustituto, o [Riesgo existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) creíble que cumple la vía del riesgo existencial de [§5.1 Clase A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) → **A**
