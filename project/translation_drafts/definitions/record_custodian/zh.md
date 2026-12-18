# Def.A-S3.6 · 记录保管机构

AI 辅助翻译，尚未审阅。英文来源：`definitions/governance_architecture.md`，SHA-256 `78f73d7ee05bc71cacdc70b544bc29c433ddf04c353ee06225b3dff6ac5d7ad1`。如有差异，以英文文本为准。

<details>
<summary><strong>溯源</strong></summary>

- 下游规定：
  - [子核心 10-B §7 记录保管与开启权限](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority)（S10-B §7）；
  - [第五章 §6 章程角色图与常设记录保管](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody)（5.000 §6）；
  - **CI-6.205 §6**（*系统与机构章程内容、审查及成立模板*）；以及
  - [子核心 10-B §9.4 备用记录保管机构](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)。
- 集群组成部分：[治理架构、权力分散与权力集中](governance_architecture.md#governance-architecture-decentralization-and-concentration)。
- 请与以下定义一并阅读：
  - [记录席位](governance_architecture.md#defa-s37-record-seat)、
  - [记录开启权限](governance_architecture.md#defa-s38-record-opening-authority)、
  - [常设记录](standing.md#defa312-standing-record)、
  - [争议席位](governance_architecture.md#defa-s31-contest-seat)、
  - [实质控制线](governance_architecture.md#defa-s48-material-control-line)、
  - [章程角色图](systems_institutions_charters.md#defc-s92-charter-role-map)，以及
  - [证据保存](transparency_and_audit.md#defo13-evidence-preservation)。
- 层级：依据[序言 §3.2](../core_00.000_preamble.md#32-governance-layers)，同时适用于**宪法契约层（CCL）**和**利益相关方系统参与（SSP）**。
</details>

*简言之：记录保管机构是在权限方授权后，登记、保存和修订常设记录的机构。它保存经过核实的内容；它本身不核实，也不审理异议。它不能是正式记录所涉主体、请求人、异议人，或控制这些人或受其控制的人。*

- **定义**
  - **范围内：**
    - **涵盖：**为[常设记录](standing.md#defa312-standing-record)持有[记录席位](governance_architecture.md#defa-s37-record-seat)的机构：登记并持有每个获授权版本，控制版本管理，公布异议途径，并对正式记录的连续性负责。可通过[章程角色图](systems_institutions_charters.md#defc-s92-charter-role-map)指定，也可作为一份正式记录的替代持有人，或担任备用记录保管机构（[子核心 10-B §9.4](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)）。
    - **规则：**指定负责常设记录之记录席位的机构。
    - **不构成抗辩：**仅持有副本或担任登记员，本身不等于持有记录席位。
  - **范围外：**负责核实并授权的[记录开启权限方](governance_architecture.md#defa-s38-record-opening-authority)；争议席位；负责归档和出具收讫凭证的登记员；偶然存储或在没有正式记录控制权时持有副本。
<a id="record-custodian-a"></a>
- **测量与评估方法**
  - **主要测量：**结合使用[问责测量系列](apex_accountability_leg.md#measuring-accountability)与[监督测量系列](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family)，检验每份常设记录是否由具名且独立于记录所涉主体、请求人和异议人的机构保管，并具有完整审计轨迹。

    **主要评估：**查明每份正式记录及其每个版本由谁保管。检查保管机构是否在采取行动前已被指定，是否处于记录所涉主体、请求人及异议人的[实质控制线](governance_architecture.md#defa-s48-material-control-line)之外，是否不是同一正式记录的权限方，以及是否保留版本历史和已公布的异议途径。
  - **次要测量：**[证据保存](transparency_and_audit.md#defo13-evidence-preservation)、[归责完整性](accountability_and_redress.md#defa-s13-attribution-integrity)、[可审计性](transparency_and_audit.md#defo11-auditability)和[可争议性](accountability_and_redress.md#defa-s16-contestability)——用于衡量完整性、重建和纠正的辅助指标。

    **次要评估：**检验异议是否在收到时即被记录；发生利益冲突或空缺时，保管权转移是否附有完整轨迹；以及保管机构是否未赋予任何效力且未隐瞒任何途径。
<a id="record-custodian-c"></a>
- **必须满足的条件**
  - **主要失效：**出现以下任一情形：
    - 保管机构本身是记录所涉主体、请求人、异议人，或处于他们的实质控制线之内；
    - 它同时核实同一正式记录，或审理针对该记录的争议；
    - 它登记了任何权限方都未授权的版本。
  - **次要失效：**保管中断；异议未在收到时即登记；移交时审计轨迹丢失；保管机构以记录所涉主体配合为登记条件；或章程方通过其控制的渠道选择、任命或资助备用保管机构。
