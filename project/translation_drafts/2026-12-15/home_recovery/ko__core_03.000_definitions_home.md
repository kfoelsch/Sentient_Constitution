<!-- Extracted historical staging; unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/ko__core_03.000_definitions_home.md
Input SHA-256: 10bbe2efa1e984d27525644a88ced1b112a6369e8188c7c58c87af82b437c0ea
Source: core_03.000_definitions_home.md; commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
-->

<!-- Staging addition: translation of current source §1 only. Source: core_03.000_definitions_home.md#1-purpose-role-and-scope; pinned commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; unreviewed; unintegrated; partial; not ready for synchronization. -->
<a id="1-purpose-role-and-scope"></a>
### 스테이징 추가 — §1 목적, 역할 및 범위

*쉽게 말해: 이 장은 사전이다. 정의된 모든 용어에는 하나의 공식 본거지가 있으며, 뒤의 장들은 그 용어를 적용하되 조용히 다시 정의하지 않는다.*

**목적:** 제3장은 권한 스택과 내부 위계, 코퍼스를 포함한 각 기초 용어의 의미와 공식 본거지가 어디인지 답한다 (**§2**).

**역할:** 이 장은 정의 스택의 명명 계층으로서 다른 계층이 다루는 용어들을 보유한다.

- 이 장의 하위 코어는 정의가 어떻게 구성되는지에 관한 메커니즘을 제공하며, 이 장은 그 메커니즘을 고정된 것으로 받아들인다.
  - [Subcore 3-A](../../../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements)는 모든 정의가 어떻게 구성되는지 말한다.
  - [Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)는 적용되는 정의를 충족하지 못한다는 것이 무엇인지 말한다.
  - [Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)는 누가 준수를 입증해야 하는지와 그 방법을 말한다.
