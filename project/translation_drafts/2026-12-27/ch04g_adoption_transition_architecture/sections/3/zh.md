<!-- locale: zh -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. 概述：五项工作与阶段关口循环

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：[第XXXIII条](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining)（*采纳转型治理、连续性与基准重设*）和[第XXV-E条](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation)（*获承认的有感知主体与非领土参与*）。
- 参照阅读：[采纳转型关口](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate)。

</details>

<br>

*简言之，每次采纳转型从首日起履行约束义务并测量基准，按采纳方实际情况并行开展五项工作，通过经验证的阶段关口检查进展，关口停滞时使用合法退出路径，并在采纳章程接管时结束。*

箭头表示各项工作的依赖关系。它们不表示一项工作完成后下一项才开始，五项工作均并行开展。圆圈 A 标出退出路径返回**工作1**（*绘制既有格局*）的位置。

```mermaid
flowchart TB
    A2((A))
    Start(["第1天：采纳文件生效<br/><br/>约束义务生效，开启采纳转型记录并进行起始测量"])

    P1["§4 工作1：绘制既有格局<br/><br/>盘点现有机构、系统、权力中心、缺口和外部接口"]
    P2["§5 工作2：将资质对应并衔接至宪法职务<br/><br/>以临时许可、衔接和非旧制路径将旧资质对应宪法职务"]
    P3["§6 工作3：建设宪法公共机构<br/><br/>设立第七章支撑机构、论坛、监督、审计与救济"]
    P5["§8 工作5：从首日起使新机构和系统一致<br/><br/>从第1天起使所有新机构、系统和实质扩展符合要求"]
    P4["§7 工作4：迁移旧机构和系统<br/><br/>重新制定章程并按优先顺序迁移，不留空档，对无法整改的资产实施补救"]

    Culture["§9 能力、人员与公民准备<br/><br/>管理者培训、公众素养及质疑和报告惯例"]
    Gate{"§10 经验证关口与执行准备检查"}
    Offramp["第XXXIII-F条：退出路径或基准重设<br/><br/>修复验证，调整日期或负责人（绝不降低底线或改变起始测量）"]
    End(["常态运行：公布采纳章程<br/><br/>临时权力失效，采纳转型记录归档"])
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
    Gate -- "停滞或失败" --> Offramp
    Gate -- "标准满足" --> End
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

**依采纳方类型调整：**五项工作没有一律适用的顺序，其权重取决于采纳方的起始现实。

- **虚拟优先和非领土采纳方**（[第XXV-E条](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation)（*获承认的有感知主体与非领土参与*））：通常只有少量旧公共机构需要迁移，因此：
- **工作2**（*将资质对应并衔接至宪法职务*）、**工作3**（*建设宪法公共机构*）和**工作5**（*从首日起使新机构和系统一致*）承担主要工作；以及
- **工作1**（*绘制既有格局*）着重绘制与尚未采纳的外部辖区之间的接口和摩擦点。
- **领土型采纳方：**现有裁判机关、机构、公用事业和旧基础设施须在不中断生存必需服务的情况下迁移，因此：
- **工作1**（*绘制既有格局*）和**工作4**（*迁移旧机构和系统*）承担大量工作；以及
- **工作2**（*将资质对应并衔接至宪法职务*）、**工作3**（*建设宪法公共机构*）和**工作5**（*从首日起使新机构和系统一致*）与之并行。
- **联邦及部分采纳方：**成员政体共享部分工作，其余自行开展：
- **成员政体间协调：****工作2**（*将资质对应并衔接至宪法职务*）的共同资质标准及**工作3**（*建设宪法公共机构*）的共同公共机构；以及
- **各成员自行开展：**依**工作1**（*绘制既有格局*）和**工作4**（*迁移旧机构和系统*）进行各自的迁移。
