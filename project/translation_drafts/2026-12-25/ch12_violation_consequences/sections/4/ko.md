<!-- locale: ko -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. 제한 설계와 집행

*쉽게 말해 [§3.2 예방 — 일반 상시 제한](#32-prevention--general-standing-locks)에 따라 제한이 필요해지면 이 절은 그 설계와 집행을 정한다. 제한의 명시, 조정, 가시성과 검토, 의무적 특별 제한, 범위나 절차를 바꾸는 특별 위반 규칙을 다룬다. 제10장(지위 평가)의 측정을 다시 열거나 기여로 제한을 상계하지 않는다.*

다음 순서로 제한을 설계한다.

- **제한을 명시한다.**
  - 무엇에 부과되는지 명시한다([§4.1 정의와 부속 사항](#41-definition-and-attachment)).
  - 위험에 필요한 범위를 넘지 않는다([§4.2 비례성과 조정](#42-proportionality-and-calibration)).
  - 조건을 명시하고 검토 경로를 유지한다([§4.3 기록 가시성과 상향 전달](#43-record-visibility-and-escalation)).
- **특별 규칙을 적용한다.**
  - 부속 범위를 정하는 특별 위반 규칙을 적용한다([§4.4 특별 위반 규칙](#44-special-violation-rules)).
  - 같은 부속 기록 사항으로 의무적 특별 제한을 적용한다([§4.5 특별 제한](#45-special-locks)).
- **임시 보류를 구분한다.**
  - 임시 보류는 제한이 아니며 이 모든 것과 구분한다([§4.6 임시 보류와 제한](#46-interim-holds-and-locks)).

**기여는 제한과 상계되지 않는다.**

- **과거의 도움:**
  - 과거 도움은 검증된 피해를 취소하거나 수리를 건너뛰거나 제한 경로를 열지 못한다.
  - 상계 금지 규칙은 [하위 본문 10-B §4.4 연결된 지위 기록과 상계 금지 연결](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge)에 있으며 여기에도 적용된다.
  - 위반 후의 도움은 [§3.1.2 구제](#312-remedy)에 따른 반환으로만 산입될 수 있다.
- **기여를 다루는 곳:**
  - [§3 위반, 시정과 예방](#3-violation-correction-and-prevention)은 기여가 제한을 결정하지 않는다고 이미 명시한다.
  - 기여가 할 수 있는 일은 [§3 기여의 결과](core_11.000_contribution_consequences.md#3-contribution-consequences)과 [§4 복원과 재평가](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment)에서 다룬다.
