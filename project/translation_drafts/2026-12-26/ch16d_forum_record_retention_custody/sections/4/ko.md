<!-- locale: ko -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. 보존 등급과 물리 백업


*쉽게 말해 포럼 사건 기록의 각 항목은 작성 시 통상 또는 비통상으로 표시된다. 종결 시 비통상 항목마다 포럼 자체 시스템과 분리된 오프라인 물리 백업을 두고 가장 중요한 항목은 여러 지역에 보관한다.*

시스템은 **CF-15.465 §4**(*필수 필드*)의 **보존 등급** 필드에 따라 포럼 사건 기록의 각 항목 작성 시 보존 등급을 표시한다. [제2장 §15.5 자동화](core_02.040_stewardship_capacity_principles.md#155-automation)에 따라 등급은 규칙으로 정하며 공직자의 선택이 아니다. 높일 수만 있고 낮출 수 없으며 변경마다 기록한다.

**통상.** 항목 상실이 누구의 권리, 구제, 이의제기 또는 감사 능력도 바꾸지 않고 다른 보존 항목으로 완전히 재구성할 수 있을 때만 통상이다. 접수 확인, 일정·알림 통지, 상태 경보, 중복 분류 기록이 예다.

**비통상.** 나머지 모든 항목은 비통상이며 의심스러우면 비통상으로 처리한다. 등급과 무관하게 다음은 비통상이다.

- 사건을 종결하거나 본안 판단에 영향을 주는 결정, 명령 또는 이유를 명시한 기록.
- [당사자 적격 기록](definitions/subcore_03.accountability_standing.md#defa312-standing-record)을 개시하거나 수정하거나 시스템 또는 기관 인증 기록을 확인, 수정 또는 철회하는 사건.
- 당사자를 넘어 구속력이나 선례 효력이 있는 포럼 사건 기록 항목. 판정 질문, 헌법 판단, 정합성 판정, 집단 전체 또는 구조적 구제가 이에 해당한다.
- 비상, 잠정, 보류 또는 제한 명령과 자유, 안전, 돌이킬 수 없는 손실에 관한 사건. 실존 위험과 생태 회복 역량을 포함한다.
- 제한 증거 사건과 보호 대상 감각 주체에 관한 포럼 사건 기록 항목.
- 포획, 회피 실패, 예비 경로, 포럼 계열 포획, 연속성 발동, 역량 실패 등 무결성 사건.
- 감각 지위 판정 기록.
- **CF-15.465 §7**(*공표, 보존 및 대조*)에 따라 저하 운영 중 종이나 오프라인으로 작성한 기록.
- 이의제기, 항소 또는 2차 심사가 계류 중일 때 앞선 처분이나 종결을 기록한 항목. 물리 백업상 사건은 심사 계류가 없는 최종 처분 때만 종결된다.

**물리 백업.** 포럼 자체 시스템과 분리해 오프라인으로 보관하는 내구성 있는 사본이다. 종이나 한 번만 쓸 수 있는 오프라인 매체를 사용해 포획, 장애, 랜섬웨어가 접근하지 못하게 한다.
- **시점:** 심사가 계류되지 않은 최종 처분으로 종결할 때 시스템은 각 비통상 포럼 사건 기록 항목의 물리 백업 하나를 만든다. 별도 요청은 없다. 재개되면 이후 추가 항목은 다음 종결 때 백업한다.
- **조기 사본:** 종결 전에 포럼 디지털 시스템이 손상되거나 **CF-15.450**(*포럼 연속성*)에 따라 연속성이 발동되면 지금까지의 비통상 항목을 즉시 백업한다.
- **디지털 사본과의 연결:** 각 물리 백업에는 디지털 항목과 연결하는 해시가 있으며 **CF-15.450 §10**(*훈련 및 시험*)의 훈련에서 복원을 시험한다.
- **보관처:** 공개 부분은 [헌법 도서관](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library)에, 제한 부분은 [헌법 기록보관소](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive)에 보관하며 [§5 헌법 도서관과 헌법 기록보관소](#5-constitutional-library-and-constitutional-archive)에 따른다.
- **이관 시:** **CF-15.415 §12**(*이관 절차*)에 따른 이관에서 보존 등급은 포럼 사건 기록과 함께 이동하며 사건은 마지막 주관 포럼에서 한 번 종결된다.

**필수 기록.** 다음은 [필수 기록](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record)이며 이들 없이는 헌법 질서를 재건할 수 없다.

 - 헌법 판단과 일반 법리. 법리를 정하는 정합성 판정과 **헌법** 포럼이 결정한 판정 질문을 포함한다.
 - 시스템 또는 기관 인증 기록을 확인, 수정 또는 철회하는 포럼 결정.
 - 감각 지위 판정 기록과 실존 위험에 관한 판정.
 - 포획, 연속성 발동, 복원 및 대조 기록.
 - 헌법 도서관과 헌법 기록보관소의 등록부와 색인. 각 물리 백업을 디지털 항목에 연결하는 해시를 포함한다.
 - 각 [헌법 충돌 기록](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record)과 필수 요소 및 연결. 적용되는 접근 제한을 보존한다.
 - 채택 사슬의 채택 기록과 [제23장 §3.2 보관 연계](core_22.000_incorporation.md#32-custody-chain)이 요구하는 보관 기록.
 - 기여 축 또는 위반 축에서 5 이상인 각 [당사자 적격 기록](definitions/subcore_03.accountability_standing.md#defa312-standing-record). 물리 백업은 [하위 본문 10-B §8.5 물리 백업과 인증 사본](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies)을 따른다.
 - [하위 본문 7-I §7.2 주요 영향자 기록](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record)에 따라 공개공시실이 보관하는 각 주요 영향자 기록.
 - [제XXVI-D조](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers)(*예외 권한의 행위 기록*)에 따라 요구되는 각 예외 권한 행위 기록. 적용되는 비밀유지 및 접근 제한을 보존한다.

필수 기록의 물리 백업은 서로 다른 지역의 최소 세 장소에 서로 다른 보관자가 보관한다. 하나의 재난, 압수, 법적 명령 또는 포획이 모든 사본에 미치지 못하게 한다. 채택자가 여럿이면 봉인 사본을 서로 교환해 더 보관하도록 권장하며 각 교환은 원본의 접근 제한을 유지한다.
