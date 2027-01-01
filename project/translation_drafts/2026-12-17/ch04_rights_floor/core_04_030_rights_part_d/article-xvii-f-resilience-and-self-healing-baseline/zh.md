<!-- locale: zh -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 第十七条 F 款：韧性与自我修复基线

<details>
<summary><strong><span style="color: #2563eb;">追溯</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">定义 (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">实施（非规范性）</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*通俗而言：发生问题时，系统必须发现问题、阻止损害扩散并完成恢复。但绝不能借“自我修复”之名掩盖故障、悄然剥夺任何人的权利，或跳过查明故障原因的步骤。若系统不能确定修复会成功，就应安全停机，而非猜测。*

本款规定从故障检测到根因处理完毕的恢复基线：

- **本款要求：**本款涵盖的每个系统都必须能够从故障中恢复。系统影响越大、他人对其依赖越强、风险越高，其恢复能力就必须越强。这符合**II**中的[**§10 韧性与自我修复设计**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)及**III**中的[**自我修复**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing)。
- **及时发现问题：**系统必须及时且清楚地发现故障、性能下降、局部崩溃和违反宪法限制的情形，以符合**第十八条 A 款**（*可审计性与可观察证据*）规定的记录保存标准（[可审计性](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)）。这不仅适用于正常运行，也适用于恢复流程本身。
- **遏制损害：**恢复措施必须限制故障扩散范围。恢复期间，系统不得：
  - 将故障传播到其他部分或其他系统（参见[级联故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure)）；
  - 更改其宣告为故障并正在修复之区域**之外**、属于有感知者、运营者或其他系统的存储数据、凭证、义务或设置；
    - 唯一例外是：更改依据**第十八条 A 款**（*可审计性与可观察证据*）（[可审计性](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)）予以记录，且可追溯至作出更改者；并且在他人受到实质影响时，须提供适度通知、征得许可或安排可供其质疑的交接，同时符合**IV**；
  - 扩张自身权限——包括其许可、访问权或可采取行动的范围——使其超过故障发生前的权限。
- **不确定时安全失效：**若无法确定自动修复能否奏效，系统必须安全停机、隔离问题（隔离封锁），或有序移交控制权，而不能试图进行纯属猜测的修复。在其他条件相同的情况下，应选择最容易撤销的方案，遵循**第二十一条 B 款**（*可审计性、质疑与可逆性优先原则*）所述的[可逆性](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility)优先原则。
- **不得掩盖：**不得通过自动恢复隐瞒、抹除或延迟获取查明故障原因所需的证据；**第二十一条**（*根因分析与适应性响应*）对此有规定。
  - 每项恢复措施、每次恢复尝试，以及每次被暂缓或阻止的恢复尝试，都必须依据**第十八条 A 款**（*可审计性与可观察证据*）予以记录；每项均可受质疑（参见[可争议性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)）。
- **降级模式下仍须保护权利：**系统以降级或备用模式运行时，仍必须保护**IV**的权利底线。若做不到，必须公开升级处理问题，而不能悄然削减这些保护。
  - 以“自我修复”为名悄然削弱权利底线保护，违反本宪章。此类情形受**第十七条 C 款**（*禁止虚假信任与误导性依赖*）（禁止虚假信任）及**第三十三条**（*过渡治理、连续性与重新设定基线*）（过渡治理）管辖。
- **自主行动系统的限制：**高自主性系统自行修复时，适用**第十七条 E 款**（*高自主性系统与工具中介流程完整性*）。
  - 绝不能利用恢复权规避任何人的质疑权（参见[可争议性](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)）、依据**第十七条 A 款**（*可靠性与可信赖性基线*）提出的质疑，或依据**第十八条**（*审计、透明度与独立核验*）进行的独立核查。
- **权宜之计不是修复：**如果自动恢复使系统重新运行，但已知缺陷仍然存在，则系统状态只是暂定的，并非最终状态。系统必须继续承担：
  - 依据**第二十一条**（*根因分析与适应性响应*）查明根因的持续义务；
  - 依据**第十八条 A 款**（*可审计性与可观察证据*）公开披露预计修复缺陷的时间表。
- **不得无限拖延：**降低运营者工作负担（参见[可避免负担](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden)及[II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)）不得成为无限期推迟修复实质影响安全或权利底线之缺陷的理由。
