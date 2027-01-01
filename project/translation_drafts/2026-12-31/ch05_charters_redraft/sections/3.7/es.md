<!-- locale: es -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 El proceso de un vistazo

El diagrama sigue a una Parte Operadora desde la pregunta de si es sustancial para otros, pasando por la publicación de su Carta de Sistema o su Carta Institucional y por mantenerla al día y exacta. Si un problema no se corrige dentro del plazo de resolución, el proceso de las cartas lo remite a una revisión que se regula fuera de este capítulo. Las secciones siguientes explican cada paso en el mismo orden.

<details>
<summary><strong><span style="color: #2563eb;">Orientación para el lector (no vinculante): cómo leer el diagrama</span></strong></summary>

> En términos sencillos: nadie concede una Carta de Sistema o una Carta Institucional, y nadie necesita permiso para constituirse. Una Parte con Carta cuya actividad es sustancial para otros publica lo que afirma tener autoridad para hacer y quién ocupa cada puesto, y se verifica a los titulares de sus cargos clave. Un titular que no supera la verificación es sustituido, o se corrige la causa, y la Parte con Carta sigue adelante. Si el incumplimiento sigue sin corregirse cuando termina el plazo de resolución, un foro puede revisar a la Parte con Carta, empezando por la medida más leve que proteja a otros. Obligar a la Parte con Carta a reducirse por debajo de la Clase L, o disolverla, llega solo si fracasan las medidas más leves. Una Parte con Carta disuelta no puede regresar mientras el bloqueo sobre ella siga vigente.
>
> Las flechas continuas son la ruta principal. Las flechas punteadas son excepciones y traspasos, rotulados con la sección que los establece. Los recuadros con barras dobles a los lados pertenecen a otro capítulo o al texto de implementación incorporado. El diagrama no añade ningún deber, puesto ni campo, y ninguno de sus pasos es una concesión de permiso.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 ¿Podría lo que haces afectar sustancialmente a otras personas?<br/>(Clase L o superior)"}
    C["§5, §6 Publicar su Carta de Sistema o<br/>Carta Institucional<br/><br/>Finalidad, límites, quién depende de ella,<br/>quién la cambia, quién ocupa cada puesto"]
    H["§7 Publicar la declaración sobre los titulares de cargos<br/><br/>Quién ocupa los cargos clave, quién los<br/>controla, cómo se les recompensa"]
    K["§9 Mantenerla fiel a la realidad<br/><br/>Revisar según el calendario<br/>Corregir abiertamente cualquier desajuste"]
    X[["Capítulo 8 — Certificación de alineación<br/><br/>Contrasta el alcance con el funcionamiento real<br/><br/>Fuera de este capítulo"]]
    P["Clase P: una Carta de Sistema o<br/>Carta Institucional es voluntaria<br/><br/>Publicarla no crea ningún deber<br/>conforme a este capítulo<br/><br/>§4 No necesitas permiso de nadie para empezar"]
    D{"§7 ¿Se supera la verificación de creación?"}
    F["§8 Un titular no supera la verificación de creación<br/><br/>Corregir el fallo, no la Parte con Carta:<br/>sustituir al titular, o corregir la causa<br/>Un plazo corto para responder,<br/>uno más largo para resolverlo"]
    W{"§8 ¿Sigue abierto el plazo de resolución?"}
    R[["Subcapítulo 12-C — Revisión estructural<br/><br/>Solo un foro decide<br/>La medida más leve que proteja a otros<br/><br/>Subcapítulo del Capítulo 12"]]
    E[["Subcapítulo 12-C — Reducir por debajo de la Clase L, o disolver<br/><br/>La disolución solo como último paso<br/>§7.5 Una Parte con Carta disuelta no puede<br/>regresar mientras el bloqueo siga vigente<br/><br/>Subcapítulo del Capítulo 12"]]
    Q -->|"Sí"| C
    Q -->|"No"| P
    P -.->|"Pasa a ser sustancial, o afirma cumplir — §3"| C
    C --> H
    H --> D
    D -->|"Sí"| K
    D -.->|"No"| F
    F --> W
    W -.->|"Sí: resuelto, verificar de nuevo"| D
    W -.->|"No: sigue sin resolverse — §8.7"| R
    R -.->|"Fracasan las medidas menores"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```
