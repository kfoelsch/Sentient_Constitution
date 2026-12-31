<!-- locale: zh -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### 第 XXI 条： 根本原因分析和适应性响应

<details>
<summary><strong><span style="color: #2563eb;">痕迹</span></strong></summary>

- **证据和挑战：** **第十八条** （*审计、透明度和独立验证*）和 **第十七条A** （*可靠性和可信度基线*）——根本原因记录必须保持开放以供审计和质疑，而不会缩小这些底线。
- **生命周期和恢复：** **第十九条** （*系统生命周期、环境和可逆性*）——自动恢复不得抑制根本原因分析所需的证据，这与本文对可逆性的偏好一致。
- **CS-4.325 / CS-4.345** — **corpus_systems.md,CS-8** （*适应性可持续性和生态系统复原力*）和 CS-4.345 （*设计、测试、验证和部署*）- 实施自适应响应，而不取代此处所述的权利底线。
</details>

<details>
<summary><strong><span style="color: #2563eb;">痕迹</span></strong></summary>

- [§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 真相](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [宪法四联体](core_00.000_preamble.md#constitutional-tetrad) · [两个宪法目标](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [可逆性](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [系统捕获](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">定义·评估·合规性</span></strong></summary>

- [实质性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [系统捕获](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [反捕获](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [可审计性](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [可竞争性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">定义·评估·合规性</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*简单来说： **第二十一条** （*根本原因分析和适应性响应*）是找到真正问题并正确修复的基础。当某些东西出现故障、性能下降或持续失败时，您获得的不仅仅是新闻稿或创可贴。系统必须找出真正造成伤害的原因——包括迟到或随着时间的推移而出现的原因——尽可能解决这些原因，并留下可供其他人检查和质疑的记录。允许快速遏制；没有诚实诊断的永久修复是不可能的。*

当检测到退化、不稳定或系统性风险时，感知者和系统有权 **实践中诊断的严谨性** ——不是象征性的回应。这种严格性要求及时识别和记录主要原因和促成原因（包括直接、间接、延迟或实质性相关的累积原因）；在适当的情况下进行多元或独立评估并捕获风险；针对原因而不仅仅是针对症状的纠正措施，并在需要时进行临时遏制和监测。

这篇文章指出 **宪法楼层** 用于根本原因分析和适应性响应 [两个宪法目标](core_00.000_preamble.md#two-constitutional-aims)：

- **芊芊：** 受失败影响的人可以了解到哪里出了问题，参与与影响相称的诊断，并接受针对真正原因的纠正措施——而不是象征性的反应、推卸责任或只留下表面问题的补丁。
- **连续性：** 随着规模和依赖性加深，系统以防止复发的方式适应退化和风险——在测试和完善修正的同时保留弹性、证据和可逆性。

合法追求贯穿始终 [宪法四联体](core_00.000_preamble.md#constitutional-tetrad)，缩放至 [物质桩](core_00.000_preamble.md#material-stake)：

- **参与：** 报告失败、提供证据以及质疑与影响和依赖性相称的肤浅、捕获或不完整的诊断。
- **监督：** 通过记录的因果分析、捕获风险或利害关系需要的多元或独立评估，以及保存自动恢复不得删除的证据线索。
- **责任：** 应对者必须对仅治疗症状、抑制根本原因探究、夸大信心或在已知原因后未能采取相应的纠正措施等问题负责。
- **时效性：** 在开放诊断、临时遏制、监测和纠正工作之前，拖延会导致危害蔓延、证据质量下降或同样的失败重复发生。

诊断的严谨性必须保持可审计和可质疑的状态。它必须符合 [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) （*适应性可持续性和生态系统弹性*），并在测试和验证环境下 [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) （*设计、测试、验证和部署*）和 **第十八条A款** （*可审计性和可观察证据*）。
