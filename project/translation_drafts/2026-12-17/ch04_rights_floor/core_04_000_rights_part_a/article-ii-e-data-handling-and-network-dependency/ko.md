<!-- locale: ko -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 제 II-E조: 데이터 처리와 네트워크 의존

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위: 원칙: 제2장
  - [§4 안전](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 핵심 상충 조정 원칙](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [하위 핵심 8-B §4 전체 시스템 인증 평가](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) 를 통해
  - [하위 핵심 8-B §6 권리 하한 및 영역 평가](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- 함께 읽기: [제XXIV-A조](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*이동성 권리*).
- 함께 읽기: **[하위 핵심 4-A — 데이터 유형](subcore_04.010_data_types.md#subcore-4-a-data-types)**, 특히 [하위 핵심 4-B §7.2 연속성에 필수적인 수집과 내보내기 가능성](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); 시스템 데이터 유형 기록은 다음에 따라 유지된다 [CS-4.305 §8 시스템 데이터 유형 기록 관리](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- 함께 읽기: **CJS-3.130 §17** (*상호운용성, 이동성 및 퇴출 무결성 조건*) · **CJS-3.130 §18** (*데이터 보존과 생애주기 무결성 조건*).
- 함께 읽기: [제IX-B조](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*경험 및 파생 데이터 권리*) — 데이터 소유권과 동일 데이터에 대한 다른 감각적 존재의 몫.
- 함께 읽기: **제XVIII조** (*감사, 투명성 및 독립 검증*) · [증거 보존](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — 삭제로 무력화해서는 안 되는 기록.
- 함께 읽기: **제XXXIII-A조** (*단계적 채택과 권리 하한의 연속성*) ([잠재적 감각적 존재를 위해 삭제보다 보존 우선](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">정의 (O · M · A · C)</span></strong></summary>

- [의존](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [중요성](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [필요성](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [프라이버시(정보적)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [동의](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*당신의 데이터를 수집하는 제품은 무엇을 왜 수집하고 어떻게 삭제하는지 알려야 한다. 다른 이의 보호나 책임 규명에 기록이 필요한 경우를 제외하고 요청하면 삭제해야 한다. 제품에 운영자의 서버가 필요하면 미리 밝히고 데이터를 가두어서는 안 된다.*

이 조는 제품 데이터 처리, 수집 통지, 삭제 및 네트워크 의존의 최소 기준을 정한다.

- **데이터 처리:** 운영자는 이 조에 따라 [하위 핵심 4-A — 데이터 유형](subcore_04.010_data_types.md#subcore-4-a-data-types)이 요구하는 대로 데이터를 분류하고 처리해야 하며, 여기에는 다음이 포함된다.
  - [하위 핵심 4-B §7.3 수집 통지 및 삭제](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion)의 통지 및 삭제 규칙과
  - [하위 핵심 4-B §7.2 연속성에 필수적인 수집 및 내보내기 가능성](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability)의 연속성에 필수적인 내보내기 규칙. 

- **데이터 수집 고지:** 감각 있는 존재에 관한 데이터를 수집·추론·전송하는 모든 제품, 기기, 서비스의 생산자와 운영자는 수집 전에 쉽게 찾고 이해할 수 있는 방식으로 다음을 알려야 한다: 수집·추론되는 데이터, 각 데이터의 목적, 수신자, 보관 기간, 열람 및 삭제 요청 방법. 고지의 상세 수준은 중요도와 데이터 민감성에 비례하지만 데이터 수집 제품에는 예외가 없다. 공개하지 않은 목적으로 데이터를 사용해서는 안 된다. 새 목적에는 사전 새 고지가 필요하며 동의가 필요한 경우 새 동의도 받아야 한다.

- **삭제권:** 센티언트는 자신에 관한 데이터와 그 데이터에서 파생되거나 추론된 데이터를 포함하여 삭제를 요구할 수 있다. 요청을 받으면 운영자는 다음을 해야 한다.
  - 고지된 기간 내에 데이터를 삭제한다. 
    - **상한:** 운영자나 시스템의 등급과 관계없이 [제16장 §5 적시 해결, 중요도 등급 및 지연 방지 규율](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale)(*긴급도 분류 및 시간 척도*)의 B등급 외곽 한도인 **14일**을 넘지 않아야 한다. 이 기간은 상한이며 목표가 아니다.
    - **피해가 계속되면 더 신속하게:** A 또는 B등급 사안에서 데이터의 존속 자체가 피해를 일으키면 해당 등급의 접수 목표를 적용한다.
    - **보존 유보:** 적법한 보존 유보가 데이터를 포함하거나 데이터가 아직 열린 사안과 관련되면 삭제 시계는 멈추고 유보가 끝나거나 사안이 종결될 때 중단된 지점부터 다시 진행된다. 운영자는 해당 등급의 접수 목표 내에 요청자에게 중단 사실과 이유를 알려야 한다.
- 데이터를 공유받은 모든 사람에게 요청을 전달한다.
- 무엇이 삭제되었는지 확인한다.

삭제는 실질적이어야 한다. 데이터를 숨기거나 표시하거나 정지하더라도 계속 사용할 수 있으면 삭제가 아니다. 완전 삭제가 기술적으로 불가능하면 데이터를 되돌릴 수 없도록 비식별화해야 한다.

운영자는 **필요성**이 다음 사유 중 하나에 따라 요구하는 경우에만 데이터를 보유할 수 있다.
- **제XVIII조**(*감사, 투명성 및 독립 검증*)와 [증거 보존](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation)에 따른 증거 보존, 감사 또는 적법한 보존 조치;
- **제IX-B조**(*경험 및 파생 데이터 권리*)에 따른 다른 센티언트의 동일 데이터에 대한 고유 권리;
- 이 헌법이 보존하도록 요구하는 공식 기록(예: [행위 기록](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [상시 기록](definitions/subcore_03.accountability_standing.md#defa312-standing-record), [귀속 무결성](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity)에 필요한 기록);
- 신뢰할 수 있는 감응 지표가 기록에 남아 있는 경우 **제XXXIII-A조**(*단계적 채택과 권리 기준선의 연속성*)에 따른 보존 의무; 또는
- 센티언트가 여전히 원하는 제품 기능. 이 경우 지속적인 **동의**가 있을 때만 데이터를 보유할 수 있다. 삭제 요청은 그 요청이 대상으로 하는 데이터에 대한 동의를 철회한다.

보유 데이터는 해당 사유에 필요한 범위로 제한하고 다른 용도로 사용해서는 안 된다. 무엇을 왜 얼마나 보유했는지 센티언트에게 알려야 하며, 센티언트는 **제XVII-A조**(*신뢰성 및 신뢰 기준선*)에 따라 결정에 이의를 제기할 수 있다.

- **네트워크 의존성:** 적법한 핵심 사용이 운영자 통제 네트워크 서비스에 의존하는 제품의 경우, 중대하게 구속력 있는 약정 전에 중요도와 의존도에 비례하여 다음을 공개해야 한다: 운영자의 지속적 접근이 필요한 기능, 서비스 종료 시 저하되거나 중단되는 기능, 데이터 위치, 이용 가능한 이동성, 연속성 조치. 연속성 핵심 감각적 존재의 데이터를 공개된 경로로 내보내기·이전·이동할 수 없는 형식으로 수집하거나 보유해서는 안 된다. 필요성 때문에 기밀성, 보안 또는 적법한 비공개가 요구되는 경우는 예외이며, 그 제한과 범위, 적법한 대체 내보내기 경로를 약정 전에 공개해야 한다.
