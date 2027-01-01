<!-- locale: ko -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. 의존 유형(Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">출처</span></strong></summary>

- 상위: [하위 핵심 8-B 시스템 정합 인증 평가](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- 함께 읽기: [시스템 분류 기록](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*쉽게 말해 시스템 등급은 걸린 이해의 크기를, 의존 유형은 타인이 얼마나 의존하고 대체가 얼마나 어려운지를 나타낸다. 둘 다 기록한다.*

모든 시스템에 다음 의존 유형 중 하나 이상을 부여한다:

| 의존 유형 | 타인의 의존 방식 | 대체 가능한가? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — 절대 의존** | 잃으면 즉시 또는 거의 즉시 생존 조건을 잃는다 | 아니오: **생존 관련** 시간 내 실행 가능한 대비책, 중복 또는 대체가 없다 |
| <a id="dep-b-operational-dependency"></a>**Dep-B — 운영 의존** | **정상적으로** 기능하려면 필요하다 | 예, 생존 관련 시간 내 |
| <a id="dep-c-broad-dependency"></a>**Dep-C — 광범위 의존** | 참여자나 시스템 사이의 조정, 상호작용, 결과를 실질적으로 형성하거나 더 큰 인구집단, 조직, 시스템이 **광범위하고 지속적으로** 의존한다 | 대체는 어려울 수 있으나 없어도 핵심 기능을 유지할 수 있다 |
| <a id="dep-l-limited-dependency"></a>**Dep-L — 제한적 의존** | **한정된** 맥락에서만 의존한다 | 예, 합리적 시간과 노력으로 시스템 영향 없이 가능하다 |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — 실질적 외부 의존 없음** | 사적 단위나 자발적 참여자 밖에서는 아무도 의존하지 않는다 | 대체가 필요 없다 |

다음과 같이 의존 유형을 찾아 기록한다:

- **가장 강한 의존 사용:** 정상, 저하, 대립적 조건을 본다. 의존 사슬, 시스템 공동 작용, 다수 시스템의 누적에 따른 의존도 포함한다.
- **시스템 등급 옆에 기록:** [시스템 분류 기록](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) 에는 둘 다 명시한다. 문자는 흔히 같지만 한 결과가 다른 것을 대신하지 않는다. 예를 들어 대형 제조업체는 위험만으로 A등급이면서 구매자의 의존은 Dep-L일 수 있다.
- **사용처:** 의존 유형은 중요 시스템 관리자를 정하는 데 도움이 된다 ([하위 핵심 9-A §6 관리자로서 분류](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) 및 구성요소에 더 가벼운 의무를 부과할 수 있는지 ([CS-8.305 §7 분류 거버넌스, 공개 및 이의](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
