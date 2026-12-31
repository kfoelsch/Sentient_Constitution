<!-- locale: ko -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. 기록 보관과 개시 권한

<details>
<summary><strong><span style="color: #2563eb;">참조 경로</span></strong></summary>

- 상위 참조:
  - **원칙:**
    - [장 6 §3 4석 헌법요건](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*이 절이 지위 기록에 적용하는 원칙 요건으로 여기서 축소 불가*);
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **이 파일:**
    - [§4.2](#42-silence-is-the-default) (*검증 개시 조건, 대상 통지*);
    - [§6.1](#61-minimum-record-contents) (*최소 내용*);
    - [§6.4](#64-versioning) (*버전 관리*);
    - [§4.7](#47-forum-boundary) (*포럼은 개시, 갱신, 정정, 보류 가능*);
  - **정의와 증거:**
    - [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*기록, 검증과 추적성*);
    - [Evidence Preservation](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*증거 보관 연쇄*).
- - 사중 요소: **책임성**(각 기입의 지정 책임자), **감독**(자기 주장을 스스로 검증하지 않음). 주목표: **번영**과 **연속성**.
- 함께 읽기:
  - **시스템 및 기관 헌장:**
    - [*System Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) and
    - [*Institutional Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*역할 지도가 해당 범위의 개시 권한자와 보관자를 명시하는 공표 범위 문서*);
    - [장 5 §6 헌장 역할 지도와 궤적 기록 보관](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6**(*시스템 및 기관 헌장 내용, 검토, 형성 양식*) — 지위 기록 보관 필드;
  - **자리와 역할 지도:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*헌장 역할 지도 필수 자리 배치, 직무 분리*);
    - **CI-6.205 §2** (*기능 분리와 자리 배치, 기관 자리 배치*);
    - **CI-6.205 §3** (*권한 계통과 위임 통제*);
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — 네 기록 자리를 유형 1~4로 정하고 잘못된 자리 규칙 적용;
  - **조사와 예비:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) and
    - **CF-15.435 §9** (*기록, 회부와 예비 경로*) 검증 판단 인계용;
    - [Subcore 15-A — §6 Lead-Default Limits](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*자기 판단 방지 예비*);
  - **관리 책임:**
    - [CS-19.305 §10 inspectable attributable action](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*승인자, 로그는 지위 기록이 아님*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*중지, 거절, 기록, 상향 회부*).
- 하위 참조: [§8](#8-handling-a-standing-record) (*보관 확정 후 보유자의 기록 처리*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*질문 3 효과는 귀속 기록으로 추적됨*).

</details>

<br>

*쉽게 말해 이 절은 [장 6 §3 4석 헌법요건](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement)의 네 자리 규칙을 지위 기록에 적용한다. 변경 요청, 사실 검증, 기록 기입과 보관, 이의 심리는 별도 업무이며 검증한 사무실은 기입하거나 이의를 심리하지 않는다([§7.1 직무 분리](#71-separation-of-duties)). 시스템 또는 기관 헌장은 [장 5 §6 헌장 역할 지도와 궤적 기록 보관](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody)의 헌장 역할 지도에서 각 자리를 명시한다. 이 절은 기록별 배제([§7.4 자기 보관 금지](#74-no-self-custody)), 운영자와 이해관계자 구별([§7.5 대상별 두 지위 기록 유형](#75-two-kinds-of-standing-record-by-subject)), 단일 기록의 이해충돌([§7.6 단일 지위 기록의 이해충돌 보관자](#76-conflicted-custodian-on-a-single-standing-record)), 미지정 자리의 경로([§7.7 시스템 또는 기관 헌장이 자리를 미지정할 때](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)), 헌장이 적용되지 않는 경우([§7.8 시스템 또는 기관 헌장이 적용되지 않을 때의 대안](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)), 비공식 소규모 업무에 맞춘 적용([§7.9 비공식 및 소규모 기록](#79-informal-and-small-scope-records)), 자리 보유자의 기준([§7.10 지위 기록 자리를 누가 맡을 수 있는가](#710-who-may-hold-a-standing-record-seat))을 다룬다. [§8 지위 기록의 처리](#8-handling-a-standing-record)은 보관 확정 후 처리를 다룬다.*

