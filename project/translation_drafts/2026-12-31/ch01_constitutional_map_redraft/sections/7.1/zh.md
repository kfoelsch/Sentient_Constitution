<!-- locale: zh -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 四席分离图

每一项**具有实质约束力的行为**都必须遵守以下针对同一行为的保障措施：

- 发起席不得核验或授权自己的行为。
- 核验或授权席不得保管该行为的正式记录。
- 核验或授权席不得审查针对该行为的异议。
- 核验或授权席和异议审查席必须处于发起席的[实质控制线](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line)之外。

<details>
<summary><strong><span style="color: #2563eb;">读者指引（不具约束力）：四席分离图</span></strong></summary>

> 本图展示四项职能，以及一项行为及其行为记录的典型流转轨迹。它不增设第五个席位，不规定普遍适用的先后顺序，也不改变第6章关于独立性、相称的席位兼任、紧急行动或异议分流的规则。

</details>

<br>

```mermaid
flowchart TB
    I["发起席<br/><br/>请求、提议、运营、<br/>主张或开始该行为"]
    V["核验或授权席<br/><br/>核查证据与权限；<br/>核验、授权、拒绝或附加条件"]
    R["正式记录保管席<br/><br/>录入、修订、保存<br/>并公布行为记录"]
    C["异议审查席<br/><br/>受理并审查异议；<br/>纠正、限制或分流"]
    I -->|行为或请求| V
    V -->|决定| R
    R -->|正式记录提供支持| C
    C -->|审查结果| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
