<!-- locale: ru -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Статья XIX-A: Управление жизненным циклом и разделение сред
<details>
<summary><strong><span style="color: #2563eb;">Прослеживаемость</span></strong></summary>

- Основы вышестоящего уровня: Глава вторая
  - [§4 Безопасность](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Субкор 8-B §4 Оценка сертификации всей системы](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4), посредством
  - [Субкор 8-B §6 Оценки пола прав и предметной области](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), и
  - [Глава вторая §20 Комплексное применение](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Управление с учетом класса](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Риск](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Подотчетность](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>

<br>

*Проще говоря: чем важнее система, тем строже нужно разделять версии, которые создаются, тестируются и используются в реальной работе. Для наиболее важных систем необходима полная цепочка отдельных сред. Для небольших локальных систем достаточно такого разделения, которое не позволит плохому изменению повредить имущество участников в системе. В любом случае ничто, работающее вне действующей версии, нельзя использовать для обхода ее защитных мер.*

Настоящая Статья устанавливает минимальные требования к целостности сред:

- **Системы классов A, B и C — полное разделение:** Эти системы, классифицированные согласно **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Механизм классификации систем*) и [Субкору 8-A — Классификация систем](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, должны работать в отдельных средах, например:
  - разработка;
  - тестирование;
  - подготовка;
  - реальная эксплуатация («production»); и
  - пилотные проекты, если это уместно.

  Для этих сред необходимы:
  - письменные правила перемещения изменений из одной среды в другую;
  - фактическая изоляция сред друг от друга; и
  - средства контроля, не позволяющие процессам вне рабочей среды обходить ее защитные меры.
- **Системы класса L — соразмерное разделение:** Системе класса L не требуется полная цепочка отдельных сред. Операторы могут создавать, тестировать и изменять ее на месте, в том числе часто менять правила, содержание, настройки и код. Однако они должны:
  - проверять каждое изменение в достаточной степени до его ввода или во время ввода, чтобы выявлять разумно предсказуемый вред участникам;
  - защищать данные, личность и ценности участников в системе от повреждения неудачным или экспериментальным изменением — например, хранить восстанавливаемые резервные копии; и
  - не использовать тестовую или экспериментальную версию для обхода защитных мер, применимых к действующей системе.
- **Системы класса P:** Валидные системы класса P следуют **Статье XXIII** (*Инновации, эксперименты и свобода творчества*), пока они остаются изолированными.
