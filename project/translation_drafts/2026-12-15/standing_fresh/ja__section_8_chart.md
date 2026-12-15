<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["三つすべての完了後にのみ表2を使う"]
        direction LR
        P1["質問1：何が起きたか確認"]
        P2["§3～§5、§6.2 質問2：検証済み利益または損失を測定"]
        P3["§7 憲法上の出典：必要な出典を特定"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["尺度の次元：深さ、感覚ある存在の範囲、脆弱性、期間、持続性または不可逆性、到達範囲、憲法上の重要性"]
    K["尺度の次元を通じ検証済みの結果を全て評価。身体傷害、心理的外傷、強制、自由の剥奪や危険、累積的害、他の認められる利益<br/>や損失"]
    E["比例性で統合LEQU影響を推定。次元は推定を形づくり、独立した加点ではない"]
    A["表2で統合推定から一つのスロットを割当て。各重要次元の影響と省いた次元が決定しなかった理由を説明"]
    M["割当ては追跡、監査、異議申立てが可能で権利最低基準を満たす。貢献は外部化せず憲法と整合する"]
    D["行為の性質は別に追跡可能な記述として記録。帰属、審査強度、保護、救済、第13章の指定を左右し得る"]
    G["義務、怠慢、意図、隠蔽、反復、加重、強制、暴力、自由への危険、是正可能性、望ましい帰結だけでスロットを変えない。大き<br/>さから性質を推測せず、検証済みの大きさを性質で代用しない"]
    Q{"検証済み結果は統合LEQU影響を変えるか"}
    Y(["推定が変わる範囲だけスロットを動かす"])
    N(["行為の性質はスロットを変えない"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|はい| Y
    Q -->|いいえ| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```
