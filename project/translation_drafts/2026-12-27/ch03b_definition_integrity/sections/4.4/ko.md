<!-- locale: ko -->
<!-- source-file-sha256: 15a7e92382b88b6159715d30894d454a258aa980001d7db48cad7407bbd0a5e0 -->
<!-- canonical-section-sha256: f47733d72db11017543471df41b00a02ff7531e2811640daa0d5b9e9b2a39e63 -->
<!-- source-title: 4.4 Temporal Integrity and Continuity Constraint -->
<!-- source-anchor: #44-temporal-integrity-and-continuity-constraint -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="44-temporal-integrity-and-continuity-constraint"></a>
#### 4.4 시간적 무결성과 연속성 제약

*간단히 말해 준수는 지속되어야 한다. 한 번 또는 시스템 수명의 한 단계에서 통과하는 것으로는 부족하다.*

모든 구성요소는 시스템 수명주기 전반에 걸쳐 완전한 기능 조건에서 지속적으로 충족해야 한다.

시스템 갱신, 버전 변경, 재훈련, 재구성 및 배포 맥락 변경을 포함하여 시간에 걸쳐 준수를 유지해야 한다.

다음의 경우 시스템은 비준수다.
- 한 시점 또는 제한된 관찰에서만 준수를 입증하는 경우
- 시스템 변경이 이전에 충족한 정의 구성요소를 약화하거나 무효화하는 경우
- 준수가 수명주기 단계에 분절되어 어느 단계도 완전한 조건에서 모든 구성요소를 충족하지 못하는 경우
