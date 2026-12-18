# Def.A-S3.6 기록 관리인

검토되지 않은 AI 지원 번역 초안입니다. 영어 원문 SHA-256 `78f73d7ee05bc71cacdc70b544bc29c433ddf04c353ee06225b3dff6ac5d7ad1`. 차이가 있을 경우 영어 원문이 우선합니다.

<details>
<summary><strong>추적 정보</strong></summary>

- 후속 문서:
  - [서브코어 10-B §7 기록 보관 및 개시 권한](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority) (S10-B §7);
  - [제5장 §6 헌장 역할 지도와 지위 기록 보관](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
  - **CI-6.205 §6** (*시스템 및 기관 헌장 내용, 검토 및 구성 템플릿*); 및
  - [서브코어 10-B §9.4 대체 기록 관리인](../subcore_10.020_standing_assessment.md#94-backup-record-custodian).
- 클러스터 구성요소: [거버넌스 아키텍처, 분권화 및 집중](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- 함께 읽기:
  - [기록 좌석](governance_architecture.md#defa-s37-record-seat),
  - [기록 개시 권한](governance_architecture.md#defa-s38-record-opening-authority),
  - [지위 기록](standing.md#defa312-standing-record),
  - [이의 좌석](governance_architecture.md#defa-s31-contest-seat),
  - [중요 통제선](governance_architecture.md#defa-s48-material-control-line),
  - [헌장 역할 지도](systems_institutions_charters.md#defc-s92-charter-role-map), 및
  - [증거 보존](transparency_and_audit.md#defo13-evidence-preservation).
- 계층: [서문 §3.2](../core_00.000_preamble.md#32-governance-layers)에 따라 [헌법 계약 계층(CCL)과 이해관계자 시스템 참여(SSP)](../core_00.000_preamble.md#32-governance-layers) 모두에 적용됩니다.

</details>

*쉽게 말해: 기록 관리인은 권한 기관이 승인한 뒤 지위 기록을 입력하고 보관하며 수정하는 기관입니다. 검증된 내용을 보존합니다. 스스로 검증하거나 이의를 심리하지 않습니다. 공식 기록의 대상, 청구인, 이의 제기자 또는 그들을 통제하거나 그들에게 통제받는 자가 될 수 없습니다.*

- **정의**
  - **범위:**
    - **포함:** [지위 기록](standing.md#defa312-standing-record)의 [기록 좌석](governance_architecture.md#defa-s37-record-seat)을 맡는 기관입니다. 승인된 각 버전을 입력하고 보유하며, 버전 관리를 하고, 이의 제기 경로를 공개하며, 공식 기록의 연속성을 책임집니다. [헌장 역할 지도](systems_institutions_charters.md#defc-s92-charter-role-map)에 따라 배치되거나, 하나의 공식 기록에 대한 대체 보유자이거나, 대체 기록 관리인일 수 있습니다([서브코어 10-B §9.4 대체 기록 관리인](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)).
    - **규칙:** 지위 기록의 기록 좌석을 책임지는 기관을 지정합니다.
    - **항변이 되지 않음:** 사본 보유자나 등록 담당자라는 사실만으로 기록 좌석을 맡는 것은 아닙니다.
  - **범위 밖:** 검증하고 승인하는 [기록 개시 권한](governance_architecture.md#defa-s38-record-opening-authority). 이의 좌석. 제출하고 접수증을 발급하는 등록 담당자. 공식 기록에 대한 권한 없이 우연히 보관하거나 사본을 보유하는 행위.
- **측정 및 평가**
  - **주요 측정:** [책임성 측정 계열](apex_accountability_leg.md#measuring-accountability)과 [감독 측정 계열](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family)을 함께 사용하여 각 지위 기록을 대상, 청구인, 이의 제기자로부터 독립된 명명된 기관이 완전한 감사 추적과 함께 보유하는지 확인합니다.

    **주요 평가:** 각 공식 기록과 각 버전의 보유자를 확인합니다. 관리인이 행동하기 전에 지정되었는지, 대상·청구인·이의 제기자의 [중요 통제선](governance_architecture.md#defa-s48-material-control-line) 밖에 있는지, 동일한 공식 기록의 권한 기관이 아닌지, 버전 이력과 공개된 이의 제기 경로를 유지하는지 확인합니다.
  - **보조 측정:** [증거 보존](transparency_and_audit.md#defo13-evidence-preservation), [귀속 무결성](accountability_and_redress.md#defa-s13-attribution-integrity), [감사 가능성](transparency_and_audit.md#defo11-auditability), [이의 제기 가능성](accountability_and_redress.md#defa-s16-contestability) — 무결성, 재구성 및 정정을 위한 보조 측정입니다.

    **보조 평가:** 이의가 접수 즉시 기록되었는지, 이해 충돌이나 공백이 생겼을 때 전체 기록과 함께 보관 책임이 이전되었는지, 관리인이 효력을 부여하지 않고 이의 제기 경로를 차단하지 않았는지 확인합니다.
- **유지되어야 할 사항**
  - **주요 실패:** 다음 중 어느 하나라도 해당하는 경우
    - 관리인이 대상, 청구인, 이의 제기자이거나 그들의 중요 통제선 안에 있음
    - 동일한 공식 기록을 직접 검증하거나 그에 대한 이의를 심리함
    - 어떤 권한 기관도 승인하지 않은 버전을 입력함
  - **보조 실패:** 보관이 중단됨, 이의가 접수 시 기록되지 않음, 이전 중 감사 추적이 사라짐, 대상의 협조를 입력 조건으로 삼음, 또는 헌장 당사자가 통제하는 경로로 대체 관리인을 선택·임명·재정 지원함.

<a id="record-custodian-a"></a>
<a id="record-custodian-c"></a>
