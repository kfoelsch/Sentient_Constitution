<!-- locale: ko -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 절차 한눈에 보기

이 도표는 운영 주체의 활동이 타인에게 중대한지 묻는 데서 시작해 시스템 헌장 또는 기관 헌장의 공개와 정확성 유지까지 이어진다. 해결 기간 안에 문제가 고쳐지지 않으면 헌장 절차는 이 장 밖의 심사로 넘긴다. 다음 절들은 각 단계를 같은 순서로 설명한다.

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(비운영): 도표 읽기</span></strong></summary>

> 쉽게 말하면, 누구도 시스템 헌장이나 기관 헌장을 승인하지 않으며 형성에 허가도 필요하지 않다. 활동이 타인에게 중대한 영향을 주는 헌장 당사자는 자신이 행사한다고 주장하는 권한과 각 의석 보유자를 공개하고 주요 직책 보유자를 심사받는다. 보유자가 실패하면 교체하거나 원인을 고치며 헌장 당사자는 계속 운영한다. 해결 기간이 끝날 때까지 실패가 고쳐지지 않으면 포럼은 타인을 보호하는 가장 가벼운 조치부터 헌장 당사자를 심사할 수 있다. 헌장 당사자를 L급 아래로 축소하거나 해산하는 것은 더 가벼운 조치로 해결되지 않을 때만 가능하다. 해산된 헌장 당사자는 lock이 유효한 동안 돌아올 수 없다.
>
> 실선 화살표는 주 경로이고 점선 화살표는 근거 절이 표시된 예외와 인계를 뜻한다. 양쪽에 이중 선이 있는 상자는 다른 장 또는 편입된 이행 문서에 속한다. 도표는 의무, 의석, 필드를 추가하지 않으며 어느 단계도 허가를 부여하지 않는다.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 활동이 다른 사람에게 중대한 영향을 줄 수 있는가?<br/>(L급 이상)"}
    C["§5, §6 시스템 헌장 또는 기관 헌장을 공개<br/><br/>목적, 한계, 의존자, 변경 권한자, 각 의석 보유자"]
    H["§7 직책 보유자 선언 공개<br/><br/>주요 직책 보유자, 누가 통제하는지,<br/>어떤 보상을 받는지"]
    K["§9 정확성 유지<br/><br/>일정에 따라 검토<br/>불일치는 공개적으로 시정"]
    X[["제8장 — 정렬 인증<br/><br/>범위를 실제 운영과 대조<br/><br/>이 장 외부"]]
    P["P급: 헌장은 선택 사항<br/><br/>공개해도 이 장의 의무 없음<br/><br/>§4 시작에 허가 불필요"]
    D{"§7 성립 심사에 통과했는가?"}
    F["§8 보유자가 성립 심사에 실패<br/><br/>헌장 당사자가 아니라 실패를 고친다:<br/>보유자를 교체하거나 원인을 시정<br/>답변은 짧은 기간, 해결은 더 긴 기간"]
    W{"§8 해결 기간이 아직 진행 중인가?"}
    R[["하위 핵심 12-C — 구조 심사<br/><br/>포럼만 결정<br/>타인을 보호하는 가장 가벼운 조치<br/><br/>제12장 하위 핵심"]]
    E[["하위 핵심 12-C — L등급 미만 축소 또는 해산<br/><br/>해산은 최후 수단<br/>§8.5 해산 당사자는 잠금 동안 복귀 불가<br/><br/>제12장 하위 핵심"]]
    Q -->|"예"| C
    Q -->|"아니요"| P
    P -.->|"중대해지거나 적합성을 주장 — §3"| C
    C --> H
    H --> D
    D -->|"예"| K
    D -.->|"아니요"| F
    F --> W
    W -.->|"예: 해결, 재확인"| D
    W -.->|"아니요: 미해결 — §8.7"| R
    R -.->|"더 가벼운 조치로 부족"| E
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
