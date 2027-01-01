<!-- locale: zh -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. 确定系统等级

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- **主题转介:**
  - [§3](#3-how-to-classify-a-system) (*如何对系统分类* — 第三章 (*基础定义*) 规定含义，本子核心加以适用).
  - [§6](#6-dependency-types-dep-ap) (*依赖类型* — 与本目录构成双轴).
- **下游:**
  - **各系统等级规则:** [§5 系统等级检验](#5-the-system-class-tests).
  - **系统等级的后续要求:** [§7 各系统等级义务](#7-duties-for-each-system-class); [§8 重新分类](#8-reclassification).
- **参照阅读:**
  - **定义:**
    - [重大影响](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [重大性](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [按分类调整的治理](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **实施术语:**
      - [风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [依赖](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [级联故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [系统性](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [系统性重大性](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [系统分类记录](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **相关章节:**
    - [第十六章 §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*裁决机构重大性层级A/B/C/L/P，仅字母对应*).
    - [子核心9-A §6 作为管理者的分类](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS遵循影响等级和Dep-A / Dep-B；C类有条件).

</details>

<br>

*简而言之，这是系统分类的第2步。从风险结果出发，与各系统等级比较，选取符合的最高等级。*

本节采用依照 [§3 如何对系统分类](#3-how-to-classify-a-system) 确定系统的**影响等级**，即其影响的严重性、结构性以及承担的共同分级义务。按以下顺序进行：

1. **先检验风险：** 每年处于风险中的LEQU确定最低系统等级 ([§4.1 风险线](#41-risk-line)).
2. **应用其他检验：** 从A类开始 ([§5.1 A类](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) 逐级降至P类 ([§5.5 P类](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **采用适用的最高等级：** 若多个等级均可能适用，以**适用的最高等级**为准。可信风险涉及以下任何一项时采用：
   - **生存关键** 系统
   - **基础性** 基础设施
   - **大规模** 感知者福祉
4. **不确定时：** 在解决前按可信的最高系统等级治理 ([CS-8.305 §1.2 分类与生存性风险](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
