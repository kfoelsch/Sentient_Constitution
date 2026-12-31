<!-- locale: ko -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 시스템 등급 비교

*쉽게 말해 A등급부터 내려가며 한 시험이라도 충족하는 첫 등급에서 멈춘다. 없으면 P등급이다. 그다음 전체 시험을 읽는다.*

이 표는 차원별 시험을 요약한다. 다음의 전체 시험이 지배한다: [§5 시스템 등급 시험](#5-the-system-class-tests) 이 적용된다:

| 시스템 등급 | 위험 | 영향 | 의존 |
|--------------|------|--------|------------|
| **A등급** | 연간 최소 25 LEQU 또는 신빙성 있는 [존립 위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) 시스템 단독으로 초래할 수 있거나 독립적인 것이 제때 막을 수 없는 위험 | 고장이 생존 조건 상실을 직접 초래한다(의존 시험과 함께만 산입) | 생존 관련 시간 내 실행 가능한 대체가 없다(영향 시험과 함께만 산입) |
| **B등급** | 연간 최소 5 LEQU 또는 신빙성 있는 위험에 대한 중대한 기여 [존립 위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) 다른 독립 고장도 필요하며 독립 안전장치가 제때 막을 수 있는 위험 | 고장은 의존자의 핵심 기능을 멈추지만 단독으로 즉시 생존 조건을 잃게 하지는 않는다(의존 시험과 함께만 산입) | 의존자의 정상 기능에 필요하나 생존 관련 시간 내 대체 가능(영향 시험과 함께만 산입) |
| **C등급** | 연간 최소 1 LEQU 또는 영역 간 능력 [연쇄 고장](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) | 인구집단이나 기관 간 조정을 중대하게 형성하거나 여러 공동체에 중대한 영향을 미친다 | 더 큰 인구집단, 조직, 시스템 전반의 광범위하고 지속적이며 대체하기 어려운 의존 |
| **L등급** | 연간 최소 1/5 LEQU | 사적 단위를 넘는 중대한 영향이나 국지적이고 억제 가능하다 | 유의미한 외부 의존이나 제한적이고 대체 가능하다 |
| **P등급** (세 조건 모두 충족) | 연간 1/5 LEQU 미만 | 영향이 사적 범위에 머물거나 모든 기준 미만 [영역별 중대성](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | 유의미한 외부 의존 없음 |

<a id="cs-local-systemic-classification-language"></a>
**여기서의 “시스템적”(분류 용법):** 이 영향 등급 목록에서 **“시스템적”**은 영역 간 능력을 뜻하며 [연쇄 고장](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) 의존자 전반에 걸친 것을 뜻하며 단순히 규모가 크거나 널리 퍼진 영향은 아니다. 이 용법은 다음 두 가지와 **구별된다**:

- 지속성 [시스템적](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) 및 [시스템적 중대성](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), 상호작용과 증폭의 의미를 지닌다;
- **A/B/C/L/P 단계** 분쟁 기간은 다음에 있으며 [제십육장 §5 적시 해결, 중대성 단계 및 지연 방지 규율](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), 문자만 대응한다.
