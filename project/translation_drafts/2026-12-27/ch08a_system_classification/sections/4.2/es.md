<!-- locale: es -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 Comparación de las clases de sistemas

*En términos sencillos: lea desde la Clase A hacia abajo y deténgase en la primera clase que cumpla alguna prueba. Si ninguna se cumple, el sistema es de Clase P. Luego lea su prueba completa.*

Esta tabla resume las pruebas por dimensión. Rigen las pruebas completas de [§5 Pruebas de las clases de sistema](#5-the-system-class-tests):

| Clase del sistema | Riesgo | Impacto | Dependencia |
|--------------|------|--------|------------|
| **Clase A** | Al menos 25 LEQU al año, o [Riesgo existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) creíble que el sistema podría provocar por sí solo o que nada independiente de él podría detener a tiempo | El fallo causa directamente pérdida de condiciones de supervivencia (solo cuenta junto con la prueba de dependencia) | Ningún sustituto viable en plazos pertinentes para la supervivencia (solo cuenta junto con la prueba de impacto) |
| **Clase B** | Al menos 5 LEQU al año, o una contribución material a [Riesgo existencial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) creíble que también requiere otro fallo independiente y que una salvaguarda independiente puede detener a tiempo | El fallo detiene la función esencial de los dependientes, pero por sí solo no causa la pérdida inmediata de condiciones de supervivencia (solo cuenta junto con la prueba de dependencia) | Necesario para que los dependientes funcionen normalmente, aunque es posible sustituirlo en plazos pertinentes para la supervivencia (solo cuenta junto con la prueba de impacto) |
| **Clase C** | Al menos 1 LEQU al año, o capacidad de [Fallo en cascada](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre dominios | Moldea materialmente la coordinación entre poblaciones o instituciones, o tiene efectos materiales que llegan a muchas comunidades | Dependencia amplia, duradera y difícil de reemplazar entre poblaciones, organizaciones o sistemas mayores |
| **Clase L** | Al menos 1/5 LEQU al año | Efectos materiales fuera de una unidad privada, pero locales y contenibles | Dependencia externa significativa, pero limitada y reemplazable |
| **Clase P** (deben cumplirse los tres) | Menos de 1/5 LEQU al año | Los efectos son privados o quedan por debajo de toda línea de [Materialidad específica del dominio](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | Sin dependencia externa significativa |

<a id="cs-local-systemic-classification-language"></a>
**«Sistémico» local (criterio de clasificación):** En este catálogo de clases de impacto, **«sistémico»** denota la capacidad de [Fallo en cascada](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) entre dominios a través de dependientes, más allá del mero impacto a gran escala o generalizado. Este lenguaje de criterio es **distinto de** otras dos cosas:

- Continuidad [Sistémico](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) y [Materialidad sistémica](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), que expresan interacción y amplificación;
- los plazos de disputa de los **niveles A/B/C/L/P** en [Capítulo Dieciséis §5 Resolución oportuna, niveles de materialidad y disciplina contra demoras](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), que solo reflejan el alfabeto.
