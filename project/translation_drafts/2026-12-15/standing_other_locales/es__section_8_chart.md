<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["Use la Tabla 2 solo tras completar los tres pasos"]
        direction LR
        P1["Pregunta 1: confirmar lo ocurrido"]
        P2["§3–§5, §6.2 Pregunta 2: medir el beneficio o pérdida<br/>verificados"]
        P3["§7 Fuentes constitucionales: identificar las necesarias"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensiones: profundidad, alcance de seres sintientes,<br/>vulnerabilidad, duración, durabilidad o irreversibilidad,<br/>alcance y criticidad constitucional"]
    K["Evaluar plenamente consecuencias verificadas por<br/>dimensiones. Lesión física, trauma psicológico, coacción,<br/>privación o peligro para la libertad, daño acumulativo y<br/>otros beneficios o pérdidas reconocibles"]
    E["Aplicar proporcionalidad para estimar el impacto LEQU<br/>integrado. Las dimensiones forman la estimación, no son<br/>bonificaciones independientes"]
    A["Asignar un solo nivel según estimación integrada con Tabla<br/>2. Explicar el efecto de cada dimensión material y por qué<br/>las omitidas no determinaron"]
    M["Toda asignación debe ser trazable, auditable, impugnable y<br/>cumplir el Piso de Derechos. La contribución tampoco<br/>externaliza cargas y se alinea con la Constitución"]
    D["Registrar el carácter de la conducta en descriptores<br/>separados y trazables. Pueden controlar atribución,<br/>intensidad de revisión, salvaguardas, remedio o<br/>designación del capítulo Trece"]
    G["No cambiar nivel solo por deber, negligencia, intención,<br/>ocultación, repetición, agravación, coacción, violencia,<br/>peligro a la libertad, corregibilidad o consecuencia<br/>preferida. No inferir carácter de magnitud ni sustituir<br/>magnitud verificada por carácter"]
    Q{"¿Las consecuencias verificadas cambian el impacto LEQU<br/>integrado?"}
    Y(["El nivel cambia solo hasta donde cambia la estimación"])
    N(["El carácter no cambia el nivel"])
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
