<!-- locale: ko -->
<!-- source-file-sha256: 0001dd51af3c357b0519d7ab8810c05abf9dd7ea2016bd9f60feb22237e1f736 -->
<!-- canonical-section-sha256: a686d21444e1130e07582b33ecc13d581031abe1cb4b0ac01f8ffcd8685f7af0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. 수탁 관리 중요도 등급

<details>
<summary><strong><span style="color: #2563eb;">참조 경로</span></strong></summary>

- 상위 참조: [§6 Classification as Steward](#6-classification-as-steward).
- 함께 읽기: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*핵심 시스템 수탁 관리*).

</details>

<br>

*쉽게 말해 CSS-A부터 CSS-C까지 세 수탁 등급은 수탁자에 대한 의존도와 실패의 심각성으로 정한다. 등급은 CS-20.305(*핵심 시스템 수탁 관리*) 의무의 엄격성을 정한다.*

수탁 관리는 위험, 시스템 영향 및 의존을 반영해야 한다. 등급은 [CS-20.305 — Critical System Stewardship](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship)의 의무 규모와 강도를 정한다.

- **CSS-A(시스템 핵심):** 다음 중 하나를 충족한다.
  - A등급 운영, 복구 또는 통치에 대체 불가능하거나 거의 대체 불가능한 의존 관계다.
  - 실패하면 필요한 시간 안에 생존 관련 또는 시스템 붕괴 상태가 발생한다.
- **CSS-B(높은 중요도):** 다음 중 하나를 충족한다.
  - B등급 운영, 복구 또는 통치의 중대하고 의존도가 높은 구성 요소다.
  - 실패하면 생존 조건의 즉각적 상실 없이 광범위하거나 시스템 전반 또는 영역 간의 혼란이 발생한다.
- **CSS-C(중간 중요도):** [§6 Classification as Steward](#6-classification-as-steward)의 조건부 C등급에 해당하는 시스템이나 의존 관계를 운영하며 상당한 조정 또는 의존 효과가 있다.
  - **복구 시간:** 이 등급에서는 **14일** 안에 대체 또는 복구가 가능하다. 이는 [Chapter Seventeen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale)의 B단계 상한이다.

같은 조직이 A 또는 B등급에도 영향을 미치면 [CS-20.305 §4 Scaling Obligations](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations)에 따라 영향을 받는 최고 시스템 등급이 지배한다. 더 높은 등급을 피하려고 조직을 CSS-C에 둘 수 없다.
