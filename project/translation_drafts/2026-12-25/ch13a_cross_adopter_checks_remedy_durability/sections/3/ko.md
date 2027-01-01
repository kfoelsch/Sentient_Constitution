<!-- locale: ko -->
<!-- source-file-sha256: 3040c5f0ddd783ee134dfdb4412189759d9653276fd314579ca0ce9de5eb8b03 -->
<!-- canonical-section-sha256: e512a201c0d07ae3875495feecbb08a2d617b85c1941a07afb4f98d64c859d6d -->
<!-- source-title: 3. Gatekeeper Checks Across Adopters -->
<!-- source-anchor: #3-gatekeeper-checks-across-adopters -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-gatekeeper-checks-across-adopters"></a>
### 3. 채택자 간 관문 확인

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 참조: [제13장 §3.1 제한 경로 효과 합산 방지](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects).
- 함께 읽기: [제13장 §5.3 관할 간 연속성](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity).

</details>

<br>

*쉽게 말해 누가 국경을 넘어 질문할 수 있고 각 신뢰 수준에서 어떤 답을 받으며 누가 수준을 정하고 낮추는지 설명한다.*

이 절은 [관문 확인](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s112-gatekeeper-check)이 채택자 간 이동하는 방식, 채택자 간 [신뢰 수준](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s114-level-of-trust)을 정하는 자와 그에 적용되는 채택자의 [포럼 권한 배정](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s111-forum-authority-assignment), 신뢰 수준이 결코 할 수 없는 일을 설명한다.

**관문 확인과 신뢰 수준:**

