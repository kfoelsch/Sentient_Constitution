<!-- locale: ko -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. 질문 1 — 무슨 일이 있었나?

<details>
<summary><strong><span style="color: #2563eb;">참조 경로</span></strong></summary>

- 상위 참조: [§3](#3-the-three-questions) (*세 질문 틀*); [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*기록, 검증과 정의에서 결과까지의 추적성*).
- 사주 중 **참여**, **감독**(이의 제기 가능성과 경로). 주된 목표는 **번영**과 **연속성**(추적 가능한 기록이 후속 측정을 위해 기여와 위반 판단을 분리 보존).
- **하위 참조:**
  - [§4.2](#42-silence-is-the-default) through [§4.7](#47-forum-boundary) (*질문 1 규칙*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) through [§8](#8-handling-a-standing-record) (*사건 유형, 기록 요건, 보관과 처리*);
  - [Subcore 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) through [Subcore 10-D §8 Question 2 measurement](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); and
  - [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*질문 3*).

</details>

<br>

*쉽게 말해 질문 1은 일어난 일의 한정되고 이의 제기 가능한 설명을 확립한다. 평점이나 결과 전에 대상, 사건 또는 양상, 기간, 검증 사실과 기록 상태를 식별한다. 검증된 도움과 위반은 서로 지우지 않도록 별도 기록을 쓴다. 지위 기록은 인기 점수나 모호한 표지가 아니다.*

**지위 기록**은 특정 대상, 기능 범위, 기록 기간, 검토 상태와 결정 맥락에 대해 이 파일이 사용하는 한정 기록이다. 측정 전에 다음을 확립해야 한다.

- **대상과 시간:**
  - 지위 기록이 누구 또는 무엇에 관한지.
  - 한정 사건인지 정의된 양상인지.
  - 관련 행위와 효과가 언제 어디서 발생했는지.
- **사실과 상태:**
  - 어떤 사실이 검증되었고 어떤 것이 다투어지는지.
  - 어떤 증거, 귀속과 이의 경로가 판단을 뒷받침하는지. 그리고
  - 지위 기록의 현재 검토, 정정, 대체 상태.

도표는 사건을 따라 지위 기록이 시작되는지와 그 기록에 담기는 것을 보여준다. 다음 하위 절은 각 규칙을 정한다. “아니요” 분기는 주 경로에서 오른쪽으로 나간다.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["사건<br/><br/>한정 사건 또는 반복 행위의 정의된 양상"])
    D{"§4.3, §4.5, §6<br/><br/>검증된 개시 조건인가?"}
    O["§7 기록 개시<br/><br/>지정 권한자가 승인한다.<br/>별도 보관자가 기입한다.<br/>§4.2 대상 통지"]
    C["§4 각 기록의 사항<br/><br/>대상, 범위, 기간<br/>한정 사건 또는 정의된 양상<br/>검증 및 분쟁 사실<br/>증거, 귀속, 이의 경로<br/>검토, 정정, 대체 상태"]
    subgraph K["§4.1 두 기록 유형, 순점수로 합치지 않음"]
        Con["§4.1 기여 지위 기록<br/><br/>검증된 도움<br/>10-D §4.2 기여 축에서 측정"]
        Vio["§4.1 위반 지위 기록<br/><br/>책임 실패를 포함한 검증 피해<br/>10-D §4.2 위반 축에서 측정"]
        Con ~~~ Vio
    end
    L["§4.4 연결 기록<br/><br/>한 대상에 여러 기록이 있을 수 있다.<br/>관련 기록은 서로 참조하되 상쇄하지 않는다"]
    X[["10-F — 질문 3<br/><br/>이 파일 밖<br/>결과는 기록에서 도출하며<br/>기록을 다시 쓰지 않는다"]]
    N["§4.3 개시 조건 아님<br/><br/>고발, 인기<br/>또는 보호된 반대"]
    S(["§4.2 기록 없음이 기본<br/><br/>기록이 없는 것이 통상 상태이며<br/>누구에 대해서도 아무것도 말하지 않는다"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|예| O
    D -->|아니요| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — 모든 결과는<br/>기록까지 추적 가능해야 함"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

