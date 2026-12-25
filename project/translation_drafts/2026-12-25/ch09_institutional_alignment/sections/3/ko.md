<!-- locale: ko -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 인증 순서

```mermaid
flowchart TB
  subgraph Inst["기관(인증 없이 설립 및 운영 가능)"]
    direction TB
    I1["1. 기관을 분류하고<br/>시스템 목록 작성"]
    I2["2. 위험을 평가하고<br/>안전조치 계획"]
    I3["3. 인증 범위 내에서 운영하고<br/>중대한 변경 보고"]
  end
  subgraph Con["헌법상 심의기구와 감독"]
    direction TB
    C1["A. 분류와 독립적<br/>위험 평가 검증"]
    C2["B. 요건을 평가하고<br/>위험 공개 검증"]
    C3["C. 독립 심의기구 검토와<br/>이해관계자 이의 제기"]
    C4["D. 결과를 기록하고<br/>기관 인증 기록 공개"]
    C5["E. 새로운 권한 또는<br/>중대한 변경 검토"]
    C6["F. 필요한 경우 영향을 받는<br/>시스템 인증 재개"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|인증 범위| I3 --> C5 --> C6
  C4 -.->|미인증:<br/>수정 후 재제출| I2
  C6 -.->|검토 재개| I2
```

기관의 지위, 인증된 권한의 범위 및 시스템 인증과의 관계는 구체적인 결과 규칙을 따른다. 이 장은 기관 인증을 기관의 설립이나 계속 운영의 선행 조건으로 삼지 않는다.
