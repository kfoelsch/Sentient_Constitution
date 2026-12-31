<!-- locale: zh -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 流程概览

下图追踪一个运营方，从它是否对他人具有实质性影响这一问题开始，经过公布其系统章程或机构章程，直到使章程保持准确。如果问题在解决期限内没有解决，章程流程将其送交审查，该审查由本章以外的规定涵盖。图后各节按同样的顺序解释每一步。

<details>
<summary><strong><span style="color: #2563eb;">读者指引（不具约束力）：如何阅读该图</span></strong></summary>

> 通俗地说：没有人授予系统章程或机构章程，组建也无需任何人许可。活动对他人具有实质性影响的持章程方，应公布它声称有权做什么、谁担任各个席位，其关键职位的任职者要接受核查。任职者未通过核查的，予以更换，或消除原因，持章程方继续运作。如果到解决期限结束时问题仍未解决，评议所可以审查该持章程方，从能保护他人的最轻措施开始。只有较轻的措施都失败了，才会要求持章程方缩减到L类以下，或将其解散。被解散的持章程方在对其的锁定存续期间不得重返。
>
> 实线箭头是主路径。虚线箭头是例外和移交，并标明作出规定的节。两侧为双竖线的方框属于另一章或纳入的实施文本。该图不增加任何义务、席位或字段，图上没有任何一步是授予许可。

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 你所做的事能否对他人产生实质性影响？<br/>（L类或更高类别）"}
    C["§5、§6 公布其系统章程或<br/>机构章程<br/><br/>宗旨、界限、谁依赖它、<br/>谁能修改它、谁担任各个席位"]
    H["§7 公布职位任职者说明书<br/><br/>谁担任关键职位、谁控制<br/>他们、他们如何获得回报"]
    K["§9 使其保持属实<br/><br/>按期审查<br/>公开纠正任何不符之处"]
    X[["第8章——对齐认证<br/><br/>对照实际运行检验范围<br/><br/>在本章之外"]]
    P["P类：系统章程或<br/>机构章程为自愿制定<br/><br/>公布章程不产生<br/>本章下的任何义务<br/><br/>§4 开始行动无需任何人许可"]
    D{"§7 成立审查是否通过？"}
    F["§8 任职者未通过成立审查<br/><br/>纠正问题，而非处置持章程方：<br/>更换任职者，或消除原因<br/>较短的答复期限，<br/>较长的解决期限"]
    W{"§8 解决期限是否尚未届满？"}
    R[["分章12-C——结构审查<br/><br/>只有评议所能作决定<br/>能保护他人的最轻措施<br/><br/>第12章分章"]]
    E[["分章12-C——缩减到L类以下，或解散<br/><br/>解散仅作为最后手段<br/>§7.5 锁定存续期间，被解散的<br/>持章程方不得重返<br/><br/>第12章分章"]]
    Q -->|"是"| C
    Q -->|"否"| P
    P -.->|"具有了实质性影响，或声称合规——§3"| C
    C --> H
    H --> D
    D -->|"是"| K
    D -.->|"否"| F
    F --> W
    W -.->|"是：已解决，再次核查"| D
    W -.->|"否：仍未解决——§8.7"| R
    R -.->|"较轻措施失败"| E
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
