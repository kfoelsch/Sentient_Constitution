<!-- locale: ko -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 인증 순서

```mermaid
flowchart TB
  subgraph Sys["시스템과 운영자"]
    direction TB
    S1["1. 시스템을 분류하고<br/>증거 제출"]
    S2["2. 위험 평가 및<br/>보호 조치 계획"]
    S3["3. 통지와 가동 개시<br/>전제 조건 완료"]
    S4["4. 운영, 모니터링 및<br/>사건 대응"]
  end
  subgraph Con["헌법상 법정과 감독"]
    direction TB
    C1["A. 등급과 독립적<br/>위험 평가 검증"]
    C2["B. 영역 평가 및<br/>위험 공개 검증"]
    C3["C. 독립 법정 심사 및<br/>이해관계자 이의"]
    C4["D. 처분과 인증<br/>조건 발행"]
    C5["E. 전제 조건 검증 및<br/>인증 기록 공표"]
    C6["F. 이의 심리,<br/>재인증 또는 재개"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["제10장: 지위 기록<br/>(검증된 입력만)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|인증| S3 --> C5 --> S4 --> C6
  C4 -.->|불인증:<br/>가동 보류 및 시정| S2
  C6 -.->|재인증 또는 재개| S2
  C5 -.->|검증된 입력만| ST
```

적용 기준에 따라 처분은 완전 인증, 잠정 인증 또는 불인증일 수 있다. 가동 개시 전에 요구되는 인증 조건은 충족되고 독립적으로 검증되어야 한다. 법정 절차, 결과 및 가동 개시 규칙은 [하위 핵심 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md)에 있다.
