<!--
Draft provenance
- Locale/variety: ko (see translations/ko/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.010_definition_structure.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ko/core_02_definition_structure.md (old Chapter Two definition structure); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-A definition structure. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<a id="chapter-two-definition-structure-and-component-requirements"></a>
# 제2장: 정의 구조와 구성 요건

<details>
<summary><strong><span style="color: #2563eb;">코퍼스에서의 위치(비운영): 파일 구조와 읽기 규칙</span></strong></summary>

> 이 파일은 [영어 제2장](../../core_02.000_definition_structure.md)의 **독자 언어 시험본**입니다. 감지자 헌법의 구속력 있는 부분이 **아닙니다**. 두 번째 헌법이 **아닙니다**. 배포판이 **아닙니다**. `SC-Corpus-2026.08.09`에 **고정**되어 있습니다. 이 번역과 영어 원문이 어긋나 보이면, 번호 파일 [`core_02_definition_structure.md`](../../core_02.000_definition_structure.md)가 이깁니다. 읽기 순서와 판본 메타데이터는 [README.md](../../README.md)에 유지됩니다. 방법과 용어표: [translations/ko/README.md](README.md).
>
> **이전(이 언어):** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)
>
> **다음(이 언어):** [core_03_definition_integrity.md](core_03_definition_integrity.md)
> **읽기 호:** §1 목적과 역할 (O/M/A/C) → §2 정의 완전성 요건 → **§3 정의 스택에 걸친 일관성**.

</details>

<details>
<summary><strong><span style="color: #2563eb;">독자 안내(비운영): 정의 스택과 제2장이 사는 곳</span></strong></summary>

