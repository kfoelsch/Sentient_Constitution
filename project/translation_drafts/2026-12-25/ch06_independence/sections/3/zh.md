<!-- locale: zh -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. 四席宪法要求

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：[§1](#1-purpose-role-and-scope)；[2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties)；[2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard)。
- 下游：从[§4](#4-independence-conflict-and-control-lines)到[§10](#10-relationship-to-later-processes)；[S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries)（*席位目录——流程角色原型与操作边界*）。
- 一并阅读：关于唯一允许的合并承载路径，参见[§7](#7-proportional-scaling-and-merged-hosting)。

</details>

<br>

*简言之：每项实质性约束行为都有四项工作——提出请求或采取行动、检查、保存正式记录，以及听取质疑。即使允许小型组织将获准的一对职能置于同一办公室，这些职能仍须彼此区分。*

<details>
<summary><strong><span style="color: #2563eb;">读者指南（非操作性）：四席图</span></strong></summary>

> **读者图示（非操作性）。**此图展示四个席位和一种常见的记录生命周期。它不会增加第五个实施席位，不要求每项行动前都完成审查，也不改变本节及 §§3–6 中的操作规则。

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["范围与实质性"]
        direction LR
        A["重要决定<br/><br/>或正式记录"]
        H["有感知者与 AI 守护者<br/><br/>适用相同的分离规则"]
        M["潜在伤害、依赖或影响范围<br/><br/>越大，越需要加强分离"]
        A --> M
        H --> M
    end
    X["发起席位不得核验自己的行为；<br/><br/>核验者也不得同时保管记录<br/>或听取质疑"]
    Map["章程角色图<br/><br/>为此行为分配席位"]
    subgraph Seats["四个核心席位"]
        direction TB
        I["发起席位<br/><br/>请求、提议、操作、主张<br/>或开始该行为"]
        V["核验或授权席位<br/><br/>检查证据与权限；<br/>授权、附加条件或拒绝"]
        E["记录席位<br/><br/>录入、版本管理、保存<br/>并发布正式记录"]
        C["质疑席位<br/><br/>接收并审查质疑；<br/>纠正、限制或转交"]
        I -.->|常见记录生命周期| V
        V -.->|授权| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["实施或应用<br/><br/>获授权的决定"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|记录的范围| Act
    C -.->|已确认或已纠正的结果| Act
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

席位框内的虚线箭头表示常见的记录生命周期。指向实施的箭头是追溯链接，不代表行动必须等待审查完成。

每项实质性约束行为都有四个功能上彼此区分的席位。第三章规定其规范性含义；本节规定跨流程的席位配置和不相容规则：

1. **[发起席位](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)**——请求、提议、操作、主张或以其他方式开始该行为。
2. **[核验或授权席位](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)**——依据适用标准检查证据与权限，并核验、授权、拒绝或对该行为附加条件。
3. **[记录席位](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)**——录入、管理版本、持有、保存并发布[行为记录](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)，记录核验或授权席位所作的决定。
4. **[质疑席位](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)**——接收并审查质疑，在获授权时下令纠正或限制，并转交超出其权限的问题。

这些席位同样适用于人类与 AI 守护者。如果一个系统执行某项行为、签署认可，然后又用自己的日志作为证明，它就同时占据了发起、核验和记录席位。自动化流程并不会使检查变得独立。

同一行为中禁止以下组合：

- 发起席位不得核验或授权自己的行为；
- 核验或授权席位不得兼任记录席位；
- 核验或授权席位不得兼任质疑席位；以及
- 系统操作员不得核验或授权涉及该系统的行为，机构的治理机关也不得核验或授权涉及该机构的行为。

后续章节或纳入的实施文本可以针对特定流程禁止其他配对，但不得允许本章禁止的配对。

职能上的四席底线适用于所有类别。按类别调整的问题在于，这些席位是否可以合并或由同一人持有：对于在 C 类范围内运行的机构或系统，始终建议完全分离四席；对于 B 类范围，几乎总是应当要求完全分离；对于 A 类范围，则始终必须完全分离。若范围混合或分类不确定，在记录支持采用较低要求之前，应适用最高的相关标准。
