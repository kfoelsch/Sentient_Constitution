<!-- locale: es -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 40a08abc7c6f90329c7ad134a33f6651e4ffdc1edaaac0f14178ff4b97a813d0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. Niveles de criticidad de custodia

<details>
<summary><strong><span style="color: #2563eb;">Rastreo</span></strong></summary>

- Aguas arriba: [§6 Clasificación como custodio](#6-classification-as-steward).
- Leer junto con: [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Custodia de sistemas críticos*).

</details>

<br>

*En términos sencillos: tres niveles de custodia, CSS-A a CSS-C, determinados por cuánto depende del custodio y la gravedad de su fallo. El nivel determina la exigencia de los deberes de CS-19.305 (*Custodia de sistemas críticos*).*

La custodia debe reflejar el riesgo, el impacto del sistema y la dependencia. El nivel determina la escala e intensidad de las obligaciones de [CS-19.305 — Custodia de sistemas críticos](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship).

- **CSS-A (Crítico para el sistema):** El custodio cumple una de estas condiciones:
  - Es una dependencia insustituible o casi insustituible para la operación, recuperación o gobierno de Clase A.
  - Su fallo produciría condiciones relevantes para la supervivencia o de colapso del sistema dentro del plazo requerido.
- **CSS-B (Alta criticidad):** El custodio cumple una de estas condiciones:
  - Es un componente material de alta dependencia para la operación, recuperación o gobierno de Clase B.
  - Su fallo causaría perturbaciones generalizadas, sistémicas o entre dominios, sin pérdida inmediata de las condiciones de supervivencia.
- **CSS-C (Criticidad moderada):** El custodio opera un sistema o dependencia de Clase C incluido conforme a [§6 Clasificación como custodio](#6-classification-as-steward) (el caso de Clase C condicionada), con efectos significativos de coordinación o dependencia.
  - **Tiempo de recuperación:** en este nivel, la sustitución o recuperación sigue siendo posible en **14 días**, el límite exterior del nivel B en [Capítulo Dieciséis §5 Resolución oportuna, niveles de materialidad y disciplina contra demoras](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Clasificación de urgencia y escala temporal*).

Si la misma organización también afecta a la Clase A o B, rige la clase más alta afectada conforme a [CS-19.305 §13 Escalado de obligaciones](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-4-scaling-obligations). No se puede mantener una organización en CSS-C para evitar un nivel superior.
