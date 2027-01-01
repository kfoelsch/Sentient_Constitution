<!-- locale: zh -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. 保留类别与实体备份


*简言之，场所案件记录的每个条目在创建时标为例行或非例行。事项结案时，每个非例行条目均须有与场所系统分离的离线实体备份，最关键条目须跨区域保存。*

系统在每个场所案件记录条目创建时，依**CF-15.465 §4**（*必填字段*）的**保留类别**字段标注类别。依[第二章 §15.5 自动化](core_02.040_stewardship_capacity_principles.md#155-automation)由规则确定类别，官员不得自行选择。类别只可提高，不得降低，每次变化均须记录。

**例行。** 条目丢失不会改变任何人的权利、救济或质疑或审计能力，且场所可从其他保留条目完整重建时，方属例行。例包括收讫确认、排期与提醒通知、状态提醒及重复分流日志。

**非例行。** 其余条目均为非例行，存疑时按非例行处理。无论等级，以下均为非例行：

 - 终结案件或影响其实质判断的决定、命令或附理由记录；
 - 启动或更正[资格记录](definitions/subcore_03.accountability_standing.md#defa312-standing-record)，或确认、更正、撤销系统或机构认证记录的案件；
 - 对当事方以外具有约束力或先例效力的场所案件记录条目，例如待裁决问题、宪法判定、协调裁决或全类别或结构性救济；
- 紧急、临时、暂停或限制令，以及涉及自由、安全或不可逆损失的任何事项，包括生存风险和生态恢复能力；
- 受限证据案件及涉及受保护感知主体的场所案件记录条目；
 - 完整性事项，包括俘获、回避失败、备用分流、场所家族俘获、连续性启动及能力失效；
 - 感知地位裁决记录；
 - 依**CF-15.465 §7**（*公布、保留与核对*）在降级运行期间以纸张或离线方式制作的记录；以及
 - 在质疑、上诉或二次审查仍待处理时记录先前处置或结案的条目；仅在最终处置且无待审查事项时，案件才为实体备份目的而结案。

**实体备份。** 指与场所自身系统分开离线保存的耐久副本，采用纸张或一次写入的离线介质，使俘获、停机或勒索软件无法触及。
 - **时间：** 在无待审查事项的最终处置结案时，系统为每个非例行案件记录条目制作一份实体备份，无须另行申请。案件重开后新增的条目在下次结案时备份。
 - **提前备份：** 如场所数字系统受损，或在结案前依**CF-15.450**（*场所连续性*）启动连续性措施，须立即备份迄今所有非例行条目。
 - **关联数字副本：** 每份实体备份均带有将其与数字条目关联的哈希值，并在**CF-15.450 §10**（*演练与测试*）规定的演练中测试恢复。
 - **存放位置：** 公开部分送往[宪制图书馆](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library)，受限部分送往[宪制档案馆](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive)，依[第5节宪制图书馆与宪制档案馆](#5-constitutional-library-and-constitutional-archive)规定执行。
 - **移交时：** 依**CF-15.415 §12**（*移交程序*）移交时，保留类别随场所案件记录转移，案件仅在最后的主办场所结案一次。

**必要记录。** 以下为[必要记录](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record)，缺少这些记录便无法重建宪制秩序。

 - 宪法判定与一般法理，包括确立法理的协调裁决及**宪制**场所决定的待裁决问题；
 - 确认、更正或撤销系统或机构认证记录的场所决定；
 - 感知地位裁决记录及生存风险裁决；
 - 俘获、连续性启动、恢复与核对记录；
 - 宪法图书馆与宪法档案馆的登记簿和索引，包括将各实体备份关联至数字条目的哈希值；
 - 每份[宪制冲突记录](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record)及其必需元素与链接，并保留适用的访问限制；
 - 采纳链中的采纳记录及[第二十三章第3.2节保管链](core_22.000_incorporation.md#32-custody-chain)要求的保管记录；
 - 贡献轴或违规轴上第5位及以上的每份[资格记录](definitions/subcore_03.accountability_standing.md#defa312-standing-record)，其实体备份依[子核心10-B第8.5节实体备份与认证副本](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies)执行；以及
 - 公共披露办公室依[子核心7-I第7.2节主要影响者记录](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record)保存的每份主要影响者记录；以及
 - 依[第二十六-D条](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers)（*特别权力行为记录*）要求的每份特别权力行为记录，并保留适用的保密与访问限制。

必要记录的实体备份至少存放在不同地区的三个独立地点，由不同保管人保管，使任何一次灾难、扣押、法律命令或俘获都无法触及全部副本。有多个采纳者时，鼓励彼此交换密封副本以增加存量，每次交换均保留原件的访问限制。
