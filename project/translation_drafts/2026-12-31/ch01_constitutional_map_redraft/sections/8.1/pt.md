<!-- locale: pt -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 Mapa dos processos

```mermaid
flowchart TB
    D["Capítulo 6<br/><br/>Independência funcional<br/>e separação de funções"]
    H["Capítulo 5<br/><br/>Cartas de Sistema<br/>e Institucionais"]
    S["Capítulo 8<br/><br/>Certificação de Alinhamento de Sistema"]
    I["Capítulo 9<br/><br/>Certificação de Alinhamento Institucional"]
    subgraph Q["Capítulo 10 · Registros de Status e medição"]
        direction LR
        E["Provas sobre condutas ou resultados<br/><br/>Verificadas conforme os Subcapítulos 3-A a 3-C"]
        C["Registro de contribuição<br/><br/>e medição"]
        V["Registro de violação<br/><br/>e medição"]
    end
    subgraph N["Capítulos 10 a 13 · efeitos do status"]
        direction LR
        U["Reconhecimento, recompensas,<br/><br/>habilitações de competência"]
        R["Travas de status,<br/><br/>correção e reparação"]
    end
    M["Capítulo 14<br/><br/>Revisão de conduta indevida anticonstitucional"]
    L["Capítulo 12<br/><br/>Trava de confiança por conduta anticonstitucional"]
    F["Fóruns dos Capítulos 15 e 16<br/><br/>Supervisão, contestação e revisão em tempo"]
    X["Capítulos 18 e 19<br/><br/>Aplicação: cumprimento das ordens vinculantes,<br/>aplicação especial dentro de limites"]
    D -.->|separa a autoridade no mapa de assentos publicado| H
    H -->|publica o escopo e os assentos da instituição| I
    H -->|publica o escopo e os assentos para a certificação| S
    D -.->|separa a autoridade em todas as etapas| I
    D -.->|separa a autoridade em todas as etapas| E
    D -.->|separa a autoridade em todas as etapas| F
    C --> U
    V --> R
    M -->|somente designação definitiva| L
    V -->|constatação qualificada<br/>e alegação| M
    S -->|provas substanciais da certificação| E
    I -->|provas substanciais da certificação| E
    E -->|contribuição verificada| C
    E -->|violação verificada| V
    F -.->|supervisiona todas as etapas| E
    F -.->|supervisiona a certificação institucional| I
    R -->|efeitos definitivos executados| X
    L -->|trava executada| X
    F -->|ordens e resultados| X
    F -.->|revisa a aplicação| X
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

O fluxo continua sendo um único processo constitucional porque cada etapa passa adiante um resultado definido e passível de revisão. Ele permanece constitucionalmente delimitado porque:

- a [**Tétrade constitucional**](core_00.000_preamble.md#constitutional-tetrad) exige que cada etapa permaneça participativa, supervisionada, sujeita à prestação de contas e atuante em tempo;
- os [**Dois objetivos constitucionais**](core_00.000_preamble.md#two-constitutional-aims) exigem que o processo sirva ao mesmo tempo ao **Florescimento** e à **Continuidade**; e
- os Pisos de Direitos proíbem que qualquer etapa restrinja, contorne ou esvazie proteções inegociáveis.

Juntas, essas regras transformam deveres constitucionais em registros e decisões que os seres sencientes podem verificar, contestar, reparar e nos quais podem confiar na prática, e não apenas no papel.
