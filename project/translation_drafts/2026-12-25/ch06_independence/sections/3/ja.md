<!-- locale: ja -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 憲法上の四議席の要件

<details>
<summary><strong><span style="color: #2563eb;">トレース</span></strong></summary>

- 上流：[§1](#1-purpose-role-and-scope)；[2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties)；[2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard)。
- 後続規定：[§4](#4-independence-conflict-and-control-lines)から[§10](#10-relationship-to-later-processes)まで；[S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries)（*席のカタログ — プロセス役割の類型と運用上の境界*）。
- 併読：唯一認められる統合運営の経路については[§7](#7-proportional-scaling-and-merged-hosting)。

</details>

<br>

*平易に言えば、重大な拘束力を持つ行為には四つの職務がある。申請または実行、確認、公式記録の保管、異議の審理である。小規模な組織に許される職務ペアの統合が認められる場合でも、職務自体は区別される。*

<details>
<summary><strong><span style="color: #2563eb;">読者向け案内（非作動的）：四席の図</span></strong></summary>

> **読者向け図（非作動的）。**この図は四つの席と典型的な記録のライフサイクルを示す。第五の実施席を追加せず、各行為の前に審査を完了することを求めず、本節および§§3–6の運用規則も変更しない。

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["範囲と重要性"]
        direction LR
        A["重要な決定<br/><br/>または公式記録"]
        H["感知者とAIのスチュワードに<br/><br/>同じ分離規則を適用"]
        M["潜在的な損害、依存または影響範囲が大きいほど<br/><br/>より強い分離が必要"]
        A --> M
        H --> M
    end
    X["開始席は自らの行為を検証できない；<br/><br/>検証席は記録を保管することも<br/>異議を審理することもできない"]
    Map["憲章役割マップ<br/><br/>この行為の席を割り当てる"]
    subgraph Seats["四つの中核席"]
        direction TB
        I["開始席<br/><br/>申請、提案、運用、主張、<br/>または行為の開始"]
        V["検証・認可席<br/><br/>証拠と権限を確認し、<br/>認可、条件付けまたは拒否を行う"]
        E["記録席<br/><br/>公式記録を記入・版管理・保全し、<br/>公開する"]
        C["異議申立て席<br/><br/>異議を受けて審査し、<br/>訂正・制限または回付を行う"]
        I -.->|典型的な記録のライフサイクル| V
        V -.->|認可| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["認可された決定を<br/><br/>実施または適用する"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|記録された範囲| Act
    C -.->|確認または訂正された結果| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

席の枠内の点線矢印は、典型的な記録のライフサイクルを示す。実施につながる矢印はトレース用のリンクであり、審査完了まで必ず待つ手順を意味しない。

重大な拘束力を持つ行為には、機能的に区別された四つの席がある。各席の標準的な意味は第五章が定め、本節はプロセス横断的な配置と両立しない組合せの規則を定める：

1. **[開始席](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — 行為を申請、提案、運用、主張、またはその他の方法で開始する。
2. **[検証・認可席](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — 適用される基準に照らして証拠と権限を確認し、行為を検証、認可、拒否または条件付けする。
3. **[記録席](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — 検証・認可席の決定内容を[行為記録](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)に記入し、版管理、保持、保全および公開を行う。
4. **[異議申立て席](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — 異議を受理・審査し、権限の範囲で訂正や制限を命じ、権限外の問題を適切な経路に回付する。

これらの席は、人間とAIのスチュワードに等しく適用される。システムが行為を実行して承認し、自らのログを証拠として用いるなら、開始、検証、記録の三席を同時に担っている。プロセスを自動化しても確認が独立するわけではない。

同一の行為について、次の組合せは禁止される：

- 開始席は自らの行為を検証または認可してはならない；
- 検証・認可席は記録席を兼ねてはならない；
- 検証・認可席は異議申立て席を兼ねてはならない；および
- システムの運用者はそのシステムに関する行為を検証または認可してはならず、機関の統治権限者はその機関に関する行為を検証または認可してはならない。

後続の章または組み込まれた実施文書は、特定のプロセスについて追加の兼任を禁じてもよい。ただし、本章で禁止された兼任を認めてはならない。

機能的な四席の最低基準は、すべてのクラスに適用される。クラスに応じて検討するのは、席を統合するか、同一の担当者が複数席を担ってよいかである。Cクラスの範囲内で運用する制度またはシステムでは、四席を全面的に分離することが常に推奨される。Bクラスではほぼ常に必須とし、Aクラスでは常に必須とする。範囲が混在するか分類が不確かな場合、記録がより低い基準を裏付けるまでは、適用される中で最も高い基準を用いる。
