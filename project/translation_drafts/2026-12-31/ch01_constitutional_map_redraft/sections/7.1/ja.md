<!-- locale: ja -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 四席分離図

各**実質的な拘束力を持つ行為**は、同一の行為に関する次の保障措置を守らなければならない。

- 発議席は、自らの行為を検証してはならず、授権してもならない。
- 検証・授権席は、その行為の公式記録の保管を担ってはならない。
- 検証・授権席は、その行為に対する異議を審査してはならない。
- 検証・授権席と異議審査席は、発議席の[実質的支配線](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line)の外になければならない。

<details>
<summary><strong><span style="color: #2563eb;">読者向け手引き（拘束力なし）：四席分離図</span></strong></summary>

> この図は、四つの機能と、行為およびその行為記録の典型的な流れを示す。第五の席を追加するものでも、普遍的な順序を定めるものでもなく、独立性、比例的な席の兼任、緊急措置、異議の振り分けに関する第6章の規則を変更するものでもない。

</details>

<br>

```mermaid
flowchart TB
    I["発議席<br/><br/>行為を要請し、提案し、実施し、<br/>主張し、または開始する"]
    V["検証・授権席<br/><br/>証拠と権限を確認する；<br/>検証し、授権し、拒み、または条件を付す"]
    R["公式記録保管席<br/><br/>行為記録を記入し、修正し、保存し、<br/>公表する"]
    C["異議審査席<br/><br/>異議を受け付けて審査する；<br/>是正し、限定し、または振り分ける"]
    I -->|行為または要請| V
    V -->|判断| R
    R -->|公式記録が裏づける| C
    C -->|審査結果| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
