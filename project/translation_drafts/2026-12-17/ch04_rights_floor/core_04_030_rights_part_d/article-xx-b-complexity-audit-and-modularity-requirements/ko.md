<!-- locale: ko -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 제XX-B조: 복잡성 감사 및 모듈성 요건
<details>
<summary><strong><span style="color: #2563eb;">추적</span></strong></summary>

- 상위 원칙: 제2장
  - [§4 안전](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [서브코어 8-B §4 전체 시스템 인증 평가](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4)를 거쳐
  - [서브코어 8-B §6 권리 바닥 및 영역 평가](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations),
  - [제2장 §17.5 모듈형 아키텍처 및 의존성 규율](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), 그리고
  - [제2장 §20 통합 적용](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">정의 (O · M · A · C)</span></strong></summary>

- [감사 가능성](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [의존성](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [시스템 경계 무결성](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">구현:</span></strong> [이해 가능성 및 복잡성 관리](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*쉬운 말로: 기술적·조직적·계약적·절차적 복잡성을 감사, 이의 제기 또는 시정을 막는 장벽으로 사용할 수 없다.*

이 조항은 복잡성 감사, 모듈성, 층위화 방지 및 프로토콜 정렬의 바닥 요건을 정한다.

- **복잡성 감사와 모듈성:** 중요 시스템은 다음 사항을 독립적으로 평가할 수 있도록 해야 한다.
  - 복잡성;
  - 의존성 결합;
  - 실패 양상;
  - 책임 또는 관찰 가능성이 인계되는 경계.
- **모듈형 아키텍처:** 중요 시스템은 구성요소, 각 구성요소의 책임, 구성요소 간 의존성을 식별하고 독립적으로 검토할 수 있도록 **반드시** 구조화해야 한다. 의존성은 인터페이스에 명시하고, 기능상 필요한 범위보다 넓지 않게 유지하며, 감사 대상과 같은 경계에 대응시켜야 한다. 모든 내부 경계에서 책임과 관찰 가능성을 유지해야 한다. 책임을 감추거나 전체 시스템 감사를 무력화하는 모듈 구조는 다음 조항의 층위화 방지 요건에 위배되며 이 요건을 충족하지 않는다.
- **층위화 방지:** 기술적·조직적·계약적·절차적 층위화를 통해 감사를 무력화하거나 이의 제기 또는 시정을 막는 데 복잡성을 사용해서는 안 된다. 이는 [제2장 §5.2.4 (*복잡성을 패배 수단으로 사용하는 행위의 규율*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline)에 명시된 원칙층 규율의 권리 바닥이다.
- **프로토콜 정렬:** 평가는 다음과 일치해야 한다.
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*이해 가능성 및 복잡성 관리*) — *이해 가능성 및 복잡성 관리***;
  - 채택된 표현 및 아키텍처 구현 요건.

  CS-4.315 (*이해 가능성 및 복잡성 관리*)와 통합된 구현이 충돌하는 경우, [가장 강한 보호 효과](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect)를 주는 해당 요건이 우선한다.
