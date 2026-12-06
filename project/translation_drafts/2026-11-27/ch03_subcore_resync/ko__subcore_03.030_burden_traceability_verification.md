<!--
Draft provenance
- Locale/variety: ko (see translations/ko/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.030_burden_traceability_verification.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ko/core_04_burden_traceability_verification.md (old Chapter Four burden/traceability/verification); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-C burden/traceability/verification. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<a id="chapter-four-burden-of-proof-traceability-and-verification"></a>
# 제4장: 증명 부담, 추적 가능성, 확인

<details>
<summary><strong><span style="color: #2563eb;">코퍼스에서의 위치(비운영): 파일 구조와 읽기 규칙</span></strong></summary>

> 이 파일은 [영어 제4장](../../core_04.000_burden_traceability_verification.md)의 **독자 언어 시험본**입니다. 감지자 헌법의 구속력 있는 부분이 **아닙니다**. 두 번째 헌법이 **아닙니다**. 배포판이 **아닙니다**. `SC-Corpus-2026.08.09`에 **고정**되어 있습니다. 이 번역과 영어 원문이 어긋나 보이면, 번호 파일 [`core_04_burden_traceability_verification.md`](../../core_04.000_burden_traceability_verification.md)가 이깁니다. 읽기 순서와 판본 메타데이터는 [README.md](../../README.md)에 유지됩니다. 방법과 용어표: [translations/ko/README.md](README.md).
>
> **이전(이 언어):** [core_03_definition_integrity.md](core_03_definition_integrity.md)
>
> **다음(이 언어):** [core_05__definitions_home.md](core_05__definitions_home.md)
> **하위:** [제9장 — 시스템 정렬 인증](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification); [제11장 — 지위 기록](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened).
> **읽기 호:** §1 부담 배분 → §2 추적 지도 → §3 관찰 가능성 → §4 보안 한도 → §5 증거 표준 → §6 인증 층 경계 (비운영)

</details>

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(비운영): 제4장이 사는 곳과 여기에 남는 것</span></strong></summary>

> 이것이 사는 곳 (안내):
> - **사원(四元) 지도:** 부담 배분, 증거, 추적 가능성, 관찰 가능성, 확인은 [전문](core_00_preamble.md#전문--기초-요건)에서 세운 [헌법 사원(四元)](core_00_preamble.md#constitutional-tetrad)의 **감독** 다리와 **책무** 다리를 시행한다; **참여**는 **3**절과 **4**절 아래의 실무 관찰 가능성과 독립 이의를 통해, 실질로 요구되는 곳에서. 요건은 [실질 이해관계](core_00_preamble.md#material-stake)에 맞춰 세기 조절된다.
> - **헌법상 담당:** 입증 부담 배분, 준수 증거, 정의 추적성, 관찰 가능성, 보안 제약을 받는 검증. 이 장과 함께 읽는 지위 기록 및 검증된 입력 규율은 **제11장**이 담당한다.
> - **시행 주관자:** 지정된 시행 파일에서의 배치, 데이터 취급, 보증 기계는 이 규칙과 일관되게 남아야 하며, 코퍼스가 이미 더 엄격한 규칙 논리를 제공하는 곳에서는 더 엄격해도 된다.
> - **관할 이전 금지 규칙:** 이 장은 입증 부담, 추적, 관찰 가능성, 보안 한계, 증거만을 다룬다. 제5장 정의, **제12장**의 기여 또는 지위 측정, 제14장의 반헌법적 위법행위 기준을 다시 서술하지 않는다. 검증된 비준수의 지위 절차 회부는 [제3장 §3 — 비준수 판단 프로필](core_03_definition_integrity.md#3-non-compliance-finding-profiles)과 [제11장 — 지위 기록](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened)이 정한다. **§6**은 제2장에서 제4장까지와 [제9장 — 시스템 정렬 인증](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)의 차이를 밝힌다.

</details>

<br>

제4장은 **부담 배분, 준수 증거, 정의 추적 가능성, 관찰 가능성, 보안 제약 확인**의 헌법 주관자다.

*쉬운 말로: 규칙을 따른다고 말하면, 그것을 증명해야 합니다 — 그리고 이 헌법이 정의하는 것에서 감지자가 실제로 관찰할 수 있는 것으로의, 분명하고 점검 가능한 경로를 보여야 합니다.*

<!-- Staging translation of pinned Subcore 3-C §§1–2; source commit da1576d8d; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **현행 출처 §§1–2의 스테이징 추가분(미통합)** This block translates the pinned current-source sections. It remains separate from the unchanged legacy body below; it does not renumber that body or establish whole-file fidelity.

<a id="purpose-role-and-scope"></a>
#### §1 목적, 역할 및 범위

*쉽게 말해, 규칙을 따른다고 주장하는 자는 한 번의 5단계 점검으로 이를 입증하고, 헌법의 정의에서 감지자가 실제로 관찰할 수 있는 것까지 명확하고 확인 가능한 경로를 보여야 한다. 증거는 현실에 기반하고 실제로 살펴볼 수 있으며 다른 사람도 검증할 수 있어야 한다. 보안상 공개 방법이나 시점이 제한되어도 마찬가지다.*

**목적:** Subcore 3-C는 준수 주장을 신뢰에 맡기지 않고 다른 사람이 확인할 수 있게 한다. 시스템이 준수한다고 주장하는 자가 입증해야 한다. 증거는 적용되는 각 정의의 요구사항과 시스템의 실제 행위를 연결하고, 시스템 외부의 감지자가 조사하고 시험할 수 있어야 한다. 보안은 공개 방법·시점·대상을 제한할 수 있지만 증거 제시 의무를 없애지 않는다.

**역할과 범위:** [Subcores 3-A–3-C](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements)는 모든 준수 주장에 적용되는 규칙을 정한다. 3-A와 [3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)의 정의 메커니즘과 정의 자체는 고정된 것으로 취급한다. [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions)가 개요를, Subcore 3-D–3-O가 전체 정의를 제공하며 [나침반](core_03.000_definitions_home.md#6-compass-and-definition-map)에 목록이 있다. 이 규칙은 Chapter Eight의 인증과 Chapter Fourteen의 Standing Records에 쓰이는 검증된 사실에 적용된다. 유효한 인증도 3-A–3-C를 우회하지 못한다(§7).

**범위:** §3 입증 책임 배분, §4 추적 가능성, §5 관찰 가능성, §6 보안 제약 아래 검증, §7 준수 증거 기준, §8 시스템 정렬 인증과의 관계. 인증 절차는 [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation), 정의의 의미는 Chapter Three, Standing Records와 효과는 [Subcore 10-B](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)에 맡긴다.

<a id="why-the-burden-of-proof-exists"></a>
#### §2 입증 책임이 존재하는 이유

*준수한다고 주장하는 자가 이를 보여야 한다. 시스템으로 피해를 입은 감지자는 무엇이 잘못되었는지 입증할 증거를 갖지 못하는 경우가 많다.*

피해를 입은 감지자는 대개 시스템 작동 방식에 대해 가장 적게 알고, 운영자는 가장 많이 안다. 피해자가 입증 책임을 지면 많은 실패를 드러낼 수 없다. 그래서 준수를 주장하는 자에게 책임을 두고, 보안상 공개 방식이나 시점이 제한되어도 증거는 추적 가능하고 조사 가능하며 다른 사람이 검증할 수 있게 한다. 그래야 아무도 시험할 수 없는 약속으로 준수 주장을 대신하지 못한다.

**Grounded in:** [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad) — [Accountability](subcore_03.040_apex_accountability_leg.md#accountability) (the claimant must show compliance) and [Oversight](subcore_03.055_apex_oversight_leg.md#oversight) (evidence must be verifiable); [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) — [Flourishing](core_00.000_preamble.md#flourishing) and [Continuity](core_00.000_preamble.md#continuity); Chapter Two [§5 Truth](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) and [§15.4 Document at Action](core_02.040_stewardship_capacity_principles.md#154-document-at-action); Chapter Four [Article XVII](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification) and [Article XVII-A](core_04.020_rights_part_c.md#article-xvii-a-auditability-and-observable-evidence).

<!-- Staging translation of pinned Subcore 3-C §3; source commit da1576d8d; source anchor #3-exclusive-enforcement-and-burden-allocation; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **현행 출처 §3의 스테이징 추가분(미통합)** 이 블록은 고정된 현재 출처의 §3을 번역한다. 아래의 변경되지 않은 기존 번역과 분리되어 있으며, 기존 본문의 번호를 바꾸거나 파일 전체의 충실성을 입증하지 않는다.

<a id="staging-current-source-3-exclusive-enforcement-and-burden-allocation"></a>
#### §3 배타적 집행과 입증 책임 배분

*쉬운 말로: 준수를 주장하는 자는 하나의 5단계 점검을 거쳐 이를 증명해야 합니다. 어느 한 단계라도 빠지면 그 주장은 실패합니다.*

이 절은 입증 책임을 누가 지는지와 이 장이 어떻게 집행되는지를 정합니다.

- **주장자에게 놓인 입증 책임:** 준수를 주장하는 시스템이나 행위자가 준수를 입증할 책임을 집니다.
- **배타적 집행 경로:** 이 장의 다른 곳에서 참조하는 모든 평가 기준은 오직 이 장 §§1–6을 통해 집행됩니다.
- **통합 절차:** §§1–6은 하나의 검증 절차를 이룹니다. 어느 한 절에서라도 실패하면 전체 절차가 실패합니다.

순서대로 읽으십시오. 각 단계는 앞 단계에 이어지므로 어느 것도 건너뛰지 마십시오.

| 단계 | 쉬운 설명 | 절 |
| --- | --- | --- |
| **1 — 누가 입증하는가** | 준수한다고 주장하는 자가 입증 책임을 집니다 | [§3 배타적 집행과 입증 책임 배분](#staging-current-source-3-exclusive-enforcement-and-burden-allocation) |
| **2 — 지도를 제시하기** | 적용되는 정의에서 관찰 가능한 행동까지 이어지는 구조화된 추적 경로 | [§4 정의 추적 가능성 요건](#4-definition-traceability-requirement) |
| **3 — 점검 가능하게 하기** | 이론이 아니라 실제로 그 경로를 검증할 만큼 충분히 드러내야 합니다 | [§5 추적 가능성의 관찰 가능성 요건](#5-observability-of-traceability-requirement) |
| **4 — 보안 한계** | 실제 보안 한계는 허용되지만, 이를 구실로 차단해서는 안 됩니다 | [§6 보안 제약 아래의 관찰 가능성 및 검증 규칙](#6-security-constrained-observability-and-verification-rule) |
| **5 — 무엇이 증거인가** | 증거는 실제적이고 완전하며 독립적이고 지속되어야 합니다 | [§7 준수 증거 기준](#7-compliance-evidence-standard) |

**쉬운 언어에 대한 접근.** [Chapter Two §5.2 — 쉬운 언어 접근성(참여 및 관리 책무)](core_02.000_values_principles.md#52-plain-language-accessibility-participation-and-stewardship-duty)은 감지자가 다음을 위해 사용하는 거버넌스·재판·운영 자료에 적용됩니다.

- 권리를 행사하기;
- 결정에 이의를 제기하기; 또는
- 준수를 검증하기.

이에 따라 세 가지 규칙이 적용됩니다.

- 쉬운 언어는 Subcores 3-A부터 3-C까지의 요구사항을 바꾸거나 줄이지 않습니다.
- 쉬운 언어 버전이 3-A부터 3-C까지의 정의 또는 검증 규칙과 다르게 말하면, 쉬운 언어 버전이 아니라 해당 subcore의 규칙이 적용됩니다.
- 전문용어, 겹겹이 쌓인 복잡성, 또는 불투명성을 이용해 [이의제기 가능성](subcore_03.070_band_accountability.md#contestability)이나 [Article XVII: 감사, 투명성 및 독립 검증](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification)에 대한 접근을 막는 것은 이 장과 **Chapter Two §5.2 쉬운 언어 접근성(참여 및 관리 책무)**에 따른 비준수입니다.


<!-- Staging translation of pinned Subcore 3-C §4; source commit da1576d8d; source anchor #4-definition-traceability-requirement; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **현행 출처 §4의 스테이징 추가분(미통합)** 이 블록은 고정된 현재 출처의 §4를 번역한다. 아래의 변경되지 않은 기존 번역과 분리되어 있으며, 기존 본문의 번호를 바꾸거나 파일 전체의 충실성을 입증하지 않는다.

<a id="staging-current-source-4-definition-traceability-requirement"></a>
#### §4 정의 추적성 요건

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위:
  - [Subcore 3-C §3 — 배타적 집행과 입증 책임 배분](#staging-current-source-3-exclusive-enforcement-and-burden-allocation);
  - [Subcore 3-A §3 — 정의 구성요소와 공동 충족](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction);
  - [Subcore 3-A §4 — 정의 무결성 요건](subcore_03.010_definition_structure.md#4-definition-integrity-requirement);
  - [Subcore 3-B §3 — 정의 무결성과 회피 금지 제약](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints);
  - [Subcore 3-B §4 — 관찰 가능한 시스템 행동으로 인한 비준수](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) — 실체적 정의와 비준수 규칙을 다룬다. §4는 추적 지도 요건만 명시하며 그 규칙을 다시 말하지 않는다.
- 하위: [Subcore 3-C §5 — 추적 가능성 요건의 관찰 가능성](#5-observability-of-traceability-requirement); [Subcore 3-C §6 — 보안 제약 아래의 관찰 가능성 및 검증 규칙](#6-security-constrained-observability-and-verification-rule); [Subcore 3-C §7 — 준수 증거 기준](#7-compliance-evidence-standard).

</details>

<br>

*쉬운 말로: 적용되는 각 정의의 구성요소(O, M, A, C)에서 시스템이 실제로 하는 일까지 이어지는, 확인 가능한 지도를 보여야 합니다. 그런 다음 **§5**와 **§6**에서 누가 이를 검증할 수 있는지, 증명이 유효한지를 판단합니다.*

이 절은 **구조화된 추적 지도**를 요구합니다. 시스템 행동에 실질적으로 적용되는 모든 정의, 즉 실질적으로 요구되는 **Chapter Three**의 각 정의에 대해 지도는 각 구성요소를 **관찰 가능한** 행동 및 현실 세계의 효과와 연결해야 합니다.

- **무엇인가 (O)** — 그 용어가 무엇에 관한 것인지
- **어떻게 측정되는가 (M)** — 각 계층에 어떤 측정값이 적용되는지
- **어떻게 판단되는가 (A)** — 그 용어를 어떻게 평가해야 하는지
- **무엇이 성립해야 하는가 (C)** — 실제로 무엇이 참이어야 하는지

추적 지도는 다음 사항도 충족해야 합니다.

- 시스템 업데이트, 버전 변경, 배포 맥락 전반에 걸쳐 **유지**되어야 합니다. 시간이 지나도 추적을 유지하지 못하면 비준수입니다.
- Subcores 3-A와 3-B가 요구하는 운영 및 평가 조건 아래에서 **검증**되어야 합니다.
- 관찰하고 독립적으로 확인할 수 있는 용어로 제시되어야 합니다. 시스템이 보안 제한 아래에서 검증할 수 있을 만큼 공개되어 있는지, 증거가 충분한지 판단할 때는 **§§5–6**의 기준을 적용합니다.
- 양방향이어야 합니다. 즉,
  - 정의의 각 구성요소(O/M/A/C)는 실질적으로 관련되는 직접·간접·지연·집계 효과를 포함하여, 관찰 가능한 시스템 행동 및 효과에 연결되어야 합니다.
  - 실질적으로 관련되는 모든 시스템 행동은 빠짐없이 대표성 있게 지도화되어야 하며, 실질적으로 관련되는 행동이나 조건을 누락해서는 안 됩니다.

실질적으로 요구되는 **Chapter Three** 정의를 호출하거나 올바르게 적용하지 못하면 관련 평가, 증거, 준수 판정이 모두 무효가 됩니다. 부분적·선택적·비대표적인 추적은 비준수입니다.

---

<!-- Staging translation of pinned Subcore 3-C §5; source commit da1576d8d; source anchor #5-observability-of-traceability-requirement; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unreviewed. -->

> **현행 출처 §5의 스테이징 추가분(미통합)** 이 블록은 고정된 현재 출처의 §5를 번역한다. 아래의 변경되지 않은 기존 번역과 분리되어 있으며, 기존 본문의 번호를 바꾸거나 파일 전체의 충실성을 입증하지 않는다.

<a id="staging-current-source-5-observability-of-traceability-requirement"></a>
#### §5 추적 가능성 요건의 관찰 가능성

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 원칙: [Subcore 3-C §4 — 정의 추적 가능성 요건](#staging-current-source-4-definition-traceability-requirement).
- 하위: [Subcore 3-C §6 — 보안 제약 아래의 관찰 가능성 및 검증 규칙](#6-security-constrained-observability-and-verification-rule); [Subcore 3-C §7 — 준수 증거 기준](#7-compliance-evidence-standard).
- 함께 읽기: [Chapter Three 군집 정의(예견 가능성)](subcore_03.085_band_oversight.md#foreseeability) (S3-M) — 합리적으로 예견 가능한 조건에서 실제로 달성할 수 없는 이론상 검증 가능성은 비준수입니다.
- 함께 읽기: [Chapter Three 군집 정의(예견 가능성)](subcore_03.085_band_oversight.md#foreseeability) (S3-M) — 설계로 인한 불투명성은 최선의 경우가 아니라 합리적으로 예견 가능한 조건을 기준으로 평가해야 합니다.

</details>

<strong><span style="color: #2563eb;">정의:</span></strong> [예견 가능성](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*쉬운 말로: §4는 추적 지도를 요구합니다. 이 절은 권한이 있거나 영향을 받는 당사자가 이론상으로만이 아니라 실제로 지도를 확인할 수 있도록 시스템이 충분한 부분을 드러내야 한다고 요구합니다. 불투명한 구조, 외부 의존성, 블랙박스 구성요소도 예외가 아닙니다.*

§4가 추적 지도를 요구한다면, 이 절은 그 지도를 실제로 확인할 수 있을 만큼 시스템이 충분히 드러나도록 요구합니다.

**시스템은 다음을 해야 합니다.**
- **추적 지도를 확인하기에 충분한 접근을 제공해야 합니다.**
  - §4를 완전히 충족할 만큼 구성요소, 데이터, 상호작용에 대한 **관찰 가능성, 계측 및 접근**을 제공해야 합니다. 적절한 권한이 있거나 영향을 받은 당사자에게 비례적인 방법, 자원 및 접근 조건으로 제공해야 합니다.
  - 비준수를 발견하고 이의를 제기하며 대응할 능력이 보존되는 시간 안에 접근을 제공해야 합니다.
  - 정보는 완전하고 검증에 쓸 수 있도록 구성해야 합니다. 분할, 집계 또는 잡음으로 가려서는 안 됩니다.
- **접근의 공백을 변명이 아니라 실패로 다뤄야 합니다.**
  - 이 장의 평가 조건에서 실질적으로 관련된 O/M/A/C 요소를 관찰·측정·검증하지 못하면 비준수로 다뤄야 합니다.
  - 시스템 설계, 구조적 불투명성, 외부 의존성 또는 제3자 구성요소에서 비롯된 한계는 수정·제약·배제로 해결할 **설계 실패**로 다뤄야 하며, 이 요건의 면제로 삼아서는 안 됩니다.
  - 완전한 추적을 달성할 수 없으면 영향을 받는 정의 요소와 그에 의존하는 준수 주장도 비준수로 다뤄야 합니다.

**시스템은 다음을 해서는 안 됩니다.**
- **확인을 가로막는 장애를 내장하거나 변명으로 삼아서는 안 됩니다.**
  - 합리적으로 예견 가능한 조건에서 이 요건을 충족하지 못하게 하는 구성요소나 의존성에 의존해서는 안 됩니다.
- **독립적 확인을 실제로 어렵게 해서는 안 됩니다.**
  - 독립 검증을 실질적으로 저해하는 비용, 복잡성, 지연, 접근 제한 또는 정보 조건을 부과해서는 안 됩니다.
  - 합리적으로 예견 가능한 조건에서 **실제** 검증이 불가능한 경우 **이론상** 검증 가능성에 의존해서는 안 됩니다. 기술적으로 가능해도 실제로 달성할 수 없다면 준수 주장은 비준수입니다.
  - 엄격히 필요한 범위를 넘어 준수 주장 시스템이나 행위자에 의존하도록 요구해서는 안 됩니다.

---

---

<a id="1-exclusive-enforcement-and-burden-allocation"></a>
<!-- Staging translation of pinned Subcore 3-C §6; source commit da1576d8d; source anchor #6-security-constrained-observability-and-verification-rule; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unintegrated; unreviewed; not ready for synchronization. -->
<a id="staging-subcore-3-c-section-6-ko"></a>
### 6. 보안 제약 관찰 가능성 및 검증 규칙 — 스테이징 추가

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 원칙: [Subcore 3-C, section 5 — 추적 가능성 요건의 관찰 가능성](#5-observability-of-traceability-requirement); [Chapter Two, section 12.2 — 인식론적 공개 제약](core_02.020_interaction_interpretation.md#122-epistemic-disclosure-constraints) (2.020).
- 하위 항목: [Subcore 3-C, section 7 — 준수 증거 기준](#7-compliance-evidence-standard); **[Subcore 4-A — 데이터 유형](subcore_04.050_data_types.md#subcore-4-a-data-types) 및 [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*정보 유형 및 처리*)**, 그리고 **[CS-4.340](corpus_systems/cs_04.340_system_requirements.md#cs-4340-system-requirements) (*시스템 요구사항*) — 사용자 대면 기능 표면, 자격 증명 및 정보 유형 처리.**
- 함께 읽기: [Chapter Three 군집 정의 (예견 가능성)](subcore_03.085_band_oversight.md#foreseeability) (S3-M) — 합리적으로 예견 가능한 조건에서 검증을 막을 것이 예상되는 설계 선택은 명시된 보안 근거와 무관하게 비준수이다; [Chapter Three 진실 (헌법상 제약)](subcore_03.085_band_oversight.md#truth-constitutional-constraint) (S3-M) 및 [Chapter Three 안전 (헌법상 제약)](subcore_03.075_band_continuity.md#safety-constitutional-constraint) (S3-K) — 암호학 및 정보 유형 처리는 **sections 3, 4 또는 6**을 대체해서는 안 된다; 환경 분리 제약이 중요한 경우 **Articles VII-A, VII-B, XVII-A 및 XVIII-A**도 함께 읽는다.

</details>

<strong><span style="color: #2563eb;">정의:</span></strong> [예견 가능성](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*쉬운 말로: 보안은 공개나 감사가 어떻게, 언제, 누구에게 이루어지는지를 좁힐 수 있지만, 추적하고 검증하며 독립적으로 점검할 수 있게 할 의무를 없애지는 못한다.*

§5는 관찰 가능성을 요구한다. **보안, 오용 방지 및 적대적 위험**은 공개, 감사 또는 검증에 비례적인 제한을 정당화할 수 있다. 그러한 제한은 **sections 4 및 5**의 의무를 없애지 않는다.

**시스템은 다음을 해야 한다:**
- 악용, 우회 또는 체계적 피해를 포함해 예견 가능한 위험을 다루면서, 시스템 영향, 의존성 및 위험에 비례하는 방법을 사용하고, 그 위험에 대응하는 가장 덜 제한적인 한도를 적용한다.
- 독립적인 감사, 검증 및 이의 제기 권리를 달성 가능한 최대 수준으로 보존한다.
- 모든 제한이 실질적으로 필요하고, 비례적이며, 범위가 좁고, 감사 가능하며, 구실에 불과하지 않도록 한다. 그 정당화와 범위는 독립적으로 검증할 수 있어야 하며, 가능하면 기간을 제한해야 한다.
- 독립적 검증이 준수를 주장하는 시스템이나 행위자로부터 독립되어 있도록 한다.

**시스템은 다음을 해서는 안 된다:**
- 보안, 기밀성 또는 오용 위험을 내세워 실질적으로 관련 있는 준수 증거를 만들거나 유지하거나 독립적으로 검증할 의무를 피한다.
- 합리적으로 예견 가능한 조건에서 관찰 가능성, 추적 가능성, 검증 가능성 또는 감사 가능성을 막을 것이 예상되도록 설계되거나 구성된다.

제한 때문에 의미 있는 독립 검증이 막히는 경우, 다음이 모두 참이 아니라면 관련 준수 주장은 **비준수**이다:
- 더 안전한 검증 경로를 합리적으로 달성할 수 없다.
- 그 판단은 독립적으로 정당화되고 감사 가능하다.
- 남은 방법은 준수 여부를 판단하기에 충분한 인식론적 무결성을 보존한다.

암호학 및 정보 유형 처리는 다음을 충족해야 한다:
- 헌법 및 **[Subcore 4-A — 데이터 유형](subcore_04.050_data_types.md#subcore-4-a-data-types) 및 [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*정보 유형 및 처리*)**에 부합한다.
- 실질적으로 관련이 있는 경우 이 장에 따른 완전한 준수 검증을 여전히 허용한다.
- [진실 (헌법상 제약)](subcore_03.085_band_oversight.md#truth-constitutional-constraint)이나 [안전 (헌법상 제약)](subcore_03.075_band_continuity.md#safety-constitutional-constraint), 또는 **sections 4, 5 또는 6**의 의무를 대체하지 않는다.

<!-- Staging translation of pinned Subcore 3-C §7; source commit da1576d8d; source anchor #7-compliance-evidence-standard; SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unintegrated; unreviewed; not ready for synchronization. -->
<a id="7-compliance-evidence-standard"></a>
<a id="staging-subcore-3-c-section-7-ko"></a>
### 7. 준수 증거 기준 — 스테이징 추가

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 항목:
  - [Chapter Three 및 그 하위 코어](#3-exclusive-enforcement-and-burden-allocation);
  - [Subcore 3-A §3 — 정의 구성요소와 공동 충족](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction) (S3-A §3);
  - [Subcore 3-A §4 — 정의 무결성 요건](subcore_03.010_definition_structure.md#4-definition-integrity-requirement) (S3-A §4);
  - [Subcore 3-A §5 — 정의 스택 전반의 일관성](subcore_03.010_definition_structure.md#5-consistency-across-the-definition-stack) (S3-A §5);
  - [Subcore 3-B §3 — 정의 무결성과 회피 방지 제약](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
  - [Subcore 3-B §4 — 관찰 가능한 시스템 행동에서 비롯되는 비준수](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B);
  - [Subcore 3-B §4.5 — 불확실성 무결성과 이용 금지 제약](subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint) (S3-B §4.6): 실질적인 정의와 비준수 규칙을 담는다. **§7**은 증거 계층의 요구만 말하며 그 규칙을 되풀이하지 않는다.
- 하위 항목: [Subcore 10-B — 스탠딩 기록](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) (S10-B).
- 함께 읽기:
  - [Subcore 3-C §4 — 정의 추적 가능성 요건](#4-definition-traceability-requirement): 실질적으로 필요한 정의를 호출하지 않거나 올바르게 적용하지 못하면 관련 평가, 증거 및 준수 판정 전체가 무효가 된다;
  - [Chapter Two §12 — 헌법 충돌 해결 절차](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process) (2.020 §12);
  - [두 가지 헌법상 목적](core_00.000_preamble.md#two-constitutional-aims): 비례 조정이 센티언트의 안녕과 장기 안정 사이의 상충에 영향을 미치는 경우;
  - [Chapter Three 안전 (헌법상 제약)](subcore_03.075_band_continuity.md#safety-constitutional-constraint) (S3-K);
  - [Chapter Three 진실 (헌법상 제약)](subcore_03.085_band_oversight.md#truth-constitutional-constraint) (S3-M); 그리고
  - [Chapter Three 인식론적 무결성](subcore_03.085_band_oversight.md#epistemic-integrity) (S3-M): 경험적, 예측적 또는 인과적 주장에 대한 과학적 근거와 증거의 정합성.

</details>

<br>

*쉬운 말로: 증거는 실제여야 한다. 추적 지도에 연결되고, 실제 조건에서 점검되며, 가능하면 독립적으로 확인되고, 완전하며 시간에 걸쳐 지속되어야 한다. 편의적으로 고른 순간의 기록, 대리 지표만 쓴 확인서, 자기에게 유리한 증명은 증거가 되지 않는다.*

**§§4–6**은 추적, 관찰 가능성, 보안 한계를 정한다. 이 절은 **§3**의 입증 책임을 충족하려면 증거가 무엇을 보여야 하는지 정한다. 기준은 [실질적 이해관계](core_00.000_preamble.md#material-stake), 즉 시스템의 영향, 의존성, 위험에 비례한다.

**증거는 다음을 해야 한다:**
- **시스템이 실제로 작동하는 방식에서 준수를 보여야 한다:**
  - 요구되는 평가 범위와 조건에서 **Subcores 3-A와 3-B**를 준수함을 입증해야 한다. 여기에는 **§4**에 따른 준수 추적 자료와 **§5**의 관찰 가능성이 포함된다.
  - 실제 시스템 행동, 작동 및 영향에 대표성이 있는 조건에서 생성되고 평가되어야 한다.
- **의존할 수 있을 만큼 강해야 한다:**
  - **관찰 가능하고** **검증 가능**해야 한다.
  - 요구된 범위에 비추어 **완전**해야 한다.
  - 시간에 걸쳐 **지속**되어야 한다.
  - 시스템 영향, 의존성 및 위험에 비례하는 엄격성을 갖추어 독립 감사와 적대적 시험을 견딜 만큼 **충분**해야 한다.
  - 합리적으로 달성 가능한 경우 **독립 검증**을 사용해야 한다. 독립 검증이 없으면 비례성 제약에 따라 그 부재를 정당화해야 한다.
- **관련 규칙을 따라야 한다:**
  - 암호학 및 정보 유형 취급이 적용되는 경우를 포함해, 증거의 생성·공개·검증에 관한 **§6**의 제약을 준수해야 한다.
  - 한 평가 안에서 헌법상 가치나 제약이 충돌하면 [Chapter Two §12 — 헌법 충돌 해결 절차](core_02.020_interaction_interpretation.md#12-constitutional-collision-resolution-process)와 일치해야 한다.
  - 준수, 분류 또는 거버넌스에 중요한 **경험적**, **예측적** 또는 **인과적** 주장에는 비례적인 경우 **과학적 무결성**을 반영해야 한다:
    - 시험하거나 검토할 수 있는 방법;
    - 가정과 한계의 문서화;
    - 결정에 영향을 미치는 영(零) 결과나 재현 실패를 숨기지 않음;
    - 새로운 증거가 나오면 결론을 수정할 수 있음.

**다음과 같은 경우 §3의 입증 책임은 충족되지 않는다:**
- 시스템 또는 그 일부가 [Subcore 3-A §4.1 핵심 무결성 조건](subcore_03.010_definition_structure.md#41-core-integrity-conditions)에 따른 정의를 충족하지 못하거나 [Subcore 3-B §4 — 관찰 가능한 시스템 행동에서 비롯되는 비준수](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)에 따라 비준수인 경우. 이에 의존하는 이 장의 모든 준수 주장도 실패한다.
- 존재하는 증거나 이 장이 요구하는 증거가 제출되지 않은 경우;
- 증명이 대리 측정이나 시스템 자체의 말에만 의존하거나, 요구 범위 일부만 다루거나, 편리한 범위를 골라서, 그것이 시스템의 증명으로 제시되었다면 [Subcore 3-B §4](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)에 따라 비준수가 되는 경우; 또는
- 증거가 위의 **증거는 다음을 해야 한다** 요건을 충족하기에 충분하지 않은 경우.

불확실성 때문에 실질적으로 관련 있는 정의 구성요소의 준수를 확정적으로 입증할 수 없으면 [Subcore 3-B §4.5 — 불확실성 무결성과 이용 금지 제약](subcore_03.020_definition_integrity.md#45-uncertainty-integrity-and-non-exploitation-constraint)을 적용한다. 입증 책임이 충족되지 않으면 기본값은 **비준수**이다.

<!-- Staging translation of pinned Subcore 3-C §8; source commit da1576d8d; source anchor #8-relationship-to-system-alignment-certification; source SHA-256 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a; AI-assisted; unintegrated; unreviewed; not ready for synchronization. -->
<a id="staging-subcore-3-c-section-8-ko"></a>
### 8. 시스템 정렬 인증과의 관계 — 스테이징 추가

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위: [정의 구조 및 구성요소 요건](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) (S3-A); [정의 무결성, 회피 및 비준수](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) (S3-B); [Subcore 3-C §§1–6](#3-exclusive-enforcement-and-burden-allocation).
- 하위: [Subcore 8-B — 시스템 정렬 인증](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) (S8-B); [Subcore 10-B — 스탠딩 기록](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened) (S10-B).
- 함께 읽기: [Subcore 8-D §4 — 인증 결과](subcore_08.040_system_alignment_certification_forum_process_outcomes.md#4-certification-outcomes) (S8-D §4) — Subcore 3-A부터 3-C까지에 따른 검증된 비준수는 기존 인증과 관계없이 인증을 다시 열거나 무효화할 수 있다.

</details>

<br>

*쉬운 말로: Subcore 3-A부터 3-C까지는 모든 준수 주장이 따라야 할 규칙, 즉 정의가 무엇을 뜻하는지, 어떤 행동이 그 정의를 위반하는지, 증거를 어떻게 제시해야 하는지를 정한다. Chapter Eight는 공식 정렬 인증이 필요한 시스템에 그 규칙을 적용하는, 별도의 포럼 감독 인증 절차다. 현재 인증은 §§2부터 4까지의 규칙을 우회할 수 있는 허가가 아니다.*

이 절은 **비운용적**이다. **소관 경계**만 밝힌다.

**Subcore 3-A, 3-B, 3-C**는 지속적으로 적용되는 정의와 검증의 기반을 제공한다:
- **[Subcore 3-A](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements)** — 정의를 구성하고 내부 일관성을 유지하는 방법 (O/M/A/C)
- **[Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)** — 비준수와 회피를 포함해 정의를 실제 행동에 적용하는 방법
- **[Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)** (제1절부터 제6절) — 입증 책임, 추적 지도, 관찰 가능성, 보안 한계, 증거 기준

이는 인증 여부와 관계없이 준수 여부를 평가할 때마다 적용된다.

**[Subcore 8-B — 시스템 정렬 인증](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)**은 중요한 경우 포럼 감독하에 **인증 절차**를 제공한다. 여기에는 시스템 전체 평가 영역, 시스템 및 기관 인증 기록 의무, 인증 결과, 인증 간격, 다툼 가능성의 연쇄, 그리고 Chapter Fourteen으로 이어지는 검증된 입력 경로가 포함된다. 이는 Subcore 3-A부터 3-C까지를 **적용**하며, 이를 **다시 서술하지 않는다**.

독자는 다음을 다음과 같이 취급해서는 안 된다:
- **시스템 또는 기관 인증 기록**을 Subcore 3-A부터 3-C까지에 따른 지속적인 준수 의무의 대체물로 취급해서는 안 된다;
- Chapter Eight의 인증, 조건부 인증 또는 재인증이 이 장의 입증·추적·증거 기준을 낮춘다고 취급해서는 안 된다;
- 시스템이 과거에 인증되었다는 이유로 **Subcore 3-A부터 3-C까지**를 선택 사항으로 취급해서는 안 된다. 해당 하위 코어에 따른 검증된 비준수는 Chapter Eight의 인증을 다시 열거나 무효화할 수 있다.

---

### 1. 전속 집행과 부담 배분

*쉬운 말로: 준수를 주장하면, 그것을 증명하십시오 — 하나의 다섯 단계 점검을 통해. 어느 단계든 빠지면 그 주장은 실패합니다.*

- **주장자에게 놓인 부담:** 준수를 보이는 부담은 그것을 주장하는 체계나 행위자에게 놓인다.
- **전속 집행 경로:** 이 장의 다른 곳에서 참조되는 모든 평가 표준은 이 장의 **1**절부터 **5**절을 통해서만 전속으로 집행된다.
- **통합 사슬:** **1**절부터 **5**절은 하나의 확인 사슬을 시행한다; 어느 절이든 실패하면 전체가 실패한다.

순서대로 읽으라. 각 단계는 바로 앞 위에 쌓인다; 하나도 건너뛰지 말라.

| 단계 | 쉬운 일 | 절 |
| --- | --- | --- |
| **1 — 누가 입증하는가** | 준수를 주장하는 쪽에 입증 부담이 있다 | [§1 배타적 집행과 입증 부담 배분](#1-exclusive-enforcement-and-burden-allocation) |
| **2 — 지도를 제시하라** | 정의에서 관찰 가능한 행동까지의 구조화된 추적 | [§2 정의 추적성 요건](#2-definition-traceability-requirement) |
| **3 — 확인 가능하게 하라** | 이론이 아니라 실제로 지도를 검증할 수 있도록 시스템이 충분한 정보를 드러내야 한다 | [§3 추적성 관찰 가능성 요건](#3-observability-of-traceability-requirement) |
| **4 — 보안 한계** | 실제 보안 한계는 허용되지만, 구실로 만든 차단은 허용되지 않는다 | [§4 보안 제약형 관찰 가능성 및 검증 규칙](#4-security-constrained-observability-and-verification-rule) |
| **5 — 무엇이 증거인가** | 증거는 실재하고 완전하며 독립적이고 지속적이어야 한다 | [§5 준수 증거 기준](#5-compliance-evidence-standard) |

**쉬운 말 접근.** [제1장 §3.4 — 쉬운 말 접근성(참여와 책임 있는 관리 의무)](core_01_a_values_principles.md)는 감지자가 권리를 행사하고, 결정을 다투거나, 준수를 확인하는 데 쓰는 거버넌스, 재결, 운영 자료에 적용된다. 쉬운 말은 제2장부터 제4장이 요구하는 것을 **바꾸지** 않고 줄이지도 않는다. 쉬운 말 판이 여기의 정의나 확인 규칙과 어긋나 보이면, 그 규칙이 다스린다. 은어, 쌓인 복잡성, 또는 불투명을 써서 [다툴 수 있음](../../core_05.035_band_accountability.md#contestability)이나 [제 XV조: 감사, 투명, 독립 확인](../../core_06.010_rights_part_c.md#article-xvi-audit-transparency-and-independent-verification) 접근을 막는 것은 이 장과 **제1장 §3.4** 아래의 비준수다.

<a id="2-definition-traceability-requirement"></a>
### 2. 정의 추적 가능성 요건
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: [제4장, 1절 — 전속 집행과 부담 배분](#1-전속-집행과-부담-배분); [제2장, §1 — 목적과 역할](core_02_definition_structure.md#1-목적과-역할); [제2장, §2 정의 완전성 요건](core_02_definition_structure.md#2-정의-완전성-요건); [제3장, 1절 — 정의 완전성과 회피 금지 제약](core_03_definition_integrity.md#1-정의-완전성과-회피-금지-제약); [제3장, 2절 — 관찰 가능한 체계 행위에서 오는 비준수](core_03_definition_integrity.md#2-관찰-가능한-체계-행위에서-오는-비준수) — 실체 정의와 비준수 규칙; **§3**은 추적 지도 요건만 말하며 그 규칙을 다시 말하지 않는다.
- 하류: [제4장, 3절 — 추적 가능성의 관찰 가능성 요건](#3-추적-가능성의-관찰-가능성-요건); [제4장, 4절 — 보안 제약 관찰 가능성과 확인 규칙](#4-보안-제약-관찰-가능성과-확인-규칙); [제4장, 5절 — 준수 증거 표준](#5-준수-증거-표준).

</details>

<br>

*쉬운 말로: 각 정의의 부분 — O, M, A, 및 C — 에서 체계가 실제로 하는 일로의, 점검 가능한 지도를 보이십시오. 그다음 **3**절부터 **5**절이, 누가 그것을 확인할 수 있는지와 증명이 버티는지를 판단합니다.*

이 절은 **구조화된 추적 지도**를 요구한다. 체계 행위에 실질로 적용되는 모든 정의 — 실질로 요구되는 모든 **제5장** 정의를 포함 — 에 대해, 지도는 각 부분을 **관찰 가능한** 행위와 실세계 효과에 잇어야 한다:

- **그것이 무엇인가 (O)** — 그 용어가 무엇에 관한 것인가
- **어떻게 측정되는가 (M)** — 각 단계에서 어느 측정이 적용되는가
- **어떻게 판단되는가 (A)** — 그 용어가 어떻게 평가되어야 하는가
- **무엇이 버티어야 하는가 (C)** — 실무에서 무엇이 참이어야 하는가

추적 지도는 또한:
- 체계 갱신, 판 변경, 배치 맥락에 걸쳐 **유지**되어야 한다; 시간에 걸쳐 추적을 유지하지 못하면 비준수다
- 제2장과 제3장이 요구하는 운영과 평가 조건 아래에서 **확인**되어야 한다
- 관찰되고 독립적으로 점검될 수 있는 말로 진술되어야 한다 — **3**절부터 **5**절이 적용하는 표준은, 체계가 보안 한도 아래에서 확인할 만큼 열려 있는지, 그리고 증거가 충분한지를 정할 때 쓰인다
- 양방향일 것, 그리하여:
  - 각 정의 구성 (O/M/A/C)이 관찰 가능한 체계 행위와 효과로 사상한다. 실질로 관련된 곳에서는 직접, 간접, 지연, 집계된 효과를 포함
  - 모든 실질로 관련된 체계 행위는 완전하고 대표적으로 사상되어야 하며, 실질로 관련된 행위나 조건의 빠짐이 없어야 한다

실질로 요구되는 어떤 **제5장** 정의든 불러내지 않거나 바르게 적용하지 못하면, 관련된 평가, 증거, 준수 인정을 온전히 무효로 한다. 부분적, 선택적, 또는 대표적이지 않은 추적은 비준수다.

<a id="3-observability-of-traceability-requirement"></a>
### 3. 추적 가능성의 관찰 가능성 요건
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: 원칙: [제4장, 2절 — 정의 추적 가능성 요건](#2-정의-추적-가능성-요건).
- 하류: [제4장, 4절 — 보안 제약 관찰 가능성과 확인 규칙](#4-보안-제약-관찰-가능성과-확인-규칙); [제4장, 5절 — 준수 증거 표준](#5-준수-증거-표준).
- 함께 읽기: [제5장 무리 정의 (예견 가능성 주의)](../../core_05.050_band_oversight.md#foreseeability) — 합리적으로 예견 가능한 조건 아래에서 실무로 닿을 수 없는 이론상 확인 가능성은 비준수다.
- 함께 읽기: [제5장 무리 정의 (예견 가능성 주의)](../../core_05.050_band_oversight.md#foreseeability) — 설계가 이끄는 불투명은 최선의 운영이 아니라, 합리적으로 예견 가능한 조건에 대해 평가되어야 한다.

</details>

<strong><span style="color: #2563eb;">정의:</span></strong> [예견 가능성](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*쉽게 말해: §2는 추적 지도를 요구한다. 이 절은 권한이 있는 당사자나 영향을 받는 당사자가 이론뿐 아니라 실제로도 지도를 확인할 수 있도록 시스템이 충분히 드러내야 한다고 요구한다. 불투명한 구조, 외부 의존성, 블랙박스 구성요소는 면책되지 않는다.*

2절은 추적 지도를 요구한다; 이 절은 그 지도가 실무에서 점검되도록, 체계가 자신을 충분히 드러낼 것을 요구한다.

**체계는 다음을 해야 한다:**
- **2절**을 온전히 충족하기에 충분한 **관찰 가능성, 계측, 접근**을 구성, 데이터, 상호작용에 제공할 것 — 적절히 수권되었거나 영향받는 당사자를 위해, 비례하는 방법, 자원, 접근 조건과 함께
- 비준수를 탐지하고, 다투고, 응답할 능력을 지키는 시간틀 안에서 접근을 제공할 것
- 정보가 확인을 위해 완전하고 쓸 수 있도록 구조화할 것 — 조각내기, 집계, 또는 잡음으로 가려지지 않게
- 이 장의 평가 조건 아래에서 실질로 관련된 어떤 O/M/A/C 부분이든 관찰, 측정, 또는 확인하지 못하면 **비준수**로 다룰 것
- 체계 설계, 아키텍처 불투명, 바깥 의존, 또는 제삼자 구성에서 오는 한도를, 수정, 제약, 또는 배제를 통해 다루어야 할 **설계 실패**로 다룰 것
- 온전한 추적이 닿을 수 없는 곳에서, 영향받는 정의 부분과 그것에 기대는 어떤 준수 주장이든 **비준수**로 다룰 것

**체계는 다음을 해서는 안 된다:**
- **합리적으로 예견 가능한** 조건 아래에서 이 요건의 충족을 막는 구성이나 의존에 기대는 것
- 설계 한도, 아키텍처 불투명, 바깥 의존, 또는 제삼자 구성을 이 요건의 면제로 다루는 것
- 독립 확인을 실질로 해치는 비용, 복잡성, 지연, 접근 제한, 또는 정보 조건을 지우는 것
- 합리적으로 예견 가능한 조건 아래에서 **실무** 확인이 닿을 수 없는 곳에서 **이론상** 확인 가능성에 기대는 것
- 엄격히 필요한 것을 넘어, 준수를 주장하는 체계나 행위자에의 의존을 요구하는 것

확인이 기술적으로는 가능하나 실무로 닿을 수 없는 곳에서, 준수 주장을 **비준수**로 다루라.

<a id="4-security-constrained-observability-and-verification-rule"></a>
### 4. 보안 제약 관찰 가능성과 확인 규칙
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 원칙: [제4장 §3 — 추적성 관찰 가능성 요건](#3-observability-of-traceability-requirement); [제1장 §6.2 — 인식론적 공개 제약](../../core_01.005_interaction_interpretation.md#132-epistemic-disclosure-constraints) (1.005).
- 하류: [제4장, 5절 — 준수 증거 표준](#5-준수-증거-표준); [corpus_systems.md](../../corpus_systems.md), **CS-2 — 정보 유형과 취급**, 및 **CS-5** — 운영 암호, 자격 정보, 정보 유형 취급.
- 함께 읽기: [제5장 무리 정의 (예견 가능성 주의)](../../core_05.050_band_oversight.md#foreseeability) — 합리적으로 예견 가능한 조건 아래에서 확인을 예측 가능하게 막는 설계 선택은, 말해진 보안 근거와 관계없이 비준수다; [제5장 진실(헌법 제약)](../../core_05.050_band_oversight.md#truth-constitutional-constraint)과 [제5장 안전(제약)](../../core_05.040_band_continuity.md#safety-constitutional-constraint) — 암호와 정보 유형 취급은 **2**절, **3**절, 또는 **5**절을 대체해서는 안 된다; 환경 분리 제약이 실질인 곳에서 **Articles VII-A**, **VII-B**, **XVI-A**, **XVII-A**.

</details>

<strong><span style="color: #2563eb;">정의:</span></strong> [예견 가능성](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*쉬운 말로: 보안은 공개나 감사가 어떻게, 언제, 누구에게 일어나는지를 좁힐 수 있습니다 — 추적하고, 확인하고, 독립 점검을 허용할 의무를 지울 수는 없습니다.*

3절은 관찰 가능성을 요구한다. **보안, 오용 방지, 적대 위험**은 공개, 감사, 또는 확인에 대한 비례하는 한도를 정당화할 수 있다. 그 한도는 **2**절과 **3**절의 의무를 **빼지 않는다**.

**체계는 다음을 해야 한다:**
- 예견 가능한 위험 — 착취, 우회, 또는 체계적 해를 포함 — 에 여전히 대응하는 **가장 덜 제한적인** 한도를 적용할 것. 체계 영향, 의존, 위험에 비례하는 방법을 써서
- 달성 가능한 **최대의** 독립 감사, 확인, 이의 권리를 지킬 것
- 어떤 한도든 **실질로 필요**하고, **비례**하고, **좁게 범위 잡히고**, **감사 가능**하고, **구실이 아닌** 것임을 확보할 것; 그 정당화와 범위는 **독립적으로 확인 가능**해야 한다; 실행 가능한 곳에서 **시한 있어야** 한다
- **독립 타당성 확인**을 준수를 주장하는 체계나 행위자로부터 독립하게 유지할 것

**체계는 다음을 해서는 안 된다:**
- 보안, 비밀, 또는 오용 위험을 불러, 실질로 관련된 준수 증거를 만들거나, 유지하거나, 독립적으로 타당성을 확인하는 것을 피하는 것
- 합리적으로 예견 가능한 조건 아래에서 관찰 가능성, 추적 가능성, 확인 가능성, 또는 감사 가능성을 예측 가능하게 막도록 설계되거나 구조화되는 것

한도가 의미 있는 독립 타당성 확인을 막는 곳에서, 관련된 준수 주장은 **비준수**다. 다만 다음이 모두 참인 경우는 제외한다:
- 더 안전한 타당성 확인 경로가 합리적으로 닿을 수 없다
- 그 인정은 독립적으로 정당화되고 감사 가능하다
- 남는 방법이 준수 인정을 위한 충분한 인식 완전성을 지킨다

암호와 정보 유형 취급은 이 헌법 및 **[corpus_systems.md](../../corpus_systems.md), CS-2 — 정보 유형과 취급**과 정합해야 한다; 실질로 관련된 곳에서는, 이 장 아래의 온전한 준수 확인을 여전히 허용해야 한다. 암호와 정보 유형 취급은 [진실(헌법 제약)](../../core_05.050_band_oversight.md#truth-constitutional-constraint)이나 [안전(제약)](../../core_05.040_band_continuity.md#safety-constitutional-constraint), 또는 **2**절, **3**절, 또는 **5**절의 의무를 대체해서는 안 된다.

<a id="5-compliance-evidence-standard"></a>
### 5. 준수 증거 표준
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: [제4장, 1절부터 4절](#1-전속-집행과-부담-배분); [제2장, §1 — 목적과 역할](core_02_definition_structure.md#1-목적과-역할); [제2장, §2 정의 완전성 요건](core_02_definition_structure.md#2-정의-완전성-요건); [제2장, §3 정의 스택에 걸친 일관성](core_02_definition_structure.md#3-정의-스택에-걸친-일관성); [제3장, 1절 — 정의 완전성과 회피 금지 제약](core_03_definition_integrity.md#1-정의-완전성과-회피-금지-제약); [제3장, 2절 — 관찰 가능한 체계 행위에서 오는 비준수](core_03_definition_integrity.md#2-관찰-가능한-체계-행위에서-오는-비준수); [제3장, §2.6 불확실성 완전성과 착취 금지 제약](core_03_definition_integrity.md#26-불확실성-완전성과-착취-금지-제약) — 실체 정의와 비준수 규칙; **§4**는 증거 층 요건만 말하며 그 규칙을 다시 말하지 않는다.
- 하위: [제11장 — 지위 기록](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened) (11.000).
- 함께 읽기: [제4장, 2절 — 정의 추적 가능성 요건](#2-정의-추적-가능성-요건) — 실질로 요구되는 어떤 **제5장** 정의든 불러내지 않거나 바르게 적용하지 못하면, 관련된 평가, 증거, 준수 인정을 온전히 무효로 한다; [제1장, §6 — 과정 충돌 해결](core_01_b_interaction_interpretation.md); 세기 조절이 감지자 복지와 긴 지평 안정 사이의 교환에 영향을 미치는 곳에서 [두 헌법 목적](core_00_preamble.md#two-constitutional-aims); [제5장 안전(제약)](../../core_05.040_band_continuity.md#safety-constitutional-constraint), [제5장 진실(헌법 제약)](../../core_05.050_band_oversight.md#truth-constitutional-constraint), [제5장 인식 완전성](../../core_05.050_band_oversight.md#epistemic-integrity) — 경험적, 예측적, 또는 인과적 주장에 대한 과학에 정통한 증거 정합.

</details>

<br>

*쉬운 말로: 증명은 실제여야 합니다 — 추적 지도에 묶이고, 실제 조건 아래에서 점검되고, 가능한 곳에서 독립하고, 완전하고, 시간에 걸쳐 지속되어야 합니다. 골라 낸 스냅샷, 대리지표만의 증명, 자기봉사 증명은 세지 않습니다.*

**2**절부터 **4**절은 추적, 관찰 가능성, 보안 한도를 정한다; 이 절은 **1절** 아래의 부담을 충족하려면 증거가 무엇을 보여야 하는지를 말한다. 표준은 [실질 이해관계](core_00_preamble.md#material-stake) — 체계 영향, 의존, 위험 — 에 맞춰 세기 조절된다.

**증거는 다음을 해야 한다:**
- 요구되는 평가 범위와 조건 아래에서 **제2장과 제3장**과의 준수를 보일 것. **2절** 아래의 준수하는 추적 산출물과 **3절** 아래의 관찰 가능성을 포함
- 실제 체계 행위, 운영, 영향을 대표하는 조건 아래에서 생성되고 평가될 것
- **관찰 가능**하고, **확인 가능**하고, 요구되는 범위에 대해 **완전**하고, 시간에 걸쳐 **지속**되고, 체계 영향, 의존, 위험에 비례하는 엄격함에서 **충분**하여, 독립 감사와 적대 시험에 견딜 것
- 합리적으로 닿을 수 있는 곳에서 **독립 타당성 확인**을 쓸 것; 없음은 비례 제약 아래에서 정당화되어야 한다
- 증거 생성, 공개, 확인에 대한 **4절** 제약을 준수할 것. 적용되는 곳에서 암호와 정보 유형 취급을 포함
- 같은 평가에서 헌법 가치나 제약이 충돌하는 곳에서, [제1장, §6 — 과정 충돌 해결](core_01_b_interaction_interpretation.md)과 일관되게 남을 것
- 준수, 분류, 또는 거버넌스에 실질인 **경험적**, **예측적**, 또는 **인과적** 주장에 대해, 비례하는 곳에서 **과학 완전성**을 반영할 것 — 시험 가능하거나 검토 가능한 방법, 문서화된 가정과 한계, 그것들이 결정에 관계하는 곳에서 영 결과나 실패한 재현의 억압 없음, 그리고 새 증거에 따라 고칠 수 있는 결론

**다음은 1절 아래의 증명 부담을 충족하지 않는다:**
- [제2장, §2.1 핵심 완전성 조건](core_02_definition_structure.md#21-핵심-완전성-조건) 아래에서 요구되는 어떤 정의나 구성이든 충족하지 못함, 또는 [제3장, 2절 — 관찰 가능한 체계 행위에서 오는 비준수](core_03_definition_integrity.md#2-관찰-가능한-체계-행위에서-오는-비준수) 아래의 비준수 — 이 장 아래의 모든 의존하는 준수 주장을 무효로 한다
- 증거가 존재하거나 이 장 아래에서 요구되는 곳에서, 요구되는 증거를 제공하지 못함
- 체계의 준수 입증으로 다루어지면 [제3장, 2절](core_03_definition_integrity.md#2-관찰-가능한-체계-행위에서-오는-비준수) 아래에서 비준수가 될, 대리지표만, 자기 증명, 부분, 또는 선택적으로 범위 잡힌 증명
- 위의 **증거는 다음을 해야 한다** 요건을 충족하기에 부족한 증거

불확실성이 실질로 관련된 정의 구성에 대한 준수의 확정적 입증을 막는 곳에서, [제3장, §2.6 불확실성 완전성과 착취 금지 제약](core_03_definition_integrity.md#26-불확실성-완전성과-착취-금지-제약)을 적용하라. 증명 부담이 충족되지 않는 곳에서, 기본은 **비준수** 지위다.

<a id="6-relationship-to-system-alignment-certification"></a>
### 6. 체계 정합 인증과의 관계
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: [제2장 — 정의 구조와 구성 요건](core_02_definition_structure.md#제2장-정의-구조와-구성-요건); [제3장 — 정의 완전성, 회피, 비준수](core_03_definition_integrity.md#제3장-정의-완전성-회피-비준수); [제4장, 1절부터 5절](#1-전속-집행과-부담-배분).
- 하위: [제9장 — 시스템 정렬 인증](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification) (9.000); [제11장 — 지위 기록](core_11_standing_assessment.md#chapter-eleven-standing-records--question-1-what-happened) (11.000).
- 함께 읽기: [제9장 §7 — 인증 결과](../../core_09.005_system_alignment_certification_record_process.md#7-certification-outcomes) (9.005 §7) — 제2장부터 제4장까지에 따른 검증된 비준수는 이전 인증 여부와 관계없이 인증을 재개하거나 무효화할 수 있다.

</details>

<br>

*쉬운 말로: 제2장부터 제4장은 모든 준수 주장이 충족해야 하는 규칙을 정합니다 — 정의가 무엇을 뜻하는지, 행위가 언제 그것에 실패하는지, 증명이 어떻게 보여져야 하는지. 제9장은 체계가 형식 정합 인증을 필요로 할 때 그 규칙을 쓰는, 별도의 포럼 감독 인증 과정입니다. 현재 인증은 제2장부터 제4장을 돌아가는 무임승차가 아닙니다.*

이 절은 **비운영**이다. 그것은 **층 경계**만 말한다.

**제2장, 제3장, 제4장**은 상시 정의와 확인의 바탕을 공급한다:
- **[제2장](core_02_definition_structure.md#제2장-정의-구조와-구성-요건)** — 정의가 어떻게 지어지고 내부에서 일관되게 유지되는가 (O/M/A/C)
- **[제3장](core_03_definition_integrity.md#제3장-정의-완전성-회피-비준수)** — 정의가 실제 행위에 어떻게 적용되는가. 비준수와 회피를 포함
- **[제4장](core_04_burden_traceability_verification.md#제4장-증명-부담-추적-가능성-확인)** (**1**절부터 **5**절) — 증명 부담, 추적 지도, 관찰 가능성, 보안 한도, 증거 표준

이것들은 준수가 평가될 때마다 적용된다 — 인증이 있든 없든.

**[제9장 — 시스템 정렬 인증](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)**은 중대한 경우 포럼 감독을 받는 **인증 절차**를 제공한다. 여기에는 시스템 전체 평가 영역, 시스템 및 기관 인증 기록 의무, 인증 결과, 인증 간격, 이의제기 가능성 경로, 제11장으로 이어지는 검증 입력 연결고리가 포함된다. 이 장은 제2장에서 제4장까지를 **적용**하며 이를 다시 서술하지는 않는다.

독자는 다음처럼 다루어서는 안 된다:
- **시스템 또는 기관 인증 기록**을 제2장에서 제4장까지에 따른 지속적 준수의 대체물로 취급하는 것
- **제9장** 인증, 조건부 인증, 또는 재인증을 이 장의 증명, 추적, 또는 증거 표준을 낮추는 것으로
- 체계가 이전에 인증되었다고 **제2장부터 제4장**을 선택으로 — 그 장들 아래의 확인된 비준수는 제9장 아래에서 인증을 재개방하거나 무너뜨릴 수 있다

---

**이전 파일(이 언어):** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**다음 파일(이 언어):** [core_05__definitions_home.md](core_05__definitions_home.md)

**구속력 있는 원문:** [core_04_burden_traceability_verification.md](../../core_04.000_burden_traceability_verification.md)
