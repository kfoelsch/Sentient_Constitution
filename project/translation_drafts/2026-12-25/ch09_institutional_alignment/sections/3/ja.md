<!-- locale: ja -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 認証の順序

```mermaid
flowchart TB
  subgraph Inst["機関（認証なしで設立・活動可能）"]
    direction TB
    I1["1. 機関を分類し<br/>システムを列挙"]
    I2["2. リスクを評価し<br/>安全措置を計画"]
    I3["3. 認証範囲内で活動し<br/>重大な変更を報告"]
  end
  subgraph Con["憲法上の審議機関と監督"]
    direction TB
    C1["A. 分類と独立した<br/>リスク評価を検証"]
    C2["B. 要件を評価し<br/>リスク開示を検証"]
    C3["C. 独立した審議機関の審査と<br/>利害関係者の異議"]
    C4["D. 結果を記録し<br/>機関認証記録を公開"]
    C5["E. 新たな権限または<br/>重大な変更を審査"]
    C6["F. 必要に応じ影響を受ける<br/>システム認証の審査を再開"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|認証範囲| I3 --> C5 --> C6
  C4 -.->|未認証：<br/>修正して再提出| I2
  C6 -.->|審査を再開| I2
```

機関の地位、認証された権限の範囲およびシステム認証との関係は、個別の結果規則に従う。本章は機関の設立または活動継続の前提として機関認証を要求しない。
