<!-- locale: ko -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### 제XXI조: 근본 원인 분석과 적응적 대응

<details>
<summary><strong><span style="color: #2563eb;">추적 정보</span></strong></summary>

- **증거와 이의 제기:** **제XVIII조**(*감사, 투명성, 독립 검증*)와 **제XVII-A조**(*신뢰성과 신뢰성 기준*) — 근본 원인 기록은 이 기본선을 축소하지 않으면서 감사 및 이의 제기에 열려 있어야 한다.
- **수명주기와 복구:** **제XIX조**(*시스템 수명주기, 환경, 가역성*) — 자동 복구는 이 조항의 가역성 선호에 맞게 근본 원인 분석에 필요한 증거를 억누르지 않아야 한다.
- **CS-4.325 / CS-4.345** — **corpus_systems.md**, **CS-8**(*적응적 지속가능성과 생태계 회복력*) 및 CS-4.345(*설계, 시험, 검증, 배포*) — 여기에서 정한 권리 기본선을 대체하지 않고 적응적 대응을 이행한다.
</details>

<details>
<summary><strong><span style="color: #2563eb;">추적 정보</span></strong></summary>

- [§4 안전](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 진실](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [헌법 사분면](core_00.000_preamble.md#constitutional-tetrad) · [두 가지 헌법상 목적](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [가역성](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [시스템 포획](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">정의 · 평가 · 준수</span></strong></summary>

- [중요성](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [시스템 포획](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [포획 방지](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [감사 가능성](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [이의 제기 가능성](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">정의 · 평가 · 준수</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*쉽게 말해 **Article XXI** (*근본 원인 분석과 적응적 대응*)는 실제 문제를 찾아 제대로 고치는 하한선이다. 무엇인가 망가지거나 저하되거나 계속 실패할 때 보도자료나 임시방편 이상의 조치를 받을 권리가 있다. system은 늦게 드러나거나 시간이 지나 쌓이는 원인을 포함해 실제 피해 원인을 찾아 가능한 범위에서 해결하고, 다른 사람이 확인하고 이의를 제기할 수 있는 공식 기록을 남겨야 한다. 신속한 containment는 허용되지만 정직한 진단 없는 영구 해결은 허용되지 않는다.*

저하, 불안정성, 시스템 위험이 발견되면 지성체와 시스템은 상징적 대응이 아닌 **실질적으로 엄정한 진단**을 받을 권리가 있다. 여기에는 중대한 관련성이 있는 경우 직접·간접·지연·누적 원인을 포함한 주요 원인과 기여 원인의 적시 식별 및 기록, 위험과 포획 가능성에 적절한 다원적 또는 독립적 평가, 증상만이 아니라 원인을 겨냥하는 시정 조치가 포함된다. 필요하면 임시 격리와 모니터링도 해야 한다.

이 조항은 [두 가지 헌법상 목적](core_00.000_preamble.md#two-constitutional-aims)에 따라 근본 원인 분석과 적응적 대응의 **헌법상 기본선**을 정한다.

- **번영:** 실패의 영향을 받은 지성체는 무엇이 잘못되었는지 알고, 영향에 비례해 진단에 참여하고, 상징적 대응·책임 전가·근본 문제를 남기는 증상만의 임시 조치가 아니라 실제 원인을 겨냥한 시정 조치를 받을 수 있다.
- **연속성:** 규모와 의존성이 깊어질수록 재발을 막는 방식으로 시스템이 저하와 위험에 적응해야 한다. 시정을 시험하고 다듬는 동안 회복력, 증거, 가역성을 보존한다.

정당한 추구는 [헌법 사분면](core_00.000_preamble.md#constitutional-tetrad)을 통해 [중대한 이해관계](core_00.000_preamble.md#material-stake)에 비례하여 이루어진다.

- **참여:** 실패를 보고하고 증거를 제출하고, 영향과 의존성에 비례해 피상적이거나 포획된 불완전한 진단에 이의를 제기한다.
- **감독:** 기록된 인과 분석, 위험이나 이해관계상 필요한 다원적 또는 독립적 평가, 자동 복구가 지워서는 안 되는 증거 경로를 통해 이뤄진다.
- **책임성:** 대응자는 증상만 다루거나, 근본 원인 조사를 억누르거나, 확신을 과장하거나, 원인을 알게 된 뒤 비례적인 시정을 하지 않은 데 답해야 한다.
- **적시성:** 지연으로 피해가 퍼지고 증거가 훼손되거나 동일한 실패가 재발하기 전에 진단 개시, 임시 격리, 모니터링, 시정 작업을 해야 한다.

진단의 엄정성은 감사 가능하고 이의를 제기할 수 있어야 한다. [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)(*적응적 지속가능성과 생태계 회복력*), [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)(*설계, 시험, 검증, 배포*)에 따른 시험·검증 환경, **제XVIII-A조**(*감사 가능성과 관찰 가능한 증거*)와 일치해야 한다.
