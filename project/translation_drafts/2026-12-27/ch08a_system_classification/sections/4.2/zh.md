<!-- locale: zh -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 系统等级比较

*简而言之，从A类向下阅读，在满足任一检验的首个系统等级停下。若均不满足，系统属P类。然后阅读其完整检验。*

本表按维度概括检验。以以下完整检验为准： [§5 系统等级检验](#5-the-system-class-tests) 。

| 系统等级 | 风险 | 影响 | 依赖 |
|--------------|------|--------|------------|
| **A类** | 每年至少25 LEQU，或可信的 [生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) 系统可单独造成或无独立事物能及时阻止的 | 故障直接导致生存条件丧失（仅与依赖检验合并计算） | 生存相关时间内无可行替代（仅与影响检验合并计算） |
| **B类** | 每年至少5 LEQU，或对可信风险有重大贡献 [生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) 还需要另一独立故障且独立保障能及时阻止的风险 | 故障使依赖者核心功能停止，但本身不立即导致生存条件丧失（仅与依赖检验合并计算） | 为依赖者正常运作所需，但生存相关时间内仍可替代（仅与影响检验合并计算） |
| **C类** | 每年至少1 LEQU，或跨领域能力 [级联故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) | 实质影响群体或机构间协调，或对众多社区产生重大影响 | 更大群体、组织或系统中的广泛、持久且难以替代的依赖 |
| **L类** | 每年至少1/5 LEQU | 私人单位以外的重大影响，但局部且可控制 | 有实质外部依赖，但有限且可替代 |
| **P类**（三项均须成立） | 每年低于1/5 LEQU | 影响保持私人范围内，或低于所有以下界线： [领域特定重大性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | 无实质外部依赖 |

<a id="cs-local-systemic-classification-language"></a>
**本地“系统性”（分类用语）：** 在此影响等级目录中，**“系统性”**指跨领域 [级联故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) 跨依赖者的能力，并非仅指大规模或广泛影响。此用法**有别于**另外两项：

- 连续性 [系统性](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) 以及 [系统性重大性](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), 其含义涉及互动与放大；
- **A/B/C/L/P层级**争议窗口见 [第十六章 §5 及时解决、重大性层级与反拖延纪律](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), 仅字母对应。
