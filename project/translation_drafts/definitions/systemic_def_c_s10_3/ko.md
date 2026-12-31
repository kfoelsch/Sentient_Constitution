# Def.C-S10.3 - ko

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 시스템적

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 집단 구성 요소: [시스템적 영향과 포획](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- 함께 읽기:
  - [시스템적 중대성](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [의존](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [위험](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [연쇄 장애](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [중대성](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*쉽게 말하면 시스템이 상호작용하고 서로 의존하는 방식에서 생기는 영향이며 한 부분을 따로 본 영향이 아니다.*

- **정의**
  - **범위 안:**
    - **시스템 상호작용과 의존 관계에서 생기는 영향을 포함하며 다음에서 생기는 영향도 포함한다 [의존](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - 두 개 이상 구성 요소의 상호작용;
      - 의존에 따른 시스템 간 전파;
      - 구성 요소와 의존 관계 사이의 피드백;
      - 각각 임계값 미만인 영향의 누적.
    - 규칙: 시스템 상호작용과 의존 관계에서 생기는 영향을 평가한다.
    - 항변 불가: 고립된 영향만으로 시스템적 상호작용이 입증되지는 않는다.
  - **범위 밖:**
    - 상호작용 없는 단일 요소 영향;
    - 의존에 따른 시스템 간 전파가 없는 영향.
<a id="systemic-a"></a>
- **측정 및 평가 방법**
  - **주요 척도:** [연속성 측정군](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *감응하는 존재와 시스템은 생태적으로, 신뢰할 수 있게, 장애를 거쳐 지속할 수 있는가?*

    **주요 평가: 다음 사이의 상호작용 영향을 추적한다**
    - 구성 요소;
    - 의존 관계 [의존](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - 그 사이의 피드백 순환.

    개별 분석이 다음의 중대한 상호작용 경로를 과소평가할 때 추적을 적용한다:
    - [중대성](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [위험](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [시스템적 중대성](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - 보조 척도: 단일 요소 분석이 놓치는 상호작용을 드러내는 공동 척도:
    - [시스템적 중대성](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [의존](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [연쇄 장애](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [중대성](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    보조 평가: 주요 결과를 확인할 때 사례에 관련된 각 척도를 사용하고 상호작용과 전파 결과를 중대성 및 위험 검토에 반영한다. 각 부분이 따로는 괜찮아 보여도 멈추지 않는다.
<a id="systemic-c"></a>
- **충족해야 할 사항**
  - 주요 실패: 어느 요소도 임계값을 넘지 않는다는 이유만으로 시스템 패턴을 제외하는 것. 여기에는:
    - 구성 요소별로 평가하며 상호작용은 평가하지 않는 것;
    - 의존에 따른 전파를 평가하지 않는 것;
    - 누적이 중대한데 개별 임계값 미만 영향을 따로만 평가하는 것이 포함된다.
  - 보조 실패: [시스템적 중대성](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) 또는 공동 집단의 규율이 상호작용과 전파 평가를 요구하는데 단일 요소 분석으로 평가를 끝내는 것.

---
