<!-- locale: ko -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 네 자리 분리 지도

각 **실질적으로 구속하는 행위**는 같은 행위에 대해 다음 보호장치를 지켜야 한다.

- 발의석은 자신의 행위를 검증하거나 수권해서는 안 된다.
- 검증·수권석은 그 행위의 공식 기록 보관을 맡아서는 안 된다.
- 검증·수권석은 그 행위에 대한 이의 제기를 심사해서는 안 된다.
- 검증·수권석과 이의 심사석은 발의석의 [실질 지배선](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) 밖에 있어야 한다.

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(구속력 없음): 네 자리 분리 지도</span></strong></summary>

> 이 지도는 네 가지 기능과, 행위와 그 행위 기록이 거치는 전형적인 흐름을 보여 준다. 다섯 번째 자리를 더하거나, 보편적인 순서를 정하거나, 독립성, 비례적 자리 겸직, 비상 조치, 이의 회부에 관한 제6장의 규칙을 바꾸지 않는다.

</details>

<br>

```mermaid
flowchart TB
    I["발의석<br/><br/>행위를 요청, 제안, 운영,<br/>주장하거나 시작"]
    V["검증·수권석<br/><br/>증거와 권한을 확인;<br/>검증, 수권, 거절하거나 조건 부과"]
    R["공식 기록 보관석<br/><br/>행위 기록을 등록, 수정, 보존,<br/>공표"]
    C["이의 심사석<br/><br/>이의를 접수해 심사;<br/>시정, 제한 또는 회부"]
    I -->|행위 또는 요청| V
    V -->|결정| R
    R -->|공식 기록이 뒷받침| C
    C -->|심사 결과| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
