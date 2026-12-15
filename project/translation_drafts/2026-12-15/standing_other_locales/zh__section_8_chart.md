<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["仅在三项都完成后使用表2"]
        direction LR
        P1["问题1：确认发生事项"]
        P2["§3–§5、§6.2 问题2：衡量经核实的利益或损失"]
        P3["§7 宪制来源：识别所需来源"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["尺度维度：深度、有感知能力者范围、脆弱性、时长、持久性或不可逆性、波及范围、宪制关键性"]
    K["通过维度充分评估经核实的后果。身体伤害、心理创伤、强制影响、自由被剥夺或受到威胁、累积伤害及其他可认知利益或损失"]
    E["应用比例原则估计综合LEQU影响。维度塑造估计，不是独立档位加分"]
    A["用表2依据综合估计分配一个档位。说明每个实质维度的影响及省略维度为何未起决定作用"]
    M["每次分配须可追溯、可审计、可质疑并满足权利底线。贡献还须不向外转嫁负担且符合宪制"]
    D["将行为性质记作单独可追溯的描述项。它们可控制归属、审查强度、保障、补救或第十三章指定"]
    G["不得仅因义务、过失、意图、隐瞒、重复、加重、强制、暴力、自由危险、可纠正性或偏好后果而改变档位。不得从幅度推断性质或<br/>以性质替代经核实的幅度"]
    Q{"经核实的后果是否改变综合LEQU影响？"}
    Y(["档位仅随估计改变的程度移动"])
    N(["行为性质不改变档位"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|是| Y
    Q -->|否| N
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
