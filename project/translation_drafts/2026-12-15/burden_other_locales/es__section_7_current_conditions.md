<!-- Current §7 source-backed condition updates. Combine with the historical evidence fields and existing prose; Trace and complete integration remain open. AI-assisted, unreviewed. -->

- Mostrar el cumplimiento en la operación real
  - demostrar el cumplimiento de 3-A y 3-B en el alcance y condiciones de evaluación exigidos, incluidos los artefactos de trazabilidad conformes bajo §4 y la observabilidad bajo §5
  - generarse y evaluarse en condiciones representativas del comportamiento, la operación y el impacto reales del sistema
- Ser suficientemente sólida
  - observable y verificable
  - completa respecto al alcance exigido
  - sostenida a lo largo del tiempo
  - suficientemente rigurosa según impacto, dependencia y riesgo para resistir auditoría independiente y pruebas adversariales
  - validación independiente cuando sea razonablemente posible; justificar su ausencia según la proporcionalidad
- Seguir las reglas relacionadas
  - cumplir las restricciones de §6 sobre generación, divulgación y verificación de pruebas, incluido el manejo criptográfico y por tipo de información cuando corresponda
  - si los valores o restricciones constitucionales chocan en la misma evaluación, mantener coherencia con [Capítulo Dos §12](../../../../core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
  - Para afirmaciones empíricas, predictivas o causales materiales para el cumplimiento, la clasificación o la gobernanza, reflejar la integridad científica cuando sea proporcionado:
    - métodos comprobables o revisables
    - supuestos y limitaciones documentados
    - no suprimir resultados nulos ni replicaciones fallidas cuando afecten decisiones
    - conclusiones revisables ante nuevas pruebas

si el sistema incumple una definición exigida o alguna de sus partes bajo [3-A §4.1](../../../../subcore_03.010_definition_structure.md#41-core-integrity-conditions), o incumple bajo [3-B §4](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior), falla toda pretensión de cumplimiento de este Subcore que dependa de ello

Si la incertidumbre impide demostrar definitivamente el cumplimiento de componentes de definición materialmente pertinentes, aplique [3-B §4.5](../../../../subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint). Si no se satisface la carga de prueba, el estado por defecto es **incumplimiento**.
