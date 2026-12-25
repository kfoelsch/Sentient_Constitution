<!-- locale: zh -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 系统或机构章程未指定席位时

通常指定途径不可用时，记录去向取决于图中依次提出的三个问题。本节涉及系统或机构章程未指定席位的情形，无章程适用的情形见 [§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)。

<details>
<summary><strong><span style="color: #2563eb;">读者指南（不具操作效力）：如何阅读图示</span></strong></summary>

> 简言之，章程指定部门处理地位记录。章程未指定席位则在补正前无效，记录转备用授权者和保管者或论坛。无章程适用时依机构公布的席位安排，若也没有，转独立核实，非正式小范围工作则转依赖该记录的机构。
>
> 每条路径均至同一框。一部门核实事实，另一部门录入和保管，随后 [§8 Handling a Standing Record](#8-handling-a-standing-record) 规范处理。实线为主路径，点线为标明章节的移交。双侧线框属其他章节，最后一框从记录导出地位效果而不改写记录。图示不增加义务、席位或字段。

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2、§7.3 记录须有<br/>开启授权者<br/>和记录保管者"])
    Q1{"§7.7、§7.8<br/>系统或机构章程<br/>是否适用于记录？"}
    Q2{"§7.7<br/>全部必需席位<br/>是否具名且有人担任？"}
    Q3{"§7.8<br/>是否有公布的<br/>席位安排？"}
    G["§7.7 席位未指定或空缺<br/><br/>补正前章程无效。<br/>备用授权者核实，备用保管者保管，<br/>或 §4.7 论坛接手。<br/>记录完整交一名保管者"]
    N["§7.2、§7.3 指定持有者行动<br/><br/>章程角色图具名。<br/>§7.4 至 §7.6 排除仍适用"]
    L["§7.8 公布席位安排决定<br/><br/>核实或授权席：核实<br/>记录席：保管<br/>发起席不做两者"]
    I["§7.8 亦无公布席位安排<br/><br/>依 §7.4 独立核实，或<br/>非正式小范围记录依 §7.9 由依赖机构处理"]
    X[["第五章 §6.7<br/><br/>本文件之外<br/>缺口日志、回应窗口<br/>及保管归还"]]
    E["§8 地位记录录入并保管<br/><br/>一部门核实，另一部门录入保管。<br/>每次录入注明人员及权限。<br/>§8 规范后续处理。"]
    T[["子核心 10-F——问题 3<br/><br/>本文件之外<br/>地位效果从记录得出<br/>绝不改写记录"]]
    S --> Q1
    Q1 -->|"是"| Q2
    Q1 -->|"否"| Q3
    Q2 -->|"否"| G
    Q2 -->|"是"| N
    Q3 -->|"是"| L
    Q3 -->|"否"| I
    G -.->|"§7.7 缺口流程"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 每项效果均须<br/>可追溯至归属录入"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

该系统或机构章程下的地位记录规则详见 [Subcore 10-A §5 Unnamed Seats in a System Charter or Institutional Charter](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter)。其保障如下。

- **补正前无效。** 未指定必需记录席或独立途径的章程无效，也不得作此变更；缺口流程由 [Chapter Five §6.7 Gaps in the Map for Operator Standing Records](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) 主管。
- **不得私下补位。** 必需席位空缺且无有效替代者时，无人履行其职能。记录转备用授权者和保管者或 [§4.7 Forum Boundary](#47-forum-boundary) 下的论坛，每份记录完整交由一名保管者。
- **线内保管则移出。** 缺口通知到达论坛、登记官或备用授权者时，章程方实质控制线内部门保管的记录连同完整轨迹移至备用保管者。
- **访问不等于授权。** 被要求担任未获授席位的管理者须拒绝、记录请求和缺口、转送记录，并继续停止、记录、保全、通知和升级的职责。

