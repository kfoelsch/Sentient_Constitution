<!-- locale: ja -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. 概要：五つの作業と段階審査の循環

<details>
<summary><strong><span style="color: #2563eb;">出典</span></strong></summary>

- 上流：[第XXXIII条](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining)（*採用移行の統治、継続性と基準再設定*）と[第XXV-E条](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation)（*認められた感覚主体と非領域的参加*）。
- 併読：[採用移行審査](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate)。

</details>

<br>

*簡単に言えば、採用移行は初日から抑制義務と初期測定で始まり、採用主体の実情に応じた五つの作業を並行して進め、検証済みの段階審査で進捗を確認する。審査が停滞すれば合法的な退出経路を用い、採用憲章が引き継ぐと終了する。*

矢印は各作業の依存関係を示す。前の作業が終わってから次が始まるという意味ではなく、五つは並行して進む。丸Aは退出経路が**作業1**（*既存の全体像を把握する*）に戻る位置を示す。

```mermaid
flowchart TB
    A2((A))
    Start(["1日目：採用文書が発効<br/><br/>抑制義務が発効し、採用移行記録を開き、初期測定を行う。"])

    P1["§4 作業1：既存の全体像を把握する<br/><br/>既存機関、システム、権力中心、隔たり、外部接点を棚卸しする"]
    P2["§5 作業2：憲法上の役割に資格を対応付け補う<br/><br/>暫定許可、補完、旧制度外の経路で既存資格を憲法上の役割に対応させる"]
    P3["§6 作業3：憲法上の公的機関を構築する<br/><br/>第七章の基盤機関、フォーラム、監督、監査、救済を整える"]
    P5["§8 作業5：新機関とシステムを初日から整合させる<br/><br/>新機関、システム、実質的拡張をすべて1日目から整合させる"]
    P4["§7 作業4：旧機関とシステムを移行する<br/><br/>憲章を再制定し、空白年を設けず優先順に移行し、是正不能資産には資産是正を用いる"]

    Culture["§9 能力、職員と市民の準備<br/><br/>管理者訓練、市民の理解、異議と通報の実務習慣"]
    Gate{"§10 検証済み審査と執行準備の確認"}
    Offramp["第XXXIII-F条：退出経路または基準再設定<br/><br/>検証を修復し、日付や責任者を調整する（最低基準や初期測定を変えない）"]
    End(["定常運用：採用憲章を公表<br/><br/>暫定権限は失効し、採用移行記録を保存する"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "停滞または失敗" --> Offramp
    Gate -- "基準充足" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**採用主体の種類に応じた調整：**五つの作業に一律の順序はなく、各作業の比重は採用主体の出発点に応じて変わる。

- **仮想優先・非領域的な採用主体**（[第XXV-E条](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation)（*認められた感覚主体と非領域的参加*））：移行すべき旧公的機関が少ないことが多く、次のようになる。
- **作業2**（*憲法上の役割に資格を対応付け補う*）、**作業3**（*憲法上の公的機関を構築する*）、**作業5**（*新機関とシステムを初日から整合させる*）が主な負担を担い、
- **作業1**（*既存の全体像を把握する*）は、未採用の外部管轄との接点と摩擦点の把握に集中する。
- **領域的な採用主体：**既存の裁定機関、行政機関、公益事業、旧インフラは、生存必需サービスを中断せず移行しなければならず、次のようになる。
- **作業1**（*既存の全体像を把握する*）と**作業4**（*旧機関とシステムを移行する*）の作業量が多く、
- **作業2**（*憲法上の役割に資格を対応付け補う*）、**作業3**（*憲法上の公的機関を構築する*）、**作業5**（*新機関とシステムを初日から整合させる*）が並行する。
- **連邦型・部分的な採用主体：**加盟体制は一部の作業を共有し、残りを各自で進める。
- **加盟体制間で調整：****作業2**（*憲法上の役割に資格を対応付け補う*）の共通資格基準と**作業3**（*憲法上の公的機関を構築する*）の共通公的機関。
- **各加盟体が実施：****作業1**（*既存の全体像を把握する*）と**作業4**（*旧機関とシステムを移行する*）に基づく自らの移行。
