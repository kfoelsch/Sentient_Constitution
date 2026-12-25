<!-- locale: es -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. Escala proporcional LEQU unificada — Ejes de Contribución y Violación

<details>
<summary><strong><span style="color: #2563eb;">Guía para lectores (no operativa) — cómo funciona la progresión por cinco</span></strong></summary>

> La escala usa una progresión por cinco anclada en `s` = 7 = una LEQU. Para cada eje, la magnitud mínima del nivel `s` es `5^(s−7)` LEQU para los niveles 2 a 9. El nivel 1 comienza en cero. La implementación adoptada puede publicar los umbrales numéricos y ejemplos de calibración. El nivel 1 incluye una base constitucional verificada en el Eje de Contribución y pérdida verificada por debajo del primer umbral positivo en el Eje de Infracción. La ausencia de contribución o infracción no constituye por sí sola un registro `s` = 1.
>
> **Referencia legible.** Con una vida humana de 80 años como ejemplo de calibración, lea la columna central hacia arriba como beneficio equivalente a una vida completa, tiempo útil o recursos y capacidad compatibles con los derechos añadidos. Léala hacia abajo como pérdida, privación, desperdicio o cierre de oportunidades equivalentes. La cantidad de recursos por sí sola no cuenta. Determina el resultado constitucional que produce o evita.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Fuentes previas: [§6 Gramática de puestos y escala compartida](#6-slot-grammar-and-shared-scaling).
- Leer junto con: [§7 Entradas constitucionales para asignar el eje](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*En términos sencillos, la **Tabla 2** sitúa la contribución y la infracción verificadas en la misma escala proporcional de impacto. Los niveles superiores indican mayor beneficio o pérdida constitucional integrados. Los registros y ejes permanecen separados. La escala común compara magnitudes, no valor moral, y nunca permite compensar daño con ayuda.*

El diagrama sigue una asignación desde el inicio hasta el final. Muestra el orden de los pasos, que difiere del orden de la lista siguiente, donde se enuncia cada regla.

```mermaid
flowchart TB
    subgraph PRE["Use la Tabla 2 solo después de completar los tres pasos"]
        direction LR
        P1["Pregunta 1<br/><br/>Confirma lo ocurrido"]
        P2["§3–§5, §6.2 Pregunta 2<br/><br/>Mide el beneficio o pérdida verificados"]
        P3["§7 Fuentes constitucionales<br/><br/>Fuentes necesarias identificadas"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensiones de escala<br/><br/>Profundidad, alcance sintiente,<br/>vulnerabilidad, duración,<br/>perdurabilidad o irreversibilidad,<br/>alcance e importancia constitucional"]
    K["Consecuencias verificadas<br/><br/>Evaluadas íntegramente según las dimensiones de escala<br/>Lesión física, trauma psicológico, efectos coercitivos, privación o peligro para la libertad, daño acumulativo y otros beneficios o pérdidas reconocibles"]
    E["Aplique Proporcionalidad<br/><br/>Estime el impacto LEQU integrado<br/>Las dimensiones determinan la estimación, sin bonificaciones independientes"]
    A["Asigne un nivel<br/><br/>Según la estimación integrada y la Tabla 2<br/>Explique cómo cada dimensión material afectó la estimación y por qué las omitidas no determinaron"]
    M["Toda asignación debe cumplir<br/><br/>Trazabilidad, auditabilidad, impugnabilidad y Piso de Derechos aplicable<br/>La contribución exige también no externalización y alineación constitucional"]
    D["Registre el carácter de conducta<br/><br/>Como descriptores rastreables por separado<br/>Pueden determinar atribución, intensidad de revisión, salvaguardias, remedio o designación del Capítulo Trece"]
    G["No suba ni baje el nivel<br/><br/>Solo porque la conducta implique deber, negligencia, intención, ocultación, repetición, agravación, coacción, violencia, peligro para la libertad, corregibilidad o consecuencia preferida<br/>No infiera el carácter de la magnitud ni lo sustituya por la magnitud verificada"]
    Q{"¿Cambian las consecuencias verificadas el impacto LEQU integrado?"}
    Y(["El nivel cambia solo hasta donde lo mueve la nueva estimación"])
    N(["El carácter de conducta no cambia el nivel"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Sí| Y
    Q -->|No| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```

Aplique la **Proporcionalidad** para estimar el impacto LEQU integrado según la profundidad, el alcance sobre sencientes, la vulnerabilidad, la duración, la perdurabilidad o irreversibilidad, el alcance y la importancia constitucional. Estas dimensiones determinan la estimación LEQU; no son bonificaciones independientes de casilla.

- **Orden y nivel:**
  - Use la **Tabla 2** después de que la Pregunta 1 confirme lo ocurrido, la Pregunta 2 mida el beneficio o pérdida verificados, se apliquen las **secciones 3–5 y 6.2** y se identifiquen las fuentes constitucionales exigidas por la **sección 7**.
  - Asigne una sola casilla a partir de la estimación LEQU integrada.
    - Explique cómo afectó a la estimación cada dimensión material de escala y por qué las dimensiones omitidas no determinaron el resultado.
    - Toda asignación debe cumplir con:
      - trazabilidad;
      - auditabilidad;
      - impugnabilidad; y
      - el Piso de Derechos aplicable.
    - La contribución también debe cumplir la no externalización y la alineación constitucional.
- **Carácter y consecuencias:**
  - Registre los hechos sobre el carácter de la conducta como descriptores rastreables por separado, nunca como cambios de nivel. La regla figura en [§4.2.2 Cómo se registra la forma en que se causó un daño](#422-how-the-way-a-harm-was-caused-is-recorded).
  - Evalúe íntegramente las consecuencias verificadas de la acción o el curso de conducta mediante las dimensiones materiales de escala, entre ellas:
    - **Corporal y mental:**
      - lesiones físicas;
      - trauma psicológico;
    - **Coacción y libertad:**
      - efectos coercitivos;
      - privación o peligro para la libertad;
    - **Acumulativo y otros:**
      - daño acumulativo; y
      - otros beneficios o pérdidas reconocibles constitucionalmente.
  - No infiera el carácter de la conducta a partir de la magnitud ni lo use en lugar de la magnitud verificada.

**La Tabla 2** enumera los nueve niveles en orden. Cada fila indica el número `s`, cuánto beneficio añadido o pérdida impuesta alcanza ese nivel (con una vida humana de 80 años como ejemplo de calibración) y su nombre en cada eje. Los umbrales son iguales en ambos, pero los nombres permanecen separados. Los niveles de contribución e infracción son registros distintos y nunca se compensan.

| `s` | Calibración de 80 años de vida humana — beneficio añadido / pérdida impuesta | Eje de Contribución | Eje de Violación |
| ---: | --- | --- | --- |
| 1 | Menos de unos **9 días** | **Contribución de base menor** — cumplimiento verificado de la referencia constitucional básica para el alcance evaluado; cualquier mejora medible permanece por debajo de `s` = 2. | **Impacto constitucional menor** — pérdida o menoscabo operativo verificados por debajo de `s` = 2, incluido un defecto formal sin daño sustantivo demostrado. |
| 2 | Unos **9–47 días** | **Contribución de base pequeña** — desempeño fiable y acotado por encima del mínimo dentro de este nivel de impacto. | **Impacto constitucional pequeño** — pérdida verificada y acotada en este nivel de impacto. |
| 3 | Unos **47 días–8 meses** | **Contribución positiva sustancial** — beneficio demostrable por encima de la base en este nivel de impacto. | **Impacto constitucional sustancial** — pérdida sustancial verificada en este nivel de impacto. |
| 4 | Unos **8 meses–3,2 años** | **Contribución positiva significativa** — beneficio verificado más profundo, duradero, repetido, atento a vulnerabilidades o de mayor alcance. | **Impacto constitucional significativo** — pérdida constitucional significativa verificada. |
| 5 | Unos **3,2–16 años** | **Contribución positiva seria de administración responsable** — administración responsable, coordinación, mantenimiento, reparación duraderos o beneficio sostenido comparable. | **Impacto constitucional serio** — pérdida constitucional seria verificada. |
| 6 | Unos **16–80 años** | **Contribución positiva importante de administración responsable** — beneficio verificado importante que se aproxima a una LEQU. | **Impacto constitucional importante** — pérdida verificada importante que se aproxima a una LEQU. |
| 7 | Unas **1–5 vidas** (**80–400 años**) | **Referente reconocido** — al menos una LEQU de beneficio verificado y alineado constitucionalmente. | **Impacto constitucional grave** — al menos una LEQU de pérdida constitucional verificada. |
| 8 | Unas **5–25 vidas** (**400–2.000 años**) | **Referente distinguido** — beneficio verificado que supera materialmente `s` = 7. | **Impacto constitucional muy grave** — pérdida verificada que supera materialmente `s` = 7. |
| 9 | Al menos **25 vidas** (**más de 2.000 años**) | **Referente ejemplar** — beneficio verificado que supera materialmente `s` = 8. | **Impacto constitucional catastrófico** — pérdida verificada que supera materialmente `s` = 8. |

<details>
<summary><strong><span style="color: #2563eb;">Nota de interoperabilidad de implementación</span></strong></summary>

> Este recurso contiene material de interoperabilidad para la implementación. Apoya las categorías operativas del archivo y no crea un sistema paralelo.

Los campos legibles por máquina para mostrar casillas (`sub_tier`, `sub_tier_display` y campos de visualización relacionados) se definen en [CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md) y [ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json). El mapa de cuatro bandas de la implementación sigue siendo una ayuda de interoperabilidad y no añade una columna de banda primaria a la **Tabla 2** operativa.

Un método de referencia y asignaciones desarrolladas, incluso para seres sintientes con ponderaciones, puntos de control de estado guardado y sin mortalidad fija, figuran en [LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md). Estos cálculos no sustituyen los umbrales y la regla de asignación proporcional de la **sección 8**, no asignan un registro real ni deciden quién cuenta.

La implementación adoptada puede publicar estimaciones LEQU y etiquetas asociadas a claves. Estas ayudas no deben sustituir los umbrales y la regla proporcional de la **sección 8** ni las salvaguardias de designación del Capítulo Catorce, salvo mediante un cambio de **documento conforme**.

</details>
