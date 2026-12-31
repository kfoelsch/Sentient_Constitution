<!-- locale: ko -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 제XVII-F조: 탄력성과 자가 치유 기준

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">정의 (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">시행(비규범적)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*간단히 말하면, 문제가 발생하면 시스템이 이를 인지하고 피해 확산을 막고 복구해야 합니다. 그러나 "자체 고치기"는 결코 잘못된 것을 숨기거나, 조용히 다른 사람의 권리를 빼앗거나, 문제가 발생한 이유를 찾는 것을 건너뛰는 데 사용될 수 없습니다. 시스템이 수리가 제대로 작동할지 확신할 수 없는 경우 추측하기보다는 안전하게 중지해야 합니다.*

이 문서에서는 탐지부터 근본 원인 종결까지 복구 기준을 제시합니다.

- **여기에 필요한 것:** 이 문서에서 다루는 모든 시스템은 오류로부터 복구할 수 있어야 합니다. 시스템이 더 많은 영향을 미칠수록 다른 사람들이 시스템에 더 많이 의존하고 위험이 커질수록 시스템의 복구는 더욱 강력해져야 합니다. 이는 다음과 같습니다 [**10 탄력성과 자가 치유 설계**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) ~에 **II** 그리고 [**자가 치유**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) ~에 **III**.
- **제 시간에 문제를 확인하십시오:** 시스템은 결함, 속도 저하, 부분적 고장 및 헌법상의 한계 위반을 신속하고 가시적으로 발견하여 기록 보관 표준을 충족해야 합니다. **제XVIII-A조** (*감사 가능성 및 관찰 가능한 증거*) ([감사 가능성](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). 이는 정상적인 작동뿐만 아니라 복구 프로세스 자체에도 적용됩니다.
- **피해를 억제하세요:** 복구는 장애가 확산되는 정도를 제한해야 합니다. 복구하는 동안 시스템은 다음을 수행해서는 안 됩니다.
  - 실패를 다른 부품이나 다른 시스템에 전가(참조: [계단식 실패](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - 지각자, 운영자 또는 기타 시스템에 속한 저장된 데이터, 자격 증명, 의무 또는 설정을 변경합니다. **밖의** 파손 및 수리 중이라고 선언한 지역
    - 유일한 예외는 기록되고 해당 변경을 수행한 사람을 추적할 수 있는 변경입니다. **제XVIII-A조** (*감사 가능성 및 관찰 가능한 증거*) ([감사 가능성](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) 그리고 다른 사람이 실질적으로 영향을 받는 경우에는 다음과 일치하여 그들이 이의를 제기할 수 있는 비례적인 통지, 허가 또는 양도가 제공됩니다. **IV**;
  - 자체 권한(권한, 액세스 또는 취할 수 있는 조치 범위)을 장애 이전에 보유했던 것 이상으로 확장합니다.
- **확실하지 않은 경우 안전하게 실패하세요:** 자동 복구가 작동할 것인지 확실하지 않은 경우 추측에 불과한 복구를 시도하는 대신 시스템을 안전하게 중지하거나 문제를 격리(격리)하거나 질서 있는 방식으로 제어권을 넘겨야 합니다. 옵션이 동일한 경우 실행 취소하기 가장 쉬운 옵션이 승리합니다. [가역성](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) 선호도 **제XXI-B조** (*감사 가능성, 챌린지 및 가역성 기본 설정*).
- **은폐하지 않음:** 자동 복구는 오류가 발생한 이유를 알아내는 데 필요한 증거를 숨기거나, 삭제하거나, 지연해서는 안 됩니다. **제XXI조** (*근본 원인 분석 및 적응형 대응*).
  - 모든 복구 작업, 모든 복구 시도, 보류되거나 차단된 모든 복구 시도는 아래에 기록되어야 합니다. **제XVIII-A조** (*감사 가능성 및 관찰 가능한 증거*), 각각은 이의를 제기할 수 있습니다(참조 [경쟁 가능성](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **축소 모드에서도 권리가 보호됩니다:** 시스템이 축소 모드나 백업 모드로 실행 중인 경우에도 여전히 데이터를 보호해야 합니다. **IV** 권리층. 그렇게 할 수 없다면 조용히 보호 장치를 축소하기보다는 공개적으로 문제를 확대해야 합니다.
  - "자가 치유"라는 이름으로 조용히 Rights Floor 보호를 약화시키는 것은 본 헌법을 위반하는 것입니다. 그러한 경우는 다음과 같습니다. **제XVII-C조** (*허위 신뢰 및 오해의 소지가 있는 신뢰 금지*) (허위 신뢰 금지) 및 **제XXXIII조** (*전환 거버넌스, 연속성 및 기준 재설정*) (전환 거버넌스).
- **자체적으로 작동하는 시스템에 대한 제한 사항:** 자율성이 높은 시스템이 스스로 수리되면, **제XVII-E조** (*고자율 시스템 및 도구 중재 프로세스 무결성*)이 적용됩니다.
  - 회복할 수 있는 힘은 누구의 도전권을 침해하는 데 결코 사용될 수 없습니다(참조: [경쟁 가능성](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), 아래의 과제 **제XVII-A조** (*신뢰성 및 신뢰성 기준*) 또는 **제XVIII조** (*감사, 투명성 및 독립적인 검증*).
- **해결 방법은 수정 사항이 아닙니다:** 자동 복구를 통해 시스템이 다시 실행되지만 알려진 결함이 여전히 존재하는 경우 시스템 상태는 최종이 아닌 잠정적입니다. 다음을 포함해야 합니다.
  - 근본 원인을 찾는 공개 의무 **제XXI조** (*근본 원인 분석 및 적응형 대응*);
  - 결함이 수정될 것으로 예상되는 일정을 공개합니다. **제XVIII-A조** (*감사 가능성 및 관찰 가능한 증거*).
- **끝없는 지연 없음:** 운영자의 작업량을 낮게 유지(참조 [피할 수 있는 부담](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) 그리고 [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden))을 안전이나 Rights Floor에 실질적으로 영향을 미치는 결함 수리를 무기한 연기하는 이유로 사용해서는 안 됩니다.
