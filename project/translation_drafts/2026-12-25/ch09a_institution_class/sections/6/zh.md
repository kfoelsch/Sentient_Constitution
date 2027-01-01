<!-- locale: zh -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. 管理者分类

<details>
<summary><strong><span style="color: #2563eb;">追溯</span></strong></summary>

- 上游:
  - **起草与角色:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*双层定义契约（有约束力的抽象定义＋主管详情）*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*角色定义前言*);
    - [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Stewardship role](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **类别:**
    - [Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class).
- 下游: [§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels); [CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- 结合阅读:
  - [Subcore 8-A §3.3 Survival Timeframes](subcore_08.010_system_classification.md#33-survival-timeframes), [Subcore 8-G §9.1 Failure and Resilience](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) 和 [Subcore 8-G §9.2 Continuity](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*依赖完整性与披露术语*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*关键系统管理级别*).

</details>

<br>

*简言之，管理者地位取决于实际运营、恢复或控制事项的系统类别。A类或B类，或其Dep-A / Dep-B依赖，均使其成为关键系统管理者。C类仅在成为瓶颈时适用。以下四项测试证明这一关系，不构成第二套分类制度。*

谁属于管理者由[Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward)的角色规定。本节补充使该角色具体化的系统层级测试。义务严格程度由[§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels)规定。

测试使用受影响系统[System Classification Record](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record)中的**影响类别**（[Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class)）和**依赖类型**（[Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)）。这些测试不创建另一套系统类别尺度。所有权和链条规则见[CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes)。

组织符合以下任一项，即为**关键系统管理者**。

- **管理A类或B类系统：** 管理系统指运营、治理、恢复系统或对其持有重大权限。
- **管理A类或B类系统的Dep-A或Dep-B依赖：** 包括这些系统在运营、恢复或治理中不可缺少的集中组件、基础设施层或恢复路径。见[Subcore 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency)和[Subcore 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency)。
- **管理C类系统或依赖并满足以下至少一个关系指标：** 这是“受限C类”情形。
  - **瓶颈：** 组织通常是A类或B类依赖方的瓶颈，或是感知者无法在规定时间内实际替代的C类协调的瓶颈。
  - **可比损害：** 组织的失败或退出对依赖方造成的损害大致相当于B类失败，使其即使在降级模式下也无法维持核心功能。

由此产生的其他规则如下。

- 不满足关系指标的C类运营者仍遵循[Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)中其系统类别的普通义务，不适用**CS-19.305**（*关键系统管理*）的附加要求。
- 如果C类层已成为A类或B类功能不可或缺的部分，依[Subcore 8-A §5.2 Class B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems)重新分类系统，并适用A类或B类推定。
- L类和P类本身不使组织成为管理者。

**关系指标。** 以下任一项足以证明A/B类或受限C类关系，均不能取代系统类别认定。

- 对运营、维护或关键组件拥有排他性或高度集中的控制。
- 持有其他任何人都无法为连续性或恢复提供的专长、访问权或权限。
- 是无法在规定时间内绕过的干预、覆盖或恢复路径的瓶颈。
- 其失败会造成与受影响系统类别的部分失败相当的系统级风险。

**并非每个供应商。** [Subcore 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency)或[Subcore 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency)供应商，或其他范围有限且可替代的贡献方，不会仅因出现在A/B依赖链中就成为管理者。
