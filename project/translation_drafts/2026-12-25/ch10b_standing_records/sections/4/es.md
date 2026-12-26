<!-- locale: es -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Pregunta 1 — ¿Qué ocurrió?

<details>
<summary><strong><span style="color: #2563eb;">Trazabilidad</span></strong></summary>

- Fuentes previas: [§3](#3-the-three-questions) (*marco de tres preguntas*); [Subnúcleos 3-A a 3-C](subcore_03.010_definition_structure.md) (*registro, verificación y trazabilidad de definiciones a resultados*).
- Componentes de la Tétrada: **participación**; **supervisión** (impugnabilidad y vías de recurso). Fines principales: **Prosperidad** y **Continuidad** (registros trazables que preservan hallazgos separados de contribución e infracción para medición posterior).
- Desarrollos posteriores:
  - [§4.2](#42-silence-is-the-default) a [§4.7](#47-forum-boundary) (*reglas de la Pregunta 1*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) a [§8](#8-handling-a-standing-record) (*tipos de eventos, requisitos de registro, custodia y manejo*);
  - [Subnúcleo 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) a [Subnúcleo 10-D §8 medición de Pregunta 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); y
  - [Subnúcleo 10-F Integración de la posición](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Pregunta 3*).

</details>

<br>

*En términos sencillos: la Pregunta 1 establece un relato delimitado e impugnable de lo ocurrido. Identifica sujeto, evento o patrón, período, hechos verificados y estado del registro antes de considerar calificaciones o consecuencias. Ayuda e infracciones verificadas usan Registros separados para que una no borre otra. No son puntuaciones de popularidad ni etiquetas vagas.*

Un **Registro de Posición** es el registro delimitado que este archivo usa para un sujeto, alcance funcional, período de registro, estado de revisión y contexto de decisión específicos. Antes de medir debe establecer:

- **Sujeto y tiempo:**
  - a quién o qué concierne el Registro;
  - si trata un evento delimitado o patrón definido;
  - cuándo y dónde ocurrieron conducta y efectos pertinentes;
- **Hechos y estado:**
  - qué hechos se verificaron y cuáles siguen disputados;
  - qué pruebas, atribución y vía de impugnación sustentan los hallazgos; y
  - el estado actual de revisión, corrección y sustitución del Registro.

El gráfico sigue un evento para ver si activa un Registro y qué contiene este; las subsecciones enuncian cada regla. La rama «no» sale a la derecha de la vía principal.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Evento<br/><br/>Un evento delimitado o patrón definido<br/>de conducta repetida"])
    D{"§4.3, §4.5, §6<br/>¿Activador verificado?"}
    O["§7 Abrir el registro<br/><br/>La autoridad nombrada aprueba.<br/>Un custodio separado hace la entrada.<br/>§4.2 Se avisa al sujeto"]
    C["§4 Lo que indica cada registro<br/><br/>Sujeto, alcance y período<br/>Un evento delimitado o patrón definido<br/>Hechos verificados y disputados<br/>Pruebas, atribución y vía de impugnación<br/>Estado de revisión, corrección y sustitución"]
    subgraph K["§4.1 Dos tipos de registro, nunca fusionados en puntuación neta"]
        Con["§4.1 Registro de contribución<br/><br/>Ayuda verificada<br/>Subnúcleo 10-D §4.2 Medida en el eje de Contribución"]
        Vio["§4.1 Registro de infracción<br/><br/>Daño verificado, incluidos fallos de responsabilidad<br/>Subnúcleo 10-D §4.2 Medido en el eje de Infracción"]
        Con ~~~ Vio
    end
    L["§4.4 Registros vinculados<br/><br/>Un sujeto puede tener varios registros a lo largo del tiempo.<br/>Se remiten entre sí sin compensarse"]
    X[["Subnúcleo 10-F — Pregunta 3<br/><br/>Fuera de este archivo<br/><br/>Las consecuencias derivan de los registros<br/>y nunca los reescriben"]]
    N["§4.3 No activan<br/><br/>Acusación, popularidad<br/>o disenso protegido"]
    S(["§4.2 El silencio es la opción predeterminada<br/><br/>Sin registro. Es el estado ordinario<br/>y no dice nada de nadie"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Sí| O
    D -->|No| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — toda consecuencia<br/>debe remitirse a un registro"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

