<!-- locale: zh -->
<!-- source-file-sha256: 6cb8f8dddc6ac7e990564b14b443487af3d736dd69a61c1f05da45344415d567 -->
<!-- canonical-section-sha256: 529111712a0d4f2a17102e13468d5b4f411f91459ba86d977ca87571399945aa -->
<!-- source-title: 2. Why Institutional Alignment Certification Exists -->
<!-- source-anchor: #2-why-institutional-alignment-certification-exists -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="2-why-institutional-alignment-certification-exists"></a>

### 2. 机构对齐认证存在的原因

<details>
<summary><strong><span style="color: #2563eb;">追溯</span></strong></summary>

- 上游: [Subcore 8-B §2 Why System Alignment Certification Exists](subcore_08.020_system_alignment_certification_evaluation.md#2-why-system-alignment-certification-exists); [Chapter Five §3 When System and Institutional Charters Are Required](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- 结合阅读: **Article XIII-B** (*机构设立与业务创设*); [Subcore 9-D §4.1 Go-Live for an Institution](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#41-go-live-for-an-institution).

</details>

<br>

机构对齐认证和系统对齐认证是通过链接相连的两种认证。二者是**通过链接组合**，并非包含。图中箭头从系统认证记录指向引用它的各机构认证记录。不属于任何机构的系统没有箭头，也不需要箭头。不运营系统的机构只有机构认证记录。

```mermaid
%%{init: {"flowchart": {"rankSpacing": 50, "nodeSpacing": 40, "padding": 12}}}%%
flowchart TB
    S1["子核心8-B（本文件之外）<br/>系统认证记录<br/>系统 1<br/><br/>系统所有，链接引用，绝不复制"]
    S2["子核心8-B（本文件之外）<br/>系统认证记录<br/>系统 2<br/><br/>系统所有，链接引用，绝不复制"]
    I1["子核心9-F §3<br/>&nbsp;&nbsp;机构认证记录&nbsp;&nbsp;<br/>机构 A<br/><br/>以链接和版本引用系统1和2，仅增加机构负责事项"]
    I2["子核心9-F §3<br/>&nbsp;&nbsp;机构认证记录&nbsp;&nbsp;<br/>机构 B<br/><br/>以同一链接引用系统2，不复制或重新决定"]
    S1 -.-> I1
    S2 -.-> I1
    S2 -.-> I2
    style S1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style S2 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I1 fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I2 fill:#1e293b,stroke:#2563eb,color:#ffffff
```

通过链接组合有两个方面，首先是机构方面。

机构方面：

- **机构认证记录引用系统记录，不重复评估：** 它以链接引用系统认证记录并注明版本。本文件不重新评估系统、不重新决定其类别，也不改变其结果、地位或认证条件。
- **机构认证不能提升System认证：**未获认证的System仍然未获认证，无论机构状态如何。持有认证的System也不会因机构的认定而获得额外保护。
- **机构事实只认定一次：**当[Subcore 8-B §4.1 Governance, Incentive, and Contestability Discipline](subcore_08.020_system_alignment_certification_evaluation.md#41-governance-incentive-and-contestability-discipline)询问运营方的治理与激励时，若运营方有当前有效的Institutional Certification Record，可通过链接提供这些事实。System的评议所仍须决定这些事实对该System是否充分。若未在System Certification Record中说明理由，不得对同一机构事实作出不同认定。

System方面：

- **系统认证记录属于系统：** 它是依[Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)编制的系统自身认证记录。
- **多个机构可引用同一系统认证记录：** 依[Chapter Five §3 When System and Institutional Charters Are Required](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required)，一个系统可由多个机构运营、管理或重大控制。各机构引用同一系统认证记录。
- **系统不必隶属机构：** 单个感知者不是机构，因此系统可能没有所属机构。无机构的系统仅依[Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)认证，无须本文件。隶属机构的系统也以相同方式认证。本文件为机构增加单独记录，并非系统认证的一步。

**依据：**

- 序言：
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad)：本文件承担的支柱
    - [Participation](definitions/subcore_03.apex_participation_leg.md#participation)：受机构影响者可以在机构评估中提出关切；
    - [Accountability](definitions/subcore_03.apex_accountability_leg.md#accountability)：根据机构实际决定的事项和持有的权力对其进行评估；
    - [Oversight](definitions/subcore_03.apex_oversight_leg.md#oversight)：类别越高，审查越独立；
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims)：本文件服务的两个目标
    - [Flourishing](core_00.000_preamble.md#flourishing)：只有其决定服务于受影响感知主体的机构才获得认证；
    - [Continuity](core_00.000_preamble.md#continuity)：评估在弱点威胁共享系统之前发现它们；
- 第二章原则：
  - [§7.2 Assembly, Collective Organization, and Institutional Formation](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation)；
  - [§17.1 Governance as Authorized Structure](core_02.050_governance_incentive_application.md#171-governance-as-authorized-structure)；
  - [§19.1.4 Role-Depth and Material-Responsibility Pathways](core_02.050_governance_incentive_application.md#1914-role-depth-and-material-responsibility-pathways)；
  - [§19.6 Keeping Responsibility When Ownership or Structure Changes](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes)；
- 第四章条款：
  - [Article XIII-B](core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation)（*机构成立与企业创建*）；
  - [Article XIII-C](core_04.020_rights_part_c.md#article-xiii-c-recertification-for-new-material-authority)（*新增重大权限的再认证*）；
  - [Article XV-A](core_04.020_rights_part_c.md#article-xv-a-non-capture-structure)（*防俘获结构*）；
  - [Article XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification)（*审计、透明度与独立核验*）。