- **관리자와 신뢰 확인:**
  - **관리자 찾기:** 한 채택자의 관문 관리자는 [제13장 §3.1 제한 경로 효과 합산 방지](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects)에 따라 효과를 보유한 채택자의 기록 관리자에게 확인을 보낸다. 해당 채택자의 [채택 헌장](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i1-adoption-charter) 또는 게시 전까지 [채택 전환 기록](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i3-adoption-transition-record)에 명시된 사무실 연락처를 사용한다([제21장 §12.4 채택 전환 기록과 채택 헌장](core_20.000_amendment_ratification.md#124-adoption-transition-record-and-adoption-charter)).
  - **신뢰 수준:** 각 채택자는 다른 채택자별로 부여할 신뢰 수준을 정한다. 기본은 공개 수준이다. 신뢰 수준은 다음과 같다.
    - **공개 수준:** 채택자는 [제13장 §3.3 위반 판정 공개 공지](core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings)에 따른 상대 공개 공지를 읽고 아래 잠금 최저선에 따라 잠금 확인에 답할 뿐이다. 다른 관문 확인은 보내거나 받지 않는다.
    - **공지 수준:** 공개 수준에 더해 [CS-4.320 §9 관할 간 집행과 회피 방지 통제](corpus_systems/cs_04.320_justice_safeguards_restitution_rehabilitation.md#cs-4320-9-cross-jurisdiction-execution-and-anti-evasion-controls)에 따라 상대 채택자의 결정 묶음을 인정하여 잠금이나 구제를 인식하고 조치할 수 있다.
    - **질의 수준:** 공지 수준에 관문 확인이 더해진다. 응답 채택자는 상대 관문 관리자의 확인에 현지와 같은 조건으로 답하고 제13장 §3.1 집계 방지에 따라 각 요청을 응답 측 대상자의 지위 기록에 남긴다.
    - **공동 수준:** 질의 수준에 채택자 간 지위 기록 이전 또는 한 기록 관리자의 보관이 더해진다. 지성체에 알리고 이전 전에 열쇠 계획에 합의하며 되돌릴 수 있는 출구를 제공한 후에만 이전한다.
- **잠금 최저선과 방향:**
  - <a id="lock-floor"></a>**잠금 최저선:** 신뢰 수준과 관계없이 모든 채택자는 채택 헌장 또는 전환 기록을 게시한 어느 채택자의 관문 관리자가 요청한 **잠금 확인**에 답한다.
    - 잠금 확인은 [제12장 §4.5 특별 제한](core_12.000_violation_consequences.md#45-special-locks)의 특별 잠금을 포함한 지위 잠금이 대상자에 관한 질문자 자신의 제한 경로에 적용되는지만 묻는다.
    - 답변은 제13장 §3.1 집계 방지가 자체적으로 주는 제한적 답변과 같다. 해당 제한 경로에 잠금이 적용되는지만 답하며 등급, 기여, 기초 사건은 답하지 않는다.
    - 응답 채택자는 질문자가 공개 문서를 가진 채택자의 해당 제한 경로 관문 관리자인지 확인하고 제13장 §3.1에 따라 요청을 대상자 지위 기록에 적으며 답을 전달한 질문자를 거부할 수 있다.
    - 최저선은 지위 기록을 이동시키지 않고도 검증된 잠금이 지성체를 따라 경계를 넘게 한다.
  - **방향:** 양측이 달리 합의하지 않으면 신뢰는 일방향이다. A가 B에 답하는 범위는 A의 B에 관한 결정에 따른다. 채택자들은 공동 기준에 합의할 수 있고 그 기준을 따르는 채택자 간 수준은 이를 따를 수 있다.
- **Limits:**
  - **어떤 신뢰 수준도 하지 않는 일:** 어떤 수준도 제13장 §3.1에 따른 관문 확인의 답변 범위를 넓히거나 비공개 데이터를 공개하거나 대상자에게 지위 기록 제시를 요구하게 하거나 지성체가 지정한 당사자에게 자기 기록을 직접 공개받을 권리를 끝내지 않는다. 모든 수준에 적용된다.

**신뢰 수준 결정 방법:**

- **신뢰 수준의 결정:**
  - **누가 결정하는가:**
    - 채택자의 기관 포럼은 채택 헌장 또는 전환 기록에 명시된 권한 배정에 따라 결정한다. 해당 포럼은 결정 대상 지위 기록의 기록 관리자 자리와 분리되어야 한다. 잠정 배정도 없는 채택자는 공개 수준만 부여한다. 항목이 아직 잠정적인 채택자는 공지 수준을 넘지 않는다.
    - 기술 포럼 분야는 보관 관행, 열쇠 처리, 감사를 포함한 개인정보 보호와 보안에 관해 기관 포럼에 조언한다. 조언은 결정과 함께 공개한다.
    - 그 조언에서 벗어난 결정은 [강화된 심사](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i6-heightened-scrutiny)을 충족해야 한다. 조언에 답하는 서면 이유, 공개, 결정 기관 포럼과 분리된 채택자 자체 [청렴 포럼](core_15.000_forum_families_escalation_timeliness_support.md#35-integrity-forums)의 심사가 필요하다. 그 포럼이 독립적으로 심리할 수 없다면 [제15장 §6 이관, 통합과 자기판단 방지 — 연속성과 포획 방지](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)의 포럼 간 자기심사 방지 규칙을 적용하고 대체 경로는 같은 채택자의 포럼을 사용한다.
    - **심사는 채택자 내부에 머문다:** 신뢰 수준 결정이나 심사를 다른 채택자 포럼 또는 결정 채택자 외부 포럼에 회부하지 않는다.
  - **이해 충돌과 공개:**
    - **공유 포럼:** [제7장 §3 기구의 독립성 요건](core_07.000_independent_bodies.md#3-what-makes-a-body-independent)(*확장*)에 따라 다른 채택자와 공유하는 포럼은 공개된 공유 합의가 정한 경우에만 자체 포럼으로 본다. 자신이 봉사하는 다른 채택자에 대한 신뢰 수준은 결정하지 않는다. [제15장 §6 이관, 통합과 자기판단 방지 — 연속성과 포획 방지](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)의 자기심사 방지 규칙에 따라 상대에게 봉사하지 않는 결정 채택자의 포럼으로 보낸다. 그 구성원에 [CF-15.410 §7 회피 사유](corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md#cf-15410-7-recusal-triggers)의 회피가 적용된다.
    - 결정, 이유, 조언은 채택 헌장에 공개한다. 신뢰 수준 상향 또는 하향은 날짜가 있는 새 버전이다.
- **신뢰 수준 하향:** 채택자는 관문 답변 전달, 감사 거부, 기록 보관 또는 열쇠 관행 실패 등의 공개된 이유로 수준을 낮추고 상대에게 통지한다. 기관 포럼은 긴급성을 결정하고 이유에 밝힌다. 긴급 하향은 통지 시 발효한다. 그 외에는 통지 후 달력일 14일인 **하향 통지 기간**이 끝날 때 발효한다. 하향은 이미 발효한 잠금을 끝내지 않으며 [제13장 §5.3 관할 간 연속성](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity)은 포럼과 법을 통해 계속 적용된다.
- **누구의 결정인가:** 신뢰 수준은 결정 채택자 자체의 결정이다. 상대 채택자는 다툴 권리가 없고 그 신청을 심리하는 포럼도 없다. 두 확인은 결정 채택자 내부에 남는다. 그 권한 아래 지성체는 자체 포럼 절차로 결정에 이의를 제기할 수 있고 기술 조언 이탈은 위의 강화 심사를 받는다. 결정 포럼 자체가 편향되거나 포획되거나 이해 충돌이 있다고 주장하면 [제15장 §6 이관, 통합과 자기판단 방지 — 연속성과 포획 방지](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture)의 포럼 간 자기심사 방지 규칙이 적용된다.

**열쇠와 탈출:**

- **열쇠와 통합:** 공동 수준 아래 모든 수준에서 각 채택자는 자체 데이터 체계와 암호화 열쇠를 보유한다([하위 본문 4-A §4.2 보호 저장, 전송 및 열쇠 보관](subcore_04.010_data_types.md#42-protective-storage-transmission-and-key-custody), 보호 저장과 열쇠 보관). 공동 수준으로의 이동은 의도적 이전이며 기본이 아니다.
- **관계가 없어도 회피 불가:** 공개 수준만 있는 두 채택자 사이에서도 검증된 잠금, 구제, 보호 또는 심사 의무는 제13장 §5.3 관할 간 연속성에 따라 경계를 넘어 구속한다. 조회 경로 부재는 무시할 이유가 아니다.
