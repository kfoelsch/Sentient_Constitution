<!-- locale: zh -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XX-B：复杂性审计与模块化要求
<details>
<summary><strong><span style="color: #2563eb;">TRACE</span></strong></summary>

- Upstream: Principles: Chapter Two
  - [§4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Whole-System Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) through
  - [Subcore 8-B §6 Rights-Floor and Domain Evaluations](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), and
  - [Chapter Two §17.5 Modular Architecture and Dependency Discipline](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), and
  - [Chapter Two §20 Integrated Application](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details><summary><strong>Definitions (O · M · A · C)</strong></summary>
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [System Boundary Integrity](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)
</details>

<strong><span style="color: #2563eb;">Implementation:</span></strong> [Comprehensibility and Complexity Stewardship](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

简而言之，复杂性不得被用于——无论通过技术、组织、合同还是程序层级——阻碍审计、质疑或纠正。

本条规定复杂性审计、模块化、反层化和协议一致性的底线：

- **复杂性审计与模块化：**关键系统必须支持对以下事项进行独立评估：
  - 复杂性；
  - 依赖耦合；
  - 失效模式；
  - 责任或可观察性发生交接的边界。
- **模块化架构：**关键系统**必须**采用这样的结构，使其组成部分、各部分的责任以及部分之间的依赖关系都能被识别并独立审查。依赖关系必须在接口处声明，不得超出功能所需范围，并须映射到受审计的同一边界。责任和可观察性必须贯穿每个内部边界。隐藏责任或妨碍全系统审计的模块结构属于下一款所禁止的层化，且不符合本要求。
- **反层化：**不得通过技术、组织、合同或程序层级利用复杂性来阻碍审计、质疑或纠正。这是原则层面[第二章 §5.2.4（复杂性挫败纪律）](core_02.000_values_principles.md#524-complexity-as-defeat-discipline)在权利底线中的体现。
- **协议一致性：**评估必须符合：
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship)（《可理解性与复杂性管理》）——*可理解性与复杂性管理***；
  - 已采纳的展示和架构实施要求。

  若 CS-4.315 与纳入的实施要求发生冲突，应适用具有[最充分保护效力](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect)的要求。
