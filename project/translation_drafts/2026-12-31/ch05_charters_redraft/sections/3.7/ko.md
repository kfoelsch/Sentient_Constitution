<!-- locale: ko -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 절차 한눈에 보기

도표는 하나의 운영 당사자가 다른 이들에게 실질적인 영향을 미치는가라는 질문에서 시작하여, 시스템 헌장이나 기관 헌장을 공표하고 이를 정확하게 유지하기까지의 과정을 따라간다. 문제가 해결 기한 안에 고쳐지지 않으면, 헌장 절차는 이 장 밖에서 다루는 심사로 그 문제를 넘긴다. 도표 뒤의 절들은 각 단계를 같은 순서로 설명한다.

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(구속력 없음): 도표 읽는 법</span></strong></summary>

> 쉽게 말해, 시스템 헌장이나 기관 헌장은 누가 내주는 것이 아니며, 설립하는 데에는 누구의 허가도 필요하지 않다. 다른 이들에게 실질적인 영향을 미치는 활동을 하는 헌장 보유 당사자는 자신이 무엇을 할 권한이 있다고 주장하는지와 누가 각 자리를 보유하는지를 공표하며, 핵심 직책의 보유자는 확인을 받는다. 통과하지 못한 보유자는 교체되거나 그 원인이 시정되고, 헌장 보유 당사자는 계속 활동한다. 해결 기한이 끝날 때까지도 결함이 고쳐지지 않으면, 포럼은 다른 이들을 보호하는 가장 가벼운 조치부터 시작하여 헌장 보유 당사자를 심사할 수 있다. 헌장 보유 당사자를 L등급 아래로 축소시키거나 해산하는 것은 더 가벼운 조치가 실패한 경우에만 이루어진다. 해산된 헌장 보유 당사자는 그에 대한 잠금이 유효한 동안에는 돌아올 수 없다.
>
> 실선 화살표는 주된 경로이다. 점선 화살표는 예외와 인계이며, 이를 정하는 절이 표시되어 있다. 양옆에 이중선이 있는 상자는 다른 장이나 편입된 이행 본문에 속한다. 도표는 어떤 의무, 자리, 항목도 추가하지 않으며, 도표의 어떤 단계도 허가를 내주는 것이 아니다.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 당신이 하는 일이 다른 사람들에게 실질적인 영향을 미칠 수 있는가?<br/>(L등급 이상)"}
    C["§5, §6 시스템 헌장 또는<br/>기관 헌장 공표<br/><br/>목적, 한계, 의존하는 이,<br/>변경하는 이, 각 자리의 보유자"]
    H["§7 직책 보유자 진술서 공표<br/><br/>누가 핵심 직책을 보유하는가, 누가<br/>그들을 통제하는가, 어떻게 보상받는가"]
    K["§9 사실에 맞게 유지<br/><br/>일정에 따라 심사<br/>불일치는 공개적으로 바로잡기"]
    X[["제8장 — 정합성 인증<br/><br/>범위를 실제 운영과 대조<br/><br/>이 장 밖"]]
    P["P등급: 시스템 헌장이나<br/>기관 헌장은 선택 사항<br/><br/>공표해도 이 장에 따른<br/>의무는 생기지 않음<br/><br/>§4 시작하는 데 누구의 허가도 필요 없음"]
    D{"§7 성립 심사를 통과하는가?"}
    F["§8 보유자가 성립 심사를 통과하지 못함<br/><br/>헌장 보유 당사자가 아니라 결함을 시정:<br/>보유자를 교체하거나 원인을 시정<br/>답변에는 짧은 기한,<br/>해결에는 더 긴 기한"]
    W{"§8 해결 기한이 아직 남아 있는가?"}
    R[["하위 장 12-C — 구조 심사<br/><br/>포럼만 결정<br/>다른 이들을 보호하는 가장 가벼운 조치<br/><br/>제12장의 하위 장"]]
    E[["하위 장 12-C — L등급 아래로 축소 또는 해산<br/><br/>해산은 마지막 조치로만<br/>§7.5 해산된 헌장 보유 당사자는<br/>잠금이 유효한 동안 돌아올 수 없음<br/><br/>제12장의 하위 장"]]
    Q -->|"예"| C
    Q -->|"아니요"| P
    P -.->|"실질적 영향이 생기거나 준수를 주장함 — §3"| C
    C --> H
    H --> D
    D -->|"예"| K
    D -.->|"아니요"| F
    F --> W
    W -.->|"예: 해결됨, 다시 확인"| D
    W -.->|"아니요: 여전히 미해결 — §8.7"| R
    R -.->|"더 가벼운 조치가 실패"| E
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
