<!-- locale: zh -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: caba3e9fb537b63f3aa1a1515303b2d06277f4eef777a28e48c331bea7070c66 -->
<!-- source-title: Article XIX: System Lifecycle, Environments, and Reversibility -->
<!-- source-anchor: #article-xix-system-lifecycle-environments-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

### 第十九条：系统生命周期、环境与可逆性

<details>
<summary><strong><span style="color: #2563eb;">参阅</span></strong></summary>



</details>

<details>
<summary><strong><span style="color: #2563eb;">追溯</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§7](core_02.000_values_principles.md#7-freedom-bounded-agency)
- [§12](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)
- [§15](core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth)
- [§18](core_02.050_governance_incentive_application.md#18-systemic-evaluation-requirement)
- [Article XXIII](#article-xxiii-innovation-experimentation-and-creative-freedom) · [Article XVIII](#article-xviii-audit-transparency-and-independent-verification) · [Article XVII-F](#article-xvii-f-resilience-and-self-healing-baseline) · XVII-F

</details>

<details>
<summary><strong><span style="color: #2563eb;">定义 (O · M · A · C)</span></strong></summary>

- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Materiality](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [安全（宪法约束）](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s67-safety-constitutional-constraint) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#safety-constraint-c)
- [Epistemic Integrity](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity) · [O](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-o) · [M](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [A](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-a) · [C](definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">实施（非规范性）</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [System Classification Machinery](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)

</details>

<br>

*通俗而言：**第十九条**（*系统生命周期、环境与可逆性*）是生命周期与可逆性的权利底线——对外部世界产生实质影响的系统必须分阶段构建、测试和推出，实验环境与生产环境必须真正隔离，发生故障时还必须有可行方式撤销或遏制伤害。不得仅为跳过保障措施而将系统标为“实验性”或“低影响”，同时却让它实际影响外部世界。*

本条依据[两项宪法目标](core_00.000_preamble.md#two-constitutional-aims)，规定系统生命周期、环境和可逆性的**宪法底线**：

- **繁荣：**在设计、测试、部署与变更全过程中保护有感知者——随着影响和依赖增加，继续保护安全、[认识论完整性](definitions/subcore_03.oversight_truth_and_publication.md#defo21-epistemic-integrity)与质疑权；若不采取措施伤害会持续，则提供回滚、遏制或补偿性恢复。
- **延续：**生命周期纪律跨时间和规模持续有效——环境保持隔离，升级保持记录并可审计；随着系统日益难以替代或更深地嵌入共享基础设施，可逆性不得悄然消失。

正当追求须通过[宪法四元组](core_00.000_preamble.md#constitutional-tetrad)进行，并按[实质利害关系](core_00.000_preamble.md#material-stake)的程度调整：

- **参与：**当升级、分类和部署决定实质影响受保护利益时，向利益相关方说明理由；在整个功能生命周期中，质疑途径均须保持开放。
- **监督：**通过可分离的环境、记录在案的提升与升级、渐进部署记录，以及与影响、依赖和不可逆性相称的审计轨迹。
- **问责：**系统受托人必须对错误分类风险、绕过安全环境、隐瞒外部影响，或在未采取相称预防措施时以阻断恢复的方式部署系统负责；若证实存在规避，应进行审计、地位审查并解决冲突。
- **及时性：**及时回滚、遏制并进行纠正性升级，以免延误使伤害不可逆，或令质疑与救济实际上无法获得。

对有感知者、共享基础设施或环境产生实质影响的系统，必须在有纪律的生命周期治理下进行设计、测试和部署。风险必须随影响、依赖和不可逆性相应提高。

有感知者有权获得守护责任，使其在整个功能生命周期中维护安全、认识论完整性与质疑权。

[8-G](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)

- A、B、C类。生存、关键服务或大规模协调所依赖的系统，或风险、影响广泛的系统，须遵守完整纪律。分离环境，书面规定晋级规则，分阶段发布并测试回退方式。变更须审慎。
- L类。影响有限且可在无严重损失下退出的本地系统，如社区游戏或俱乐部日程。实行轻量但真实的纪律。无需完整链条即可每日更改规则、内容、设置和代码，但须通知重要变更、允许迅速回退或修复并保护参与者的积累。
- P类。私有且受控的系统，以及低于所有领域实质性门槛的普通社区活动。维持P类时完整链条为指导。本条权利及所有宪法约束仍有约束力。XXIII规范受控或实验系统的轻量路径。 [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality)
- 类别不确定时，依不确定情况下的实质性和CS-8.305 §1，在确定前按较高类别处理。 [P-S1.8](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s18-materiality-under-uncertainty) [CS-8.305 §1](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)

类别依CS-8.305和分核心8-A确定。 [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

分核心8-A和实施文本落实这些底线，不得缩减。 [8-A](subcore_08.010_system_classification.md#subcore-8-a-system-classification)

XXIII下的P路径仅适用于无外部影响或已证明影响受控的情况。低于所有领域门槛的普通社区活动无需成为沙盒即属P类，无需通过遏制测试，但须遵守所有宪法约束。L类仅在影响局限于本地且有界、参与者可无严重损失退出时维持轻量义务。否则依8-A §8.1重新评估，必要时升级。 [P-S11](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) [8-A §8.1](subcore_08.010_system_classification.md#81-reclassification-edges) [8-A §8.1](subcore_08.010_system_classification.md#81-moving-to-a-higher-system-class)

CS-4.345 §3规定游戏及创意或娱乐系统何时可快速变更、何时须走完整路径。 [CS-4.345 §3](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-3-creative-entertainment-and-expressive-systems)
