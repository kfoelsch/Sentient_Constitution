<!-- locale: ko -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. 수탁자로서의 분류

<details>
<summary><strong><span style="color: #2563eb;">참조 경로</span></strong></summary>

- 상위 참조:
  - **기초 작성과 역할:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*이층 정의 계약(구속력 있는 추상화 + 소관 세부사항)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*역할 정의 서문*);
    - [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Stewardship role](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **분류:**
    - [Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class).
- 하위 참조: [§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels); [CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- 함께 읽기:
  - [Subcore 8-A §3.3 Survival Timeframes](subcore_08.010_system_classification.md#33-survival-timeframes), [Subcore 8-G §9.1 Failure and Resilience](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) 및 [Subcore 8-G §9.2 Continuity](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*의존 관계 건전성과 공개 용어*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*핵심 시스템 수탁 관리 등급*).

</details>

<br>

*쉽게 말해 수탁자 지위는 실제로 운영, 복구 또는 통제하는 것의 시스템 등급에 따른다. A 또는 B등급이나 그 시스템의 Dep-A / Dep-B 의존 관계는 핵심 시스템 수탁자에 해당한다. C등급은 병목이 된 경우에만 해당한다. 아래 네 시험은 이 관계를 입증하며 별도의 분류 체계가 아니다.*

누가 수탁자인지는 [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) 역할이 정한다. 이 절은 그 역할을 구체화하는 시스템 수준 시험을 추가한다. 의무의 엄격성은 [§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels)에서 정한다.

시험은 해당 시스템의 [System Classification Record](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record)에서 **영향 등급**([Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class))과 **의존 유형**([Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap))을 사용한다. 별도의 시스템 등급 척도를 만들지 않는다. 소유권과 사슬 규칙은 [CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes)에 있다.

다음 중 하나라도 참이면 조직은 **핵심 시스템 수탁자**다.

- **A 또는 B등급 시스템을 수탁한다.** 수탁은 운영, 통치, 복구 또는 중대한 권한 보유를 뜻한다.
- **A 또는 B등급 시스템의 Dep-A 또는 Dep-B 의존 관계를 수탁한다.** 해당 시스템이 운영, 복구 또는 통치에 필요로 하는 집중 구성 요소, 기반시설 계층 또는 복원 경로가 포함된다. [Subcore 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency)와 [Subcore 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency) 참조.
- **C등급 시스템이나 의존 관계를 수탁하고 아래 관계 지표를 하나 이상 충족한다.** 이는 ‘조건부 C등급’의 경우다.
  - **병목:** 대개 A 또는 B등급에 의존하는 이들이나 센티언트가 필요한 시간 내 실질적으로 대체할 수 없는 C등급 조정에 대해 조직이 병목이다.
  - **비교 가능한 피해:** 조직의 실패나 철수가 B등급 실패만큼 의존자에게 피해를 주어 낮은 성능 상태에서도 핵심 기능을 유지할 수 없게 하는 경우에도 적용한다.

이에 따른 다른 규칙은 다음과 같다.

- 관계 지표를 충족하지 않는 C등급 운영자는 [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)의 일반 의무를 따르며 **CS-19.305**(*핵심 시스템 수탁 관리*)는 추가 적용되지 않는다.
- C등급 계층이 A 또는 B등급 기능에 필수적인 것이 되면 [Subcore 8-A §5.2 Class B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems)에 따라 시스템을 재분류하고 A 또는 B등급 추정을 적용한다.
- L등급과 P등급만으로는 조직이 수탁자가 되지 않는다.

**관계 지표.** 다음 중 하나면 A/B등급 또는 조건부 C등급 관계를 입증하기에 충분하다. 어느 것도 시스템 등급 판정을 대체하지 않는다.

- 운영, 유지보수 또는 핵심 구성 요소에 대해 독점적이거나 고도로 집중된 통제권을 갖는다.
- 연속성이나 복구에 관해 다른 누구도 제공할 수 없는 전문 지식, 접근권 또는 권한을 보유한다.
- 필요한 시간 안에 우회할 수 없는 개입, 재정의 또는 복원 경로의 병목이다.
- 그 실패가 해당 시스템 등급의 부분 실패에 견줄 시스템 수준 위험을 만든다.

**모든 공급자가 해당하는 것은 아니다.** [Subcore 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency)나 [Subcore 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) 공급자 또는 범위가 제한되고 대체 가능한 다른 기여자는 A/B 의존 사슬에 등장한다는 이유만으로 수탁자가 되지 않는다.
