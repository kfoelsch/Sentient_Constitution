<a id="chapter-four-burden-of-proof-traceability-and-verification"></a>
# 第四章：举证责任、可追溯性与核验

<details>
<summary><strong><span style="color: #2563eb;">在文本库中的位置（非操作性）：文件结构与阅读规则</span></strong></summary>

> 本文件是[英语第四章](../../core_04.000_burden_traceability_verification.md)的**读者语言试点**。**不是**感知者宪法的约束性部分。**不是**第二部宪法。**不是**发送版。**钉住** `SC-Corpus-2026.08.09`。若本译文与英语原文看似不一致，以编号文件 [`core_04_burden_traceability_verification.md`](../../core_04.000_burden_traceability_verification.md) 为准。阅读顺序与版本元数据保存在 [README.md](../../README.md)。方法与用语表：[translations/zh/README.md](README.md)。
>
> **上一篇（本语种）：** [core_03_definition_integrity.md](core_03_definition_integrity.md)
>
> **下一篇（本语言）：** [core_05__definitions_home.md](core_05__definitions_home.md)
> **阅读弧线：** §1 负担分配 → §2 追溯图 → §3 可观察性 → §4 安全限度 → §5 证据标准 → §6 认证层级边界（非操作性）。
> **下游影响：**[第九章——系统对齐认证](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)；[第十一章——持续记录](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)。

</details>

<details>
<summary><strong><span style="color: #2563eb;">读者指引（非操作性）：第四章所在位置与本章保留者</span></strong></summary>

