<!-- locale: zh -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. 系统等级检验

<details>
<summary><strong><span style="color: #2563eb;">溯源</span></strong></summary>

- **主题转介:**
  - [§3](#3-how-to-classify-a-system) (*如何对系统分类*).
  - [§6](#6-dependency-types-dep-ap) (*依赖类型* — 常与系统等级一致).
  - [§3.3 生存时间范围](#33-survival-timeframes), [子核心8-G §9.1 故障与韧性](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), 以及 [子核心8-G §9.2 连续性](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, 以及 Challenge*).
- **参照阅读:**
  - **实施术语:**
    - **可理解性与披露：**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*可理解性与复杂性管理*); **Article XX** (*可理解性与复杂性管理*);
      - **CJS-3.120 §8** (*参与：可理解性与认知可及性术语*)–
      - **CJS-3.120 §10** (*参与：披露充分性与可观察性术语*),
    - **验证（C类）：** **CJS-3.110 §5** (*监督：独立验证与主张完整性术语*);
    - **连续性：**
      - **CJS-3.130 §16** (*连续性：依赖完整性与披露术语*),
      - **CJS-3.130 §19** (*连续性：渐进降级与故障模式完整性术语*),
      - **CJS-3.130 §21** (*连续性：对抗稳健性与抗滥用术语*).
  - [CS-19.305 §11 综合风险治理（A/B类）](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*重大分类记录的诚实性*).
  - [生存性风险](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [级联故障](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 本地“系统性”](#cs-local-systemic-classification-language).

</details>

<br>

*简而言之，这是从A类到P类各等级的完整检验。前节比较表为简版。*

本节仅确定适用等级。后续表格说明从A类到P类各等级的后续要求：

- [§6 依赖类型（Dep-A–P）](#6-dependency-types-dep-ap): 与系统等级并列记录的第二项认定
- [子核心8-G 按系统等级规定的义务](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): 运营方对各等级系统须履行的义务及其严格程度
- [§8 重新分类](#8-reclassification): 何时须重新检验及如何升至更高等级
