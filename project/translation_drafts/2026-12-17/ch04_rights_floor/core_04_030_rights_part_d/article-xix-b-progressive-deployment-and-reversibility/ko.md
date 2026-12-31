<!-- locale: ko -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 제XIX-B조: 단계적 배포와 가역성
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 원칙: 제2장
  - [§4 안전](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 핵심 상충 원칙](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), 그리고
  - [서브코어 8-B §4 전체 시스템 인증 평가](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)를 거쳐
  - [서브코어 8-B §6 권리 바닥 및 영역 평가](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">정의 (O · M · A · C)</span></strong></summary>

- [가역성](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [비례성](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*쉬운 말로: 중요한 시스템은 변경 사항을 단계적으로 배포하고, 각 단계를 기록하며, 되돌릴 방법을 유지해야 한다. 소규모 지역 시스템은 참여자에게 알리고, 잘못된 변경을 신속히 되돌릴 수 있으며, 참여자가 축적한 것을 예고 없이 잃지 않는 한 자주 한꺼번에 바꿀 수 있다. 완전히 되돌릴 수 없다면 피해를 억제하거나 보상할 계획이 있어야 한다.*

**Class A, Class B, Class C** 시스템은 시스템의 영향 범위를 넓히거나 더 많은 것을 시스템에 의존하게 만드는 변경을 기록된 단계에 따라 진행해야 한다. 각 단계를 정당화하고 기록해야 하며 **[CS-4.345 — 시스템 수명주기](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**를 따라야 한다. 가능한 경우 변경을 되돌리고 억제할 방법도 포함해야 한다.

- **잦은 변경 (Class L):** Class L 시스템은 매일처럼 자주 변경을 배포할 수 있고 단계적 배포가 필요하지 않지만, 다음 조건을 지켜야 한다.
  - 참여자에게 실질적 영향을 주는 변경, 즉 할 수 있는 일, 보유한 것, 적용되는 규칙에 대한 변경은 효력이 발생할 때까지, 늦어도 효력 발생 시점에는 알려야 한다. (공개 변경 기록이면 대체로 충분하다.)
  - 잘못된 변경은 신속하게 되돌리거나 바로잡을 수 있어야 한다.
  - 진행 상황, 지위, 가치 있는 항목, 평판 등 참여자가 얻거나 쌓아 온 것을 통지와 이의 제기 방법 없이 박탈해서는 안 된다.
  - 시스템의 효과가 제한된 범위를 넘어서게 하거나 참여자가 떠나기 어려운 방식으로 의존하게 만들 변경은 **CS-8.305** (*시스템 분류 체계*) 및 **서브코어 8-A** (*시스템 분류*)에 따라 등급을 재평가해야 한다. 검토가 끝날 때까지 그 변경에는 더 높은 등급의 규칙을 적용한다.
- **되돌리는 방법 (모든 등급):** 시스템은 발생 가능한 피해의 정도에 비례하여 피해를 되돌릴 방법을 갖춰야 한다. 여기에는 다음이 포함된다.
  - 변경 롤백;
  - 피해 억제;
  - 완전한 롤백이 불가능할 때 손실된 것을 복구하거나 보상.

  Class L 시스템은 이전 버전 또는 복원 가능한 백업을 보관하는 것으로 충분한 경우가 많다.
- **배포로 복구가 불가능해질 수 있는 경우 (모든 등급):** 배포가 [비가역적 피해](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm)를 일으키거나 권리 바닥 또는 다른 헌법 요건을 영구적으로 회복하지 못하게 할 수 있다면, 더 강화된 배포 전 예방조치 없이 진행해서는 안 된다. 예방조치에는 필요성, 가역적 대안이 작동하지 않는 이유, 위험을 억제하는 보호조치를 제시하고, 배포 전에 영향을 받는 이해관계자에게 서면 이유를 공개하는 것이 포함된다. 이는 [제2장 §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*핵심 상충 원칙*) 및 제3장의 [가역성](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility)에 따른다.
