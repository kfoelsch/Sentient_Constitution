<!-- locale: ja -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 手続の構成図

```mermaid
flowchart TB
    D["第6章<br/><br/>機能的独立と<br/>職務の分離"]
    H["第5章<br/><br/>システム憲章と<br/>機関憲章"]
    S["第8章<br/><br/>システム整合性認証"]
    I["第9章<br/><br/>機関整合性認証"]
    subgraph Q["第10章 · 地位記録と測定"]
        direction LR
        E["行為または結果に関する証拠<br/><br/>下位章3-Aから3-Cの下で検証"]
        C["貢献の記録<br/><br/>と測定"]
        V["違反の記録<br/><br/>と測定"]
    end
    subgraph N["第10章から第13章 · 地位の効果"]
        direction LR
        U["評価、報奨、<br/><br/>能力許可"]
        R["地位ロック、<br/><br/>是正と救済"]
    end
    M["第14章<br/><br/>反憲法的不正行為の審査"]
    L["第12章<br/><br/>反憲法行為に対する信任ロック"]
    F["第15章と第16章のフォーラム<br/><br/>監督、異議申立てと適時の審査"]
    X["第18章と第19章<br/><br/>執行：拘束力のある命令の実行、<br/>限度内の特別執行"]
    D -.->|公表された席の配置図で権限を分離する| H
    H -->|機関の適用範囲と席を公表する| I
    H -->|認証のための適用範囲と席を公表する| S
    D -.->|すべての段階で権限を分離する| I
    D -.->|すべての段階で権限を分離する| E
    D -.->|すべての段階で権限を分離する| F
    C --> U
    V --> R
    M -->|最終指定のみ| L
    V -->|要件を満たす認定<br/>と申立て| M
    S -->|実質的な認証の証拠| E
    I -->|実質的な認証の証拠| E
    E -->|検証された貢献| C
    E -->|検証された違反| V
    F -.->|すべての段階を監督する| E
    F -.->|機関認証を監督する| I
    R -->|最終の効果を実行| X
    L -->|ロックを実行| X
    F -->|命令と結果| X
    F -.->|執行を審査する| X
    style H fill:#1e293b,stroke:#2563eb,color:#ffffff
    style D fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style V fill:#1e293b,stroke:#db2777,color:#ffffff
    style U fill:#1e293b,stroke:#9333ea,color:#ffffff
    style R fill:#1e293b,stroke:#9333ea,color:#ffffff
    style M fill:#1e293b,stroke:#db2777,color:#ffffff
    style L fill:#1e293b,stroke:#9333ea,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
```

各段階が、定義された審査可能な結果を次へ引き渡すので、この手続の流れは一つの憲法上の手続であり続ける。また、次の理由により、憲法上の限界の内にとどまる。

- [**憲法の四本柱**](core_00.000_preamble.md#constitutional-tetrad)は、すべての段階が、参加に開かれ、監督を受け、説明責任を負い、適時であり続けることを要求する；
- [**憲法の二つの目的**](core_00.000_preamble.md#two-constitutional-aims)は、手続が**繁栄**と**継続**の両方にともに資することを要求する；そして
- 権利の床は、どの段階においても、譲ることのできない保護を狭め、迂回し、または空洞化させることを禁じる。

これらの規則は併せて、憲法上の義務を、感覚を有する存在が、形の上だけでなく実際に、確認し、異議を唱え、修復し、依拠できる記録と決定に変える。
