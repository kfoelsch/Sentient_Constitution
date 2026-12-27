<!-- locale: ko -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 회복 범위와 반복 지속에 따른 제한

복원은 자동 용서, 기록 삭제, 기여 상쇄가 아니다. 부분 완료는 남은 보호가 충분할 때만 더 좁은 잠금을 정당화한다. 구제 완료가 예방 필요를 끝내지는 않는다. 구제 완료 후 같은 피해나 양상이 반복된 것으로 검증되거나 검증된 재발 위험이 지속되면 [§3.2 예방 — 일반 상시 제한](core_12.000_violation_consequences.md#32-prevention--general-standing-locks)에 따라 일반 지위 잠금을 설정 또는 지속할 수 있다(재발 지속 잠금). 별도 잠금 유형은 아니며 [§4 제한의 설계와 집행](core_12.000_violation_consequences.md#4-lock-design-and-enforcement)도 충족해야 한다. 포럼 봉사, 이해관계자 참여, 기관 권한, 반헌법적 신뢰 잠금의 특별 복원 규칙이 이 일반 규칙에 우선한다. 해산 재편 잠금은 [§4.2 영구 제한](#42-permanent-locks)의 영구성 규칙을 따른다.
