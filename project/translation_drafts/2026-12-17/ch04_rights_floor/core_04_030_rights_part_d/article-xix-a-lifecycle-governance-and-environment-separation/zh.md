<!-- locale: zh -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XIX-A：系统生命周期治理与环境隔离
<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>
- 上游：第二章原则中的[§4 安全](core_02.000_values_principles.md#4-safety-harm-constraint)、[子核心 8-B §4 全系统认证评估](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)（S8-B §4），通过[子核心 8-B §6 权利底线与领域评估](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)，以及[第二章 §20 综合应用](core_02.050_governance_incentive_application.md#20-integrated-application)（2.050 §20）。
</details>
<details>
<summary><strong><span style="color: #2563eb;">定义（O · M · A · C）</span></strong></summary>
- [按分类等级实施治理](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [问责](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>
<br>
*简而言之：系统越重要，正在开发、测试和实际使用的版本就越必须严格分开。对最重要的系统，这意味着完整的独立环境链。对小型本地系统，则要有足够隔离，防止错误变更破坏参与者在系统中的内容。无论哪种情况，都不得利用实时版本之外运行的内容绕过实时版本的保护措施。*
本条规定环境完整性的底线：
- **Class A、Class B 和 Class C 系统——完全隔离：** 按**[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)（*系统分类机制*）和[子核心 8-A——系统分类](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**分类的系统必须在独立环境中运行，例如开发、测试、预发布、实时使用（“生产”）以及适当时的试点环境。必须有书面规则规定变更如何从一个环境进入下一个环境；环境之间必须真正隔离；并设置控制，确保实时环境外运行的任何内容都不能绕过实时环境的保护措施。
- **Class L 系统——相称隔离：** Class L 系统不需要完整的独立环境链。运营者可以在原处构建、测试和更改系统，包括频繁更改规则、内容、设置和代码。但必须在变更上线前或上线时进行充分检查，以发现可合理预见的参与者伤害；保护参与者的数据、身份和其在系统中持有的任何有价值内容，避免错误或实验性变更造成损害，例如保留可恢复的备份；并且不得用测试或实验版本绕过适用于实时系统的保护措施。
- **Class P 系统：** 有效的 Class P 系统在保持受控期间遵循 **Article XXIII**（*创新、实验与创作自由*）。
