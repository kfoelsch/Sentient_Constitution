<!-- locale: zh -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 流程一览

图示跟随一个运营方从“其行为是否对他人产生实质影响”的问题开始，经过发布系统章程或机构章程，直到持续保持其准确性。如果问题未在解决期限内纠正，章程流程会将其转交本章以外规定的审查。后续各节按相同顺序解释每个步骤。

<details>
<summary><strong><span style="color: #2563eb;">读者指南（非操作性）：如何阅读图示</span></strong></summary>

> 通俗地说：没有人授予系统章程或机构章程，也没有人需要许可才能成立组织。活动对他人有实质影响的章程方应公开其声称拥有的权限及各席位持有人，并对其关键职务持有者进行检查。未通过检查的持有者应被替换，或应纠正造成问题的原因；章程方随后继续运营。若解决期限结束时仍未纠正，论坛可审查章程方，并从保护他人所需的最轻措施开始。只有较轻措施失效后，才考虑将章程方缩减至 L 类以下或予以解散。被解散的章程方在相关锁持续期间不得重返。
>
> 实线箭头表示主流程。虚线箭头表示例外和移交，并标明对应条款。两侧带双竖线的方框属于其他章节或已纳入的实施文本。图示不增加义务、席位或字段；其中任何步骤都不是许可授予。

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 你的活动是否可能对他人造成实质影响？<br/>（L 类或以上）"}
    C["§5、§6 发布系统章程或<br/>机构章程<br/><br/>目的、边界、依赖方、修订方、<br/>每个席位的持有人"]
    H["§7 发布职务持有人声明<br/><br/>关键职务持有人、控制方、<br/>以及其获得的报酬"]
    K["§9 保持其准确<br/><br/>按期审查<br/>公开纠正不一致"]
    X[["第八章 — 对齐认证<br/><br/>将范围与实际运作核对<br/><br/>本章之外"]]
    P["P 类：系统章程或机构章程<br/>为自愿发布<br/><br/>发布不产生本章义务<br/><br/>§4 无须许可即可开始"]
    D{"§7 是否通过成立审查？"}
    F["§8 持有者未通过成立审查<br/><br/>纠正问题，而非章程方：<br/>替换持有者或纠正原因<br/>较短答复期限、<br/>较长解决期限"]
    W{"§8 解决期限是否仍未届满？"}
    R[["子核心 12-C — 结构审查<br/><br/>仅论坛决定<br/>保护他人的最轻步骤<br/><br/>第十二章子核心"]]
    E[["子核心 12-C — 缩至 L 类以下或解散<br/><br/>解散为最后手段<br/>§8.5 锁定有效期间已解散方不得返回<br/><br/>第十二章子核心"]]
    Q -->|"是"| C
    Q -->|"否"| P
    P -.->|"变得具有实质影响，或声称合规 — §3"| C
    C --> H
    H --> D
    D -->|"是"| K
    D -.->|"否"| F
    F --> W
    W -.->|"是：已解决，重新检查"| D
    W -.->|"否：仍未解决 — §8.7"| R
    R -.->|"较轻措施失效"| E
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
