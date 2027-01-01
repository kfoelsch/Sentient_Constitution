<!-- locale: zh -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 流程图

```mermaid
flowchart TB
    D["第6章<br/><br/>职能独立<br/>与职责分离"]
    H["第5章<br/><br/>系统章程与<br/>机构章程"]
    S["第8章<br/><br/>系统对齐认证"]
    I["第9章<br/><br/>机构对齐认证"]
    subgraph Q["第10章 · 地位记录与衡量"]
        direction LR
        E["关于行为或结果的证据<br/><br/>依分章3-A至3-C核验"]
        C["贡献记录<br/><br/>与衡量"]
        V["违规记录<br/><br/>与衡量"]
    end
    subgraph N["第10章至第13章 · 地位效力"]
        direction LR
        U["认可、奖励、<br/><br/>胜任准许"]
        R["地位锁定、<br/><br/>纠正与救济"]
    end
    M["第14章<br/><br/>违宪不当行为审查"]
    L["第12章<br/><br/>违宪行为信任锁定"]
    F["第15章和第16章的评议所<br/><br/>监督、异议与及时审查"]
    X["第18章和第19章<br/><br/>执行：落实具有约束力的命令，<br/>限度内的特别执行"]
    D -.->|在公布的席位图中分离权限| H
    H -->|公布机构范围与席位| I
    H -->|公布供认证使用的范围与席位| S
    D -.->|在每一阶段分离权限| I
    D -.->|在每一阶段分离权限| E
    D -.->|在每一阶段分离权限| F
    C --> U
    V --> R
    M -->|仅限终局认定| L
    V -->|符合条件的认定<br/>与指控| M
    S -->|实质性认证证据| E
    I -->|实质性认证证据| E
    E -->|经核实的贡献| C
    E -->|经核实的违规| V
    F -.->|监督所有阶段| E
    F -.->|监督机构认证| I
    R -->|终局效力付诸执行| X
    L -->|锁定付诸执行| X
    F -->|命令与结果| X
    F -.->|审查执行情况| X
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

这一流程链始终是一个统一的宪法流程，因为每一阶段都向下一阶段交付一项界定清楚、可供审查的结果。它始终受宪法约束，因为：

- [**宪法四要素**](core_00.000_preamble.md#constitutional-tetrad)要求每一阶段都保持可参与、受监督、受问责且及时；
- [**两项宪法宗旨**](core_00.000_preamble.md#two-constitutional-aims)要求该流程同时服务于**繁盛**与**连续性**；以及
- 权利底线禁止任何阶段缩减、绕过或架空不容协商的保护。

这些规则合在一起，将宪法义务转化为记录和决定，使有感知者能够在实践中、而不只是在纸面上加以核查、提出异议、修复和依靠。
