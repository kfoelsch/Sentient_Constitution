<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["Use a Tabela 2 só após concluir os três"]
        direction LR
        P1["Pergunta 1: confirmar o ocorrido"]
        P2["§3–§5, §6.2 Pergunta 2: medir benefício ou perda<br/>verificados"]
        P3["§7 Fontes constitucionais: identificar fontes necessárias"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensões: profundidade, alcance senciente,<br/>vulnerabilidade, duração, durabilidade ou<br/>irreversibilidade, alcance e criticidade constitucional"]
    K["Avaliar plenamente consequências verificadas pelas<br/>dimensões. Lesão física, trauma psicológico, coerção,<br/>privação ou perigo à liberdade, dano cumulativo e outros<br/>benefícios ou perdas reconhecíveis"]
    E["Aplicar proporcionalidade para estimar impacto LEQU<br/>integrado. As dimensões moldam a estimativa, sem bônus<br/>independentes de slot"]
    A["Atribuir um slot pela estimativa integrada usando Tabela<br/>2. Explicar cada dimensão material e por que as omitidas<br/>não foram determinantes"]
    M["Toda atribuição deve ser rastreável, auditável,<br/>contestável e cumprir o Piso de Direitos. Contribuição<br/>também sem externalização e alinhada à Constituição"]
    D["Registrar caráter da conduta como descritores<br/>separadamente rastreáveis. Podem controlar atribuição,<br/>intensidade de revisão, salvaguardas, reparação ou<br/>designação do Capítulo Treze"]
    G["Não mudar slot apenas por dever, negligência, intenção,<br/>ocultação, repetição, agravamento, coerção, violência,<br/>perigo à liberdade, corrigibilidade ou consequência<br/>preferida. Não inferir caráter da magnitude nem substituir<br/>magnitude verificada por caráter"]
    Q{"Consequências verificadas mudam o impacto LEQU integrado?"}
    Y(["O slot muda apenas até onde a estimativa muda"])
    N(["Caráter da conduta não muda o slot"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Sim| Y
    Q -->|Não| N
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
