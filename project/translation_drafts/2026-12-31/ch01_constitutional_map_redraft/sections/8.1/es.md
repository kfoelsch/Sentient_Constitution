<!-- locale: es -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 Mapa de procesos

```mermaid
flowchart TB
    D["Capítulo 6<br/><br/>Independencia funcional<br/>y separación de funciones"]
    H["Capítulo 5<br/><br/>Cartas de Sistema<br/>e Institucionales"]
    S["Capítulo 8<br/><br/>Certificación de alineación de sistema"]
    I["Capítulo 9<br/><br/>Certificación de alineación institucional"]
    subgraph Q["Capítulo 10 · Registros de Estatus y medición"]
        direction LR
        E["Pruebas sobre conductas o resultados<br/><br/>Verificadas según los Subcapítulos 3-A a 3-C"]
        C["Registro de contribución<br/><br/>y medición"]
        V["Registro de infracción<br/><br/>y medición"]
    end
    subgraph N["Capítulos 10 a 13 · efectos sobre el estatus"]
        direction LR
        U["Reconocimiento, recompensas,<br/><br/>habilitaciones de competencia"]
        R["Bloqueos de estatus,<br/><br/>corrección y reparación"]
    end
    M["Capítulo 14<br/><br/>Revisión de conducta indebida anticonstitucional"]
    L["Capítulo 12<br/><br/>Bloqueo de confianza por conducta anticonstitucional"]
    F["Foros de los capítulos 15 y 16<br/><br/>Supervisión, impugnación y revisión oportuna"]
    X["Capítulos 18 y 19<br/><br/>Ejecución: cumplimiento de órdenes vinculantes,<br/>ejecución especial dentro de límites"]
    D -.->|separa la autoridad en el mapa de puestos publicado| H
    H -->|publica el alcance y los puestos institucionales| I
    H -->|publica el alcance y los puestos para la certificación| S
    D -.->|separa la autoridad en cada etapa| I
    D -.->|separa la autoridad en cada etapa| E
    D -.->|separa la autoridad en cada etapa| F
    C --> U
    V --> R
    M -->|solo designación definitiva| L
    V -->|constatación que cumple los requisitos<br/>y alegación| M
    S -->|pruebas sustanciales de certificación| E
    I -->|pruebas sustanciales de certificación| E
    E -->|contribución verificada| C
    E -->|infracción verificada| V
    F -.->|supervisa todas las etapas| E
    F -.->|supervisa la certificación institucional| I
    R -->|efectos definitivos ejecutados| X
    L -->|bloqueo ejecutado| X
    F -->|órdenes y resultados| X
    F -.->|revisa la ejecución| X
    style H fill:#1e293b,stroke:#2563eb,color:#ffffff
    style D fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style V fill:#1e293b,stroke:#db2777,color:#ffffff
    style U fill:#1e293b,stroke:#9333ea,color:#ffffff
    style R fill:#1e293b,stroke:#9333ea,color:#ffffff
    style M fill:#1e293b,stroke:#db2777,color:#ffffff
    style L fill:#1e293b,stroke:#9333ea,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
```

La cadena sigue siendo un único proceso constitucional porque cada etapa entrega a la siguiente un resultado definido y revisable. Se mantiene dentro de los límites constitucionales porque:

- la [**Tétrada constitucional**](core_00.000_preamble.md#constitutional-tetrad) exige que cada etapa siga siendo participativa, esté supervisada, rinda cuentas y actúe a tiempo;
- los [**Dos fines constitucionales**](core_00.000_preamble.md#two-constitutional-aims) exigen que el proceso sirva a la vez al **Florecimiento** y a la **Continuidad**; y
- los Pisos de Derechos prohíben que cualquier etapa restrinja, eluda o vacíe de contenido las protecciones no negociables.

Juntas, estas reglas convierten los deberes constitucionales en registros y decisiones que los seres sintientes pueden comprobar, impugnar, enmendar y en los que pueden confiar en la práctica, no solo sobre el papel.
