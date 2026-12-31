<!-- locale: ko -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. 시스템 등급 결정

<details>
<summary><strong><span style="color: #2563eb;">출처</span></strong></summary>

- **주제 경로:**
  - [§3](#3-how-to-classify-a-system) (*시스템 분류 방법* — 제3장 (*기초 정의*) 의미를 정하며 이 하위 핵심은 이를 적용한다).
  - [§6](#6-dependency-types-dep-ap) (*의존 유형* — 이 목록과 이중 축을 이룸).
- **하위:**
  - **시스템 등급별 규칙:** [§5 시스템 등급 시험](#5-the-system-class-tests).
  - **시스템 등급에 따른 사항:** [§7 시스템 등급별 의무](#7-duties-for-each-system-class); [§8 재분류](#8-reclassification).
- **함께 읽기:**
  - **정의:**
    - [중대한 영향](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [중대성](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [분류에 따른 거버넌스](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **구현 용어:**
      - [위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [의존](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [연쇄 고장](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [존립 위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [시스템적](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [시스템적 중대성](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [시스템 분류 기록](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **관련 절:**
    - [제16장 §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*심판 기관 중대성 단계 A/B/C/L/P, 문자만 대응*).
    - [하위 핵심 9-A §6 관리자로서 분류](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS는 영향 등급과 Dep-A / Dep-B를 따르며 C등급은 조건부).

</details>

<br>

*쉽게 말해 시스템 분류의 2단계다. 위험 결과에서 시작해 각 등급과 비교하고 해당하는 최고 등급을 택한다.*

이 절은 다음에 따라 평가한 위험, 영향, 의존을 취해 [§3 시스템 분류 방법](#3-how-to-classify-a-system) 시스템의 **영향 등급**, 즉 영향의 심각성과 구조성 및 공유되는 차등 의무를 정한다. 다음 순서로 진행한다:

1. **위험 먼저 시험:** 연간 위험 LEQU가 최저 시스템 등급을 정한다 ([§4.1 위험선](#41-risk-line)).
2. **다른 시험 적용:** A등급부터 시작해 ([§5.1 A등급](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) P등급까지 내려간다 ([§5.5 P등급](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **적용 가능한 최고 선택:** 여러 등급이 맞을 수 있으면 **적용 가능한 최고** 분류가 지배한다. 신빙성 있는 위험이 다음 중 하나에 닿을 때 사용한다:
   - **생존에 필수적인** 시스템
   - **기초적인** 기반시설
   - **대규모** 존재의 안녕
4. **불확실한 경우:** 해결될 때까지 개연성 있는 최고 등급으로 관리한다 ([CS-8.305 §1.2 분류와 존립 위험](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
