<!-- locale: ru -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. Определение класса системы

<details>
<summary><strong><span style="color: #2563eb;">Ссылки</span></strong></summary>

- **Тематические ссылки:**
  - [§3](#3-how-to-classify-a-system) (*Как классифицировать систему* — Глава Три (*Основополагающие определения*) содержит значения; это Подъядро их применяет).
  - [§6](#6-dependency-types-dep-ap) (*Типы зависимости* — двойная ось с этим каталогом).
- **Последующие разделы:**
  - **Правила для каждого класса системы:** [§5 Проверки класса системы](#5-the-system-class-tests).
  - **Что следует из класса системы:** [§7 Обязанности каждого класса системы](#7-duties-for-each-system-class); [§8 Переклассификация](#8-reclassification).
- **Читать вместе с:**
  - **Определения:**
    - [Существенное воздействие](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [Существенность](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [Управление по уровню классификации](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Термины реализации:**
      - [Риск](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [Зависимость](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Каскадный отказ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Экзистенциальный риск](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Системный](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [Системная существенность](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [Запись классификации системы](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **Связанные разделы:**
    - [Глава Шестнадцать §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*уровни существенности форума A/B/C/L/P — только буквенное соответствие*).
    - [Подкорпус 9-A §6 Классификация как распорядителя](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS следует классу воздействия и Dep-A / Dep-B; класс C обусловлен).

</details>

<br>

*Проще говоря, это шаг 2 классификации системы. Начните с результата оценки риска, сравните систему с каждым классом и выберите самый высокий подходящий.*

Этот раздел берет риск, воздействие и зависимость, оцененные в [§3 Как классифицировать систему](#3-how-to-classify-a-system) и определяет **класс воздействия**: насколько серьезны и структурны его эффекты и какие общие соразмерные обязанности он несет. Действуйте в таком порядке:

1. **Сначала проверьте риск:** годовой LEQU под риском задает минимальный класс системы ([§4.1 Линия риска](#41-risk-line)).
2. **Примените остальные проверки:** начните с класса A ([§5.1 Класс A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) и двигайтесь вниз до класса P ([§5.5 Класс P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **Выберите высший применимый класс:** если подходят несколько классов, применяется **наивысший подходящий** класс. Используйте его, когда достоверный риск затрагивает что-либо из следующего:
   - **системы**, критически важные для выживания
   - **базовая** инфраструктура
   - **крупномасштабное** благополучие чувствующих существ
4. **При неопределенности:** применяйте наивысший правдоподобный класс до ее разрешения ([CS-8.305 §1.2 Классификация и экзистенциальный риск](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
