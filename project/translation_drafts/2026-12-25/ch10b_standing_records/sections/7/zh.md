<!-- locale: zh -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. 记录保管与开启权限

<details>
<summary><strong><span style="color: #2563eb;">追溯路径</span></strong></summary>

- 上游:
  - **原则:**
    - [章 6 §3 四席宪法要求](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*本节适用于地位记录的原则层要求，不得在此缩窄*);
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **本文件:**
    - [§4.2](#42-silence-is-the-default) (*核实触发条件、通知对象*);
    - [§6.1](#61-minimum-record-contents) (*最低内容*);
    - [§6.4](#64-versioning) (*版本管理*);
    - [§4.7](#47-forum-boundary) (*论坛可开启、更新、纠正或搁置*);
  - **定义和证据:**
    - [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*记录、核实和可追溯性*);
    - [Evidence Preservation](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*证据保管链*).
- - 四要素：**问责**（每次录入有指定责任人）；**监督**（任何一方不核实自身主张）。主要目标为**繁荣**与**延续**。
- 结合阅读:
  - **系统和机构章程:**
    - [*System Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) and
    - [*Institutional Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*章程角色图指定开启授权者和保管者的已公布范围文件*);
    - [章 5 §6 章程角色图与地位记录保管](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6**（*系统和机构章程内容、审查与设立模板*）——地位记录保管栏；
  - **席位和角色图:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*章程角色图必需席位安排、职责分离*);
    - **CI-6.205 §2** (*职能分离与席位安排、机构席位安排*);
    - **CI-6.205 §3** (*权限链和委托控制*);
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — 四记录席为席位类型 1–4，含错误席位规则;
  - **调查和备用:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) and
    - **CF-15.435 §9** (*记录、转介和备用途径*) 用于移交核实认定;
    - [Subcore 15-A — §6 Lead-Default Limits](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*防止自审的备用机制*);
  - **管理责任:**
    - [CS-19.305 §10 inspectable attributable action](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*谁授权；日志非地位记录*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*停止、拒绝、记录、升级*).
- 下游: [§8](#8-handling-a-standing-record) (*保管确定后持有者如何处理记录*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*问题 3 效果可追溯至归属记录*).

</details>

<br>

*简言之，本节将 [章 6 §3 四席宪法要求](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) 的四席规则用于地位记录。请求变更、核实事实、录入和保管记录、听取质疑各为独立工作，核实部门不得录入或听取质疑（[§7.1 职责分离](#71-separation-of-duties)）。系统或机构章程通过 [章 5 §6 章程角色图与地位记录保管](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) 的章程角色图指定各席。本节说明记录特有的排除（[§7.4 禁止自行保管](#74-no-self-custody)）、运营者与利益相关者记录的区别（[§7.5 按对象区分的两类地位记录](#75-two-kinds-of-standing-record-by-subject)）、单份记录的利益冲突（[§7.6 单份地位记录的冲突保管者](#76-conflicted-custodian-on-a-single-standing-record)）、未指定席位的去向（[§7.7 系统或机构章程未指定席位时](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)）、无适用章程时的处理（[§7.8 无系统或机构章程适用时的后备途径](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)）、非正式小范围工作的适用（[§7.9 非正式和小范围记录](#79-informal-and-small-scope-records)）及各席持有者条件（[§7.10 谁可担任地位记录席位](#710-who-may-hold-a-standing-record-seat)）。[§8 地位记录的处理](#8-handling-a-standing-record) 规定保管确定后的处理。*