> **제2장부터 제5장**은 헌법 정의 스택을 이룬다. **[CJS](../../corpus_joint_structure.md)** 는 그것을 적용하는 운영 정의를 운반한다:
> - **제2장 (이 파일)** — O/M/A/C 정의 구조와 구성 정합: 모든 정의는 **존재론 (O)** (그것이 무엇인가), **평가 (A)** 의무와 엮인 **측정 (M)** 등록 (어떻게 측정되고 평가되어야 하는가), 그리고 **준수 (C)** (무엇이 버티어야 하는가)를 잇는다 ([§1 목적과 역할](core_02_definition_structure.md#1-목적과-역할); [§2 정의 완전성 요건](core_02_definition_structure.md#2-정의-완전성-요건)).
> - **제3장** — 정의 완전성, 회피, 비준수 ([제3장](core_03_definition_integrity.md#제3장-정의-완전성-회피-비준수)).
> - **제4장** — 증명 부담, 정의 추적 가능성, 관찰 가능성, 보안 한도 아래의 확인, 확인의 접근성 ([제4장 — 증명 부담, 추적 가능성, 확인](../../core_04.000_burden_traceability_verification.md#chapter-four-burden-of-proof-traceability-and-verification)).
> - **제5장** — 측정, 평가, 준수를 위한 공유 어휘 (사원(四元)의 다섯 띠 파일과 헌법 목적 파일에 걸친 1–3절의 독립, 무리, 묶음 정의: [번영 목적](core_05_apex_flourishing_aim.md), [감독](../../core_05.050_band_oversight.md), [참여](../../core_05.055_band_participation.md), [책무](../../core_05.035_band_accountability.md), [연속](../../core_05.040_band_continuity.md), [통합](../../core_05.045_band_integrative.md)); 읽기 순서와 지도는 [A부분](core_05__definitions_home.md#제5장-나침반과-정의-지도).
> - **CJS** — 교차 시행 용어의 운영 정의 ([CJS-5.105](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) 운영 무리 도서관); 제5장 정전 거처를 적용하라 — 재정의하지 말라. **CS**, **CI**, **CF**의 영역 분류와 규약도 같은 규칙을 따른다.
>
> 추가 안내:
> - **자리 옮김 금지 규칙:** 절차 작업 흐름, 집행 기계, 정의 범위를 넘는 분류 도식은 이 장에 흡수되면 안 된다.

</details>

<br>

제2장은 **정의 구조와 구성 정합**의 헌법 주관자다.

*쉽게 말해: 제2장부터 제5장까지는 헌법상 정의의 구조를 이룹니다. 제2장에서 구성하고, 제3장에서 온전하게 유지하며, 제4장에서 검증하고, 제5장에서 이름을 붙입니다. 제2장은 서로 연결된 부분으로 각 정의를 구성합니다. 즉 용어가 무엇을 가리키는지(O), 어떻게 측정하고 평가해야 하는지(평가와 결합된 측정 등록부, M/A), 실제로 무엇이 성립해야 하는지(C)입니다. 구현 간 운영 정의는 공동 구조 계열에 있습니다(../../[CJS-5.105 §1 헌법적 나침반 및 클러스터 지도](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)). 이는 제5장의 용어를 적용하며 새로 정의하지 않습니다.*

<br>


<a id="1-purpose-and-role"></a>
### 1. 목적과 역할
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: [전문 §1 모형](core_00_preamble.md#the-model) — [헌법 사원(四元)](core_00_preamble.md#constitutional-tetrad), [두 헌법 목적](core_00_preamble.md#two-constitutional-aims), [실질 이해관계](core_00_preamble.md#material-stake) 세기 조절은 절 추적을 통해 장 전체에 적용된다; [제1장 §1 목적과 역할](core_01_a_values_principles.md#1-purpose-and-role) (*이 정의 스택이 섬기는 가치와 제약*).
- 상류: [제2장 열림](#제2장-정의-구조와-구성-요건) — O/M/A/C 분해와 내부 정합 요건.
- 사원(四元) 다리: **감독**, **책무** (정의는 관찰 가능한 행위에 대해 평가 가능하고 집행 가능해야 한다). 일차 목적: **번영**과 **연속**. [실질 이해관계](core_00_preamble.md#material-stake) 세기 조절은 장 전체에 적용된다.
- 하류: [§1.2 측정 구성](#12-measurement-components)과 [§1.3 평가 구성](#13-assessment-components) (*평가 의무와 엮인 측정 (M) 등록; 이 장에서의 O/M/A/C 입구 형태*); [§2 정의 완전성 요건](#2-정의-완전성-요건); [제3장, 1절 — 정의 완전성과 회피 금지 제약](core_03_definition_integrity.md#1-정의-완전성과-회피-금지-제약); [제4장, 1절 — 전속 집행과 부담 배분](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation); [제5장 나침반과 정의 지도](core_05__definitions_home.md#제5장-나침반과-정의-지도).
- 함께 읽기: [전문 — 양의 주관자 등록](core_00_preamble.md#4-원칙-정의-권리)과 [권위 스택과 내부 위계](../../core_05.045_band_integrative.md#authority-stack-and-internal-hierarchy); [헌법 제약](../../core_05.045_band_integrative.md#constitutional-constraint) — 이후의 집행, 거버넌스, 시행, 측정, 감사, 분류 기계는 준수해야 한다; [CJS-5.105 §1 헌법 나침반과 무리 지도](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) — 운영 정의는 제5장 정전 거처를 적용하며, 재정의해서는 안 된다.

</details>

<br>

쉽게 말해, 이것은 제2장의 직무 설명입니다. 제2장은 정의 구조의 첫 번째 층을 맡습니다. 모든 헌법상 정의는 서로 연결된 부분으로 구성됩니다. 즉, 용어가 무엇을 뜻하는지(O), 어떻게 측정하고 평가해야 하는지(평가에 짜여 있는 측정 등록부, M/A), 실제로 무엇이 참이어야 하는지(C)이며, 이 부분들은 서로 정렬되어야 합니다. 한 부분을 충족하면서 다른 부분을 회피하는 것은 인정되지 않습니다. 집행, 거버넌스 및 측정 운영은 뒤이은 장에서 다루며, 이 장이 정한 바를 따라야 합니다.

모든 헌법상 정의는 연결된 부분들로 구성되어야 하며, 각 부분은 정확히 하나의 역할만 맡아야 합니다:
- **존재론 (O)** — 그 용어가 무엇에 관한 것인가.
- **측정(M)** — 각 계층에 어떤 측정값이 적용되는지입니다. 측정 라우팅은 평가가 적절한 증거를 향하도록 하지만, 합격 또는 불합격 결과를 정하지는 않습니다.
- **평가 (A)** — 그 용어가 어떻게 평가되어야 하는가. 제5장 잎 정의에서는 **측정 (M)** 등록이 **평가 (A)** 구성에 엮인다. [§1.3 평가 구성](#13-assessment-components)을 보라.
- **준수 (C)** — 실무에서 무엇이 참이어야 하는가.

그 부분들은 각 정의 안에서 일관되어야 한다. 집행, 거버넌스, 시행, 측정 운영, 감사, 정의 범위를 넘는 분류 기계는 이후 장에 속한다; 그것들은 여기서 세운 [헌법 제약](../../core_05.045_band_integrative.md#constitutional-constraint)을 준수해야 한다.

각 정의는 센티언트, 기계, 장소에 걸쳐 있는 시스템을 포함하여 실제로 운영되는 시스템 전체에 충족되어야 한다. O, M, A, C 항목은 동일한 평가 범위와 동일한 시험 조건에서 모두 함께 통과해야 한다. 시스템 일부를 제외하거나, 무엇을 포함하는지 범위를 좁히거나, 다른 항목을 약화해 한 항목만 통과하는 것은 인정되지 않는다.

<a id="11-ontological-components-o--what-it-is"></a>
<a id="11-ontological-components-o-what-it-is"></a>
#### 1.1 존재론 구성 (O) — 그것이 무엇인가

*쉬운 말로: O 부분은 하나의 단순한 질문에 답합니다 — **이 용어는 무엇에 관한 것인가?** 대상을 이름 붙이고 가장자리를 그립니다. 용어를 어떻게 재거나 판단하는지를 말하지 않고, 무엇이 합격 또는 불합격으로 세는지도 말하지 않습니다; 그것은 뒤에 옵니다.*

존재론 부분 (O)은 그 용어가 무엇에 관한 것인지를 기술한다. 용어를 어떻게 측정하거나 평가하는지를 말해서는 안 되고, 무엇이 합격 또는 불합격으로 세는지를 말해서도 안 된다 — 그것은 측정 (M), 평가 (A), 준수 (C) 부분에 산다. 그것은 또한 체계가 실제로 작동하는 방식과 맞아야 한다: 이름, 공식 범주, 관할, 또는 말해진 목적은, 실제 행위나 실제 효과가 달리 말할 때, 용어가 무엇을 덮는지를 결말하지 않는다.

정의에서 O 부분은 꼬리표가 붙은 짧은 필드 목록으로 쓴다. 각 필드는 평이한 질문에 답한다:

- **범위 안:** 그 용어가 *실제로* 덮는 것. 체계의 실제 부분, 그것들이 어떻게 함께 작동하는지, 무엇에 기대는지, 이 용어에 실제로 중요한 효과를 열거한다.
- **범위 밖:** 그 용어가 *덮지 않는* 것. 인접 개념, 형제 거처, 또는 사항 밖의 보통 사례를 이름 붙이라 — 빈 꼬리표, 종이 대체물, 그 밖의 비준수 틀 짓기가 아니다. 그것은 C (**일차 실패**)에 속한다.
- **의존:** *(적용될 때에만 쓴다)* 이 용어가 그 위에 지어지는 *다른*, 이미 정의된 것 — 예를 들어 한도, 최소 바닥, 또는 이미 자리에 있다고 가정하는 목표. 그 다른 것이 존재할 때에만 용어가 성립하면, 여기서 이름 붙인다.

어떤 것은 일부러 O 부분에 **넣지 않는다**:

- 그 용어가 *흘려 들어가는* 것, 또는 그것이 *자리하는* 더 큰 무리 — 그것은 정의의 교차 참조에 속하며, 여기가 아니다;
- 용어가 어떻게 측정되거나 평가되는가 — 그것은 M과 A에 속한다;
- 무엇이 용어를 충족하거나 깨뜨리는 것으로 세는가 — 그것은 C에 속한다. 실제 효과 없이 충족을 주장하는 꼬리표나 서류를 포함한다.

제5장 잎 정의는 이 절이 말한 존재론 구성 형태를 써서 그 O 요건을 실어야 한다.

<a id="12-measurement-components"></a>
<a id="12-measurement-components-m--how-it-must-be-measured"></a>
<a id="12-measurement-components-m-how-it-must-be-measured"></a>
#### 1.2 측정 구성 (M) — 어떻게 측정되어야 하는가

*쉬운 말로: M 부분은 하나의 단순한 질문에 답합니다 — **이 용어를 판단하려면 무엇을 보아야 하는가?** 적용되는 측정을 이름 붙입니다. 용어가 합격하는지 불합격하는지는 말하지 않습니다; 그것은 뒤에 옵니다.*

측정 부분(M)은 각 계층에서 용어에 어떤 측정이 적용되는지 명시합니다. 평가가 올바른 증거를 향하도록 안내합니다. 무엇을 통과 또는 실패로 볼지 정해서는 안 되며, 이는 준수 부분(C)에만 속합니다.

제5장의 말단 정의에서는 독자용 표제 **측정 및 평가 방법** 아래에서 측정(M)이 평가 부분(A)에 통합됩니다. 각 계층은 먼저 측정 항목을 제시하고, 바로 다음 줄에 이에 대응하는 평가를 제시합니다. 각 필드는 다음과 같이 작동합니다:

- **일차 측정:** 먼저 보아야 할 주요한 것 — 이 맥락에서 이 용어에 대해 평가하는 이가 따라야 할 첫 증거 경로.
- **이차 측정:** *(적용될 때 쓴다)* 일차와 함께 포함되어야 하는 추가 측정 — 선택적 보탬이 아니다. 점검을 넓혀, 문제가 좁은 증거 조각 뒤에 숨지 못하게 한다.
- **삼차 측정:** *(적용될 때 쓴다)* 측정 자체에 대한 완전성 점검 — 특히 숫자, 꼬리표, 자기 보고, 또는 형식 범주가 실제 결과를 대신할 수 있는 곳에서.

모든 정의에 세 계층이 필요한 것은 아닙니다. 일부 용어는 기본 측정만 선언하고, 더 넓거나 깊은 점검이 필요한 경우에는 보조 또는 3차 측정을 추가합니다.

어떤 것은 일부러 M 부분에 **넣지 않는다**:

- 무엇이 용어를 충족하거나 깨뜨리는 것으로 세는가 — 그것은 C에 속한다;
- 그 용어가 무엇에 관한 것인가 — 그것은 O에 속한다;
- 그 자체로서의 온전한 평가 의무 — 그것은 A에 속한다 (다만 각 측정은 바로 아래 줄의 평가와 짝을 이룬다).

제5장 잎 정의는 이 절이 말한 측정 구성 형태를 써서 그 M 요건을 실어야 한다.

<a id="13-assessment-components"></a>
<a id="13-assessment-components-a--how-it-must-be-assessed"></a>
<a id="13-assessment-components-a-how-it-must-be-assessed"></a>
#### 1.3 평가 구성 (A) — 어떻게 평가되어야 하는가
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: 원칙: [제2장 열림](#제2장-정의-구조와-구성-요건); [§1 목적과 역할](#1-목적과-역할) — O/M/A/C 분해 안의 A 구성 역할.
- 하류: [제3장, 1절 — 정의 완전성과 회피 금지 제약](core_03_definition_integrity.md#1-정의-완전성과-회피-금지-제약); [제4장, 1절 — 전속 집행과 부담 배분](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation) — 제2장과 제3장에서 정의된 평가 요건에 대한 전속 집행의 명명된 경로; [제4장, 5절 — 준수 증거 표준](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard) — 그 집행을 위한 증거의 충분성.
- 함께 읽기: [제5장 독립 정의](core_05__definitions_home.md#1-interdependent-definitions) — 평가의 범위와 조건을 다스리는 적용되는 정의; 평가 요건은 입장 범위 안에서 적용되는 모든 제5장 정의와 일관되게 적용된다.

</details>

<br>

*쉬운 말로: A 부분은 하나의 단순한 질문에 답합니다 — **이 용어는 어떻게 판단되어야 하는가?** 평가하는 이가 무엇을 보아야 하는지, 어떤 조건 아래에서인지, 불확실성을 어떻게 다루는지를 말합니다. 용어가 합격하는지 불합격하는지는 말하지 않습니다; 그것은 뒤에 옵니다.*

평가 부분(A)은 정의를 어떻게 평가해야 하는지 설명합니다. 무엇을 통과 또는 실패로 볼지 정해서는 안 되며, 이는 준수 부분(C)에만 속합니다.

제5장의 개별 용어 정의에서는 측정(M)과 평가(A)가 **측정 및 평가 방법**이라는 하나의 절에 함께 나타납니다.

해당 절에서 각 계층은 한 쌍으로 구성됩니다. 측정을 먼저 제시하고, 바로 아래 줄에 그 측정에 대한 평가를 둡니다. 평가 항목은 다음과 같습니다:

- **1차 평가:** 기본 측정을 판단하는 방법—평가자가 먼저 무엇을 평가해야 하는지, 그리고 그 점검이 실제로 어디까지 도달해야 하는지(명칭이나 서류가 아니라 실질).
- **2차 평가:** *(해당하는 경우 사용)* 보조 측정을 판단하는 방법—기본 측정이 양호해 보여도 더 폭넓은 증거가 중요한 경우 무엇을 포함해야 하는지.
- **3차 평가:** *(해당하는 경우 사용)* 3차 측정을 판단하는 방법—대리 지표, 측정 기준 또는 공식 범주가 여전히 실제 결과를 반영하는지 확인합니다.

모든 단계에 걸쳐 A 부분은 다음을 해야 한다:

- 무엇이 평가되어야 하는지를 말할 것;
- 평가가 어떤 조건 아래에서 일어나야 하는지를 말할 것;
- 중요한 곳에서 불확실성을 어떻게 다루는지를 말할 것.

어떤 것은 일부러 A 부분에 **넣지 않는다**:

- 무엇이 용어를 충족하거나 깨뜨리는 것으로 세는가 — 그것은 C에 속한다;
- 그 용어가 무엇에 관한 것인가 — 그것은 O에 속한다;
- 각 단계에서 어느 측정이 그 자체로 적용되는가 — 그것은 M에 속한다 (다만 각 측정은 바로 아래 줄의 평가와 짝을 이룬다).

제5장 잎 정의는 이 절이 말한 평가 구성 형태를 써서 그 A 요건을 실어야 한다.

이 평가 규칙이 시험에 놓일 때, 판단은 충분한 실제 증거에 서야 한다 — 주장이나 서류만으로는 안 된다 — 그리고 같은 규칙은 그 용어가 적용되는 어디서나 적용되어야 한다.

<a id="14-compliance-components-c--what-must-be-true-in-practice"></a>
<a id="14-compliance-components-c-what-must-be-true-in-practice"></a>
#### 1.4 준수 구성 (C) — 실무에서 무엇이 참이어야 하는가

*쉬운 말로: C 부분은 하나의 단순한 질문에 답합니다 — **실제로 무엇이 버티어야 하며, 언제 이 용어는 깨졌는가?** 충족되어야 하는 실세계 조건과, 세는 실패를 말합니다 — 체계가 스스로에 대해 주장하는 것이 아니라, 행위와 효과에서 볼 수 있는 것에 기초합니다.*

준수 부분(C)은 용어가 충족되기 위해 현실에서 성립해야 하는 조건을 명시합니다. 시스템 자체의 주장, 서류 또는 밝힌 의도가 아니라 관찰 가능한 행동과 효과를 근거로 해야 합니다.

제5장의 개별 용어 정의에서는 준수 부분(C)이 **무엇이 충족되어야 하는가**라는 제목 아래에 나타납니다. 각 항목은 다음과 같이 작동합니다:

- **1차 실패:** 기본 계층에서 용어가 위반되는 경우입니다. 예를 들어 주요 측정이 공허하거나 추적할 수 없거나 시스템의 실제 작동 방식과 모순되는 경우입니다.
- **2차 실패:** *(해당하는 경우 사용)* 2차 계층에서 용어가 위반되는 경우입니다. 예를 들어 1차 점검은 안정적으로 보여도 더 넓은 문제가 용어를 무너뜨리는 경우로, 의존하는 시스템이나 상호작용하는 연결 시스템의 고장 등이 있습니다.
- **3차 실패:** *(해당하는 경우 사용)* 3차 계층에서 용어가 위반되는 경우입니다. 예를 들어 대리 지표나 측정 기준 하나만으로 충분하다고 취급하거나, 알려진 불일치를 무시하거나 시정하지 않는 경우입니다.

모든 정의가 세 가지 실패 계층을 모두 열거하는 것은 아닙니다. 일부 용어는 1차 실패만 선언하고, 계층에 맞춘 위반 조건이 필요한 경우 다른 용어는 2차 또는 3차 실패를 추가합니다.

모든 단계에 걸쳐 C 부분은 다음을 해야 한다:

- 관찰되고 집행될 수 있는 결과를 말할 것;
- 정의가 언제 충족되고 언제 위반되는지를 말할 것;
- 꼬리표, 형식 범주, 또는 말해진 목적만이 아니라, 실제 행위와 효과에 묶여 남을 것.

어떤 것은 일부러 C 부분에 **넣지 않는다**:

- 그 용어가 무엇에 관한 것인가 — 그것은 O에 속한다;
- 어느 측정이 적용되는지, 또는 평가가 어떻게 돌아가야 하는가 — 그것은 M과 A에 속한다.

제5장 잎 정의는 이 절이 말한 준수 구성 형태를 써서 그 C 요건을 실어야 한다.

<a id="2-definition-integrity-requirement"></a>
### 2. 정의 완전성 요건
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: [§1 목적과 역할](#1-목적과-역할) — O/M/A/C 구성 구조와 전체 체계 공동 충족 규칙.
- 하류: [§2.4 모호성 아래의 해석 규칙](#24-모호성-아래의-해석-규칙); [§3 정의 스택에 걸친 일관성](#3-정의-스택에-걸친-일관성); [제3장, 1절 — 정의 완전성과 회피 금지 제약](core_03_definition_integrity.md#1-정의-완전성과-회피-금지-제약); [제4장, 1절 — 전속 집행과 부담 배분](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation); [제4장, 5절 — 준수 증거 표준](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard).
- 함께 읽기: [제5장 무리 정의 (예견 가능성 주의)](../../core_05.050_band_oversight.md#foreseeability) — 제2장부터 제4장의 모든 「합리적으로 예견 가능한」에 대한 운영 의미.

</details>

<br>

*쉬운 말로: 정의를 바르게 짓는 것만으로는 부족합니다 — 적용될 때 온전해야 합니다. 정의는 조각조각 충족되거나, 해석으로 약화되거나, 범위 잘라 내기로 농락되어서는 안 됩니다 — 그것이 나타내는 결과가 나빠지는 동안 측정을 최적화하는 것을 포함합니다. 문언이 둘 이상의 읽기를 허용하는 곳에서, 보호 범위를 온전히 지키는 읽기를 고르십시오.*

<a id="21-core-integrity-conditions"></a>
#### 2.1 핵심 완전성 조건
모든 정의는 적용될 때 함께 버티어야 한다. [§1 목적과 역할](#1-목적과-역할)이 요구하는 연결된 부분은 다음이어야 한다:
- 서로 여전히 일치할 것
- 모두 함께 충족될 것; 하나나 둘을 충족하는 것만으로는 부족하다
- 같은 체계에서, 같은 조건 아래에서 충족될 것 — 좁은 조각에서 한 부분을 통과하고 다른 조각에서 다른 부분을 통과할 수 없다

어느 부분이든 실패하면 정의는 충족되지 않은 것이다.

<a id="22-non-compliance-by-structural-or-applied-weakening"></a>
#### 2.2 구조 또는 적용 약화에 의한 비준수
정의가 지어지고, 읽히고, 적용되는 방식이 한 부분을 충족하면서 다음을 허용하면, 그 정의는 충족되지 않는다:
- 다른 부분을 깎고, 피하고, 또는 그와 충돌하는 것
- 전체 체계가 돌아가고 있을 때 정의의 온전한 의미, 평가, 실세계 요건을 충족하지 못할 결과를 내는 것
- 일부에서만, 선택된 사례에서만, 또는 어떤 조건 아래에서만 통과를 허용하는 것 — 정의가 실제로 요구하는 조건 아래에서는 버티지 못할 합격

<a id="23-construction-constraints"></a>
#### 2.3 작성 제약
정의는 다음이 되도록 쓰여야 한다:
- 모든 부분(O, M, A, C)은 시스템이 실제로 어떻게 작동하고 무엇을 만들어 내는지를 반영하는 조건에서만 함께 충족될 수 있습니다.
- 일반화하거나, 쪼개거나, 범위를 좁히거나, 실제로 중요한 시스템 요소·상호작용·영향을 누락하는 방식으로 설명하여 어떤 부분을 충족해서는 안 됩니다.
- 어떤 측정도 포착하려는 결과를 대신할 수 없습니다. 대표하는 현실의 결과에서 벗어난 측정(../../[대리 지표 편차](core_05_band_oversight.md#proxy-divergence) 참조)은 정의를 충족할 수 없으며, 측정 선택으로 평가해야 할 사항이나 실제로 충족해야 할 사항의 범위를 줄여서는 안 됩니다.
- 명시되지 않은 가정, 숨겨진 의존성 또는 누락된 조건이 무엇을 평가해야 하는지, 실무에서 무엇이 충족되어야 하는지를 변경하거나 약화해서는 안 됩니다.

<a id="24-interpretation-rule-under-ambiguity"></a>
#### 2.4 모호성 아래의 해석 규칙
정의를 둘 이상의 합리적인 방식으로 읽을 수 있을 때, 그 온전한 의미를 지키는 읽기를 쓰라. 그 읽기가 정의가 어떻게 적용되는지를 다스린다. 그 읽기는 또한 평가를 엄격하게 유지해야 하며, 실세계 요건을 온전하게 유지해야 한다.

정의를 적용하는 과정에서 정의 내부의 모순, 명시된 범위와 실제로 다뤄야 하는 내용 사이의 공백, 또는 다른 필수 부분을 우회하면서 한 부분만 통과하는 일이 발생한다면, 그 정의를 준수 여부 판단이나 결정에 사용해서는 안 됩니다.

결함이 있는 정의는 그 자체로 비준수입니다. 시스템이 잘 작동하는 것처럼 보이거나 아직 아무 문제도 발생하지 않았더라도 마찬가지입니다.

합리적인 한 해석이 문구와 구조가 허용하는 다른 해석보다 보호장치를 약화하거나, 확인해야 할 범위를 좁히거나, 요구되는 현실적 결과를 낮춘다면 그 약한 해석은 허용되지 않습니다.

<a id="3-consistency-across-the-definition-stack"></a>
### 3. 정의 스택에 걸친 일관성
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류: 원칙: [§2 정의 완전성 요건](#2-정의-완전성-요건); [§1 목적과 역할](#1-목적과-역할).
- 하류: [제3장, 2절 — 관찰 가능한 체계 행위에서 오는 비준수](core_03_definition_integrity.md#2-관찰-가능한-체계-행위에서-오는-비준수); [제4장, 2절 — 정의 추적 가능성 요건](../../core_04.000_burden_traceability_verification.md#2-definition-traceability-requirement); 「합리적으로 예견 가능한」이 제5장으로의 줄 안 포인터 없이 나타나는 제4장 절 **4.1**, **3**, **5**, **6**.
- 함께 읽기: [제5장 무리 정의 (예견 가능성 주의)](../../core_05.050_band_oversight.md#foreseeability) — 제2장부터 제4장의 모든 「합리적으로 예견 가능한」을 다스리는 규칙; 운영 의미는 [합리적으로 예견 가능한](../../core_05.050_band_oversight.md#reasonably-foreseeable) (제5장, 3절 — 의존 무리 (진실과 인식 완전성 무리; 예견 가능성 주의)).

</details>

<strong><span style="color: #2563eb;">정의:</span></strong> [예견 가능성](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*쉬운 말로: 정의는 종이 위에서만 함께 버티면 안 됩니다 — 실세계의 정의 스택에 걸쳐 함께 버텨야 합니다. 그 부분들은 보통, 저하, 적대 운영에 걸쳐, 시간에 걸쳐, 연결된 체계에 걸쳐, 합리적으로 내다볼 수 있는 모든 상황에서, 그 말의 모든 공정한 읽기 아래에서, 같은 방식으로 맞춰져야 합니다.*

「합리적으로 예견 가능한」이 **제2장부터 제4장** 어디에 나타나든, 그것은 제5장, 3절 — 의존 무리 (진실과 인식 완전성 무리; 예견 가능성 주의)의 예견 가능성 정의가 말하는 것과 정확히 같은 뜻이다 — 더 느슨한 것이 아니다. 각 쓰임은 그 정의로 분명하게 되짚어야 한다.

정의의 부분들은 다음에 걸쳐 일관되어야 한다:
- 체계가 돌아가는 조건의 온전한 범위 — 보통 운영, 저하된 운영, 적대 압력, 시간에 걸친 변화, 다른 체계와의 상호작용을, 그것이 중요한 곳에서 포함한다.
- 제5장, 3절 — 의존 무리 (진실과 인식 완전성 무리; 예견 가능성 주의) (예견 가능성)에 말한, 모든 합리적으로 예견 가능한 조건
- 정의의 문언과 구조가 허용하는 모든 합리적인 읽기

---

**이전 파일:** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)

**다음 파일(이 언어):** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**구속력 있는 원문:** [core_02_definition_structure.md](../../core_02.000_definition_structure.md)

<!-- STAGING ADDITION — source: subcore_03.010_definition_structure.md#2-why-definitions-need-a-fixed-structure; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted draft; unreviewed. The remaining legacy material is unreconciled. -->

## 초안 추가 — 현행 원문 §2 (최종 배치는 미확정)

### 2. 정의에 고정된 구조가 필요한 이유

*쉽게 말해, 편의에 따라 무엇이든 뜻할 수 있는 말은 누구도 보호하지 못한다. 이 파일은 헌법의 모든 용어를 실제로 일어나는 일에 비추어 점검할 수 있게 한다.*

규칙의 강도는 그 규칙이 사용하는 말의 강도만큼이다. *안전*이나 *공정한 대우* 같은 용어가 목표를 가리키면서도 그것을 어떻게 측정할지, 실제로 무엇이 충족되어야 하는지를 말하지 않는다면 누구나 요건을 충족했다고 주장할 수 있다. 이 파일은 모든 정의에 동일한 네 부분(용어가 무엇을 뜻하는지, 어떻게 측정하는지, 어떻게 평가하는지, 무엇이 충족되어야 하는지)을 두고, 시스템이 실제로 작동하는 방식에서 네 부분 모두 충족되도록 요구한다. 그래야 감지자가 시스템이 약속한 문언에 따라 이행하도록 요구할 수 있다.

**근거:**

- 전문:
  - [헌법상 테트라드](../../../core_00.000_preamble.md#constitutional-tetrad): 이 파일이 담당하는 요소:
    - [책임성](../../../subcore_03.040_apex_accountability_leg.md#accountability): 결정은 자신이 사용하는 조건의 모든 부분에 대해 책임을 물을 수 있다.
    - [감독](../../../subcore_03.055_apex_oversight_leg.md#oversight): 모든 용어는 실제로 일어나는 일에 비추어 점검할 수 있다.
  - [두 가지 헌법상 목적](../../../core_00.000_preamble.md#two-constitutional-aims): 이 파일이 뒷받침하는 두 목적:
    - [번영](../../../core_00.000_preamble.md#flourishing): 편의에 따라 뜻이 바뀌지 않는 용어는 감지자를 보호한다.
    - [연속성](../../../core_00.000_preamble.md#continuity): 고정된 구조는 본문이 확장되어도 정의의 건전성을 지킨다.
- 제2장 원칙:
  - [§5 진실(인식론적 무결성 제약)](../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 헌법상 우회 금지 원칙](../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
- 제4장 조항:
  - [제XIX조](../../../core_04.020_rights_part_d.md#article-xix-audit-transparency-and-independent-verification) (*감사, 투명성, 독립 검증*);
  - [제XXVI-A조](../../../core_04.030_rights_part_e.md#article-xxvi-a-proportional-comprehensibility-right) (*비례적 이해 가능성에 대한 권리*).
