<!-- locale: zh -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. 问题 1——发生了什么？

<details>
<summary><strong><span style="color: #2563eb;">追溯路径</span></strong></summary>

- 上游: [§3](#3-the-three-questions) (*三问框架*); [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*记录、核实及从定义到结果的可追溯性*).
- 四柱中的**参与**与**监督**（可质疑性和质疑途径）。主要目标为**繁荣**与**连续性**（可追溯记录分开保存贡献和违规认定以供后续衡量）。
- **下游：**
  - [§4.2](#42-silence-is-the-default) through [§4.7](#47-forum-boundary) (*问题 1 规则*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) through [§8](#8-handling-a-standing-record) (*事件类型、记录要求、保管和处理*);
  - [Subcore 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) through [Subcore 10-D §8 Question 2 measurement](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); and
  - [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*问题 3*).

</details>

<br>

*简言之，问题 1 确立有界且可质疑的事件叙述，在考虑评级或后果前识别对象、事件或模式、时段、核实事实及记录状态。核实帮助与违规使用独立记录，互不抹消。地位记录并非人气分数或模糊标签。*

**地位记录**是本文件针对特定对象、职能范围、记录跨度、审查状态和决定背景使用的有界记录。衡量前须确立以下事项。

- **对象与时间：**
  - 地位记录涉及谁或什么；
  - 涉及有界事件还是定义模式；
  - 相关行为及影响何时何地发生；
- **事实与状态：**
  - 哪些事实已核实、哪些仍有争议；
  - 何种证据、归属和质疑途径支持认定；以及
  - 地位记录当前审查、纠正和替换状态。

图示跟踪事件是否触发地位记录及记录随后包含的事项。后续小节规定各项规则。“否”分支从主路径向右离开。

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["事件<br/><br/>有界事件或定义的重复行为模式"])
    D{"§4.3、§4.5、§6<br/><br/>核实的触发条件？"}
    O["§7 开启记录<br/><br/>指定授权者批准。<br/>独立保管者录入。<br/>§4.2 通知对象"]
    C["§4 每份记录说明事项<br/><br/>对象、范围和时段<br/>一个有界事件或定义模式<br/>核实和争议事实<br/>证据、归属和质疑途径<br/>审查、纠正和替换状态"]
    subgraph K["§4.1 两类记录，绝不合为净分"]
        Con["§4.1 贡献地位记录<br/><br/>核实帮助<br/>10-D §4.2 在贡献轴衡量"]
        Vio["§4.1 违规地位记录<br/><br/>核实伤害，包括问责失败<br/>10-D §4.2 在违规轴衡量"]
        Con ~~~ Vio
    end
    L["§4.4 关联记录<br/><br/>同一对象可随时间有多份记录。<br/>相关记录互引但不抵减"]
    X[["子核心 10-F——问题 3<br/><br/>本文件之外<br/>后果从记录得出<br/>不改写记录"]]
    N["§4.3 非触发条件<br/><br/>指控、受欢迎程度<br/>或受保护的异议"]
    S(["§4.2 无记录为默认<br/><br/>无记录是通常状态<br/>不说明任何人的情况"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|是| O
    D -->|否| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1——每项后果<br/>须可追溯至记录"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

