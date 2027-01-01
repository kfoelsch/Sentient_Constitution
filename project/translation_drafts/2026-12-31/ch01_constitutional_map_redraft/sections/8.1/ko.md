<!-- locale: ko -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 절차 지도

```mermaid
flowchart TB
    D["제6장<br/><br/>기능적 독립과<br/>직무 분리"]
    H["제5장<br/><br/>시스템 헌장과<br/>기관 헌장"]
    S["제8장<br/><br/>시스템 정합성 인증"]
    I["제9장<br/><br/>기관 정합성 인증"]
    subgraph Q["제10장 · 지위 기록과 측정"]
        direction LR
        E["행위나 결과에 관한 증거<br/><br/>하위 장 3-A부터 3-C까지에 따라 검증"]
        C["기여 기록과<br/><br/>측정"]
        V["위반 기록과<br/><br/>측정"]
    end
    subgraph N["제10장부터 제13장까지 · 지위 효과"]
        direction LR
        U["인정, 보상,<br/><br/>역량 승인"]
        R["지위 잠금,<br/><br/>시정과 구제"]
    end
    M["제14장<br/><br/>반헌법적 비위 심사"]
    L["제12장<br/><br/>반헌법 행위 신뢰 잠금"]
    F["제15장 및 제16장의 포럼<br/><br/>감독, 이의 제기와 적시 심사"]
    X["제18장 및 제19장<br/><br/>집행: 구속력 있는 명령의 이행,<br/>한계 안의 특별 집행"]
    D -.->|공표된 자리 지도에서 권한을 분리| H
    H -->|기관의 범위와 자리를 공표| I
    H -->|인증을 위한 범위와 자리를 공표| S
    D -.->|모든 단계에서 권한을 분리| I
    D -.->|모든 단계에서 권한을 분리| E
    D -.->|모든 단계에서 권한을 분리| F
    C --> U
    V --> R
    M -->|최종 지정에 한함| L
    V -->|요건을 충족하는 판정과<br/>혐의 제기| M
    S -->|실질적인 인증 증거| E
    I -->|실질적인 인증 증거| E
    E -->|검증된 기여| C
    E -->|검증된 위반| V
    F -.->|모든 단계를 감독| E
    F -.->|기관 인증을 감독| I
    R -->|최종 효과를 이행| X
    L -->|잠금을 이행| X
    F -->|명령과 결과| X
    F -.->|집행을 심사| X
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

각 단계가 정해진 심사 가능한 결과를 다음 단계로 넘기므로, 이 절차 흐름은 하나의 헌법적 절차로 유지된다. 또한 다음과 같은 이유로 헌법의 테두리 안에 머문다.

- [**헌법의 네 기둥**](core_00.000_preamble.md#constitutional-tetrad)은 모든 단계가 참여가 보장되고, 감독을 받으며, 책임성을 갖추고, 제때 이루어지는 상태를 유지하도록 요구한다;
- [**두 가지 헌법적 목표**](core_00.000_preamble.md#two-constitutional-aims)는 이 절차가 **번영**과 **연속**에 함께 이바지하도록 요구한다; 그리고
- 권리 최저선은 어떤 단계도 타협할 수 없는 보호를 좁히거나 우회하거나 속 빈 것으로 만들지 못하게 금지한다.

이 규칙들은 함께, 헌법상 의무를 지각 있는 존재가 문서상에서만이 아니라 실제로 확인하고, 이의를 제기하고, 바로잡고, 믿고 의지할 수 있는 기록과 결정으로 바꾼다.
