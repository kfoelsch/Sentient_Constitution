<!-- Current-source integration draft; AI-assisted, unreviewed, not ready for synchronization.
Source: subcore_03.010_definition_structure.md SHA-256: 82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89
Historical input: project/translation_drafts/2026-12-15/group_b_extracted/ko__subcore_03.010_definition_structure.md
Sections 1–4.1 carried forward pending comparison; §§4.2–4.4 and §5 prose updated. Navigation and trace require review.
-->

<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/ko__subcore_03.010_definition_structure.md
Input SHA-256: f69d087563e67ce189817930635ffcd8b9dc8fafcafb321d8c41e6210ab6d6ea
Source: subcore_03.010_definition_structure.md; commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
-->

<!-- Staging addition: translation of pinned source §§1–5. Source: subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements; base commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. -->
<a id="subcore-3-a-definition-structure-and-component-requirements"></a>
# SUBCORE 3-A: 정의 구조와 구성요건

<details>
<summary><strong><span style="color: #2563eb;">코퍼스 내 위치(비운영): 파일 구조와 읽기 규칙</span></strong></summary>

> 이 파일은 [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions)에 붙은 [subcore](../../../../subcore_03.080_band_integrative.md#subcore) 파일로서, 해당 장과 같은 효력을 지니며 번호가 붙은 `core_*` 파일 및 나머지 subcore와 함께 하나의 텍스트로 읽을 때만 구속력을 갖는 [Sentient Constitution]의 일부다. 2026-11-20 전까지는 독립 장이었다. 이 파일은 **Subcore 3-A**, 곧 정의 구조와 구성요소 정렬(O/M/A/C)을 담는다. **Subcore 3-B**—정의의 무결성, 회피, 비준수—는 [`subcore_03.020_definition_integrity.md`](../../../../subcore_03.020_definition_integrity.md)에 있다. 장 번호와 상호 참조는 통합된 텍스트와 일치한다. 읽기 순서, 구속/지원 구분, 코퍼스 판본 메타데이터는 [README.md](../../../../README.md)에서 관리한다.
>
> **상류:** 이 파일이 붙어 있는 [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions).
> **하류:** [Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification).

</details>

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(비운영): 정의 스택과 Subcore 3-A의 위치</span></strong></summary>

> **Chapter Three와 그 subcore**가 헌법상 정의 스택을 이룬다. 이를 적용하는 운영 정의는 **[CJS](../../../../corpus_joint_structure.md)**에 담긴다.
> - **Subcore 3-A(이 파일)** — O/M/A/C 정의 구조와 구성요소 정렬: 모든 정의는 **존재론(O)**(무엇인가), 평가 의무와 엮인 **측정(M) 등록부**(어떻게 측정하고 평가해야 하는가), **준수(C)**(무엇이 성립해야 하는가)를 연결한다 ([§3 정의 구성요소와 공동 충족](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 정의 무결성 요건](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement)).
> - **Subcore 3-B** — 정의의 무결성, 회피, 비준수 ([Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)).
> - **Subcore 3-C** — 입증 책임, 정의 추적 가능성, 관찰 가능성, 보안 한도 아래의 검증, 검증 접근성 ([입증 책임, 추적 가능성, 검증](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)).
> - **제3장과 하위헌법 3-D부터 3-O** — 측정, 평가, 준수에 공통되는 어휘다. 각 목적과 다리에 하나의 정점 파일([하위헌법 3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg)부터 3-I), 각 띠에 하나의 파일([하위헌법 3-K](../../../../subcore_03.070_band_accountability.md#subcore-3-k-accountability-definitions)부터 3-J)이 있다. 읽기 순서와 지도는 [Chapter Three compass](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).
> - **CJS** — 구현 간 용어의 운영 정의 ([CJS-3.105](../../../../corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef) 운영 클러스터 라이브러리). Chapter Three의 정전상 거처를 적용하며 재정의하지 않는다. **CS**, **CI**, **CF**의 분야 분류체계와 프로토콜에도 같은 규칙이 적용된다.
>
> 추가 안내:
> - **재배치 금지 규칙:** 정의 범위를 넘어서는 절차 흐름, 집행 장치, 분류 체계를 이 장에 흡수해서는 안 된다.

</details>

<br>

Subcore 3-A는 **정의 구조와 구성요소 정렬**을 다루는 헌법상 정전 파일이다.

<a id="1-purpose-role-and-scope"></a>
### 1. 목적, 역할 및 범위
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Preamble §1 The Model](../../../../core_00.000_preamble.md#the-model);
  - [Chapter Two §1 Purpose, Role, and Scope](../../../../core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*values and constraints this definition stack serves*);
  - [Chapter Two §14.2 Definitional Layer and Required Disciplines](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines) (2.030 §14.2) (*Chapter Three and its subcore govern the meaning, evaluation, and satisfaction conditions of every term*).
- Tetrad leg(s): **oversight**, **accountability** (definitions must be assessable and enforceable on observable behavior). Primary aim(s): **Flourishing** and **Continuity**. [material stake](../../../../core_00.000_preamble.md#material-stake) scaling applies chapter-wide.
- Downstream:
  - within this Subcore:
    - [§3.2 Measurement Components](#32-measurement-components-m--how-it-must-be-measured) and
    - [§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed) (*Measurement (M) register interwoven with the assessment duty; O/M/A/C entry shape used by Chapter Three's definitions*);
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement);
  - in the rest of the definition stack:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Chapter Three Compass and Definition Map](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- Read with:
  - [Chapter One — constitutional owner register](../../../../core_01.000_constitutional_map.md#6-principles-definitions-and-rights) and
  - [Authority Stack and Internal Hierarchy](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Constitutional Constraint](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) — later enforcement, governance, implementation, measurement, audit, and classification mechanics must comply.

</details>

**목적:** 3-A는 모든 헌법상 정의의 구성 방법을 정한다. 정의는 용어가 무엇인지(O), 어떻게 측정하고(M) 평가하는지(A), 실제로 무엇이 성립해야 하는지(C)를 밝혀야 한다. 네 부분은 일치하며 실제 작동하는 시스템 전체에 대해 모두 충족되어야 한다.

**역할:** 3-A는 정의 체계의 첫 층이다. 이후의 집행, 거버넌스, 구현, 측정, 감사 및 분류 장치는 여기서 정한 [헌법적 제약](../../../../subcore_03.080_band_integrative.md#constitutional-constraint)을 따라야 한다. 제2장은 가치와 제약을, 3-B는 적용되는 정의의 미충족을, 3-C는 준수 입증 책임과 방법을 정한다. [제3장](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions)은 정의의 개요이며 3-D부터 3-O까지 각 목적과 각 다리의 정점 파일 및 각 밴드 파일에 완전한 정의가 있다. [제3장 나침반](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map)에 목록이 있다.

**범위:** 이 하위헌법은 네 구성 요소와 각각의 역할 및 공동 충족(3절, 3.1~3.4), 정의 무결성 요건(4절), 정의 체계 전체의 정합성(5절)을 다룬다. 정의 미충족 판단은 3-B, 입증 책임과 추적 및 검증은 3-C, 정식 정의 자체는 제3장에 맡긴다.

### 2. 정의에 고정된 구조가 필요한 이유

*쉽게 말해: 편리한 대로 무엇이든 뜻할 수 있는 말은 누구도 보호하지 못한다. 이 파일은 헌법의 모든 용어를 실제로 일어나는 일에 비추어 확인할 수 있게 한다.*

규칙은 사용하는 말만큼만 강하다. *안전*이나 *공정한 대우* 같은 용어가 목표만 가리키고 측정 방법이나 실무에서 참이어야 할 것을 말하지 않으면 누구든 충족했다고 주장할 수 있다. 이 파일은 모든 정의에 동일한 네 부분(용어가 무엇인지, 측정 방법, 평가 방법, 성립해야 할 조건)을 두고 실제 작동하는 시스템에 대해 네 부분 모두 충족하도록 요구한다. 그래야 sentient가 시스템에 약속된 문구를 근거로 책임을 물을 수 있다.

**근거:**

- 전문:
  - [헌법상 Tetrad](../../../../core_00.000_preamble.md#constitutional-tetrad): 이 파일이 담당하는 다리:
    - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability): 결정은 사용된 조건의 모든 요소에 대해 책임을 물을 수 있다;
    - [Oversight](../../../../subcore_03.055_apex_oversight_leg.md#oversight): 모든 용어를 실제로 일어나는 일에 비추어 확인할 수 있다;
  - [두 헌법 목적](../../../../core_00.000_preamble.md#two-constitutional-aims): 이 파일이 섬기는 두 목적:
    - [Flourishing](../../../../core_00.000_preamble.md#flourishing): 편의에 따라 뜻을 바꿀 수 없는 용어가 sentient를 보호한다;
    - [Continuity](../../../../core_00.000_preamble.md#continuity): 고정된 구조가 텍스트가 확장되어도 정의를 견고하게 유지한다;
- Chapter Two 원칙:
  - [§5 진실(인식론적 무결성 제약)](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 헌법상 우회 금지 원칙](../../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
  - [§14.2 정의 계층과 필수 규율](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines);
- Chapter Four 조항:
  - [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*감사, 투명성, 독립 검증*);
  - [Article XX-A](../../../../core_04.030_rights_part_d.md#article-xx-a-proportional-comprehensibility-right) (*비례적 이해 가능성에 대한 권리*).

<a id="3-definition-components-and-joint-satisfaction"></a>
### 3. 정의 구성요소와 공동 충족

*쉽게 말해: 모든 헌법상 정의는 연결된 부분으로 구성된다. 용어가 무엇인지(O), 어떻게 측정·평가해야 하는지(평가와 엮인 측정 등록부, M/A), 실무에서 무엇이 성립해야 하는지(C)이며, 이 부분들은 서로 정렬되어야 한다. 한 부분을 충족하면서 다른 부분을 회피하면 충족이 아니다. 집행, 거버넌스, 측정 운영은 이후 장에 두고 이 장의 규칙을 따라야 한다.*

모든 헌법상 정의는 각각 정확히 하나의 역할을 맡는 연결된 부분으로 구성되어야 한다.

- **존재론(O)** — 용어가 무엇에 관한 것인지.
- **측정(M)** — 각 층위에서 어떤 측정이 적용되는지. 측정 경로 지정은 평가가 적절한 증거를 향하도록 하지만 합격/불합격 결과를 정하지 않는다.
- **평가(A)** — 용어를 어떻게 평가해야 하는지. Subcore 3-D부터 3-O까지의 각 정의 항목에서는 **측정(M)** 등록부가 **평가(A)** 구성요소에 엮인다. [§3.3 평가 구성요소](#33-assessment-components-a--how-it-must-be-assessed)를 보라.
- **준수(C)** — 실무에서 무엇이 참이어야 하는지.

이 부분들은 각 정의 안에서 일관성을 유지해야 한다. 정의 범위를 넘어서는 집행, 거버넌스, 시행, 측정 운영, 감사, 분류 장치는 이후 장에 속하며 여기서 정한 [헌법상 제약](../../../../subcore_03.080_band_integrative.md#constitutional-constraint)을 준수해야 한다.

적용되는 정의는 sentient, 기계, 장소에 걸쳐 있는 시스템을 포함하여 실제 작동하는 시스템 전체에 적용되어야 한다. O/M/A/C 네 부분은 동일한 평가 범위와 시험 조건에서 모두 동시에 통과해야 한다. 시스템 일부를 떼어내거나, 산정 범위를 좁히거나, 다른 부분을 약화시켜 한 부분만 통과시키는 것은 허용되지 않는다.

<a id="31-ontological-components-o--what-it-is"></a>
#### 3.1 존재론 구성요소(O) — 그것은 무엇인가

*쉽게 말해: O 부분은 한 가지 질문에 답한다. **이 용어는 무엇에 관한 것인가?** 대상과 경계를 정한다. 측정·판정 방법이나 합격·실패 기준을 정하지 않는다. 그것들은 이후 부분에서 다룬다.*

존재론 부분(O)은 용어가 무엇에 관한지 설명한다. 용어의 측정이나 평가 방법, 합격 또는 실패 기준을 정해서는 안 된다. 이는 각각 측정(M), 평가(A), 준수(C) 부분에 속한다. 또한 실제 시스템 작동 방식과 맞아야 한다. 이름, 공식 분류, 관할권, 명시된 목적만으로 용어의 범위가 결정되는 것은 아니며 실제 행위나 영향이 달리 보여 준다면 그에 따른다.

정의에서 O 부분은 표지가 붙은 짧은 필드 목록으로 작성한다. 각 필드는 일상적인 질문에 답한다.

- **범위 안:** 용어가 실제로 포함하는 것. 시스템의 실제 구성요소, 상호 작용, 의존 요소, 이 용어와 관련해 중요한 실제 효과를 적는다.
- **범위 밖:** 용어가 포함하지 않는 것. 해당 사안과 인접한 개념, 다른 정전상 거처, 통상적인 예외 사안을 적는다. 속이 빈 표지, 문서상 대체물, 기타 비준수 방식은 여기에 넣지 않는다. 이는 C의 **주요 실패**에 속한다.
- **의존:** *(해당하는 경우에만 사용)* 이 용어가 기반으로 삼는, 이미 정의된 다른 것(예: 한도, 최소 기준, 전제하는 목표)을 적는다. 다른 것이 있어야만 이 용어가 성립한다면 여기서 이름을 밝힌다.

다음 사항은 의도적으로 O 부분에 넣지 않는다.

- 용어가 *무엇에 기여하는지* 또는 더 큰 그룹에서 *어디에 속하는지* — 정의의 상호 참조에 둔다;
- 용어를 측정하거나 평가하는 방법 — M과 A에 둔다;
- 충족 또는 위반의 기준 — 표지나 문서가 실제 효과 없이 충족을 주장하는 경우를 포함해 C에 둔다.

하위 코어 3-D부터 3-O까지의 각 정의 항목은 이 절에서 정한 존재론 구성요소 형식으로 O 요건을 갖춰야 한다.

<a id="32-measurement-components-m--how-it-must-be-measured"></a>

#### 3.2 측정 구성요소(M) — 어떻게 측정해야 하는가

*쉽게 말해: M 부분은 한 가지 질문에 답한다. **이 용어를 판단할 때 무엇을 살펴봐야 하는가?** 적용되는 측정 항목을 지정한다. 합격 또는 실패 여부는 정하지 않는다. 그 판단은 이후에 한다.*

측정 부분(M)은 각 층위에서 용어에 적용되는 측정 항목을 정한다. 평가가 적절한 증거를 향하도록 한다. 합격이나 실패의 기준을 정해서는 안 된다. 그것은 준수(C) 부분에만 속한다.

Chapter Three의 말단 정의에서 M은 **측정 및 평가 방법**이라는 독자용 표제 아래 평가(A) 부분에 엮인다. 각 층위는 측정 항목을 먼저 적고 그 바로 아래 줄에 대응하는 평가를 적는다. 필드는 다음과 같다.

- **주요 측정:** 먼저 살필 핵심 항목, 즉 해당 맥락에서 평가자가 따라야 할 첫 증거 경로.
- **보조 측정:** *(해당하는 경우 사용)* 주요 측정과 함께 포함해야 하는 추가 측정이며 선택 사항이 아니다. 좁은 증거 일부 뒤에 문제가 숨지 않도록 평가 범위를 넓힌다.
- **3차 측정:** *(해당하는 경우 사용)* 특히 수치, 표지, 자체 보고, 공식 분류가 실제 결과를 대신할 수 있는 경우 측정 자체의 무결성을 확인한다.

모든 정의에 세 층위가 필요한 것은 아니다. 어떤 용어는 주요 측정만 두고, 더 넓거나 깊은 검토가 필요한 경우 보조 또는 3차 측정을 둔다.

다음 사항은 의도적으로 M 부분에 넣지 않는다.

- 충족 또는 위반 기준 — C에 둔다;
- 용어의 대상 — O에 둔다;
- 그 자체로 완결된 평가 의무 — A에 둔다(다만 각 측정은 바로 아래 줄의 평가와 짝을 이룬다).

하위 코어 3-D부터 3-O까지의 각 정의 항목은 이 절에서 정한 측정 구성요소 형식으로 M 요건을 갖춰야 한다.

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 평가 구성요소(A) — 어떻게 평가해야 하는가
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [Subcore 3-A opening](#subcore-3-a-definition-structure-and-component-requirements)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — A component role within O/M/A/C decomposition.
- Downstream: [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — exclusive enforcement pathway for evaluation requirements defined in Subcores 3-A and 3-B; [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — evidence sufficiency for that enforcement.
- Read with: [Chapter Three §3 Independent Definitions](../../../../core_03.000_definitions_home.md#3-independent-definitions) (3.000) — applicable definitions that govern assessment scope and conditions; assessment requirements apply consistently with every applicable Chapter Three definition within its admission scope.

</details>

<br>

*쉽게 말해: A 부분은 한 가지 질문에 답한다. **이 용어를 어떻게 판단해야 하는가?** 평가자가 무엇을 어떤 조건에서 살펴봐야 하는지, 불확실성을 어떻게 다룰지 정한다. 합격 또는 실패 기준은 정하지 않는다. 그것은 나중에 정한다.*

평가 부분(A)은 정의를 어떻게 평가해야 하는지 정한다. 합격 또는 실패의 기준을 정해서는 안 된다. 그것은 준수(C) 부분에만 속한다.

Chapter Three의 개별 용어 정의에서는 측정(M)과 평가(A)를 **측정 및 평가 방법**이라는 하나의 절에 함께 둔다.

그 절의 각 층위는 한 쌍이다. 측정 항목을 먼저 놓고, 그 측정에 대한 평가를 바로 아래 줄에 둔다. 평가 필드는 다음과 같다.

- **주요 평가:** 주요 측정을 판단하는 방법 — 평가자가 우선 평가해야 할 것과 그 평가가 실제로 도달해야 할 범위(표지나 문서가 아닌 실질).
- **보조 평가:** *(해당하는 경우 사용)* 보조 측정을 판단하는 방법 — 주요 측정이 양호해 보여도 더 넓은 증거가 중요한 경우 포함해야 할 것.
- **3차 평가:** *(해당하는 경우 사용)* 3차 측정을 판단하는 방법 — 대리 지표, 척도, 공식 분류가 실제 결과를 계속 반영하는지 확인한다.

모든 층위에서 A 부분은 다음을 해야 한다.

- 평가해야 할 대상을 밝힌다;
- 평가가 이루어져야 하는 조건을 밝힌다;
- 중요한 경우 불확실성을 다루는 방법을 밝힌다.

다음 사항은 의도적으로 A 부분에 넣지 않는다.

- 충족 또는 위반 기준 — C에 둔다;
- 용어의 대상 — O에 둔다;
- 각 층위에서 적용되는 측정 자체 — M에 둔다(다만 각 측정은 바로 아래 줄의 평가와 짝을 이룬다).

하위 코어 3-D부터 3-O까지의 각 정의 항목은 이 절에서 정한 평가 구성요소 형식으로 A 요건을 갖춰야 한다.

이 평가 규칙을 적용할 때 판정은 주장이나 문서만이 아닌 충분한 실제 증거에 근거해야 하며, 용어가 적용되는 모든 곳에 같은 규칙을 적용해야 한다.

<a id="34-compliance-components-c--what-must-be-true-in-practice"></a>
#### 3.4 준수 구성요소(C) — 실무에서 무엇이 참이어야 하는가

*쉽게 말해: C 부분은 한 가지 질문에 답한다. **실제로 무엇이 성립해야 하며, 언제 이 용어가 위반되는가?** 관찰 가능한 행위와 효과를 근거로 충족 조건과 실패 기준을 정하며, 시스템 자신의 주장이나 문서에 의존하지 않는다.*

준수 부분(C)은 용어가 충족되기 위해 실세계에서 성립해야 할 조건을 정한다. 시스템 자신의 주장, 문서, 표명된 의도가 아니라 관찰 가능한 행위와 효과를 토대로 해야 한다.

Chapter Three의 개별 용어 정의에서 준수(C)는 **성립해야 하는 것**이라는 표제 아래에 둔다. 필드는 다음과 같다.

- **주요 실패:** 주요 층위에서 용어를 위반하는 경우 — 예컨대 핵심 측정 항목이 속이 비었거나, 추적할 수 없거나, 실제 시스템 작동 방식과 모순되는 경우.
- **보조 실패:** *(해당하는 경우 사용)* 보조 층위에서 용어를 위반하는 경우 — 예컨대 주요 검토는 안정적으로 보여도 의존 시스템의 붕괴나 상호 작용하는 연결 시스템처럼 더 넓은 문제가 용어를 무력화하는 경우.
- **3차 실패:** *(해당하는 경우 사용)* 3차 층위에서 용어를 위반하는 경우 — 예컨대 대리 지표나 척도를 그것만으로 충분하다고 취급하거나, 알려진 괴리를 무시하거나 바로잡지 않는 경우.

모든 정의에 세 실패 층위가 있는 것은 아니다. 어떤 용어는 주요 실패만 정하고, 층위에 맞춘 위반 조건이 필요한 경우 보조 또는 3차 실패를 추가한다.

실패 층과 측정 층이 일대일로 대응할 필요는 없다. 정의는 해당 층의 측정을 명시하지 않고 이차 또는 삼차 실패를 명시할 수 있다. 그 실패는 정의가 명시한 측정에 따라 평가하며, 측정 층이 없다고 실패의 범위가 좁아지지는 않는다.

모든 층위에서 C 부분은 다음을 해야 한다.

- 관찰하고 집행할 수 있는 결과를 명시한다;
- 정의가 충족되거나 위반되는 때를 명시한다;
- 표지, 공식 분류, 표명된 목적만이 아닌 실제 행위와 효과에 연결한다.

다음 사항은 의도적으로 C 부분에 넣지 않는다.

- 용어의 대상 — O에 둔다;
- 적용되는 측정 항목이나 평가 방법 — M과 A에 둔다.

하위 코어 3-D부터 3-O까지의 각 정의 항목은 이 절에서 정한 준수 구성요소 형식으로 C 요건을 갖춰야 한다.

<a id="4-definition-integrity-requirement"></a>
### 4. 정의 무결성 요건
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — O/M/A/C component structure and whole-system joint-satisfaction rule.
- Downstream:
  - within this Subcore:
    - [§4.4 Interpretation Rule under Ambiguity](#44-interpretation-rule-under-ambiguity);
    - [§5 Consistency across the Definition Stack](#5-consistency-across-the-definition-stack);
  - in Subcores 3-B and 3-C:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C).
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — operative meaning for every “reasonably foreseeable” in Subcores 3-A to 3-C.

</details>

<br>

*쉽게 말해: 정의를 올바르게 구성하는 것만으로는 부족하다. 적용될 때도 온전해야 한다. 정의를 부분적으로 충족하거나, 해석으로 약화하거나, 범위를 잘라 악용해서는 안 된다. 측정값을 최적화하면서 그 측정이 대표하는 결과를 악화시키는 일도 포함된다. 문언이 여러 해석을 허용하면 보호 범위를 온전히 유지하는 해석을 택한다.*

<a id="41-core-integrity-conditions"></a>
#### 4.1 핵심 무결성 조건

모든 정의는 적용될 때 온전해야 한다. [§3 정의 구성요소와 공동 충족](#3-definition-components-and-joint-satisfaction)에서 요구하는 연결된 부분은 다음과 같아야 한다.

- 서로 일치해야 한다;
- 모두 함께 충족되어야 한다. 한두 부분만 충족하는 것으로는 부족하다;
- 같은 시스템과 같은 조건에서 충족되어야 한다. 좁은 일부에서 한 부분을 통과시키고 다른 일부에서 다른 부분을 통과시킬 수 없다.

어느 한 부분이라도 실패하면 정의는 충족되지 않는다.

<a id="42-non-compliance-by-structural-or-applied-weakening"></a>
<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 정의를 약화하면 그 정의를 충족하지 못한다

이 절은 정의를 구성하고 읽는 방법에 관한 규칙이다. 시스템이 실제로 정의를 충족하지 못했는지, 어떤 회피 유형을 판단에 포함하는지는 [하위 코어 3-B §3 정의의 온전성 및 회피 방지 제약](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints)과 [§4 관찰 가능한 시스템 행동에 따른 미준수](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)가 정한다.

정의를 구성하거나 읽거나 적용하는 방식이 한 부분을 충족하면서 다음 중 하나를 허용한다면 그 정의는 충족되지 않은 것이다.
- 다른 부분을 약화하거나 우회하거나 그와 충돌하는 것
- 전체 시스템이 작동할 때 정의의 온전한 의미, 평가 요건 및 현실 세계의 요건을 충족하지 못하는 결과를 내는 것
- 일부만, 선택된 사례에서만, 또는 특정 조건에서만 통과하는 것 — 정의가 실제로 요구하는 조건에서는 유지되지 않을 통과 판정

<a id="43-construction-constraints"></a>
#### 4.3 구성 제약

정의는 다음과 같이 작성해야 한다.

- 시스템의 실제 행동과 결과를 반영하는 조건에서만 O/M/A/C 모든 부분이 함께 충족될 수 있어야 한다;
- 일반화, 분할, 평가 범위 축소, 관련 시스템 요소·상호작용·효과의 누락으로 어느 한 부분만 충족할 수 없어야 한다;
- 어떤 측정도 그것이 포착하려는 결과를 대신하지 못한다.
  - 실제 결과와 괴리되는 측정은 정의를 충족할 수 없다([대리 지표 괴리](../../../../subcore_03.085_band_oversight.md#proxy-divergence) 참조)
  - 측정의 선택이 평가하거나 실제로 충족해야 할 범위를 좁혀서는 안 된다
- 명시되지 않은 가정, 숨은 의존관계, 빠진 조건이 평가 대상이나 실무상 성립 조건을 바꾸거나 약화시키지 않아야 한다.


<a id="44-interpretation-rule-under-ambiguity"></a>
#### 4.4 모호한 경우의 해석 규칙
정의를 합리적으로 여러 방식으로 읽을 수 있다면 제2장 §14.3이 요구하는 대로 전체 의미를 보존하는 해석을 사용한다. [최대한의 보호 효과](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect)를 갖는 해석을 사용하며 [추상적 엄격성](../../../../subcore_03.080_band_integrative.md#abstract-strictness)에 따른 해석은 사용하지 않는다. 이 해석은 정의의 적용을 규율하고 평가의 엄밀성과 실제 요건을 유지해야 한다.
적용 결과 다음 문제가 생기면 정의에 결함이 있다.
- 정의가 스스로 모순된다.
- 명시된 범위가 실제로 다뤄야 할 범위에 미치지 못한다.
- 필수인 다른 부분을 건너뛰고 한 부분만 충족한다.
결함 있는 정의는 시스템이 잘 작동하는 것처럼 보이고 아직 문제가 없더라도 그 자체로 이 하위헌법에 부합하지 않는다.
결함 있는 정의는 준수 판정의 근거가 될 수 없으며 정의의 결함은 평가 회피나 지연의 이유가 될 수 없다. 정식 위치에서 정의가 수정될 때까지 문구와 목적이 허용하는 최대한의 보호 효과를 갖는 해석과 다른 모든 적용 가능한 정의에 따라 평가한다.
문구와 구조가 허용하는 다른 합리적 해석보다 보호를 약화하거나 확인 범위를 좁히거나 실제 요구 결과를 낮추는 해석은 허용되지 않는다.

<a id="5-consistency-across-the-definition-stack"></a>
### 5. 정의 스택 전체의 정합성
<!-- Trace and definition links use English labels pending localization. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction).
- Downstream: [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, section 4 — Definition Traceability Requirement](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); Subcore 3-C sections **4**, **3**, **5**, and **6** where “reasonably foreseeable” appears without an inline Chapter Three pointer.
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — the rule for every “reasonably foreseeable” in Subcores 3-A to 3-C. The term itself is defined at [Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) in Subcore 3-N.

</details>


<strong><span style="color: #2563eb;">정의:</span></strong> [Foreseeability](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*쉽게 말해 정의는 문서상으로만이 아니라 실제 정의 체계 전체에서 일관되어야 한다. 정상 작동, 저하된 작동, 적대적 압력, 시간의 경과, 다른 시스템과의 상호작용, 합리적으로 예견 가능한 모든 상황과 문구의 모든 합리적 해석에서 각 부분이 일치해야 한다.*

하위헌법 3-A부터 3-C 어디에서든 “합리적으로 예견 가능한”은 하위헌법 3-N의 [예견 가능성과 합리적으로 예견 가능](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) 정의(Def.O2 진실과 인식적 무결성의 일부)가 정하는 의미 그대로이며 더 느슨한 의미는 없다. 각 사용은 그 정의를 명확히 가리켜야 한다.
정의의 구성 부분은 다음 모두에서 일관되어야 한다.
- 관련되는 경우 정상 작동, 저하된 작동, 적대적 압력, 시간에 따른 변화와 다른 시스템과의 상호작용을 포함한 전체 작동 조건;
- 모든 [합리적으로 예견 가능한](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) 조건;
- 정의의 문구와 구조가 허용하는 모든 합리적 해석.

---

**Previous file:** [core_03.000_definitions_home.md](../../../../core_03.000_definitions_home.md)

**Next file:** [subcore_03.020_definition_integrity.md](../../../../subcore_03.020_definition_integrity.md)
