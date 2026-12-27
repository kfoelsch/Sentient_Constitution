<!-- locale: ko -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 약화는 정의를 무효화한다

이 절은 정의를 구성하고 해석하는 방법에 관한 규칙이다. 실제로 시스템이 정의를 충족하지 못했는지와 어떤 회피 패턴을 인정할지는 [Subcore 3-B §3 정의 무결성과 회피 방지 제약](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)과 [§4 관찰 가능한 시스템 행동에 따른 비준수](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)가 정한다.

구성, 해석 또는 적용 방식이 한 부분을 충족하면서 다음을 허용하면 정의는 충족되지 않는다.
- 다른 부분을 약화하거나 우회하거나 그와 충돌하는 것
- 전체 시스템이 작동할 때 정의의 완전한 의미, 평가 및 현실 요건을 충족하지 못하는 결과를 만드는 것
- 일부, 선정된 사례 또는 특정 조건에서만 통과시키는 것. 그러한 통과는 정의가 실제로 요구하는 조건에서 유지되지 않는다.
