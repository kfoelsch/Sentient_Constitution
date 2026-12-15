<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["세 가지 완료 후에만 표 2 사용"]
        direction LR
        P1["질문 1: 발생한 일 확인"]
        P2["§3~§5, §6.2 질문 2: 검증된 이익 또는 손실 측정"]
        P3["§7 헌법 출처: 필요한 출처 식별"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["척도 차원: 깊이, 감각 존재 범위, 취약성, 기간, 지속성 또는 비가역성, 도달 범위, 헌법적 중요성"]
    K["척도 차원으로 검증된 결과를 전부 평가. 신체 손상, 심리 외상, 강압, 자유 박탈 또는 위험, 누적<br/>피해, 기타 인정되는 이익이나 손실"]
    E["비례성으로 통합 LEQU 영향 추정. 차원은 추정을 형성하며 독립적 가산점이 아님"]
    A["표 2로 통합 추정에서 한 슬롯 배정. 각 중요 차원의 영향과 제외 차원이 결정적이지 않은 이유 설명"]
    M["모든 배정은 추적, 감사, 이의제기가 가능하고 권리 최저선을 충족. 기여는 외부 전가 금지와 헌법<br/>정합성도 충족"]
    D["행위 성격을 별도 추적 가능한 기술자로 기록. 귀속, 심사 강도, 보호, 구제 또는 제13장 지정을<br/>통제할 수 있음"]
    G["의무, 과실, 의도, 은폐, 반복, 가중, 강압, 폭력, 자유 위험, 시정 가능성 또는 선호 결과만으로<br/>슬롯을 바꾸지 않음. 크기에서 성격을 추론하거나 검증된 크기를 성격으로 대체하지 않음"]
    Q{"검증된 결과가 통합 LEQU 영향을 바꾸는가"}
    Y(["추정이 바뀐 만큼만 슬롯 변경"])
    N(["행위 성격은 슬롯을 바꾸지 않음"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|예| Y
    Q -->|아니요| N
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
