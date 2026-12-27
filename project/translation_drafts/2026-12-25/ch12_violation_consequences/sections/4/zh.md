<!-- locale: zh -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. 限制的设计与执行

*简言之，依[§3.2 预防——一般持续限制](#32-prevention--general-standing-locks)确定需要限制后，本节规定如何设计和执行，包括明确限制、校准、保持可见和可审查、必须适用的特别限制，以及改变范围或程序的特别违规规则。它不重开第十章（地位评估）的衡量，也不允许以贡献抵销限制。*

按以下顺序设计限制。

- **明确限制：**
  - 说明限制所附的对象（[§4.1 定义与附属事项](#41-definition-and-attachment)）。
  - 范围不得超出风险所需（[§4.2 相称性与校准](#42-proportionality-and-calibration)）。
  - 公开条款并保留审查路径（[§4.3 记录可见性与升级处理](#43-record-visibility-and-escalation)）。
- **适用特别规则：**
  - 适用决定附加方式的特别违规规则（[§4.4 特别违规规则](#44-special-violation-rules)）。
  - 使用相同附属字段施加强制性特别限制（[§4.5 特别限制](#45-special-locks)）。
- **单独处理临时暂停：**
  - 临时暂停不属于限制，须与上述各项分开（[§4.6 临时暂停与限制](#46-interim-holds-and-locks)）。

**贡献不得抵销限制：**

- **既往帮助：**
  - 既往帮助不能取消经核实的伤害、跳过修复或开放受限路径。
  - 不得抵销规则见[副编10-B §4.4 关联地位记录与不得抵销的衔接](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge)，在此适用。
  - 违规后提供的帮助仅可依[§3.1.2 救济](#312-remedy)计作返还性补偿。
- **贡献的处理：**
  - [§3 违规、纠正与预防](#3-violation-correction-and-prevention)已说明贡献不决定限制。
  - 贡献可以发挥的作用见[§3 贡献后果](core_11.000_contribution_consequences.md#3-contribution-consequences)和[§4 恢复与重新评估](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment)。
