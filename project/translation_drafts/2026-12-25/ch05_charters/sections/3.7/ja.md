<!-- locale: ja -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 手続の概要

この図は、運営主体の活動が他者にとって重要かという問いから始まり、システム憲章または機関憲章の公表と正確性の維持までを示す。解決期間内に問題が直らなければ、憲章手続は本章外の審査へ引き継がれる。以下の各節は各段階を同じ順序で説明する。

<details>
<summary><strong><span style="color: #2563eb;">読者向け案内（非操作性）：図の読み方</span></strong></summary>

> 平たい言葉で言えば、誰かがシステム憲章または機関憲章を認可するのではなく、組織形成に許可も要らない。活動が他者に重要な影響を及ぼす憲章主体は、主張する権限の範囲と各席の保持者を公表し、主要職務の保持者の審査を受ける。保持者が不合格なら交代するか原因を直し、憲章主体は運営を続ける。解決期間終了時も問題が直っていなければ、他者を保護する最も軽い措置からフォーラムが審査できる。L級未満への縮小または解散は、軽い措置で足りない場合に限る。解散した憲章主体はロックが有効な間、再び活動できない。
>
> 実線矢印は主経路、点線矢印は例外や引継ぎを示し、それぞれ根拠となる節を記す。両側に二重線のある箱は別の章または組み込まれた実装文書に属する。この図は義務、席、項目を追加せず、どの段階も許可を与えるものではない。

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 活動が他者に重要な影響を及ぼしうるか？<br/>(L級以上)"}
    C["§5、§6 システム憲章または機関憲章を公表<br/><br/>目的、限界、依存者、変更権限者、各席の保持者"]
    H["§7 職務保持者声明を公表<br/><br/>主要職務の保持者、誰が制御するか、報酬の内容"]
    K["§9 正確性を維持<br/><br/>定期審査<br/>不一致を公開して是正"]
    X[["第八章 — 整合認証<br/><br/>範囲を実際の運営と照合<br/><br/>本章外"]]
    P["P級：憲章は任意<br/><br/>公表しても本章上の義務は生じない<br/><br/>§4 開始に許可は不要"]
    D{"§7 成立審査に合格したか？"}
    F["§8 保持者が不合格<br/><br/>憲章主体でなく失敗を直す：保持者の交代か原因の是正<br/>答弁は短期間、解決はそれより長い期間"]
    W{"§8 解決期間はまだ有効か？"}
    R[["下位中核12-C — 構造審査<br/><br/>フォーラムのみが決定<br/>他者を守る最も軽い措置<br/><br/>第十二章の下位中核"]]
    E[["下位中核12-C — L級未満への縮小または解散<br/><br/>解散は最後の措置<br/>§8.5 解散した主体はロック中に復帰できない<br/><br/>第十二章の下位中核"]]
    Q -->|"はい"| C
    Q -->|"いいえ"| P
    P -.->|"重要となる、または適合を主張 — §3"| C
    C --> H
    H --> D
    D -->|"はい"| K
    D -.->|"いいえ"| F
    F --> W
    W -.->|"はい：是正後に再審査"| D
    W -.->|"いいえ：未解決 — §8.7"| R
    R -.->|"軽い措置では不十分"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```
