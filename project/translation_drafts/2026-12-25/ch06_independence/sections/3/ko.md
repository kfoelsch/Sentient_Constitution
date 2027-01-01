<!-- locale: ko -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 4석 헌법요건

<details>
<summary><strong><span style="color: #2563eb;">추적 경로</span></strong></summary>

- 상위 근거: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- 후속 규정: [§4](#4-independence-conflict-and-control-lines)부터 [§10](#10-relationship-to-later-processes)까지; [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries)(*좌석 목록 — 절차 역할 원형 및 운영 경계*).
- 허용되는 유일한 통합 운영 경로에 관해서는 [§7](#7-proportional-scaling-and-merged-hosting)을 함께 읽으십시오.

</details>

<br>

*쉽게 말해, 모든 실질적 구속 행위에는 네 가지 업무가 있습니다. 요청 또는 조치, 확인, 공식 기록 보관, 이의 심리입니다. 소규모 조직에 허용된 두 업무를 한 사무실에 둘 수 있는 경우에도 각 업무의 구분은 유지됩니다.*

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(비작동 규정): 4좌석 지도</span></strong></summary>

> **독자 지도(비작동 규정).** 이 도표는 네 좌석과 일반적인 기록 수명주기를 보여줍니다. 다섯 번째 이행 좌석을 추가하지 않고, 모든 조치 전에 검토를 마치도록 요구하지 않으며, 이 절과 §§3–6의 작동 규칙을 변경하지 않습니다.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["범위와 중요성"]
        direction LR
        A["중요한 결정<br/><br/>또는 공식 기록"]
        H["지각 있는 존재와 AI 보호자에게<br/><br/>동일한 분리 규칙 적용"]
        M["잠재적 피해, 의존성,<br/><br/>영향 범위가 클수록 더 강한 분리 필요"]
        A --> M
        H --> M
    end
    X["개시 좌석은 자신의 행위를 검증할 수 없고;<br/><br/>검증자는 기록을 보관하거나<br/>이의를 심리할 수도 없다"]
    Map["헌장 역할 지도<br/><br/>이 행위의 좌석을 배정한다"]
    subgraph Seats["네 가지 핵심 좌석"]
        direction TB
        I["개시 좌석<br/><br/>행위를 요청, 제안, 운영,<br/>주장 또는 시작"]
        V["검증 또는 승인 좌석<br/><br/>증거와 권한을 확인;<br/>승인, 조건 부과 또는 거부"]
        E["기록 좌석<br/><br/>공식 기록을 입력, 버전 관리,<br/>보존 및 공개"]
        C["이의 좌석<br/><br/>이의를 접수하고 검토;<br/>수정, 제한 또는 전달"]
        I -.->|일반적인 기록 수명주기| V
        V -.->|승인| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["승인된 결정<br/><br/>이행 또는 적용"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|기록된 범위| Act
    C -.->|확인되거나 수정된 결과| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

좌석 상자 안의 점선 화살표는 일반적인 기록 수명주기를 나타냅니다. 이행으로 향하는 화살표는 추적 링크이지, 검토가 끝날 때까지 기다리도록 의무화하는 순서는 아닙니다.

모든 실질적으로 구속력 있는 행위에는 기능적으로 구분된 네 좌석이 있습니다. 제3장은 각 좌석의 정본적 의미를 제시하며, 이 절은 절차 전반에 걸친 배치 및 양립 불가 규칙을 정합니다.

1. **[개시 좌석](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — 행위를 요청·제안·운영·주장하거나 그 밖의 방식으로 시작합니다.
2. **[검증 또는 승인 좌석](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — 적용 기준에 따라 증거와 권한을 확인하고, 행위를 검증·승인·거부하거나 조건을 부과합니다.
3. **[기록 좌석](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — 검증 또는 승인 좌석이 결정한 사항에 관한 [행위 기록](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)을 입력하고, 버전 관리·보유·보존·공개합니다.
4. **[이의 좌석](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — 이의를 접수하고 검토하며, 권한이 있는 경우 수정 또는 제한을 명하고, 권한 밖의 사안은 전달합니다.

이 좌석은 인간과 AI 보호자 모두에게 똑같이 적용됩니다. 시스템이 행위를 수행하고 승인한 다음 자기 로그를 증거로 사용하면, 개시·검증·기록 좌석을 동시에 차지하고 있는 것입니다. 절차를 자동화한다고 검증이 독립적으로 바뀌지는 않습니다.

동일한 행위에서 다음 조합은 금지됩니다.

- 개시 좌석은 자신의 행위를 검증하거나 승인해서는 안 됩니다.
- 검증 또는 승인 좌석은 기록 좌석을 맡아서는 안 됩니다.
- 검증 또는 승인 좌석은 이의 좌석을 맡아서는 안 됩니다.
- 시스템 운영자는 해당 시스템에 관한 행위를 검증하거나 승인해서는 안 되며, 기관의 통치 권한자는 해당 기관에 관한 행위를 검증하거나 승인해서는 안 됩니다.

후속 장이나 편입된 이행 문서는 특정 절차에 대해 추가 조합을 금지할 수 있습니다. 그러나 여기서 금지된 조합을 허용할 수는 없습니다.

기능적인 4좌석 기준선은 모든 등급에 적용됩니다. 등급별 판단 사항은 좌석을 통합하거나 한 명이 겸할 수 있는지 여부입니다. C등급 범위에서 운영되는 기관 또는 시스템에는 4좌석 완전 분리가 항상 권고됩니다. B등급 범위에서는 거의 항상 요구되어야 하며, A등급 범위에서는 언제나 요구됩니다. 범위가 혼합되어 있거나 분류가 불확실하면 기록이 낮은 수준을 뒷받침할 때까지 적용 가능한 가장 높은 기준을 적용합니다.
