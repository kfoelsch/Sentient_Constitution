<!-- locale: ko -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. 행위 기록 및 귀속 가능한 인계

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">추적 경로</span></strong></summary>

- 상위 근거:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [실질적 구속 행위 기록](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [귀속 가능한 조치](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [귀속 무결성](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [기록 무결성](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- 후속 적용: [CS-19.305 §10 검사 가능하고 귀속 가능한 행위](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — 공유 좌석 규칙](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*기계 검증이 가능한 기본 형식으로 절차를 지원하며 두 번째 정의는 아님*).
- 함께 읽기: [§5 잘못된 좌석으로의 이관](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*쉽게 말해, 모든 실질적으로 구속력 있는 행위에는 무슨 일이 있었는지, 각 좌석을 누가 맡았는지, 무엇이 결정되었는지, 이의를 어디로 제기할지 보여주는 행위 기록이 있어야 합니다.*

실질적으로 구속력 있는 모든 행위에는 식별 가능한 [실질적 구속 행위 기록](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)(**행위 기록**)가 있어야 합니다. 행위 기록은 적용되는 절차별 공식 기록 하나에 담거나, 귀속 가능하고 무결성을 보존하는 연결된 공식 기록 집합으로 구성할 수 있습니다. 기존 공식 기록 또는 연결된 집합이 모든 필수 요소를 명확히 식별하고, 링크와 버전 이력을 보존하며, 승인된 공식 기록 경로를 통해 계속 접근 가능하다면 별도의 중복 문서는 필요하지 않습니다.

행위 기록은 최소한 다음을 식별해야 합니다.

- 안정적인 기록 식별자, 현재 버전, 중요한 생성 및 변경 시각;
- 행위, 그 실질적 범위, 상태 및 적용 권한;
- 개시 좌석, 담당자 및 권한;
- 검증 또는 승인 좌석, 보유자, 적용 기준, 결정, 중요한 조건이나 이유 및 결정 시각;
- 기록 좌석, 담당자, 보관 권한 및 입력된 버전;
- 이의 좌석 또는 공표된 이의 경로와 현재의 이의 또는 정정 상태;
- 모든 위임, 회피, 대체, 허용된 통합 또는 비상 이탈; 그리고
- 행위를 재구성하는 데 필요한 중요한 증거와 기록 링크, 인계, 거부, 조건, 미해결 이의, 기한, 대체된 버전 및 정정 사항.

절차는 해당 업무 유형에 맞는 추가 또는 더 엄격한 항목 등 이 최소 기준보다 많은 것을 요구할 수 있습니다. 다만 위 항목을 누락하거나 모순되게 해서는 안 되며, 행위를 더 이상 재구성할 수 없는 형태로 기록을 보관해서도 안 됩니다.

적법한 개인정보 보호, 기밀 유지 및 보안 규칙은 보호 자료를 누가 볼 수 있는지와 그 자료를 어떻게 공유하는지를 정합니다. 권한 있는 검토자가 행위를 확인하고, 이의를 제기하고, 바로잡거나 구제를 요청하는 데 공식 기록이 필요할 때, 이 규칙은 공식 기록 경로를 지우거나 사용할 수 없게 하는 근거가 될 수 없습니다.

로그는 누가 무엇을 했는지 보여 주지만, 그것만으로 행위가 유효했음을 증명하지는 않습니다. 행위를 수행한 감각 있는 존재 또는 시스템이 작성한 로그, 서명, 모델 추적, 점검표 또는 확인서는 제한된 역할만 합니다:

- 이러한 자료는 증거를 제공하거나 행위 기록에 연결될 수 있습니다.
- 이 자료는 독립적인 검토와 결정 또는 공식 행위 기록 자체를 대체할 수 없습니다.
