<!-- locale: zh -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. 统一比例 LEQU 量表——贡献轴与违规轴

<details>
<summary><strong><span style="color: #2563eb;">读者指南（非规范性）——五倍递进如何运作</span></strong></summary>

> 量表以五倍递进，锚定 `s` = 7 = 一 LEQU。任一轴上，档位 `s` 的最低量级在 2 至 9 档为 `5^(s−7)` LEQU，第 1 档从零开始。采用的实施方案可公布所得数值阈值和校准示例。第 1 档包括贡献轴上经核实的宪法基线，以及违规轴上低于首个正阈值的经核实损失。没有贡献或违规本身不构成 `s` = 1 记录。
>
> **人类可读基准。** 以 80 年人类寿命为校准示例，向上读中列表示全生命等值利益、可用时间或增加的符合权利的资源与能力，向下读表示等值损失、剥夺、浪费或机会封锁。资源数量本身不计，取决于其造成或避免的宪法结果。

</details>

<details>
<summary><strong><span style="color: #2563eb;">追踪</span></strong></summary>

- 上游: [§6 档位语法与共同尺度](#6-slot-grammar-and-shared-scaling).
- 合读: [§7 用于指定轴的宪法输入](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*用直白的话说：**表2**将已核实贡献与已核实违反行为放在同一比例影响尺度上。槽位越高，综合宪法利益或损失越大。状态记录与轴仍然分开：共同尺度比较量级，不比较道德价值，也绝不允许帮助抵消伤害。*

图表展示一次分档的全过程。其工作顺序与下列清单顺序不同，清单列出各项规则。

```mermaid
flowchart TB
    subgraph PRE["三项均完成后才使用表 2"]
        direction LR
        P1["问题 1<br/><br/>确认发生了什么"]
        P2["§3–§5、§6.2 问题 2<br/><br/>测量经核实的利益或损失"]
        P3["§7 宪法来源<br/><br/>确定所需来源"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["尺度维度<br/><br/>深度、感知主体范围、脆弱性、持续时间、耐久性或不可逆性、覆盖范围和宪法关键性"]
    K["经核实的后果<br/><br/>通过尺度维度全面评估<br/>身体伤害、心理创伤、胁迫影响、自由剥夺或危险、累积伤害及其他可认定利益或损失"]
    E["适用比例原则<br/><br/>估算综合 LEQU 影响<br/>维度塑造估算，不是独立档位加分"]
    A["分配一档<br/><br/>依据表 2 从综合估算确定<br/>说明各实质维度如何影响估算及未采用维度为何不具决定性"]
    M["每次分配均须满足<br/><br/>可追溯、可审计、可质疑及适用权利底线<br/>贡献还须满足不外部化和宪法一致性"]
    D["记录行为性质<br/><br/>作为可分别追溯的描述<br/>可决定归责、审查强度、保障、救济或第十三章认定"]
    G["不得升降档位<br/><br/>仅因义务、过失、意图、隐瞒、重复、加重、胁迫、暴力、自由危险、可纠正性或偏好后果而调整<br/>不得由量级推断性质或以性质替代核实量级"]
    Q{"经核实后果是否改变综合 LEQU 影响？"}
    Y(["档位仅随估算变化而移动"])
    N(["行为性质不改变档位"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|是| Y
    Q -->|否| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```

应用**比例原则**，根据深度、感知主体范围、脆弱性、持续时间、耐久性或不可逆性、覆盖范围和宪法关键性估算综合 LEQU 影响。这些维度塑造估算，不是独立档位加分。

- **顺序与档位：**
  - 问题 1 确认事件、问题 2 测量经核实利益或损失、适用**第 3–5 节和 6.2 节**并确定**第 7 节**所需宪法来源后，使用**表 2**。
  - 从综合 LEQU 估算分配一档。
    - 说明各实质量度维度如何影响估算，以及未采用的维度为何不具决定性。
    - 每次分配均须满足：
      - 可追溯性；
      - 可审计性；
      - 可质疑性；以及
      - 适用权利底线。
    - 贡献还须满足不外部化和宪法一致性。
- **性质与后果：**
  - 将行为性质事实记录为可分别追溯的描述，绝不作为档位变化（规则见[§4.2.2 伤害如何造成及其记录方式](#422-how-the-way-a-harm-was-caused-is-recorded)）。
  - 通过实质量度维度全面评估行为或行为过程的经核实后果，包括
    - **身体与心理：**
      - 身体伤害；
      - 心理创伤；
    - **胁迫与自由：**
      - 强制效果；
      - 剥夺自由或自由受到威胁；
    - **累积与其他：**
      - 累积伤害；以及
      - 其他宪法上可识别的利益或损失。
  - 不得从影响大小推断行为性质，也不得以行为性质替代经核实的影响大小。

**表2**按顺序列出九个槽位。每行均列明槽位编号 `s`、达到该槽位的利益增量或损失量（以80年人类寿命作为校准示例），以及该槽位在两个轴上的名称。两个轴的阈值相同，但名称保持分开：Contribution Axis 槽位与 Violation Axis 槽位是不同记录，绝不相互抵消。

| `s` | 80年人类校准——增加的利益／造成的损失 | Contribution Axis | Violation Axis |
| ---: | --- | --- | --- |
| 1 | 少于约**9天** | **轻微基线贡献**——针对所评估范围，已核实满足宪法底线；任何可测量的提升仍低于 `s` = 2。 | **轻微宪法影响**——低于 `s` = 2 的已核实损失或运行损害，包括尚未证明实质伤害的正式缺陷。 |
| 2 | 约**9–47天** | **小幅基线贡献**——在此影响等级内，可靠且范围有限地超过最低底线。 | **小幅宪法影响**——在此影响等级内，经核实的有限损失。 |
| 3 | 约**47天–8个月** | **实质性正向贡献**——在此影响等级内，超越基线且可证明的利益。 | **实质性宪法影响**——在此影响等级内，经核实的重大损失。 |
| 4 | 约**8个月–3.2年** | **显著正向贡献**——更深、持久、反复发生、响应脆弱性或范围更广的已核实利益。 | **显著宪法影响**——经核实的显著宪法损失。 |
| 5 | 约**3.2–16年** | **严重尽责管理正向贡献**——持久的尽责管理、协调、维护、修复或类似的持续利益。 | **严重宪法影响**——经核实的严重宪法损失。 |
| 6 | 约**16–80年** | **重大尽责管理正向贡献**——重大且已核实、接近一个 LEQU 的利益。 | **重大宪法影响**——重大且已核实、接近一个 LEQU 的损失。 |
| 7 | 约**1–5个生命周期**（**80–400年**） | **获认可的模范者**——至少一个 LEQU、已核实且符合宪法的利益。 | **严峻宪法影响**——至少一个 LEQU 的已核实宪法损失。 |
| 8 | 约**5–25个生命周期**（**400–2,000年**） | **杰出的模范者**——实质性超过 `s` = 7 的已核实利益。 | **严重宪法影响**——实质性超过 `s` = 7 的已核实损失。 |
| 9 | 至少**25个生命周期**（**2,000年以上**） | **典范模范者**——实质性超过 `s` = 8 的已核实利益。 | **灾难性宪法影响**——实质性超过 `s` = 8 的已核实损失。 |

<details>
<summary><strong><span style="color: #2563eb;">实施互操作说明</span></strong></summary>

> 此组件包含面向实施的互操作材料，支持本文件的规范类别，不创建平行类别体系。

槽位显示的机器可读字段（`sub_tier`、`sub_tier_display`及相关显示字段）定义于[CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md)和[ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json)。实施中的四区间映射仍是互操作性辅助工具，不会给操作性**表2**增加主要区间列。

含权重的感知主体、保存状态检查点和无固定死亡期限等情形的参考方法及档位实例见[LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md)。这些演算不得替代共同阈值和**第 8 节**比例分档规则，不得为实际记录分档或决定谁计入。

采用的实施方案可公布 LEQU 估算和带键显示标签。除非通过**符合性文件**变更，这些辅助资料不得替代**第 8 节**的共同阈值和比例分档规则或第十四章的认定保障。

</details>