- Subcore 3-D부터 3-O까지는 모든 정의의 전체 내용을 담는다. 각 목적과 테트라드 다리마다 하나의 정점 파일(3-D부터 3-I까지), 각 밴드마다 하나의 밴드 파일(3-J부터 3-O까지)이 있으며, [나침반](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map)에 나열되어 있다. 이 장은 그 개요다.
- 뒤의 장들과 이행 문서는 **§2**의 규칙에 따라 제3장의 용어를 적용한다.
- [제4장](../../../../core_04.000_rights_part_a.md#chapter-four-foundational-rights)은 권리의 바닥선을 둔다. 권리 자체는 그 장에서 읽고, 해석·감사·심의에서 용어를 정확히 이해하려면 이 장으로 돌아온다.

다른 장이 제3장의 정의를 호출한 뒤 충족하는 방식은 두 규칙이 정한다.

- 독립 정의는 한 번 호출되면 존재론, 측정, 평가, 준수의 모든 부분을 완전히 충족해야 한다 (**§3**).
- 종속 클러스터의 구성원은 함께 충족해야 하며, 어느 구성원도 나머지를 건너뛰는 지름길이 될 수 없다 (**§4**).

**장 범위:** 이 장은 다음을 다룬다.

- 정식 본거지와 중복 금지 규칙 (**§2**)
- 독립 정의 규칙 (**§3**)과 종속 클러스터 규칙 (**§4**)
- 각 보장을 한 줄로 제시하는 정의와 증명의 작동 방식. 전체 규칙은 이 장의 하위 코어 파일에 있다 (**§5**)
- 각 정의가 어디에 있는지 알려 주는 알파벳순 목록을 포함한 나침반과 정의 지도 (**§6**)
- 모든 정의가 갖추는 구조의 예로, 독립 정의 하나와 종속 클러스터 하나를 전체 내용으로 보여 주는 두 가지 정의 (**§7**, 장의 마지막 절)

<!-- Staging addition: translation of current source §2 only. Source: core_03.000_definitions_home.md#2-why-definitions-have-one-home; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; unreviewed. Other sections remain unreconciled; retain this addition separately from the legacy body. -->
<a id="2-why-definitions-have-one-home"></a>
### 스테이징 추가 — §2 정의마다 하나의 공식 본거지가 필요한 이유

*쉽게 말해, 정의된 각 용어에는 하나의 공식 본거지가 있다. 그 본거지가 용어의 의미를 결정한다. 다른 파일은 그 용어를 적용할 수 있지만 조용히 다시 정의할 수는 없다.*

헌법은 그 단어들의 의미만큼만 견고하다. 같은 용어를 두 곳에서 정의할 수 있다면, 더 약한 정의를 적용하는 것만으로 개정 없이 규칙을 좁힐 수 있다. 각 용어에 하나의 본거지를 두면 모든 독자, 심의기관, 채택 주체가 지배적인 의미를 찾을 수 있고, 의미의 변경은 드러나며 그 본거지에 적용되는 개정 절차를 거치게 된다.

다음 세 규칙은 정의된 각 용어를 한곳에 둔다.

- 모든 헌법상 정의, 정의 설명, 그리고 군집형 추적가능성 개념은 이 코퍼스 안에 하나의 **정식 본거지**를 가져야 한다. 그곳은 용어의 의미, 범위, 충족으로 인정되는 것을 통제하는 하나의 공식 장소다.
  - 이 헌법 또는 그에 따라 채택된 코퍼스 구조 지도에서 정식 본거지가 이미 지정된 용어에 대해, 편입 문서나 이행 문서는 두 번째 정의, 경쟁하는 설명, 또는 범위를 좁힌 재진술을 만들어서는 안 된다.
- 편입된 이행 문서는 정식 용어의 본거지를 다시 가리키고, 할당된 범위 안에서 계층별 기준, 절차, 분류, 통제 또는 조건을 밝히는 경우에만 그 용어를 적용할 수 있다.
  - 그런 문서가 현지 표지나 약칭을 사용하면 이를 분명히 밝혀야 한다. 그 현지 표현은 새로운 정의가 아니다. 해당 용어의 정식 본거지를 개정해 그 표현을 포함할 때에만 공식 표현이 된다.
- 정식 본거지 밖의 문구가 정식 정의를 넓히거나 좁히거나 대체하거나 경쟁하는 것처럼 보이면 정식 정의가 우선한다. 가능하면 그 밖의 문구를 이행 세부사항으로 읽는다. 그렇게 할 수 없다면 충돌하는 문구는 충돌하는 범위에서 적용되지 않는다.

<!-- Staging addition: translation of pinned current source §3. Source: core_03.000_definitions_home.md#3-independent-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="3-independent-definitions"></a>
### 스테이징 추가 — §3 독립 정의

*쉽게 말해: 독립 정의는 여러 번 사용할 수 있는 구성 요소다. 클러스터가 함께 충족하라고 요구하지 않는 한 자체적으로 성립한다.*

독립 정의는 여러 정의에서 호출할 수 있는 재사용 가능한 의미 구성 요소다. 이는 공유된 존재론, 측정, 평가 및 준수 구성 개념을 정한다. 시스템의 행태, 결과, 평가 범위 또는 준수 판정과 실질적으로 관련되는 모든 곳에 적용한다.

독립 정의와 준독립 정의는 종속 클러스터 정의가 명시적으로 요구하지 않는 한 다른 정의와 공동 충족을 요구하지 않는다 ([§4 — 종속 클러스터 규칙](#4-dependent-cluster-rules)). [§3.1 호출, 충족 및 준수](#31-invocation-satisfaction-and-compliance)는 독립 정의가 호출될 때마다 적용된다.

<a id="31-invocation-satisfaction-and-compliance"></a>
#### 3.1 호출, 충족 및 준수
*쉽게 말해: 독립 정의가 적용되면 호출하고, 추적 가능하게 하며, 전부 충족해야 한다. 편리한 부분만 골라서는 안 된다.*

이 하위 절은 여섯 부분으로 구성된다:

- [§3.1.1 필수 호출](#311-required-invocation);
- [§3.1.2 호출된 정의의 추적 가능성](#312-traceability-of-invoked-definitions);
- [§3.1.3 완전한 충족](#313-full-satisfaction);
- [§3.1.4 다른 정의와의 일관성](#314-consistency-with-other-definitions); 및
- [§3.1.5 선택적 호출과 파편화는 회피다](#315-selective-invocation-and-fragmentation-are-evasion).

<a id="311-required-invocation"></a>
##### 3.1.1 필수 호출
*쉽게 말해: 어떤 정의가 사안에 중요하다면 사용해야 한다.*

독립 정의가 준수 결정에 실질적으로 영향을 미치는 경우, 그 결정은 해당 정의를 사용하고 올바르게 적용해야 한다. 그러한 정의를 누락하거나 잘못 적용한 준수 결정은 유효하지 않다.

<a id="312-traceability-of-invoked-definitions"></a>
##### 3.1.2 호출된 정의의 추적 가능성
*쉽게 말해: 평가에서 사용하는 모든 정의는 시스템의 실제 행위와 각 부분별로 연결되어 추적 가능해야 한다.*

시스템 평가에서 호출된 모든 독립 정의는 [정의 추적성 매핑](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)에 명시적으로 포함되어야 한다. 이 매핑에는 각 정의의 다음 구성요소가 포함되어야 한다:

- 존재론적 (O) 구성요소;
- 측정 (M) 구성요소;
- 평가 (A) 구성요소; 및
- 준수 (C) 구성요소.

호출된 각 독립 정의에 대해, 추적성 매핑은 해당 정의가 시스템에서 관찰할 수 있는 행위 및 시스템의 준수 여부와 어떻게 연결되는지 보여야 한다. 시스템의 기능을 축소하거나 시험 전용 버전으로 바꾸지 말고, 실제로 작동하는 시스템 전체에 대해 이를 보여야 한다.

<a id="313-full-satisfaction"></a>
##### 3.1.3 완전한 충족
*쉽게 말해: 정의의 일부를 충족하는 것은 정의를 충족하는 것이 아니다.*

독립 정의가 호출되면 시스템은 네 부분 모두를 충족해야 한다: 용어가 무엇인지 (O), 어떻게 측정되는지 (M), 어떻게 평가되는지 (A), 그리고 실제로 무엇이 성립해야 하는지 (C). [Subcore 3-A §3 정의 구성요소와 공동 충족](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction)이 요구하듯 네 부분은 함께 충족된다. 일부만 충족하거나 자신에게 맞는 부분만 적용하는 것은 불준수다.

<a id="314-consistency-with-other-definitions"></a>
##### 3.1.4 다른 정의와의 일관성
*쉽게 말해: 하나의 정의는 같은 시스템, 같은 시점, 같은 조건에 적용되는 다른 정의들과 함께 읽는다.*

독립 정의는 자체적으로 성립하지만 고립되어 적용되지는 않는다. 동일한 평가 조건과 동일한 시점에서 동일한 기능을 기준으로 판단할 때, 같은 시스템에 적용되는 다른 모든 정의와 일치해야 한다. [Subcore 3-B §3 정의 무결성과 회피 방지 제약](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) 및 [§4 관찰 가능한 시스템 행태로부터의 불준수](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)가 이를 요구한다.

<a id="315-selective-invocation-and-fragmentation-are-evasion"></a>
##### 3.1.5 선택적 호출과 파편화는 회피다
*쉽게 말해: 더 나은 답을 얻으려고 사용할 정의를 고르는 것은 회피다. 전체는 실패하는데 각 조각은 통과하도록 시스템을 나누는 것도 회피다.*

선택적 호출, 실질적으로 관련된 정의의 누락, 준수 판정을 바꾸거나 약화하거나 우회하는 적용은 회피다. 독립 정의를 이용해 필요한 평가 조건에서 전체 시스템을 평가하지 못하도록 준수 여부를 파편화하거나, 고립시키거나, 재분배하는 것도 회피다. 그러한 행위에는 [Subcore 3-B §3 정의 무결성과 회피 방지 제약](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) 및 [§4 관찰 가능한 시스템 행태로부터의 불준수](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)가 적용된다.

---

<a id="chapter-five-foundational-definitions"></a>

<!-- Staging addition: translation of pinned current source §4. Source: core_03.000_definitions_home.md#4-dependent-cluster-rules; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="4-dependent-cluster-rules"></a>
### 스테이징 추가 — §4 종속 클러스터 규칙

*쉽게 말해: 클러스터의 구성원들은 함께 읽고 함께 충족해야 한다. 어떤 구성원도 공동 요건을 우회하는 단독 지름길이 될 수 없다.*

**종속 클러스터**란 각 클러스터가 정한 범위 안에서 함께 충족해야 하는 정의들의 집합이다. [§4.1 공동 호출과 충족](#41-joint-invocation-and-satisfaction) 및 [§4.2 독립 정의와의 상호작용 및 전체 맥락](#42-standalone-definitions-interaction-and-full-context)은 모든 클러스터에 적용된다. 종속 클러스터 **Def.O1–Def.I1**은 헌법상 띠 파일에 있다. [클러스터 A–Z](#clusters-a-z)와 [나침반](#6-compass-and-definition-map)을 참조한다.

<a id="41-joint-invocation-and-satisfaction"></a>
#### 4.1 공동 호출과 충족

정의 또는 그 일부가 종속 클러스터에 속하면, 그것을 단독으로 적용하거나 충족하거나 판단해서는 안 된다. 클러스터 구성원들이 하나의 요건을 이루는 부분들이라면 모두 충족되어야 한다. 일부만 충족하는 것은 준수가 아니다.

이는 [분할 금지 원칙](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle)의 클러스터 적용이다. 요건을 나누어 편리한 부분만 충족할 수는 없다.

각 클러스터는 **우회 방지**라는 짧은 주석에서 이 규칙이 해당 클러스터에 어떻게 적용되는지 보여 준다. 그 주석은:
- 클러스터의 구성 부분을 *구획*이라 부르며 그 부분들을 밝히고;
- 그 부분들이 보호하는 의무를 밝히며; 그리고
- 분할 금지 원칙으로 돌아가는 링크로 끝난다.

이 주석은 이미 모든 클러스터에 적용되는 이 규칙을 되풀이하지 않는다.

<a id="42-standalone-definitions-interaction-and-full-context"></a>
#### 4.2 독립 정의와의 상호작용 및 전체 맥락

종속 클러스터에 속하는 정의는 독립 또는 준독립으로 표시되어도 해당 클러스터의 구속을 계속 받는다. 클러스터가 적용될 때에는 시스템의 현실 세계 전체 맥락에서 모든 구성원을 함께 충족해야 한다. 시스템의 준수 여부를 바꾸는 방식으로 어떤 구성원도 떼어 내거나, 다시 표시하거나, 단독 적용해서는 안 된다.

<!-- Staging addition: translation of pinned current source §5. Source: core_03.000_definitions_home.md#5-how-definitions-and-proof-work; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="5-how-definitions-and-proof-work"></a>
### 스테이징 추가 — §5 정의와 증명은 어떻게 작동하는가

*쉽게 말해: 이 헌법의 단어는 확인할 수 있는 의미를 가져야 하고, 누구도 그 단어를 유지하면서 그 취지를 피할 수 없으며, 준수한다고 말하는 자는 이를 입증해야 한다. 전체 규칙은 이 장의 세 하위 코어 파일에 있다.*

이 헌법에 따른 모든 정의와 준수 주장에는 다음 보장이 적용된다.

- **모든 정의는 확인할 수 있다:** 각 정의는 용어가 무엇인지, 어떻게 측정되는지, 어떻게 평가되는지, 실제로 무엇이 성립해야 하는지를 말하며, 실제 운영되는 시스템에서 네 부분 모두 충족되어야 한다 ([Subcore 3-A](../../../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements), *정의 구조*).
- **회피로 이길 수 없다:** 정의의 문구는 유지하면서 그 취지를 무력화하는 것—적용 범위를 좁히거나, 피해를 너무 작은 조각으로 나누거나, 문제가 없는 곳에서만 시험하는 것—은 그 정의를 충족하지 못하는 것이다 ([Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance), *정의 무결성*).
- **준수를 주장하는 자가 입증한다:** 입증 책임은 준수한다고 주장하는 자에게 있고 영향을 받는 감지자에게 있지 않다. 보안이 공개 방식이나 시점을 제한하더라도, 증거는 추적 가능하고, 실제로 검사할 수 있도록 공개되며, 다른 이들이 확인할 수 있어야 한다 ([Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification), *입증 책임, 추적 가능성 및 검증*).

각 하위 코어 파일은 전체 규칙을 제시한다. 어느 파일도 이 절의 기준을 좁혀서는 안 된다.

<!-- Staging translation of pinned source §6, including both full A-Z directories. Source anchor: #6-compass-and-definition-map; base commit: da1576d8d; SHA-256: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. -->

<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상류:
  - [헌법 사원(四元)](../../../../core_00.000_preamble.md#constitutional-tetrad);
  - [두 헌법 목적](../../../../core_00.000_preamble.md#two-constitutional-aims);
  - [실질 이해관계](../../../../core_00.000_preamble.md#material-stake);
  - [전문 §2 측정 개관](../../../../core_00.000_preamble.md#2-measurements-overview).
- 하류: 제3장의 모든 밴드 정의와 **Def.** 종속 클러스터를 위한 헌법적 방향 설정.
- 함께 읽기:
  - [Independent Definitions](../../../../core_03.000_definitions_home.md#3-independent-definitions),
  - [§3.1 Invocation, Satisfaction, and Compliance](../../../../core_03.000_definitions_home.md#31-invocation-satisfaction-and-compliance),
  - [§4.1 Joint Invocation and Satisfaction](../../../../core_03.000_definitions_home.md#41-joint-invocation-and-satisfaction), and
  - [§4.2 Standalone Definitions Interaction and Full Context](../../../../core_03.000_definitions_home.md#42-standalone-definitions-interaction-and-full-context) meta rules before applying any dependent cluster.
</details>

<br>

*쉽게 말해: 제3장은 두 목적과 사원(四元)의 네 다리로 분류됩니다. 첫 번째 표는 각 목적과 다리의 정점 파일을, 두 번째 표는 정의 본문이 있는 밴드 파일을 보여 주며, 알파벳순 색인은 모든 정의를 이름별로 열거합니다.*

제3장의 정의는 다음에 따라 분류됩니다:  [두 헌법 목적](../../../../core_00.000_preamble.md#two-constitutional-aims) and the [헌법 사원(四元)](../../../../core_00.000_preamble.md#constitutional-tetrad).

**정점 파일.** 각 정점 파일에는 하나의 목적 또는 다리의 핵심 정의, 그것이 밴드 정의로 나뉘는 방식의 지도, 그리고 측정 계열이 들어 있습니다.

| 목적 또는 다리 | 종류 | 하위 코어 | 파일 |
|---|---|---|---|
| **Accountability** | Tetrad leg | [3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](../../../../subcore_03.040_apex_accountability_leg.md) |
| **Continuity** | Constitutional aim | [3-E](../../../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](../../../../subcore_03.045_apex_continuity_aim.md) |
| **Flourishing** | Constitutional aim | [3-F](../../../../subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](../../../../subcore_03.050_apex_flourishing_aim.md) |
| **Oversight** | Tetrad leg | [3-G](../../../../subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](../../../../subcore_03.055_apex_oversight_leg.md) |
| **Participation** | Tetrad leg | [3-H](../../../../subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](../../../../subcore_03.060_apex_participation_leg.md) |
| **Timeliness** | Tetrad leg | [3-I](../../../../subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](../../../../subcore_03.065_apex_timeliness_leg.md) |

**밴드 파일.** 각 밴드 파일에는 독립 용어, 준독립 용어, 종속 클러스터 등 정의 전체가 들어 있습니다.

| 밴드 | 하위 코어 | 파일 | **Def.** 클러스터 범위 |
|---|---|---|---|
| **Accountability** | [3-J](../../../../subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](../../../../subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Continuity** | [3-K](../../../../subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](../../../../subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Integrative** (cross-leg) | [3-L](../../../../subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](../../../../subcore_03.080_band_integrative.md) | **Def.I1** |
| **Oversight** | [3-M](../../../../subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](../../../../subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Participation** | [3-N](../../../../subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](../../../../subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Constitutional Performance** | [3-O](../../../../subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](../../../../subcore_03.095_band_performance.md) | none; holds only the measurement family, and its terms are in the Continuity band |

열두 파일 모두 이 장에 효력을 갖고 연결된 하위 코어 파일입니다. 두 목적과 적시성 다리에는 자체 밴드 파일이 없습니다. 해당 용어는 위 밴드 파일에 있으며, 각각의 정점 파일이 그 위치를 안내합니다.

---

아래 알파벳순 색인은 모든 정의와 클러스터 이름을 검색할 수 있는 목록입니다. 위치를 안내할 뿐, 이름의 의미를 바꾸지 않습니다.

<details>
<summary><strong><span style="color: #2563eb;">알파벳순 색인: 정의와 클러스터</span></strong></summary>

> 이 색인은 **독자 안내일 뿐**입니다. 이 장의 구속력 있는 의무를 더하거나, 빼거나, 재배열하거나, 좁히지 않습니다. 운영상 의미는 아래 정의 항목에 있습니다.

이 색인은 **정의 A-Z**와 **클러스터 A-Z**를 별도로 열거합니다. 제3장에 보이는 각 정의 표지는 한 번씩, 번호가 있는 각 클러스터 제목도 한 번씩 나타납니다. 링크는 탐색을 위한 안정 앵커만 사용하며 라우팅 규칙, 포인터 항목, 대체 본거지 또는 스텁 정의를 만들지 않습니다. 종속 클러스터의 공동 충족 규칙은 위의 [§4 — 종속 클러스터 규칙](#4-dependent-cluster-rules)에 명시되어 있습니다.

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

#### 정의 A-Z

- [추상적 엄격성](../../../../subcore_03.080_band_integrative.md#abstract-strictness)
- [접근성](../../../../subcore_03.090_band_participation.md#accessibility)
- [책무](../../../../subcore_03.040_apex_accountability_leg.md#accountability)
- [재결과 분쟁 해결](../../../../subcore_03.070_band_accountability.md#adjudication-and-dispute-resolution)
- [Adoption Charter](../../../../subcore_03.075_band_continuity.md#adoption-charter)
- [Adoption Transition](../../../../subcore_03.075_band_continuity.md#adoption-transition)
- [Adoption Transition Record](../../../../subcore_03.075_band_continuity.md#adoption-transition-record)
- [적대적·규모화된·착취된 조건](../../../../subcore_03.085_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [동물 학대](../../../../subcore_03.070_band_accountability.md#animal-cruelty)
- [동물 생명](../../../../subcore_03.090_band_participation.md#animal-life)
- [포획 금지](../../../../subcore_03.075_band_continuity.md#anti-capture)
- [반헌법 부당행위 검토](../../../../subcore_03.070_band_accountability.md#anti-constitutional-misconduct-review)
- [축출 금지 바닥](../../../../subcore_03.075_band_continuity.md#anti-displacement-floor)
- [집회](../../../../subcore_03.090_band_participation.md#assembly)
- [귀속 가능 행위](../../../../subcore_03.070_band_accountability.md#attributable-action)
- [귀속 완전성](../../../../subcore_03.070_band_accountability.md#attribution-integrity)
- [감사 가능성](../../../../subcore_03.085_band_oversight.md#auditability)
- [권한 체계와 내부 위계](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy)
- [자율 강제 도구](../../../../subcore_03.070_band_accountability.md#autonomous-coercion-tool)
- [자율 살상 체계](../../../../subcore_03.070_band_accountability.md#autonomous-lethal-system)
- [피할 수 있는 부담](../../../../subcore_03.075_band_continuity.md#avoidable-burden)
- [최선의 이익 표준](../../../../subcore_03.090_band_participation.md#best-interest-standard)
- [이해관계자의 구속력 있는 선택 — 결정 해결 요건](../../../../subcore_03.090_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [생존 바닥 접근](../../../../subcore_03.075_band_continuity.md#bodily-maintenance-access)
- [부담 감축 의무](../../../../subcore_03.075_band_continuity.md#burden-reduction-duty)
- [사업 창설](../../../../subcore_03.090_band_participation.md#business-creation)
- [능력 요건](../../../../subcore_03.085_band_oversight.md#capability-requirement)
- [연쇄 실패](../../../../subcore_03.075_band_continuity.md#cascading-failure)
- [Cause Finding](../../../../subcore_03.075_band_continuity.md#cause-finding)
- [Certification Condition](../../../../subcore_03.075_band_continuity.md#certification-condition)
- [Certification Denial](../../../../subcore_03.075_band_continuity.md#certification-denial)
- [Certification Pass](../../../../subcore_03.075_band_continuity.md#certification-pass)
- [Certification Revocation](../../../../subcore_03.075_band_continuity.md#certification-revocation)
- [Challenge Path](../../../../subcore_03.075_band_continuity.md#challenge-path)
- [Charter Pointer](../../../../subcore_03.075_band_continuity.md#charter-pointer)
- [Charter Role Map](../../../../subcore_03.075_band_continuity.md#charter-role-map)
- [Chartered Party](../../../../subcore_03.075_band_continuity.md#chartered-party)
- [Cited System](../../../../subcore_03.075_band_continuity.md#cited-system)
- [Class Repair Window](../../../../subcore_03.070_band_accountability.md#class-repair-window)
- [분류에 맞춰 세기 조절된 거버넌스](../../../../subcore_03.085_band_oversight.md#classification-scaled-governance)
- [Clean Recertification](../../../../subcore_03.075_band_continuity.md#clean-recertification)
- [강제와 조작](../../../../subcore_03.090_band_participation.md#coercion-and-manipulation)
- [집단 책무 실패](../../../../subcore_03.070_band_accountability.md#collective-accountability-failure)
- [집단 해 경계](../../../../subcore_03.070_band_accountability.md#collective-harm-boundary)
- [집단 조직](../../../../subcore_03.090_band_participation.md#collective-organization)
- [전투원 / 비전투원 구분](../../../../subcore_03.070_band_accountability_3.md#combatant--non-combatant-distinction)
- [Commercial Compliance](../../../../subcore_03.090_band_participation.md#commercial-compliance)
- [역량 문턱](../../../../subcore_03.070_band_accountability.md#competency-bar)
- [역량 허가](../../../../subcore_03.070_band_accountability.md#competency-clearance)
- [동의](../../../../subcore_03.090_band_participation.md#consent)
- [동의, 성적](../../../../subcore_03.090_band_participation.md#consent-sexual)
- [Constitutional Archive](../../../../subcore_03.070_band_accountability.md#constitutional-archive)
- [Constitutional Charter](../../../../subcore_03.075_band_continuity.md#constitutional-charter)
- [헌법적 충돌](../../../../subcore_03.080_band_integrative.md#constitutional-collision)
- [헌법적 충돌 기록](../../../../subcore_03.080_band_integrative.md#constitutional-collision-record)
- [헌법 공동체](../../../../subcore_03.090_band_participation.md#constitutional-community)
- [헌법 제약](../../../../subcore_03.080_band_integrative.md#constitutional-constraint)
- [헌법 계약 층](../../../../subcore_03.080_band_integrative.md#constitutional-contract-layer)
- [헌법 효율](../../../../subcore_03.075_band_continuity.md#constitutional-efficiency)
- [헌법 비상과 비상대비](../../../../subcore_03.075_band_continuity.md#constitutional-emergency-and-contingency)
- [Constitutional Library](../../../../subcore_03.070_band_accountability.md#constitutional-library)
- [이의제기 담당석](../../../../subcore_03.070_band_accountability.md#contest-seat)
- [다툴 수 있음](../../../../subcore_03.070_band_accountability.md#contestability)
- [다툼 있는 감지자 생명](../../../../subcore_03.090_band_participation.md#contested-sentient-life)
- [조건 청구](../../../../subcore_03.070_band_accountability.md#contingent-claim)
- [Continuity (Constitutional Aim)](../../../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim)
- [기여의 성격](../../../../subcore_03.070_band_accountability.md#contribution-nature)
- [코퍼스](../../../../subcore_03.080_band_integrative.md#corpus)
- [창작물 귀속](../../../../subcore_03.075_band_continuity.md#creative-work-attribution)
- [시스템 간 추출](../../../../subcore_03.075_band_continuity.md#cross-system-extraction)
- [잔인](../../../../subcore_03.070_band_accountability.md#cruelty)
- [분권](../../../../subcore_03.070_band_accountability.md#decentralization)
- [의존](../../../../subcore_03.075_band_continuity.md#dependency)
- [파생 정보](../../../../subcore_03.080_band_integrative.md#derived-information)
- [파생 감지자](../../../../subcore_03.090_band_participation.md#derived-sentient)
- [발달 중인 감지자](../../../../subcore_03.090_band_participation.md#developing-sentient)
- [존엄과 평등한 도덕 지위](../../../../subcore_03.090_band_participation.md#dignity-and-equal-moral-standing)
- [Direct Case](../../../../subcore_03.070_band_accountability.md#direct-case)
- [분산된 이해](../../../../subcore_03.075_band_continuity.md#distributed-understanding)
- [문서화된 정당성 메커니즘](../../../../subcore_03.080_band_integrative.md#documented-legitimacy-mechanism)
- [Domain-Specific Materiality](../../../../subcore_03.085_band_oversight.md#domain-specific-materiality)
- [적법절차](../../../../subcore_03.070_band_accountability.md#due-process)
- [저항 의무](../../../../subcore_03.070_band_accountability.md#duty-to-resist)
- [생태 발자국](../../../../subcore_03.075_band_continuity.md#ecological-footprint)
- [생태 완전성](../../../../subcore_03.075_band_continuity.md#ecological-integrity)
- [생태 회복 능력](../../../../subcore_03.075_band_continuity.md#ecological-recovery-capacity)
- [교육 행위주체성](../../../../subcore_03.090_band_participation.md#educational-agency)
- [고도 소통 생명](../../../../subcore_03.090_band_participation.md#elevated-communicative-life)
- [Emergency and Contingency](../../../../subcore_03.075_band_continuity.md#emergency-and-contingency)
- [비상 사전 심의 행위 (구속력 있는 집단 선택)](../../../../subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Enforcement Record](../../../../subcore_03.070_band_accountability.md#enforcement-record)
- [환경 전제](../../../../subcore_03.075_band_continuity.md#environmental-preconditions)
- [인식 완전성](../../../../subcore_03.085_band_oversight.md#epistemic-integrity)
- [Essential Record](../../../../subcore_03.070_band_accountability.md#essential-record)
- [필수 환경 상품화 금지](../../../../subcore_03.075_band_continuity.md#essential-environment-non-commodification)
- [평가 완전성 제약](../../../../subcore_03.085_band_oversight.md#evaluation-completeness-constraint)
- [사건 계약 시장](../../../../subcore_03.070_band_accountability.md#event-contract-market)
- [증거 보존](../../../../subcore_03.085_band_oversight.md#evidence-preservation)
- [존재 위험](../../../../subcore_03.075_band_continuity.md#existential-risk)
- [표현](../../../../subcore_03.090_band_participation.md#expression)
- [공정 보상](../../../../subcore_03.075_band_continuity.md#fair-compensation)
- [가족과 돌봄 관계](../../../../subcore_03.090_band_participation.md#family-and-care-relationships)
- [실행 가능성](../../../../subcore_03.070_band_accountability.md#feasibility)
- [번영](../../../../subcore_03.050_apex_flourishing_aim.md#flourishing-constitutional)
- [불가항력](../../../../subcore_03.070_band_accountability.md#force-majeure)
- [예견 가능성](../../../../subcore_03.085_band_oversight.md#foreseeability)
- [Formation Check](../../../../subcore_03.070_band_accountability.md#formation-check)
- [포럼 사건 기록](../../../../subcore_03.070_band_accountability.md#forum-case-record)
- [포럼 가족, 헌법](../../../../subcore_03.070_band_accountability.md#forum-family-constitutional)
- [포럼 가족, 환경](../../../../subcore_03.070_band_accountability.md#forum-family-environment)
- [포럼 가족, 제도](../../../../subcore_03.070_band_accountability.md#forum-family-institutional)
- [포럼 가족, 완전성](../../../../subcore_03.070_band_accountability.md#forum-family-integrity)
- [포럼 가족, 감지자](../../../../subcore_03.070_band_accountability.md#forum-family-sentient)
- [포럼 가족, 기술](../../../../subcore_03.070_band_accountability.md#forum-family-technical)
- [기초 헌법 선택](../../../../subcore_03.080_band_integrative.md#foundational-constitutional-choice)
- [자유(한정된 행위주체성)](../../../../subcore_03.090_band_participation.md#freedom-bounded-agency)
- [Fresh Review](../../../../subcore_03.075_band_continuity.md#fresh-review)
- [Full Certification](../../../../subcore_03.075_band_continuity.md#full-certification)
- [최대한의 보호 효과](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect)
- [우연 게임](../../../../subcore_03.070_band_accountability.md#game-of-chance)
- [관문](../../../../subcore_03.085_band_oversight.md#gate)
- [관문 기준](../../../../subcore_03.085_band_oversight.md#gate-criteria)
- [Gated Pathway](../../../../subcore_03.070_band_accountability.md#gated-pathway)
- [가동 개시](../../../../subcore_03.075_band_continuity.md#go-live)
- [선의](../../../../subcore_03.070_band_accountability.md#good-faith)
- [거버넌스](../../../../subcore_03.070_band_accountability.md#governance)
- [Governance Violation](../../../../subcore_03.075_band_continuity.md#governance-violation)
- [단계적 능력](../../../../subcore_03.090_band_participation.md#graduated-capability)
- [괴롭힘과 따돌림](../../../../subcore_03.070_band_accountability.md#harassment-and-bullying)
- [핵심 내용](../../../../subcore_03.090_band_participation.md#hard-content)
- [해](../../../../subcore_03.070_band_accountability.md#harm)
- [해 최소화(교환 선택)](../../../../subcore_03.070_band_accountability.md#harm-minimization-tradeoff-selection)
- [강화된 심사](../../../../subcore_03.085_band_oversight.md#heightened-scrutiny)
- [고영향·체계적 해 공개 제약](../../../../subcore_03.085_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [신원 데이터 보호](../../../../subcore_03.075_band_continuity.md#identity-data-protection)
- [유인 정합](../../../../subcore_03.080_band_integrative.md#incentive-alignment)
- [인센티브 정렬 — 기본 헌법 정렬](../../../../subcore_03.080_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [인센티브 정렬 — 조건부 청구, 우연 게임 및 이벤트 계약 시장](../../../../subcore_03.080_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [인센티브 정렬 — 전략적·규모화·적대적 평가](../../../../subcore_03.080_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [유인 정합, 대리지표 완전성, 조건 결제](../../../../subcore_03.080_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Independence](../../../../subcore_03.070_band_accountability.md#independence)
- [원주민 연속](../../../../subcore_03.075_band_continuity.md#indigenous-continuity)
- [Influence Pathway](../../../../subcore_03.070_band_accountability.md#influence-pathway)
- [정보권](../../../../subcore_03.090_band_participation.md#info-sphere)
- [개시 담당석](../../../../subcore_03.070_band_accountability.md#initiating-seat)
- [혁신 보상과 울타리 금지](../../../../subcore_03.080_band_integrative.md#innovation-reward-and-anti-enclosure)
- [내부자 이점](../../../../subcore_03.070_band_accountability.md#insider-advantage)
- [구현 동의](../../../../subcore_03.090_band_participation.md#instantiation-consent)
- [기관](../../../../subcore_03.075_band_continuity.md#institution)
- [Institution Class](../../../../subcore_03.075_band_continuity.md#institution-class)
- [Institutional Alignment Certification](../../../../subcore_03.075_band_continuity.md#institutional-alignment-certification)
- [기관 기관 상설 잠금 장치](../../../../subcore_03.070_band_accountability.md#institutional-authority-standing-lock)
- [Institutional Certification Record](../../../../subcore_03.075_band_continuity.md#institutional-certification-record)
- [Institutional Charter](../../../../subcore_03.075_band_continuity.md#institutional-charter)
- [Institutional Data Types and Handling](../../../../subcore_03.075_band_continuity.md#institutional-data-types-and-handling)
- [제도적 발전](../../../../subcore_03.075_band_continuity.md#institutional-development)
- [Intake Target](../../../../subcore_03.075_band_continuity.md#intake-target)
- [이해관계자](../../../../subcore_03.070_band_accountability.md#interested-party)
- [세대 간 책임](../../../../subcore_03.075_band_continuity.md#intergenerational-responsibility)
- [Interim Hold](../../../../subcore_03.070_band_accountability.md#interim-hold)
- [Interim Protection](../../../../subcore_03.075_band_continuity.md#interim-protection)
- [되돌릴 수 없는 박탈 척도](../../../../subcore_03.070_band_accountability.md#irreversible-deprivation-measure)
- [되돌릴 수 없는 해](../../../../subcore_03.070_band_accountability.md#irreversible-harm)
- [관할권](../../../../subcore_03.070_band_accountability.md#jurisdiction)
- [언어, 문화, 유산](../../../../subcore_03.075_band_continuity.md#language-culture-and-heritage)
- [Lead Forum](../../../../subcore_03.075_band_continuity.md#lead-forum)
- [여가와 휴식](../../../../subcore_03.075_band_continuity.md#leisure-and-rest)
- [수명 등가 단위 (LEQU)](../../../../subcore_03.090_band_participation.md#lifespan-equivalent-unit-lequ)
- [초상과 기록 묘사 인터페이스](../../../../subcore_03.075_band_continuity.md#likeness-and-documentary-depiction-interface)
- [시장 집중 문턱](../../../../subcore_03.070_band_accountability.md#market-concentration-threshold)
- [시장 구조](../../../../subcore_03.070_band_accountability.md#market-structure)
- [실질](../../../../subcore_03.085_band_oversight.md#material)
- [중대한 통제선](../../../../subcore_03.070_band_accountability.md#material-control-line)
- [실질 저하](../../../../subcore_03.085_band_oversight.md#material-degradation)
- [실질 영향](../../../../subcore_03.085_band_oversight.md#material-impact)
- [실질 위험](../../../../subcore_03.085_band_oversight.md#material-risk)
- [중요성](../../../../subcore_03.085_band_oversight.md#materiality)
- [실질성 완전성 제약](../../../../subcore_03.085_band_oversight.md#materiality-integrity-constraint)
- [Materiality Tier](../../../../subcore_03.075_band_continuity.md#materiality-tier)
- [불확실성 아래의 실질성](../../../../subcore_03.085_band_oversight.md#materiality-under-uncertainty)
- [실질적 구속 행위](../../../../subcore_03.070_band_accountability.md#materially-binding-act)
- [실질적 구속 행위 기록](../../../../subcore_03.070_band_accountability.md#materially-binding-act-record)
- [의미 있는 행위주체성](../../../../subcore_03.090_band_participation.md#meaningful-agency)
- [실체 인정](../../../../subcore_03.070_band_accountability.md#merits-determination)
- [Minority](../../../../subcore_03.090_band_participation.md#minority)
- [정렬 불일치 보상 시정](../../../../subcore_03.080_band_integrative.md#misaligned-reward-correction)
- [정렬 불일치 탐지](../../../../subcore_03.080_band_integrative.md#misalignment-detection)
- [이동과 이주](../../../../subcore_03.090_band_participation.md#movement-and-relocation)
- [자연 체계의 궤적](../../../../subcore_03.090_band_participation.md#natural-systems-standing)
- [필요성](../../../../subcore_03.070_band_accountability.md#necessity)
- [과실](../../../../subcore_03.070_band_accountability.md#negligence)
- [New Material Authority](../../../../subcore_03.075_band_continuity.md#new-material-authority)
- [우회 금지](../../../../subcore_03.080_band_integrative.md#no-bypass)
- [비준수](../../../../subcore_03.080_band_integrative.md#non-compliance)
- [비준수 소견 프로필](../../../../subcore_03.070_band_accountability.md#non-compliance-finding-profile)
- [비부과 (협력 상호작용)](../../../../subcore_03.090_band_participation.md#non-imposition-cooperative-interaction)
- [비분리](../../../../subcore_03.090_band_participation.md#non-separation)
- [무국적 금지](../../../../subcore_03.090_band_participation.md#non-statelessness)
- [점유 연속](../../../../subcore_03.075_band_continuity.md#occupancy-continuity)
- [One-System Evaluation](../../../../subcore_03.075_band_continuity.md#one-system-evaluation)
- [개방형 시스템, 데이터 및 감사](../../../../subcore_03.080_band_integrative.md#open-systems-data-and-auditing)
- [개방성의 지향](../../../../subcore_03.075_band_continuity.md#openness-aspiration)
- [Operating Party](../../../../subcore_03.085_band_oversight.md#operating-party)
- [Operator](../../../../subcore_03.075_band_continuity.md#operator)
- [결과 해결 출처](../../../../subcore_03.070_band_accountability.md#outcome-resolution-source)
- [감독](../../../../subcore_03.055_apex_oversight_leg.md#oversight-constitutional)
- [부모 체계 관계](../../../../subcore_03.090_band_participation.md#parent-system-relationship)
- [참여자 궤적](../../../../subcore_03.070_band_accountability.md#participant-standing)
- [참여](../../../../subcore_03.060_apex_participation_leg.md#participation-constitutional)
- [인격성](../../../../subcore_03.090_band_participation.md#personhood)
- [파일럿](../../../../subcore_03.075_band_continuity.md#pilot)
- [Portfolio](../../../../subcore_03.075_band_continuity.md#portfolio)
- [언론과 저널리즘 활동](../../../../subcore_03.085_band_oversight.md#press-and-journalistic-activity)
- [일차 이해관계 라우팅](../../../../subcore_03.070_band_accountability.md#primary-stakes-routing)
- [프라이버시(정보)](../../../../subcore_03.075_band_continuity.md#privacy-informational)
- [절차 공정](../../../../subcore_03.090_band_participation.md#procedural-fairness)
- [과정](../../../../subcore_03.075_band_continuity.md#process)
- [생산 능력](../../../../subcore_03.075_band_continuity.md#productive-capacity)
- [비례](../../../../subcore_03.070_band_accountability.md#proportionality)
- [비례하는 체계 간 기여](../../../../subcore_03.075_band_continuity.md#proportionate-cross-system-support)
- [보호 특성 대리와 차별 영향](../../../../subcore_03.090_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [보호 특성](../../../../subcore_03.090_band_participation.md#protected-characteristics)
- [보호 데이터와 내부상태 공개 제약](../../../../subcore_03.085_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [보호되는 내부상태 경계](../../../../subcore_03.075_band_continuity.md#protected-internal-state-boundary)
- [보호된 친밀 신호 게이트와 제VII-E조 지위 우회](../../../../subcore_03.090_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [보호 신고(내부고발)](../../../../subcore_03.070_band_accountability.md#protected-reporting-whistleblowing)
- [보호 신고 보복과 접근 간섭](../../../../subcore_03.070_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [Provisional Certification](../../../../subcore_03.075_band_continuity.md#provisional-certification)
- [대리지표 이탈](../../../../subcore_03.085_band_oversight.md#proxy-divergence)
- [심리적 해](../../../../subcore_03.070_band_accountability.md#psychological-harm)
- [공개 감독 기준선 공개](../../../../subcore_03.085_band_oversight.md#public-oversight-baseline-disclosure)
- [Publication Integrity](../../../../subcore_03.070_band_accountability.md#publication-integrity)
- [공개의 진실성과 무모함 바닥](../../../../subcore_03.085_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [합리적으로 예견 가능한](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable)
- [Recertification](../../../../subcore_03.075_band_continuity.md#recertification)
- [Record Custodian](../../../../subcore_03.070_band_accountability.md#record-custodian)
- [Record Integrity](../../../../subcore_03.070_band_accountability.md#record-integrity)
- [기록 담당석](../../../../subcore_03.070_band_accountability.md#record-seat)
- [Record-Opening Authority](../../../../subcore_03.070_band_accountability.md#record-opening-authority)
- [Redress and Remediation](../../../../subcore_03.070_band_accountability.md#redress-and-remediation)
- [비준수로부터의 피난](../../../../subcore_03.090_band_participation.md#refuge-from-non-compliance)
- [Reliance Limits](../../../../subcore_03.075_band_continuity.md#reliance-limits)
- [수정 준비](../../../../subcore_03.070_band_accountability.md#remediation-readiness)
- [구제 체계](../../../../subcore_03.070_band_accountability.md#remedy-system)
- [Reopened Review](../../../../subcore_03.075_band_continuity.md#reopened-review)
- [Reopening Trigger](../../../../subcore_03.075_band_continuity.md#reopening-trigger)
- [생식 자율](../../../../subcore_03.090_band_participation.md#reproductive-autonomy)
- [잔여 위험 / 어긋남](../../../../subcore_03.075_band_continuity.md#residual-risk--misalignment)
- [회복 정의](../../../../subcore_03.070_band_accountability.md#restorative-justice)
- [가역성](../../../../subcore_03.075_band_continuity.md#reversibility)
- [검토와 교정 의무](../../../../subcore_03.075_band_continuity.md#review-and-correction-duty)
- [Review Case](../../../../subcore_03.070_band_accountability.md#review-case)
- [위험](../../../../subcore_03.075_band_continuity.md#risk)
- [위험 공개](../../../../subcore_03.085_band_oversight.md#risk-disclosure)
- [위험 평가](../../../../subcore_03.075_band_continuity.md#risk-evaluation)
- [안전 조건](../../../../subcore_03.075_band_continuity.md#safe-conditions)
- [안전 (헌법상 제약)](../../../../subcore_03.075_band_continuity.md#safety-constitutional-constraint)
- [보안 민감 공개 균형](../../../../subcore_03.085_band_oversight.md#security-sensitive-disclosure-balance)
- [자기결정](../../../../subcore_03.090_band_participation.md#self-determination)
- [자기치유](../../../../subcore_03.075_band_continuity.md#self-healing)
- [감지 비배제](../../../../subcore_03.090_band_participation.md#sentience-non-exclusion)
- [감지 지위 재결](../../../../subcore_03.090_band_participation.md#sentience-status-adjudication)
- [감지 지위 재결 기록](../../../../subcore_03.090_band_participation.md#sentience-status-adjudication-record)
- [감지자](../../../../subcore_03.090_band_participation.md#sentient)
- [공유 체계 능력](../../../../subcore_03.075_band_continuity.md#shared-system-capacity)
- [짧은 시계 거버넌스 결함](../../../../subcore_03.075_band_continuity.md#short-horizon-governance-defect)
- [단일 파국 사건](../../../../subcore_03.070_band_accountability.md#single-catastrophic-incident)
- [영향받는 쪽](../../../../subcore_03.090_band_participation.md#stakeholder)
- [영향받는 쪽의 비상과 비상대비](../../../../subcore_03.075_band_continuity.md#stakeholder-emergency-and-contingency)
- [영향받는 쪽 대표와 무게 한도 (구속력 있는 영향받는 쪽 선택)](../../../../subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [영향받는 쪽 권리 충돌 기록 (구속력 있는 영향받는 쪽 선택)](../../../../subcore_03.090_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [영향받는 쪽 무게](../../../../subcore_03.090_band_participation.md#stakeholder-weight)
- [표준화](../../../../subcore_03.070_band_accountability.md#standardization)
- [지위 효과](../../../../subcore_03.070_band_accountability.md#standing-effect)
- [Standing Lock](../../../../subcore_03.070_band_accountability.md#standing-lock)
- [지위 기록](../../../../subcore_03.070_band_accountability.md#standing-record)
- [정지](../../../../subcore_03.070_band_accountability.md#stay)
- [책임 있는 관리](../../../../subcore_03.075_band_continuity.md#stewardship)
- [책임 있는 관리 결함](../../../../subcore_03.075_band_continuity.md#stewardship-defect)
- [전략적 책임 있는 관리 의무](../../../../subcore_03.075_band_continuity.md#strategic-stewardship-obligation)
- [실체 공정](../../../../subcore_03.090_band_participation.md#substantive-fairness)
- [기질 부류](../../../../subcore_03.090_band_participation.md#substrate-class)
- [전복](../../../../subcore_03.070_band_accountability.md#subversion)
- [감시 경계](../../../../subcore_03.075_band_continuity.md#surveillance-boundary)
- [지속가능성](../../../../subcore_03.075_band_continuity.md#sustainability)
- [지속된 고심각 패턴](../../../../subcore_03.070_band_accountability.md#sustained-high-gravity-pattern)
- [시스템](../../../../subcore_03.075_band_continuity.md#system)
- [체계 정합 인증](../../../../subcore_03.075_band_continuity.md#system-alignment-certification)
- [체계 경계](../../../../subcore_03.075_band_continuity.md#system-boundaries)
- [체계 경계 완전성](../../../../subcore_03.075_band_continuity.md#system-boundary-integrity)
- [체계 포획](../../../../subcore_03.075_band_continuity.md#system-capture)
- [체계 인증 기록](../../../../subcore_03.075_band_continuity.md#system-certification-record)
- [System Charter](../../../../subcore_03.075_band_continuity.md#system-charter)
- [체계 분류 기록](../../../../subcore_03.075_band_continuity.md#system-classification-record)
- [체계 창설](../../../../subcore_03.090_band_participation.md#system-creation)
- [체계 데이터 유형 기록](../../../../subcore_03.075_band_continuity.md#system-data-types-record)
- [체계적](../../../../subcore_03.075_band_continuity.md#systemic)
- [체계 잠금](../../../../subcore_03.075_band_continuity.md#systemic-lock-in)
- [체계 실질성](../../../../subcore_03.075_band_continuity.md#systemic-materiality)
- [Tier Window](../../../../subcore_03.075_band_continuity.md#tier-window)
- [적시성](../../../../subcore_03.065_apex_timeliness_leg.md#timeliness-constitutional)
- [제때 해결](../../../../subcore_03.070_band_accountability.md#timely-resolution)
- [훈련 데이터 사용](../../../../subcore_03.075_band_continuity.md#training-data-use)
- [투명](../../../../subcore_03.085_band_oversight.md#transparency)
- [신뢰](../../../../subcore_03.075_band_continuity.md#trust)
- [신뢰 저하와 오도하는 의존](../../../../subcore_03.075_band_continuity.md#trust-degradation-and-misleading-reliance)
- [신뢰성](../../../../subcore_03.075_band_continuity.md#trustworthiness)
- [진실(헌법 제약)](../../../../subcore_03.085_band_oversight.md#truth-constitutional-constraint)
- [Under Challenge](../../../../subcore_03.070_band_accountability.md#under-challenge)
- [통합 사건](../../../../subcore_03.070_band_accountability.md#unified-incident)
- [통합 사건 기록](../../../../subcore_03.070_band_accountability.md#unified-incident-record)
- [Urgent Protection](../../../../subcore_03.075_band_continuity.md#urgent-protection)
- [무력 사용](../../../../subcore_03.070_band_accountability.md#use-of-force)
- [확인 가능성](../../../../subcore_03.085_band_oversight.md#verifiability)
- [궤적을 위한 확인된 입력](../../../../subcore_03.070_band_accountability.md#verified-inputs-for-standing)
- [검증 또는 승인 담당석](../../../../subcore_03.070_band_accountability.md#verify-or-authorize-seat)
- [위반의 성격](../../../../subcore_03.070_band_accountability.md#violation-nature)
- [의지 완전성](../../../../subcore_03.090_band_participation.md#volitional-integrity)
- [자발적 중단](../../../../subcore_03.075_band_continuity.md#voluntary-discontinuation)
- [대규모 해 무기](../../../../subcore_03.070_band_accountability.md#weapons-of-mass-harm)
- [복지](../../../../subcore_03.075_band_continuity.md#wellbeing)

<a id="clusters-a-z"></a>

#### 클러스터 A-Z

- [Def.P1 동물 생명, 감지자 생명, 감지 지위](../../../../subcore_03.090_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 구속력 있는 영향받는 쪽 선택](../../../../subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 집단 해 경계, 해, 괴롭힘과 따돌림](../../../../subcore_03.070_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 코퍼스와 권위 스택](../../../../subcore_03.080_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 발달 중인 감지자, 최선의 이익 표준, 단계적 능력](../../../../subcore_03.090_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 포럼 가족과 분쟁 라우팅](../../../../subcore_03.070_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 노동과 경제 바닥: 보상, 조직, 안전 조건, 여가, 창작](../../../../subcore_03.075_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 프라이버시(정보) — 동료 층 무리 머리](../../../../subcore_03.075_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 자기결정, 의미 있는 행위주체성, 표현, 교육 행위주체성, 의지 완전성](../../../../subcore_03.090_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 궤적 상태, 기여, 위반](../../../../subcore_03.070_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 책임 있는 관리, 거버넌스 규율, 공유 체계 능력](../../../../subcore_03.075_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 투명, 감사 가능성, 확인](../../../../subcore_03.085_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 신뢰와 신뢰성](../../../../subcore_03.075_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 진실과 인식 완전성](../../../../subcore_03.085_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 무력 사용, 자율 강제, 자율 살상 체계, 대규모 해 무기](../../../../subcore_03.070_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<br>

<!-- Staging addition: translation of pinned source §7. Source anchor: #7-two-complete-definitions; base commit: da1576d8d; SHA-256: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. -->
<a id="7-two-complete-definitions"></a>
### 7. 두 가지 완전한 정의

*쉬운 말로: 이 헌법의 모든 정의가 어떤 모습인지 보여 주기 위해 실제 정의 두 개를 온전히 옮겼다. 어떤 정의에도 축약판은 없다. 정의는 전체 문장으로만 적용된다.*

이 절은 정본 위치에 있는 정의 두 개를 그대로 보여 준다. 하나는 독립 정의이고 하나는 종속 클러스터다. 이는 읽기 예시이지 별도의 규범 문장이 아니다. 각 사본은 정본과 동일하게 유지되며, 정본이 우선한다.

**정의에는 축약형이 없다.** 정의의 이름, 쉬운 말 문장, 다른 곳의 요약은 정의 자체를 대신하지 않는다. 정의는 모든 구성 부분을 갖춘 전체 문장으로만 호출되고, 충족되고, 판단된다([§3](#3-independent-definitions) 및 [§4](#4-dependent-cluster-rules)).

모든 정의는 같은 부분으로 이루어진다.

- 정의의 출처와 함께 읽어야 할 대상을 밝히는 **추적(Trace)**;
- 독자를 돕지만 정의의 범위를 좁히지 않는 ***쉬운 말로(In plain terms)*** 문장;
- 적용 범위와 제외 범위를 정하는 존재론적(O) 부분인 **무엇인가(What it is)**;
- 정의를 확인하는 방법을 정하는 측정(M) 및 평가(A) 부분인 **측정 및 평가 방법(How to measure and assess)**; 그리고
- 무엇이 위반인지 정하는 준수(C) 부분인 **무엇이 충족되어야 하는가(What must hold)**.

종속 클러스터에는 구성원 앞에 머리말이 더해진다. 머리말은 클러스터의 적용 시점을 말하고, 구성원을 나열하며, **우회 방지(Anti-bypass)** 아래에서 각 부분을 따로 충족할 수 없음을 밝힌다.

<a id="71-an-independent-definition-no-bypass"></a>
#### 7.1 독립 정의: 우회 금지(No-Bypass)

[우회 금지](subcore_03.080_band_integrative.md#no-bypass)는 가장 짧은 독립 정의 중 하나다. 정본은 [Subcore 3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions)이다.

<!-- ch3-example:start subcore_03.080_band_integrative.md#no-bypass #### No-Bypass -->

---

##### No-Bypass

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Downstream: Principles: [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) (2.030 §14.1); [Article XXVIII-B](core_04.040_rights_part_e.md#article-xxviii-b-periodic-revalidation-and-transparent-change) (*Periodic Revalidation and Transparent Change*) (anti-bypass floor on constitutional change).
- Read with:
  - [Authority Stack and Internal Hierarchy](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy),
  - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability),
  - [Auditability](subcore_03.085_band_oversight.md#auditability), and
  - [Contestability](subcore_03.070_band_accountability.md#contestability). Cluster-local **Anti-bypass** rules apply this definition inside their own cluster.

</details>

<br>

*In plain terms: a constitutional requirement follows the act, not its packaging. Changing the label, route, owner, forum, document, or timing of the same act does not lift the requirement. Emergency, contract, certification, and similar framings are allowed only when the step itself follows this Constitution. Whether a requirement was met is judged on checkable evidence of what the act does, not on its own label or paperwork.*

- **What it is**
  - **In scope:** A constitutional requirement attaches to the substantive act.
    - **No escape by repackaging:** The requirement cannot be avoided by changing any of these for the same act:
      - its label;
      - its route;
      - its owner, including a supplier, partner, or other system that performs or bears the act;
      - its forum;
      - its document; or
      - its timing.
      Packaging the act as a special process does not skip it either.
    - **Judged on substance:** Whether a requirement was met is judged on what the act substantively is and does, shown by evidence that can be checked, not on the actor's own label, self-report, or paperwork.
    - **Special framings:** The following framings, and comparable ones, are allowed only if the step itself follows this Constitution:
      - emergency designation;
      - Adoption Transition planning;
      - implementation detail;
      - custody transfer;
      - certification;
      - contract;
      - standing consequence;
      - institutional restructuring;
      - efficiency, cost, innovation, or scale justification; and
      - administrative convenience.
    - **What they may never bypass:** No framing may be used to bypass:
      - Rights-Floor minimums;
      - the rules for lawfully changing the Constitution;
      - [Contestability](subcore_03.070_band_accountability.md#contestability);
      - [Auditability](subcore_03.085_band_oversight.md#auditability);
      - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability); or
      - functional independence and separation of duties.
  - **Out of scope:** an ordinary choice of form, route, or timing that leaves every constitutional requirement for the act in force.
- **How to measure and assess**
  - **Primary measure:** [Accountability measurement family](subcore_03.040_apex_accountability_leg.md#measuring-accountability) — *Do reward structures, market power, and answerability keep duties real?* Use it here to ask whether the same substantive act still carries every constitutional requirement after its label, route, owner, forum, document, or timing has changed.

    **Primary assessment:** Compare the act as framed with the act as it substantively is. A requirement counts as bypassed if it would have applied under the plain framing and does not apply under the chosen one, with no change in what the act does.
- **What must hold**
  - **Primary failure:** Any of these is non-compliant:
    - avoiding a constitutional requirement by changing the label, route, owner, forum, document, or timing of the same act;
    - using an allowed framing whose own step does not follow this Constitution;
    - a no-bypass statement or review step that leaves the act's actual treatment unchanged; or
    - accepting the actor's own label, self-report, or paperwork as proof that a requirement was met.
<!-- ch3-example:end -->

<a id="72-a-dependent-cluster-binding-stakeholder-choice"></a>
#### 7.2 종속 클러스터: 구속력 있는 이해관계자 선택

[구속력 있는 이해관계자 선택](subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)은 세 구성원으로 된 가장 작은 종속 클러스터다. 정본은 [참여 밴드](subcore_03.090_band_participation.md)다.

<!-- ch3-example:start subcore_03.090_band_participation.md#binding-stakeholder-choice-cluster #### Def.P2 Binding Stakeholder Choice -->

---

##### Def.P2 Binding Stakeholder Choice

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Owner floor: [Chapter Twenty-One §6.3](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) (21.000 §6.3) (*Decision-Resolution Requirements for Binding Stakeholder Choice*).
- Read with:
  - [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers);
  - [System Charter](subcore_03.075_band_continuity.md#system-charter),
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter);
  - [Stakeholder Status and Weight](subcore_03.090_band_participation.md#stakeholder-status-and-weight),
  - [Governance](subcore_03.070_band_accountability.md#governance),
  - [Constitutional Contract Layer](subcore_03.080_band_integrative.md#constitutional-contract-layer),
  - [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice),
  - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight),
  - [Article XII](core_04.010_rights_part_b.md#article-xii-stakeholder-system-participation-representation-and-due-process) (*Stakeholder System Participation, Representation, and Due Process*),
  - [Article XXVII-B: Rights-Collision Procedure and Restorative Alignment](core_04.040_rights_part_e.md#article-xxvii-b-rights-collision-procedure-and-restorative-alignment), and
  - [Chapter Two §12.1.5](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test) (2.020 §12.1.5).
- Layer: **Stakeholder System Participation (SSP)** — voice inside already-authorized systems. Distinct from **Constitutional Contract Layer (CCL)** authorization.
- Constitutional frame: **Participation** leg; **Flourishing** aim (primary); scales with [material stake](core_00.000_preamble.md#material-stake) via [Materiality](subcore_03.085_band_oversight.md#materiality).
- Cross-leg note: integrative with **Accountability** procedural integrity.
- Chapter Two basis: Chapter Two §14.1, §5.2, §17.4, §14, §16 (see [Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000) map).
- Implementation publication: institutional
  - **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) /
  - **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) files carry local process and weighting substance;
  - [System Charter](subcore_03.075_band_continuity.md#system-charter) or
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) /
  - **CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 10 points to those files without absorbing them.

</details>

<br>

*In plain terms: when sentients who are affected by a system disagree about a decision that will stick, there must be a published fair process — who gets a say, how much influence anyone may have, how the decision gets made and challenged, and how conflicts among rights get written down — not back-room power.*

**Admission scope.** This cluster applies when a real disagreement requires a binding stakeholder choice inside a system, institution, or decision domain that is already authorized — especially where any of these is at issue:

- who may take part;
- how they are represented;
- how much influence they get;
- rights-affecting outcomes; or
- rights-collision records.

Outside that cluster's scope, the individual pieces may still guide procedure without pulling in the whole compound requirement.

Where admission scope is met, this cluster is the place those rules live together inside the **Stakeholder System Participation** layer. It covers:

- **how the decision gets made** — a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence;
- **who gets how much say** — published, bounded weighting by impact, dependency, standing, or similar factors, open to contest and revalidation; and
- **what the Stakeholder Rights-Collision Record must show when rights collide** — the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.

It does not replace:

- [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice);
- equal-weight authorization rules under **[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**; or
- emergency exception controls under [Emergency Pre-Deliberation Action (Binding Collective Choice)](subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice).

When any of those stakeholder-choice questions is in play, read the cluster members together rather than treating one as enough on its own.

**System Charter and Institutional Charter relationship:**

- **The System Charter or Institutional Charter points to the rules:** A governing [System Charter](subcore_03.075_band_continuity.md#system-charter) or [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) states operated scope and, where this cluster's admission scope applies, **points to** the published process rules that satisfy this cluster. The System Charter or Institutional Charter does not itself carry:
  - the decision sequence;
  - the weighting model; or
  - the rights-collision record.
- **Where the pointers lead for institutions:** Those [Charter Pointers](subcore_03.075_band_continuity.md#charter-pointer) ordinarily resolve to:
  - the **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) participation-window / decision-path materials; and
  - the **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) weighting publication file (**CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 9).
- **Failure:** Either of these fails both the System Charter or Institutional Charter duty and this cluster:
  - dead Charter Pointers; or
  - System Charter or Institutional Charter text offered as a substitute for those rules.

**Cluster members.** This cluster comprises:

- [Binding Stakeholder Choice — Decision-Resolution Requirements](subcore_03.090_band_participation.md#binding-collective-choice-decision-resolution-process);
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice);
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#rights-collision-record-binding-stakeholder-choice);
- [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice), as the governance owner floor for the compound requirement.

**Anti-bypass.** Compartments: deliberation, representation, weighting, record, and rights-collision. Checking one while the others fail is non-compliant; none of these counts as compliance on its own:

- a published sequence without meaningful stakeholder representation;
- a weighting model that cannot be contested or revalidated; or
- a binding rights-affecting outcome without the required rights-collision record.

See **Anti-Segmentation Principle**.

*Measurements (family routing):* Measured under the Participation measurement family. Find the concrete measures on the member definitions below.

###### Binding Stakeholder Choice — Decision-Resolution Requirements

*In plain terms: when material disagreement requires a binding stakeholder choice inside an already-authorized domain, there must be a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence — not ad hoc power.*

- **What it is**
  - **In scope:** A **Stakeholder System Participation** layer requirement: when material disagreement requires a binding stakeholder choice within an already-authorized:
    - system;
    - institution; or
    - bounded decision domain,
    the process must provide a published, transparent, and auditable sequence for:
      - affected-party participation;
      - representation;
      - contestability; and
      - any proportional influence.
      The sequence must not substitute ad hoc power for recorded process.
  - **Out of scope:**
    - informal straw polls;
    - unilateral operator decrees; or
    - Foundational Constitutional Choice equal-weight voting rules used inside already-authorized Stakeholder System Participation decisions.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether the full published sequence is real — deliberation, plural evaluation where stakes rise, and lawful reopening — not a rubber stamp.

    **Primary assessment:**
    - **Structured sequence:** verify the full sequence is:
      - pre-published; and
      - audit-equipped.
    - **Local deliberation first:** verify the sequence opens with meaningful opportunity for affected participants to:
      - deliberate;
      - submit reasons; and
      - preserve materially different views.
    - **Plural evaluation where stakes rise:** when any of the following rises:
      - impact;
      - irreversibility;
      - [Dependency](subcore_03.075_band_continuity.md#dependency); or
      - uncertainty,
      verify plural and appropriately independent evaluation rather than:
      - sole-authority lock-in; or
      - unchallengeable interpretation lock-in.
    - **Review and divergence reopening:** verify materially binding outcomes remain challengeable. Verify reopening through applicable lawful challenge and review routes consistent with [Contestability](subcore_03.070_band_accountability.md#contestability) when any of the following arises:
      - results turned out meaningfully different from what was expected;
      - important new evidence comes to light; or
      - the process itself is shown to have been defective.
- **What must hold**
  - **Primary failure:**
    - skipping the published sequence;
    - sham deliberation;
    - rubber-stamp plural review; or
    - foreclosing challenge or lawful reopening where required.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)

*In plain terms: within already-authorized governance, weighting by impact, dependency, standing, or similar factors must be published, bounded against single-factor dominance, and open to contest and revalidation — and must not replace foundational equal-weight authorization rules.*

- **What it is**
  - **In scope:** Limits on how much say affected sentients may have — **weighting** — in binding stakeholder choices *inside* already-authorized [Governance](subcore_03.070_band_accountability.md#governance). How much say a stakeholder gets may track:
    - [Material Impact](subcore_03.085_band_oversight.md#material-impact);
    - [Dependency](subcore_03.075_band_continuity.md#dependency);
    - **standing**; or
    - similar factors.
    These limits do **not** replace one-person-one-vote [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice) rules. Read [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers) to tell which set of rules applies (**[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**).
  - **Out of scope:**
    - foundational constitutional choice equal-weight rules; or
    - informal straw polls that do not set binding stakeholder weights.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether weighting rules are published, bounded against single-factor dominance, and subject to contest and periodic revalidation.

    **Primary assessment:** Weighting rules must be:
    - published;
    - bounded against single-factor dominance; and
    - subject to contest and periodic revalidation.
    Cross-check against:
    - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight); and
    - **Article XII** (*Stakeholder System Participation, Representation, and Due Process*)
    where applicable.
- **What must hold**
  - **Primary failure:**
    - unpublished weights;
    - unchecked single-factor dominance; or
    - absent contest or revalidation where periodic review is required for the mechanism class.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Rights-Collision Record (Binding Stakeholder Choice)

*In plain terms: when a binding stakeholder choice turns on a material conflict among rights or structural duties, the Stakeholder Rights-Collision Record must show the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.*

- **What it is**
  - **In scope:** The Stakeholder Rights-Collision Record elements required when a binding stakeholder choice **turns on material conflict** among:
    - constitutional Rights Floors;
    - protections; or
    - structural duties —
    the **Stakeholder System Participation** record discipline read together with:
    - [Chapter Two §12.1.5 Rights-Collision Procedure](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test); and
    - **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*).
  - This Stakeholder Rights-Collision Record is the Stakeholder System Participation instance of the [Constitutional Collision Record](subcore_03.080_band_integrative.md#constitutional-collision-record). Its elements map to the required Collision Record elements, and do not narrow them:
    - rights in tension → the operative rule and triggering facts;
    - feasible alternatives → alternatives considered;
    - least-restrictive rationale and accepted trade-offs → the basis for selection;
    - uncertainty treatment → evidence and uncertainty; and
    - review or reversal triggers → review triggers.
  - **Out of scope:**
    - ordinary meeting minutes; or
    - the Chapter Two rights-collision procedure itself when no binding stakeholder choice turns on the conflict.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether binding rights-affecting stakeholder choices carry a usable rights-collision record — not silent or opaque trade-offs.

    **Primary assessment:** The Stakeholder Rights-Collision Record must identify:
    - rights in tension;
    - feasible alternatives;
    - least-restrictive rationale;
    - accepted trade-offs;
    - uncertainty treatment; and
    - review or reversal triggers —
    consistent with **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) and Chapter Two §12.3 (*Minimization of Avoidable Burden*). Do not treat this list as narrowing **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) where that article imposes additional duties.
- **What must hold**
  - **Primary failure:**
    - a binding stakeholder choice is finalized without a clear written account of how colliding rights were resolved, when those rights effects matter; or
    - the required Stakeholder Rights-Collision Record pieces are missing when a real rights conflict is in play.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).
<!-- ch3-example:end -->
