<!-- locale: ko -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->
#### 제XIX-A조: 수명주기 거버넌스와 환경 분리
<details><summary><strong><span style="color: #2563eb;">추적</span></strong></summary>
- 상위 원칙: 제2장 [§4 안전](core_02.000_values_principles.md#4-safety-harm-constraint), [서브코어 8-B §4 전체 시스템 인증 평가](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)(S8-B §4)를 거쳐 [서브코어 8-B §6 권리 최저선 및 영역 평가](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), 그리고 [제2장 §20 통합 적용](core_02.050_governance_incentive_application.md#20-integrated-application)(2.050 §20).
</details>
<details><summary><strong><span style="color: #2563eb;">정의 (O · M · A · C)</span></strong></summary>
- [분류 비례 거버넌스](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [위험](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [책임성](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>
<br>
*쉽게 말해 시스템이 중요할수록 구축·시험·실제 사용에 쓰이는 버전을 더 엄격히 분리해야 한다. 가장 중요한 시스템에는 완전히 분리된 환경의 전체 연쇄가 필요하다. 소규모 로컬 시스템에는 잘못된 변경이 참여자가 시스템 안에 보유한 것을 망가뜨리지 않을 만큼의 분리가 필요하다. 어느 경우든 실시간 버전 밖에서 실행되는 것을 이용해 안전장치를 우회해서는 안 된다.*

이 조항은 환경 무결성의 최저선을 정한다.
- **A·B·C등급 시스템 — 완전 분리:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery)(*시스템 분류 체계*) 및 [서브코어 8-A — 시스템 분류](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**에 따라 분류된 이 시스템들은 예를 들어 다음과 같이 별도 환경에서 운영해야 한다.
  - 개발
  - 시험
  - 스테이징
  - 실사용(“운영”)
  - 적절한 경우 파일럿

  각 환경에는 변경이 다음 환경으로 이동하는 방법에 관한 서면 규칙, 환경 간 실질적 격리, 실사용 환경 밖에서 실행되는 것이 실사용 환경의 안전장치를 우회하지 못하도록 하는 통제가 있어야 한다.
- **L등급 시스템 — 비례적 분리:** L등급 시스템은 별도 환경의 전체 연쇄가 필요하지 않다. 운영자는 규칙, 콘텐츠, 설정, 코드를 자주 바꾸면서 같은 곳에서 구축·시험·변경할 수 있다. 다만 참여자에게 합리적으로 예상 가능한 위해를 발견하도록 변경마다 충분히 확인하고, 잘못되거나 실험적인 변경으로부터 참여자의 데이터, 신원, 시스템 내 가치 있는 것을 보호해야 한다(복원 가능한 백업 등). 또한 시험판이나 실험판을 이용해 실사용 시스템에 적용되는 안전장치를 우회해서는 안 된다.
- **P등급 시스템:** 유효한 P등급 시스템은 격리된 상태를 유지하는 동안 **제XXIII조**(*혁신, 실험 및 창작의 자유*)를 따른다.
