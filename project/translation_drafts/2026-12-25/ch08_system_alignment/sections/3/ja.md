<!-- locale: ja -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 認証の順序

```mermaid
flowchart TB
  subgraph Sys["システムと運用者"]
    direction TB
    S1["1. システムを分類し<br/>証拠を提出"]
    S2["2. リスクを評価し<br/>保障措置を計画"]
    S3["3. 通知と稼働開始の<br/>前提条件を完了"]
    S4["4. 運用、監視、<br/>事故への対応"]
  end
  subgraph Con["憲法上の法廷と監督"]
    direction TB
    C1["A. 区分と独立した<br/>リスク評価を検証"]
    C2["B. 領域を評価し<br/>リスク開示を検証"]
    C3["C. 独立法廷の審査と<br/>利害関係者の異議"]
    C4["D. 処分と認証条件を<br/>発行"]
    C5["E. 前提条件を検証し<br/>認証記録を公表"]
    C6["F. 異議を審理し、<br/>再認証または再開"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["第十章：地位記録<br/>（検証済み入力のみ）"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|認証| S3 --> C5 --> S4 --> C6
  C4 -.->|不認証：<br/>稼働開始を保留し是正| S2
  C6 -.->|再認証または再開| S2
  C5 -.->|検証済み入力のみ| ST
```

適用基準により、処分は完全認証、暫定認証または不認証となりうる。稼働開始前に必要な認証条件は完了し、独立して検証されなければならない。法廷の手続き、結果および稼働開始の規則は[サブコア8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md)にある。
