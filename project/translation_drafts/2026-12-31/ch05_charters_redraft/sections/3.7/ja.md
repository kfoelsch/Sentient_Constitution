<!-- locale: ja -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 手続の概観

この図は、一つの運営当事者を、他者に実質的な影響を及ぼすかという問いから、システム憲章または機関憲章を公表し、それを正確に保つところまで追う。問題が解決期間内に是正されない場合、憲章の手続はその問題を、本章の外で扱う審査に送る。この図の後の各節が、各段階を同じ順序で説明する。

<details>
<summary><strong><span style="color: #2563eb;">読者向け手引き（拘束力なし）：図の読み方</span></strong></summary>

> 平たく言えば：システム憲章や機関憲章を与える者はおらず、設立するのに誰の許可も要らない。活動が他者に実質的な影響を及ぼす憲章を持つ当事者は、何をする権限があると主張するか、誰が各席を保持するかを公表し、その主要な役職の保持者は審査を受ける。審査に通らない保持者は交代させるか、原因を是正し、憲章を持つ当事者は活動を続ける。解決期間が終わってもなお不備が是正されない場合、フォーラムは、他者を守る最も軽い手段から始めて、憲章を持つ当事者を審査することができる。憲章を持つ当事者をクラスL未満に縮小させること、または解散させることは、より軽い手段が失敗した場合にのみ行われる。解散させられた憲章を持つ当事者は、それに対するロックが存続する間、戻ることができない。
>
> 実線の矢印が主な経路である。点線の矢印は例外と引き継ぎを示し、それを定める節を付記している。両側が二重線の枠は、他の章または組み込まれた実施規定に属する。この図は、義務も席も記載項目も追加せず、図のどの段階も許可の付与ではない。

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 あなたの行うことは他の人々に実質的な影響を及ぼしうるか？<br/>（クラスL以上）"}
    C["§5, §6 システム憲章または<br/>機関憲章を公表する<br/><br/>目的、限度、誰が依存するか、<br/>誰が変更するか、誰が各席を保持するか"]
    H["§7 役職保持者の陳述書を公表する<br/><br/>誰が主要な役職を保持するか、<br/>誰がその者を支配するか、どのような報酬を受けるか"]
    K["§9 正確に保つ<br/><br/>日程どおりに審査する<br/>不整合は公開の場で是正する"]
    X[["第8章 — 整合性認証<br/><br/>適用範囲を実際の運用と照合する<br/><br/>本章の外"]]
    P["クラスP：システム憲章または<br/>機関憲章は任意<br/><br/>公表しても本章に基づく<br/>義務は生じない<br/><br/>§4 始めるのに誰の許可も要らない"]
    D{"§7 成立審査に通るか？"}
    F["§8 保持者が成立審査に通らない<br/><br/>是正するのは不備であり、憲章を持つ当事者ではない：<br/>保持者を交代させるか、原因を是正する<br/>回答には短い期間、<br/>解決にはより長い期間"]
    W{"§8 解決期間はまだ残っているか？"}
    R[["下位章12-C — 構造審査<br/><br/>決定するのはフォーラムのみ<br/>他者を守る最も軽い手段<br/><br/>第12章の下位章"]]
    E[["下位章12-C — クラスL未満への縮小、または解散<br/><br/>解散は最後の手段としてのみ<br/>§7.5 解散させられた憲章を持つ当事者は<br/>ロックが存続する間は戻れない<br/><br/>第12章の下位章"]]
    Q -->|"はい"| C
    Q -->|"いいえ"| P
    P -.->|"影響が実質的になる、または準拠を主張する — §3"| C
    C --> H
    H --> D
    D -->|"はい"| K
    D -.->|"いいえ"| F
    F --> W
    W -.->|"はい：解決したら再審査"| D
    W -.->|"いいえ：なお未解決 — §8.7"| R
    R -.->|"より軽い手段が失敗"| E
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
