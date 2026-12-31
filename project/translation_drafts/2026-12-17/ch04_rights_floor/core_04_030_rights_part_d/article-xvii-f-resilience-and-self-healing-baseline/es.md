<!-- locale: es -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Artículo XVII-F: Línea de base de resiliencia y autocuración

<details>
<summary><strong><span style="color: #2563eb;">Rastro</span></strong></summary>

- [§4 Seguridad](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5 Verdad](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definiciones (O · M · A · C)</span></strong></summary>

- [Autorreparación](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibilidad](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditabilidad](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [impugnabilidad](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Implementación no operativa</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*En términos sencillos: cuando algo sale mal, el sistema debe darse cuenta, evitar que el daño se propague y recuperarse. Pero "arreglarse a sí mismo" nunca puede usarse para ocultar lo que salió mal, quitarle silenciosamente los derechos a alguien o evitar descubrir por qué se rompió. Si un sistema no está seguro de que una reparación funcionará, debe detenerse de forma segura en lugar de adivinar.*

Este artículo establece la línea base de recuperación, desde la detección hasta el cierre de la causa raíz:

- **Qué requiere esto:** Todos los sistemas cubiertos por este artículo deben poder recuperarse de fallas. Cuanto mayor es el impacto de un sistema, más dependen de él los demás, y cuanto más riesgoso sea, más sólida debe ser su recuperación. Esto sigue a [** 10 Diseño de resiliencia y autorreparación **](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) en **II** y [** Autocuración **](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) en **III**.
- **Notificar problemas a tiempo:** Un sistema debe detectar fallas, desaceleraciones, averías parciales y violaciones de los límites constitucionales con la suficiente rapidez y visibilidad para cumplir con el estándar de mantenimiento de registros establecido en **Artículo XVIII-A** (*Auditabilidad y observabilidad). Evidencia*) ([Auditabilidad](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Esto se aplica al proceso de recuperación en sí, no sólo al funcionamiento normal.
- **Mantenga el daño contenido:** La recuperación debe limitar hasta qué punto se propaga una falla. Durante la recuperación, un sistema no debe:
  - transmitir el fallo a otras piezas u otros sistemas (consulte [Fallo en cascada](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - cambiar datos almacenados, credenciales, obligaciones o configuraciones que pertenecen a sensibles, operadores u otros sistemas **fuera** del área que ha declarado como averiada y en reparación;
- La única excepción es un cambio que se registra y se puede rastrear hasta quien lo realizó conforme al **Artículo XVIII-A** (*Auditabilidad y evidencia observable*) ([Auditabilidad](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) y que, cuando otros se ven afectados materialmente, viene con un aviso, un permiso o una transferencia proporcionados que pueden impugnar, de conformidad con **IV**;
  - expandir su propia autoridad (sus permisos, acceso o rango de acciones que puede realizar) más allá de lo que tenía antes del fallo.
- **Cuando no esté seguro, falle de manera segura:** Si no está claro que una reparación automática funcionará, el sistema debe detenerse de manera segura, aislar el problema (cuarentena) o entregar el control de manera ordenada, en lugar de intentar una reparación que es solo una suposición. Cuando las opciones son iguales, gana la que sea más fácil de deshacer, según la preferencia [Reversibilidad](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) en **Artículo XXI-B** (*Preferencia de auditabilidad, desafío y reversibilidad*).
- **Sin encubrimiento:** La recuperación automática no debe ocultar, borrar ni retrasar la evidencia necesaria para determinar por qué ocurrió la falla según **Artículo XXI** (*Análisis de causa raíz y respuesta adaptativa*).
  - Cada acción de recuperación, cada intento de recuperación y cada intento de recuperación que fue retenido o bloqueado debe registrarse según **Artículo XVIII-A** (*Auditabilidad y evidencia observable*), y cada uno puede ser impugnado (consulte [Impugnabilidad](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **Los derechos permanecen protegidos en modo reducido:** Cuando un sistema se ejecuta en modo reducido o de respaldo, aún debe proteger el **IV** Piso de derechos. Si no puede, debe intensificar el problema abiertamente en lugar de recortar silenciosamente esas protecciones.
  - Debilitar silenciosamente las protecciones del Piso de Derechos en nombre de la "autocuración" es una violación de esta Constitución. Dichos casos se incluyen en el **Artículo XVII-C** (*Prohibición de confianza falsa y confianza engañosa*) (prohibición de confianza falsa) y **Artículo XXXIII** (*Gobernanza de transición, continuidad y nueva línea de base*) (gobernanza de transición).
- **Límites a los sistemas que actúan por sí solos:** Cuando un sistema de alta autonomía se repara a sí mismo,**Se aplica el artículo XVII-E** (*Sistemas de alta autonomía e integridad de procesos mediada por herramientas*).
  - El poder de recuperación nunca puede usarse para eludir el derecho de alguien a impugnar (consulte [Impugnabilidad](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), impugnaciones según **Artículo XVII-A** (*Línea base de confiabilidad y confiabilidad*) o verificación independiente según el artículo ** XVIII** (*Auditoría, Transparencia y Verificación Independiente*).
- **Una solución alternativa no es una solución:** Si la recuperación automática hace que el sistema vuelva a funcionar pero aún persiste un defecto conocido, el estado del sistema es provisional, no definitivo. Debe llevar:
  - un deber abierto para encontrar la causa raíz según el **Artículo XXI** (*Análisis de causa raíz y respuesta adaptativa*);
  - a reveló un cronograma sobre cuándo se espera que se solucione el defecto, según **Artículo XVIII-A** (*Auditabilidad y evidencia observable*).
- **Sin retrasos interminables:** Mantener baja la carga de trabajo de los operadores (consulte [Carga evitable](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) y [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) no debe usarse como una razón para posponer, indefinidamente, la reparación defectos que afecten materialmente a la seguridad o al Piso de Derechos.
