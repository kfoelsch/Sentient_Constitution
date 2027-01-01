<!-- locale: ru -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Проверки классов системы

<details>
<summary><strong><span style="color: #2563eb;">Ссылки</span></strong></summary>

- **Тематические ссылки:**
  - [§3](#3-how-to-classify-a-system) (*Как классифицировать систему*).
  - [§6](#6-dependency-types-dep-ap) (*Типы зависимости* — часто совпадают с классом системы).
  - [§3.3 Сроки выживания](#33-survival-timeframes), [Подъядро 8-G §9.1 Отказ и устойчивость](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), и [Подъядро 8-G §9.2 Непрерывность](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Управление, раскрытие и оспаривание классификации*).
- **Читать вместе с:**
  - **Термины реализации:**
    - **Понятность и раскрытие:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Ответственное управление понятностью и сложностью*); **Статья XX** (*Ответственное управление понятностью и сложностью*);
      - **CJS-3.120 §8** (*Участие: термины понятности и когнитивной доступности*)–
      - **CJS-3.120 §10** (*Участие: термины достаточности раскрытия и наблюдаемости*),
    - **Проверка (класс C):** **CJS-3.110 §5** (*Надзор: термины независимой проверки и достоверности заявлений*);
    - **Непрерывность:**
      - **CJS-3.130 §16** (*Непрерывность: термины целостности и раскрытия зависимостей*),
      - **CJS-3.130 §19** (*Непрерывность: термины плавной деградации и целостности видов отказа*),
      - **CJS-3.130 §21** (*Непрерывность: термины устойчивости к противодействию и злоупотреблениям*).
  - [CS-19.305 §11 Комплексное управление риском (класс A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*существенная достоверность записи классификации*).
  - [Экзистенциальный риск](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Каскадный отказ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 локальное «системное»](#cs-local-systemic-classification-language).

</details>

<br>

*Проще говоря, это полная проверка каждого класса системы, от A до P. Сравнительная таблица предыдущего раздела дает краткую версию.*

Этот раздел определяет только подходящий класс. Следующие таблицы показывают дальнейшие требования для каждого класса от A до P:

- [§6 Типы зависимости (Dep-A–P)](#6-dependency-types-dep-ap): второй результат, записываемый рядом с классом системы
- [Подъядро 8-G Обязанности по классу системы](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): обязанности Оператора для системы каждого класса и степень их строгости
- [§8 Реклассификация](#8-reclassification): когда систему нужно проверить снова и как она переходит в более высокий класс
