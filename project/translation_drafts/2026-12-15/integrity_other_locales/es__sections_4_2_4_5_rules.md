<!-- Unreviewed current-source §4.2–4.5 operative rules. SHA-256 a4b820260669457dbaafa24f265bded64b18f6fc23c0edc44cad60be2131974f.
Historical opening excerpts remain separate. Plain-language introductions, headings,
Trace, and precise source list layout require assembly and fluent review. -->

#### 4.2 Restricción de integridad de alcance entre componentes

*Las cuatro partes deben cumplirse en el mismo sistema, bajo las mismas condiciones y al mismo tiempo. Aprobar cada parte en una porción distinta no cuenta.*

La restricción aplica el Principio Antisegmentación a las partes de una definición. 3-A §4.1 exige cumplir juntas las cuatro partes en el mismo sistema, condiciones y marco temporal.

La desalineación entre componentes es evasión e incumplimiento e incluye

- Aplicar la parte ontológica a un alcance más amplio o distinto del de cumplimiento.
- medir alcances, condiciones o tiempos distintos de los componentes apoyados.
- evaluar en condiciones ideales restringidas y afirmar cumplimiento en operación plena.
- demostrar las partes en distintos tiempos, instancias o estados.

[Anti-Segmentation Principle](../../../../core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle) · [3-A §4.1](../../../../subcore_03.010_definition_structure.md#41-core-integrity-conditions)

#### 4.3 Restricción de integridad de interacción entre sistemas

*Se juzga un sistema junto con los sistemas de los que depende y a los que afecta. Trasladar un daño a otro sistema no lo elimina.*

El sistema se evalúa dentro del sistema funcional más amplio, incluidas dependencias previas, efectos posteriores y vías de interacción materialmente pertinentes. Las definiciones se aplican entre sistemas que interactúan cuando esa interacción afecta materialmente los resultados regidos por la definición.

- La conducta junto con otros sistemas produce resultados que violan una definición aplicable.
- se externalizan efectos a sistemas, poblaciones o entornos para conservar cumplimiento local.
- se usan límites para excluir interacciones materialmente pertinentes.

#### 4.4 Restricción de integridad temporal y continuidad

*El cumplimiento debe durar. Aprobar una vez o en una etapa de la vida del sistema no basta.*

Todas las partes deben cumplirse continuamente en condiciones funcionales plenas durante el ciclo de vida, incluidos cambios de versión, actualizaciones, reentrenamiento, reconfiguración y cambios del contexto de despliegue.

El sistema incumple cuando

- Mostrar cumplimiento solo en un instante u observación limitada.
- degradar o invalidar componentes antes satisfechos mediante cambios.
- fragmentar el cumplimiento entre etapas sin satisfacer todas las partes en ninguna bajo condiciones plenas.

#### 4.5 Restricción de integridad de la incertidumbre y no explotación

*La incertidumbre nunca es una excusa. Si el cumplimiento no puede demostrarse con certeza, el sistema debe tomar precauciones acordes con el daño posible.*

Ante incertidumbre se preserva el alcance semántico, de medición, evaluación y cumplimiento completo en condiciones proporcionales al daño, dependencia y riesgo potenciales. No se usa la incertidumbre para debilitar, retrasar o eludir la aplicación.

El sistema incumple si

- Invocar incertidumbre para aplazar o evitar evaluación o determinación.
- aplicarla asimétricamente a favor del cumplimiento.
- amplificar ambigüedad para debilitar rigor o resultados.
- exigir certeza inalcanzable para reconocer incumplimiento.

Si la incertidumbre impide demostrar definitivamente el cumplimiento de componentes materialmente relevantes, se exige una carga precautoria proporcional al daño potencial. Fallar constituye incumplimiento y no satisface la carga probatoria de 3-C §7.

[3-C §7](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard)