> 本章所在位置（导航）：
> - **四元地图：** 负担分配、证据、可追溯性、可观察性与核验，实施[序言](core_00_preamble.md#序言--基础要求)所确立的[宪法四元](core_00_preamble.md#constitutional-tetrad)**监督**与**问责**腿；凡具实质性要求之处，通过第 **3** 节与第 **4** 节下的实践可观察性与独立质疑实施**参与**。要求按[实质利害](core_00_preamble.md#material-stake)缩放。
> - **宪制责任归属：**举证责任分配、合规证据、定义可追溯性、可观察性及受安全约束的核验。第十一章负责持续记录和经核实的输入纪律，应与本章合读。
> - **实施主责者：** 指定实施文件中的部署、数据处理与保证机制必须与这些规则保持一致，并且凡文本库已提供更严规则逻辑之处可以更严。
> - **禁止转移规则：**本章仅规范举证责任、追溯、可观察性、安全限制和证据。本章不复述第五章定义、**第十二章**贡献或持续状态衡量，也不复述第十四章反宪制不当行为标准。经核实的不合规如何转入持续状态，由[第三章§3——不合规发现类型档案](core_03_definition_integrity.md#3-non-compliance-finding-profiles)和[第十一章——持续记录](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)规范。**第6节**说明第二至第四章与[第九章——系统对齐认证](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)的区别。

</details>

<br>

第四章是**负担分配、合规证据、定义可追溯性、可观察性，以及受安全约束的核验**的宪法主责者。

*用直白的话说：若你声称在遵守规则，就必须证明 — 并出示一条清楚、可核对的路径，从本宪法所定义者通向感知者实际能够观察到者。*

<a id="1-exclusive-enforcement-and-burden-allocation"></a>
### 1. 排他执行与负担分配

*用直白的话说：若你主张合规，就要证明它 — 通过一项五步核对。漏掉任何一步，该主张即失败。*

- **主张者负担：** 展示合规的负担落在主张合规的系统或行动者身上。
- **排他执行路径：** 本章他处所引用的全部评价标准，排他地通过本章第 **1** 节至第 **5** 节执行。
- **一体化流程链：** 第 **1** 节至第 **5** 节实施一条核验流程链；任一节失败则整体失败。

按顺序阅读。每一步建立在上一步之上；一步都不可跳过。

| 步骤 | 直白工作 | 节 |
| --- | --- | --- |
| **1——谁来证明** | 主张合规者承担举证责任 | [§1 专属执行与举证责任分配](#1-exclusive-enforcement-and-burden-allocation) |
| **2——展示映射** | 从定义到可观察行为的结构化追溯 | [§2 定义可追溯性要求](#2-definition-traceability-requirement) |
| **3——确保可核查** | 系统必须充分披露，使映射在实践中而非仅理论上可核验 | [§3 追溯性的可观察性要求](#3-observability-of-traceability-requirement) |
| **4——安全限制** | 允许真实的安全限制；不允许借口式阻碍 | [§4 受安全约束的可观察性与核验规则](#4-security-constrained-observability-and-verification-rule) |
| **5——何为证据** | 证据必须真实、完整、独立且持续 | [§5 合规证据标准](#5-compliance-evidence-standard) |

**通俗语言可及性。**[第一章§5.2——通俗语言可及性（参与和管理责任）](core_01_a_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty)适用于感知主体为行使权利、质疑决定或核验合规而使用的治理、裁决和操作材料。通俗语言**不会**改变或降低第二至第四章的要求。若通俗语言版本与此处的定义或核验规则不一致，以这些规则为准。使用术语堆砌、层层复杂化或晦涩表达来阻碍[可质疑性](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#contestability)或[第十六条：审计、透明度与独立核验](core_06_rights_part_c.md#article-xvi-audit-transparency-and-independent-verification)的访问，违反本章及**第一章§5.2 通俗语言可及性（参与和管理责任）**。

<a id="2-definition-traceability-requirement"></a>
### 2. 定义可追溯性要求
<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：[第四章，第 1 节 — 排他执行与负担分配](#1-排他执行与负担分配)；[第二章，§1 — 宗旨与角色](core_02_definition_structure.md#1-宗旨与角色)；[第二章，§2 定义完整性要求](core_02_definition_structure.md#2-定义完整性要求)；[第三章，第 1 节 — 定义完整性与反规避约束](core_03_definition_integrity.md#1-定义完整性与反规避约束)；[第三章，第 2 节 — 来自可观察系统行为的不合规](core_03_definition_integrity.md#2-来自可观察系统行为的不合规) — 实质性定义与不合规规则；**§3** 仅陈述追溯图要求，不重述那些规则。
- 下游：[第四章，第 3 节 — 可追溯性的可观察性要求](#3-可追溯性的可观察性要求)；[第四章，第 4 节 — 受安全约束的可观察性与核验规则](#4-受安全约束的可观察性与核验规则)；[第四章，第 5 节 — 合规证据标准](#5-合规证据标准)。

</details>

<br>

*用直白的话说：出示一张可核对的图，从每一项定义的各部分 — O、M、A 与 C — 通向系统实际所做者，然后才由**第 3 节**至**第 5 节**判断是否有人能够核验它、以及该证明是否成立。*

本节要求一份**结构化追溯图**。对每一项对系统行为具有实质性适用的定义 — 包括每一项具实质性要求的**第五章**定义 — 该图必须把每一部分链接到**可观察**行为与真实世界效果：

- **它是什么（O）** — 该用语关于什么
- **衡量方式（M）**——每一层适用的衡量指标
- **如何评估（A）** — 该用语必须如何被评估
- **必须成立什么（C）** — 实践中必须为真者

该追溯图还必须：
- 跨系统更新、版本变更与部署语境被**维持**；未能随时间维持追溯即不合规
- 在第二、三章所要求的运行与评估条件下被**核验**
- 以可被观察并被独立核对的用语陈述 — **第 3 节**至**第 5 节**的标准，在决定系统是否足够开放以便在安全限度下核验、以及证据是否充分时适用
- 双向的，使得：
  - 每一项定义组件（O/M/A/C）映射到可观察系统行为与效果，包括凡具实质性相关之处的直接、间接、延迟与聚合效果
  - 全部具实质性相关的系统行为必须被完整且有代表性地映射，不得省略具实质性相关的行为或条件

未能调用或正确适用任何一项具实质性要求的**第五章**定义，使相关评价、证据与合规判定全部失效。部分的、选择性的或非代表性的追溯即不合规。

<a id="3-observability-of-traceability-requirement"></a>
### 3. 可追溯性的可观察性要求
<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：原则：[第四章第3节——追溯性的可观察性要求](#3-observability-of-traceability-requirement)；[第一章第6.2节——认知披露限制](core_01_b_interaction_interpretation.md#132-epistemic-disclosure-constraints)（1.005）。
- 下游：[第四章第5节——合规证据标准](#5-compliance-evidence-standard)；**[CS-6.305](../../corpus_systems/cs_06.305_information_types_and_handling.md#cs-6305-part-a-information-types-and-handling)（*信息类型与处理*）和[CS-6.310——数据分类](../../corpus_systems/cs_06.310_data_classifications.md#cs-6310-part-b-data-classifications)**，以及**[CS-6.340](../../corpus_systems/cs_06.340_system_requirements.md#cs-6340-system-requirements)（*系统要求*）**——面向用户的能力界面、凭证及信息类型处理。
- 一并阅读：[第五章聚类定义（可预见性勤勉）](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) — 在合理可预见条件下并非实践上可达成的理论可核验性，即不合规。
- 一并阅读：[第五章聚类定义（可预见性勤勉）](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) — 由设计驱动的不透明必须对照合理可预见条件来评估，而不是对照最佳情形运行。

</details>

<strong><span style="color: #2563eb;">定义：</span></strong> [可预见性](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) · [O](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) · [M](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability-diligence-a) · [A](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability-diligence-a) · [C](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability-diligence-c)

*用直白的话说：第 2 节要求一张追溯图 — 本节要求系统暴露足够的自身，使经授权或受影响的各方能够在实践中、而不只是在理论上核对该图。不透明的架构、外部依赖与黑箱组件不能过关。*

第 2 节要求一张追溯图；本节要求系统暴露足够的自身，使该图能够在实践中被核对。

**系统必须：**
- 提供充分的**可观察性、仪表化与通路**，通向组件、数据与互动，以完整满足**第 2 节** — 面向经适当授权或受影响的各方，使用相称的方法、资源与通路条件
- 在保全发现、质疑并应对不合规之能力的时限内提供通路
- 把信息结构化，使其对核验完整且可用 — 不得通过碎片化、聚合或噪声加以遮蔽
- 把在本章评价条件下未能观察、测量或核验任何具实质性相关的 O/M/A/C 部分，当作**不合规**
- 把系统设计、架构不透明、外部依赖或第三方组件造成的限度，当作须通过修改、约束或排除来处理的**设计失败**
- 凡无法达成完整追溯之处，把受影响的定义部分以及任何依赖它们的合规主张当作**不合规**

*简而言之：第2节要求提供追溯映射——本节要求系统披露足够内容，让获授权或受影响的各方在实践中而非仅理论上核查该映射。架构不透明、依赖外部组件及黑箱组件均不构成免责理由。*
- 依赖在**合理可预见**条件下会阻止满足本要求的组件或依赖
- 把设计限度、架构不透明、外部依赖或第三方组件当作对本要求的豁免
- 施加会实质损害独立核验的成本、复杂性、拖延、通路限制或信息条件
- 在合理可预见条件下**实践**核验无法达成之处，依赖**理论**可核验性
- 要求对主张合规的系统或行动者的依赖超出严格必要者

凡核验在技术上可能但实践中无法达成之处，把合规主张当作**不合规**。

<a id="4-security-constrained-observability-and-verification-rule"></a>
### 4. 受安全约束的可观察性与核验规则
<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：原则：[第四章，第 3 节 — 可追溯性的可观察性要求](#3-可追溯性的可观察性要求)；[第一章，第 6.2 节 — 认识披露约束](core_01_b_interaction_interpretation.md#132-epistemic-disclosure-constraints)。
- 下游：[第四章，第 5 节 — 合规证据标准](#5-合规证据标准)；[corpus_systems.md](../../corpus_systems.md)，**CS-2 — 信息类型与处理**，以及 **CS-5** — 操作性密码学、凭证与信息类型处理。
- 一并阅读：[第五章聚类定义（可预见性勤勉）](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) — 在合理可预见条件下可预见地阻止核验的设计选择，不论所声称的安全理由为何，即不合规；[第五章 真理（宪法约束）](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#truth-constitutional-constraint)与[第五章 安全（约束）](../../core_05.040_band_continuity.md#safety-constitutional-constraint) — 密码学与信息类型处理不得取代第 **2**、**3** 或 **5** 节；凡环境隔离约束具有实质性之处，适用 **Articles VII-A**、**VII-B**、**XVI-A** 与 **XVII-A**。

</details>

<strong><span style="color: #2563eb;">定义：</span></strong> [可预见性](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) · [O](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability) · [M](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability-diligence-a) · [A](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability-diligence-a) · [C](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability-diligence-c)

*用直白的话说：安全可以收窄披露或审计如何发生、何时发生、向谁发生 — 它不能抹去追溯、核验并允许独立核对的义务。*

第 3 节要求可观察性。**安全、防误用与对抗性风险**可以正当化对披露、审计或核验的相称限度。那些限度**不**取消第 **2** 节与第 **3** 节中的义务。

**系统必须：**
- 适用仍能应对可预见风险 — 包括利用、绕过或系统性伤害 — 的**限制最少**限度，使用与系统影响、依赖与风险相称的方法
- 保全**最大可达成**的独立审计、核验与质疑权利
- 确保任何限度都是**具实质性必要的**、**相称的**、**范围收窄的**、**可审计的**，以及**非借口性的**；其正当化与范围必须**可独立核验**；凡可行之处必须**有时限**
- 使**独立核验**独立于主张合规的系统或行动者

**系统不得：**
- 援引安全、保密或误用风险，以回避创建、维持或独立核验具实质性相关的合规证据
- 被设计或构造为在合理可预见条件下可预见地阻断可观察性、可追溯性、可核验性或可审计性

凡一项限度阻断有意义的独立核验之处，相关合规主张为**不合规**，除非下列全部为真：
- 没有更安全的核验路径可合理达成
- 该项判定经独立正当化且可审计
- 剩余方法保全足以作出合规判定的认识完整性

密码学和信息类型处理必须符合宪法以及**[CS-6.305](../../corpus_systems/cs_06.305_information_types_and_handling.md#cs-6305-part-a-information-types-and-handling)（*信息类型与处理*）和[CS-6.310——数据分类](../../corpus_systems/cs_06.310_data_classifications.md#cs-6310-part-b-data-classifications)**；在具有实质相关性时，仍须允许依本章进行完整的合规核验。密码学和信息类型处理不得取代[真实（宪制约束）](definitions/subcore_03.oversight_truth_and_publication.md#truth-constitutional-constraint)、[安全（宪制约束）](../../core_05.040_band_continuity.md#safety-constitutional-constraint)，或**第2、3、5节**规定的义务。

<a id="5-compliance-evidence-standard"></a>
### 5. 合规证据标准
<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 上游：[第四章，第 1 节至第 4 节](#1-排他执行与负担分配)；[第二章，§1 — 宗旨与角色](core_02_definition_structure.md#1-宗旨与角色)；[第二章，§2 定义完整性要求](core_02_definition_structure.md#2-定义完整性要求)；[第二章，§3 跨定义栈的一致性](core_02_definition_structure.md#3-跨定义栈的一致性)；[第三章，第 1 节 — 定义完整性与反规避约束](core_03_definition_integrity.md#1-定义完整性与反规避约束)；[第三章，第 2 节 — 来自可观察系统行为的不合规](core_03_definition_integrity.md#2-来自可观察系统行为的不合规)；[第三章，§2.6 不确定性完整性与不利用约束](core_03_definition_integrity.md#26-不确定性完整性与不利用约束) — 实质性定义与不合规规则；**§4** 仅陈述证据层要求，不重述那些规则。
- 下游：[第十一章——持续记录](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)（11.000）。
- [第一章§13——宪制冲突解决程序](core_01_b_interaction_interpretation.md#13-constitutional-collision-resolution-process)（1.005 §13）；

</details>

<br>

*用直白的话说：证明必须是真实的 — 绑在追溯图上，在实际条件下被核对，凡可能之处保持独立，完整，并随时间维持。精挑细选的快照、仅替代指标的声明，以及自利证明，都不算数。*

第 **2** 节至第 **4** 节设定追溯、可观察性与安全限度；本节陈述证据必须展示什么，以在**第 1 节**下满足该负担。该标准按[实质利害](core_00_preamble.md#material-stake)缩放 — 系统影响、依赖与风险。

**证据必须：**
- 在所要求的评估范围与条件下展示对**第二、三章**的合规，包括**第 2 节**下的合规追溯制品与**第 3 节**下的可观察性
- 在代表实际系统行为、运行与影响的条件下被生成与评估
- 是**可观察的**、**可核验的**、相对所要求范围**完整的**、跨时间**持续的**，并且严格性**充分**、与系统影响、依赖与风险相称，以经受独立审计与对抗性检验
- 凡可合理达成之处使用**独立核验**；缺失必须在相称性约束下被正当化
- 遵守**第 4 节**对证据生成、披露与核验的约束，包括凡适用之处的密码学与信息类型处理
- 若同一评估中宪制价值或约束发生冲突，应遵循[第一章§13——宪制冲突解决程序](core_01_b_interaction_interpretation.md#13-constitutional-collision-resolution-process)
- 对合规、分类或治理具有实质性的**经验**、**预测**或**因果**主张，凡相称之处反映**科学完整性** — 可检验或可审查的方法，已记录的假定与限度，凡它们影响决定之处不压制空结果或失败复现，以及结论可随新证据而修订

**下列各项未满足第 1 节下的举证责任：**
- 未能满足[第二章，§2.1 核心完整性条件](core_02_definition_structure.md#21-核心完整性条件)下任何一项所要求的定义或组件，或[第三章，第 2 节 — 来自可观察系统行为的不合规](core_03_definition_integrity.md#2-来自可观察系统行为的不合规)下的不合规 — 使本章下全部依赖它们的合规主张失效
- 未能提供本章下已存在或被要求的所要求证据
- 仅替代指标的、自我声明的、部分的或选择性范围的证明，若被当作该系统的合规展示，会在[第三章，第 2 节](core_03_definition_integrity.md#2-来自可观察系统行为的不合规)下构成不合规
- 不足以满足上文**证据必须**要求的证据

凡不确定性使具实质性相关的定义组件无法被确定地展示合规之处，适用[第三章，§2.6 不确定性完整性与不利用约束](core_03_definition_integrity.md#26-不确定性完整性与不利用约束)。凡举证责任未被满足之处，默认处于**不合规**状态。

<a id="6-relationship-to-system-alignment-certification"></a>
### 6. 与系统对齐认证的关系
<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- 下游：[第九章——系统对齐认证](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)（9.000）；[第十一章——持续记录](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)（11.000）。
- 合读：[第九章§7——认证结果](core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes)（9.005 §7）——第二至第四章下经核实的不合规，无论此前是否认证，均可导致重新开启认证或认证失败。
- 一并阅读：[第九章 §7 — 认证结果](../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes) — 第二至四章下的经核实不合规可以重开或击败认证，不论先前认证如何。

</details>

<br>

*用直白的话说：第二至四章设定每一项合规主张必须满足的规则 — 定义意味着什么、行为何时未满足它们，以及证明必须如何出示。第九章是一条分开的、评议所监督的认证过程，在系统需要正式对齐认证时使用那些规则。现行认证不是绕过第二至四章的通行证。*

本节为**非操作性**。它仅陈述一条**层级边界**。

**第二、三、四章**提供常设的定义与核验底层：
- **[第二章](core_02_definition_structure.md#第二章定义结构与组件要求)** — 定义如何被建造并保持内部一致（O/M/A/C）
- **[第三章](core_03_definition_integrity.md#第三章定义完整性规避与不合规)** — 定义如何适用于真实行为，包括不合规与规避
- **[第四章](core_04_burden_traceability_verification.md#第四章举证责任可追溯性与核验)**（第 **1** 节至第 **5** 节） — 举证责任、追溯图、可观察性、安全限度与证据标准

这些凡评价合规时即适用 — 不论有无认证。

**[第九章——系统对齐认证](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)**在相关情况下提供受论坛监督的**认证程序**：全系统评估领域、系统和机构认证记录职责、认证结果、认证周期、可质疑链条，以及通往第十一章的经核实输入桥梁。第九章**适用**第二至第四章；并不复述这些章节。

读者不得把以下各项当作：
- 以**系统或机构认证记录**替代第二至第四章规定的持续合规
- **第九章**认证、有条件认证或再认证降低本章中的证明、追溯或证据标准
- **第二至四章**因为一系统先前已被认证而成为可选项 — 那些章下的经核实不合规可以在第九章下重开或击败认证

---

**上一文件（本语种）：** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**下一文件（本语言）：** [core_05__definitions_home.md](core_05__definitions_home.md)

**有约束力的原文：** [core_04_burden_traceability_verification.md](../../core_04.000_burden_traceability_verification.md)
