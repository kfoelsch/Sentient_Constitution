<!-- locale: ru -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Статья XX-B: Аудит сложности и требования к модульности
<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Основания: Принципы: Глава Два
  - [§4 Безопасность](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Подкорпус 8-B §4 Оценка сертификации всей системы](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) через
  - [Подкорпус 8-B §6 Оценки правового минимума и предметной области](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), а также
  - [Глава Два §17.5 Модульная архитектура и дисциплина зависимостей](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5) и
  - [Глава Два §20 Комплексное применение](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Аудируемость](definitions/transparency_and_audit.md#defo11-auditability) · [O](definitions/transparency_and_audit.md#defo11-auditability) · [M](definitions/transparency_and_audit.md#auditability-a) · [A](definitions/transparency_and_audit.md#auditability-a) · [C](definitions/transparency_and_audit.md#auditability-c)
- [Зависимость](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/efficiency_capacity_dependency.md#dependency-a) · [A](definitions/efficiency_capacity_dependency.md#dependency-a) · [C](definitions/efficiency_capacity_dependency.md#dependency-c)
- [Целостность границ системы](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">Реализация:</span></strong> [Понятность и управление сложностью](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*Проще говоря: сложность нельзя использовать — технически, организационно, договорно или процедурно — как барьер для аудита, оспаривания или исправления.*

Эта Статья устанавливает минимальные требования к аудитам сложности, модульности, запрету уклоняющегося наслоения и согласованности протоколов:

- **Аудиты сложности и модульность:** критически важные системы должны поддерживать независимую оценку:
  - сложности;
  - связанности зависимостей;
  - режимов отказа;
  - границ, на которых передаются ответственность или возможность наблюдения.
- **Модульная архитектура:** критически важные системы **должны** быть устроены так, чтобы их компоненты, ответственность каждого и зависимости между компонентами можно было независимо выявлять и проверять. Зависимости необходимо объявлять на интерфейсах, ограничивать тем, что требуется функции, и сопоставлять с теми же границами, которые проходят аудит. Ответственность и возможность наблюдения должны сохраняться на каждой внутренней границе. Модульная структура, скрывающая ответственность или мешающая аудиту всей системы, считается уклоняющимся наслоением по следующему правилу и не соответствует этому требованию.
- **Запрет наслоения:** сложность нельзя использовать — посредством технического, организационного, договорного или процедурного наслоения — для срыва аудита, оспаривания или исправления. Это Правовой минимум для дисциплины, установленной на уровне принципов в [Главе Два §5.2.4 (*Дисциплина против использования сложности для срыва требований*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline).
- **Согласованность протоколов:** оценка должна соответствовать:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Понятность и управление сложностью*) — *понятность и управление сложностью***;
  - принятым требованиям реализации представления и архитектуры.

  Если CS-4.315 (*Понятность и управление сложностью*) противоречит включенной реализации, применяется требование с [наибольшим защитным эффектом](definitions/interpretation_and_compliance.md#defi-i8-fullest-protective-effect).
