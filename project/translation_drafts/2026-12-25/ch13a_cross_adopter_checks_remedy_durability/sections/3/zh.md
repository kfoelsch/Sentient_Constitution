<!-- locale: zh -->
<!-- source-file-sha256: 3040c5f0ddd783ee134dfdb4412189759d9653276fd314579ca0ce9de5eb8b03 -->
<!-- canonical-section-sha256: e512a201c0d07ae3875495feecbb08a2d617b85c1941a07afb4f98d64c859d6d -->
<!-- source-title: 3. Gatekeeper Checks Across Adopters -->
<!-- source-anchor: #3-gatekeeper-checks-across-adopters -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-gatekeeper-checks-across-adopters"></a>
### 3. 跨采用者守门核查

<details>
<summary><strong><span style="color: #2563eb;">追踪</span></strong></summary>

- 上游： [第十三章§3.1 防止受限渠道效果累加](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects).
- 参照阅读： [第十三章§5.3 跨管辖连续性](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity).

</details>

<br>

*简言之，本节说明谁可跨界提问、各信任级别可获得何种答复、由谁设定及如何降低。*

本节说明[守门核查](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s112-gatekeeper-check)如何跨采用者进行、谁决定彼此的[信任级别](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s114-level-of-trust)及其所依的采用者[论坛权力分配](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s111-forum-authority-assignment)，以及信任级别绝不可做什么。

**守门核查与信任级别：**

- **查找保管人和信任：**
  - **查找保管人：** 一名采用者的守门人依[第十三章§3.1 防止受限渠道效果累加](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects)向持有该影响的采用者的记录保管人发送核查，使用该采用者[采用宪章](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i1-adoption-charter)中指定的办公室级联系人，宪章公布前则使用[采用过渡记录](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i3-adoption-transition-record)中的联系人（[第二十一章 §12.4 采用过渡记录与采用宪章](core_20.000_amendment_ratification.md#124-adoption-transition-record-and-adoption-charter)）。
  - **信任级别：** 各采用者自行决定给予每一其他采用者的信任级别，默认公开级别。各级别如下。
    - **公开级别：** 采用者阅读对方依[第十三章 §3.3 违规认定的公开公告](core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings)发布的公告，并依下述锁定底线回答锁定核查，除此之外不发送或接收其他守门核查。
    - **公告级别：** 在公开级别之上，依[CS-4.320 §9 跨辖区执行与反规避控制](corpus_systems/cs_04.320_justice_safeguards_restitution_rehabilitation.md#cs-4320-9-cross-jurisdiction-execution-and-anti-evasion-controls)承认另一采用者的决定材料，使锁定或救济得以承认和执行。
    - **查询级别：** 在公告级别之上加入守门核查。答复方按本地核查相同条件答复对方，并依第十三章§3.1反汇总要求，将每次请求记入本方对象地位记录。
    - **联合级别：** 在查询级别之上转移采用者间的地位记录，或由一名保管人保管。须事先告知有感知者、就密钥方案达成协议，并提供可逆退出途径后方可转移。
- **锁定底线与方向：**
  - <a id="lock-floor"></a>**锁定底线：** 无论信任级别如何，各采用者均须回答已公布采用宪章或过渡记录的任何采用者守门人提出的**锁定核查**。
    - 锁定核查仅询问地位锁定（包括[第十二章§4.5 特别限制](core_12.000_violation_consequences.md#45-special-locks)中的特别锁定）是否适用于提问方针对该对象的自身受控途径。
    - 答复与第十三章§3.1反汇总规则在本地提供的狭窄答复相同，仅说明锁定是否适用于该受控途径，不涉及档位、贡献或基础事件。
    - 答复方须确认提问方是已公布文件的采用者中该受控途径的守门人，依第十三章§3.1将请求记入对象地位记录，并可拒绝曾转发答复的提问方。
    - 该底线让经核实的锁定随有感知者跨界，而其背后的地位记录不随之转移。
  - **方向：** 除非双方另有约定，信任为单向。A向B答复什么取决于A对B的决定。采用者可商定共同标准，遵循共同标准者之间的级别可依该标准。
- **Limits:**
  - **任何信任级别均不可：** 扩大第十三章§3.1下守门核查的答复范围、公开私人数据、允许任何人要求对象出示地位记录，或终止有感知者向其指定一方直接披露自身记录的权利。各级别均受此限制。

**信任级别如何设定：**

- **信任级别的决定：**
  - **由谁决定：**
    - 采用者的机构论坛依采用宪章或过渡记录所列论坛权力分配作决定。该论坛须与所决定地位记录的保管席位分离。没有论坛权力分配（包括临时分配）的采用者仅给予公开级别。条目仍为临时的采用者最多给予公告级别。
    - 技术论坛领域就隐私和安全向机构论坛提供建议，包括保管实践、密钥处理和审计。建议与决定一并公布。
    - 偏离该建议的决定须满足[加强审查](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i6-heightened-scrutiny)，包括回应建议的书面理由、公布，以及由与决定机构论坛分离的采用者自身[诚信论坛](core_15.000_forum_families_escalation_timeliness_support.md#35-integrity-forums)复核。若该论坛无法独立审理，适用[第十五章§6 移交、合并与禁止自审——连续性与防俘获](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)的跨论坛防自审规则，备用路径使用同一采用者的论坛。
    - **复核留在采用者内部：** 信任级别决定及其复核均不得提交另一采用者的论坛或决定方以外的任何论坛。
  - **冲突与公布：**
    - **共享论坛：** 依[第七章 §3 机构独立性的条件](core_07.000_independent_bodies.md#3-what-makes-a-body-independent)（*扩展*）与其他采用者共享的论坛仅在公开共享协议如此规定时才算本方论坛。它绝不决定对其同时服务的采用者的信任级别。依[第十五章§6 移交、合并与禁止自审——连续性与防俘获](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)的防自审规则，决定交由决定方中不服务另一方的论坛作出。其成员适用[CF-15.410 §7 回避触发条件](corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md#cf-15410-7-recusal-triggers)的回避规定。
    - 决定、理由和建议须在采用宪章中公布。提高或降低信任级别构成有日期的新版本。
- **降低信任级别：** 采用者依据公布的理由降低级别并通知对方，理由可包括转发守门答复、拒绝审计、记录保管或密钥实践失误。机构论坛决定是否紧急并在理由中说明。紧急降低在通知时生效，其他降低在自通知起十四个日历日的**降低通知期**结束时生效。降低不终止已生效的锁定，[第十三章§5.3 跨管辖连续性](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity)仍通过论坛和法律适用。
- **决定归属：** 信任级别由决定方自行决定。另一采用者无权争议，亦无论坛受理其申请。两项检查留在决定方内部。有感知者可经该方自身论坛程序质疑决定，偏离技术建议须受上述加强审查。若质疑指决定论坛本身存在偏见、被俘获或利益冲突，则适用[第十五章§6 移交、合并与禁止自审——连续性与防俘获](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)的跨论坛防自审规则。

**密钥与退出：**

- **密钥与合并：** 联合级别以下各级，各采用者保有自己的数据体系和加密密钥（[副编4-A §4.2 保护性存储、传输与密钥保管](subcore_04.010_data_types.md#42-protective-storage-transmission-and-key-custody)，保护性存储和密钥保管）。转至联合级别是有意转移，绝非默认。
- **无关系也不能逃避：** 两采用者仅有公开级别时，经核实的锁定、救济、保障或复核义务仍依第十三章§5.3跨界约束。没有查询途径不构成忽视义务的理由。
