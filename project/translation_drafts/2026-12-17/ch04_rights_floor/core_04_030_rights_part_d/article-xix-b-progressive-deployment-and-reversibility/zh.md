<!-- locale: zh -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

<details>
<summary><strong>Trace</strong></summary>
- Upstream: Principles: Chapter Two [§4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint), [§12.1 Core Tradeoff Principles](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), and [Subcore 8-B §4 Whole-System Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) through [Subcore 8-B §6 Rights-Floor and Domain Evaluations](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>
<details><summary><strong>Definitions (O · M · A · C)</strong></summary>
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Proportionality](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

#### 第十九-B条：渐进式部署与可逆性

*简而言之：重要系统必须分阶段发布变更、记录每一步并保留撤销途径。小型本地系统可以频繁整体变更，但须告知参与者、能迅速撤销有害变更，且不得让参与者在毫无预警时失去已积累的成果。若无法完全撤销，必须制定遏制损害或补偿的计划。*

对于 **A 类、B 类和 C 类**系统，凡扩大系统影响或使更多事项依赖该系统的变更，都必须按有记录的阶段推进。每一步都须说明理由并记录，遵循 **[CS-4.345 — System lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**，并在可行时包含回滚及遏制变更的方法。

- **频繁变更（L 类）：** L 类系统可以频繁发布变更，甚至每天发布，但须满足：在生效时或之前告知受重大影响的参与者；有害变更能迅速撤销或修复；不得在未通知且不给申诉途径的情况下剥夺参与者已获得或积累的进度、地位、贵重物品或声誉；若变更使影响超出既定范围，或造成难以退出的依赖，须依据 **CS-8.305** 和 **Subcore 8-A** 重新评估类别。在评估完成前，适用较高类别的规则。
- **撤销方式（所有类别）：** 系统须按潜在损害程度提供撤销、遏制以及在无法完全回滚时恢复或补偿的途径。对 L 类系统，保留先前版本或可恢复的备份通常足够。
- **发布可能令修复无法进行时（所有类别）：** 若发布可能造成[不可逆伤害](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm)，或永久阻止恢复权利底线或其他宪法要求，必须先采取更严格的发布前预防措施：证明必要性、说明为何没有可逆方案可行、列明遏制风险的保障，并在发布前向受影响利益相关方披露书面理由，依据[第二章 §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)及第三章的[可逆性](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility)。
