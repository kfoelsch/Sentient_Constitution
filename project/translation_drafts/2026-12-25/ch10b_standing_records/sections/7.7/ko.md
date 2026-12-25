<!-- locale: ko -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 시스템 또는 기관 헌장이 자리를 미지정할 때

일반 지정 경로가 없을 때 기록의 행선지는 도표가 순서대로 다루는 세 질문에 달려 있다. 이 절은 자리를 미지정한 시스템 또는 기관 헌장을 다루며, 헌장이 적용되지 않는 경우는 [§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)이 다룬다.

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(비규범적): 도표 읽는 법</span></strong></summary>

> 쉽게 말해 헌장이 지정한 사무실이 지위 기록을 처리한다. 자리가 미지정이면 해결까지 헌장은 무효이며 기록은 예비 권한자와 보관자 또는 포럼으로 간다. 헌장이 적용되지 않으면 기관의 공표 자리 배치가 결정하고 그것도 없으면 독립 검증으로, 비공식 소규모 업무는 의존 기구로 보낸다.
>
> 모든 경로는 같은 상자에 이른다. 한 사무실이 사실을 검증하고 별도 사무실이 기록을 기입하고 보관하며 이후 [§8 Handling a Standing Record](#8-handling-a-standing-record)이 처리를 관할한다. 실선은 주 경로, 점선은 절이 표시된 인계다. 이중 측면 상자는 다른 장에 속하며 마지막은 기록을 다시 쓰지 않고 지위 효과를 도출한다. 도표는 의무, 자리, 필드를 추가하지 않는다.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 기록에 필요<br/>개시 권한자와<br/>기록 보관자"])
    Q1{"§7.7, §7.8<br/>시스템 또는 기관 헌장이<br/>기록에 적용되는가?"}
    Q2{"§7.7<br/>모든 필수 자리가<br/>명시되고 채워졌는가?"}
    Q3{"§7.8<br/>공표된 자리 배치가<br/>있는가?"}
    G["§7.7 자리 미지정 또는 공석<br/><br/>정정까지 헌장 무효.<br/>예비 권한자가 검증하고 예비 보관자가 보관하거나<br/>§4.7 포럼이 맡는다.<br/>기록은 한 보관자 아래 온전히 유지"]
    N["§7.2, §7.3 지정 보유자 행동<br/><br/>헌장 역할 지도에 명시된다.<br/>§7.4~§7.6 배제는 계속 적용"]
    L["§7.8 공표 자리 배치 적용<br/><br/>검증 또는 승인 자리: 검증<br/>기록 자리: 보관<br/>개시 자리는 둘 다 하지 않음"]
    I["§7.8 공표 자리 배치도 없음<br/><br/>§7.4 독립 검증 또는<br/>비공식 소규모 기록은 §7.9 의존 기구"]
    X[["제5장 §6.7<br/><br/>이 파일 밖<br/>공백 기록, 응답 기간과<br/>보관 반환"]]
    E["§8 지위 기록 기입과 보관<br/><br/>한 사무실이 검증하고 다른 곳이 기입, 보관한다.<br/>모든 기입은 누가 어떤 권한으로 했는지 명시한다.<br/>§8이 이후 처리를 관할한다."]
    T[["10-F — 질문 3<br/><br/>이 파일 밖<br/>지위 효과는 기록에서 도출하며<br/>기록을 다시 쓰지 않는다"]]
    S --> Q1
    Q1 -->|"예"| Q2
    Q1 -->|"아니요"| Q3
    Q2 -->|"아니요"| G
    Q2 -->|"예"| N
    Q3 -->|"예"| L
    Q3 -->|"아니요"| I
    G -.->|"§7.7 공백 절차"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 모든 효과는<br/>귀속 기입으로 추적 가능해야 함"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

그 헌장에 따른 지위 기록 규칙 전체는 [Subcore 10-A §5 Unnamed Seats in a System Charter or Institutional Charter](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter)에 있다. 보장은 다음과 같다.

- **정정 전 무효:** 필수 기록 자리나 독립 경로를 미지정한 헌장은 무효이며 그런 변경도 허용되지 않는다. 공백 절차는 [Chapter Five §6.7 Gaps in the Map for Operator Standing Records](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records)의 관할이다.
- **우회 충원 금지:** 유효 대체자 없이 필수 자리가 비면 아무도 그 기능을 수행하지 않는다. 기록은 예비 권한자와 보관자 또는 [§4.7 Forum Boundary](#47-forum-boundary) 포럼으로 가며 각 기록은 한 보관자 아래 온전히 남는다.
- **통제선 안에서 밖으로:** 공백 통지가 포럼, 등록관 또는 예비 권한자에게 도달하면 헌장 당사자의 통제선 안에서 보관된 기록은 전체 추적과 함께 예비 보관자로 이전된다.
- **접근은 권한이 아님:** 부여받지 않은 자리를 요청받은 관리자는 거절하고 요청과 공백을 기록하고 기록을 전달하며 중지, 기록, 보존, 통지, 상향 회부 의무를 유지한다.

