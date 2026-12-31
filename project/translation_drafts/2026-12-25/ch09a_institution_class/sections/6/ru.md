<!-- locale: ru -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Классификация в качестве ответственного хранителя

<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Вышестоящие связи:
  - **Составление и роли:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Двухуровневый договор определения (обязательная абстракция и детали владельца)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*Введение к определению роли*);
    - [Хранитель критической системы](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Роль хранителя](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Классы:**
    - [Подглава 8-A §6 Типы зависимости](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Подглава 8-A §4 Определение класса системы](subcore_08.010_system_classification.md#4-finding-the-system-class).
- Нижестоящие связи: [§7 Уровни критичности попечения](#7-stewardship-criticality-levels); [CS-19.305 §13 Связь с классами систем](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- Читать вместе с:
  - [Подглава 8-A §3.3 Сроки выживания](subcore_08.010_system_classification.md#33-survival-timeframes), [Подглава 8-G §9.1 Отказ и устойчивость](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), и [Непрерывность](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*целостность и раскрытие зависимостей*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Уровни попечения о критических системах*).

</details>

<br>

*Проще говоря: статус хранителя определяется классом системы, которой вы фактически управляете, которую восстанавливаете или доступ к которой контролируете. Класс A или B либо зависимость Dep-A или Dep-B такой системы делает вас ответственным хранителем критической системы. Класс C учитывается лишь при возникновении узкого места. Четыре проверки ниже доказывают эту связь и не образуют второй схемы классификации.*

Роль [Хранитель критической системы](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) определяет, кто считается хранителем. Этот раздел добавляет проверки на уровне систем, уточняющие эту роль. Требовательность обязанностей устанавливает [§7 Уровни критичности попечения](#7-stewardship-criticality-levels).

Проверки используют [Запись о классификации системы](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) затронутой системы, ее **класс воздействия** ([Подглава 8-A §4 Определение класса системы](subcore_08.010_system_classification.md#4-finding-the-system-class)) и **типы зависимости** ([Подглава 8-A §6 Типы зависимости](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). Они не создают отдельной шкалы классов систем. Правила собственности и цепочки изложены в [CS-19.305 §13 Связь с классами систем](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

Организация является **ответственным хранителем критической системы**, если верно любое из следующего:

- **Она осуществляет попечение о системе класса A или B:** это значит эксплуатировать ее, управлять ею, восстанавливать ее или иметь над ней существенные полномочия.
- **Она осуществляет попечение о зависимости Dep-A или Dep-B системы класса A или B:** сюда входят сосредоточенный компонент, слой инфраструктуры или путь восстановления, без которых эти системы не могут работать, восстанавливаться или управляться. См. [Подглава 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) и [Подглава 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **Она осуществляет попечение о системе или зависимости класса C и соответствует хотя бы одному показателю связи:** это случай «условного класса C».
  - **Узкие места:** организация обычно является узким местом для зависимых от класса A или B либо для координации класса C, которую чувствующие существа не могут практически заменить в требуемый срок.
  - **Сопоставимый вред:** это также применимо, когда отказ или выход организации нанесет зависимым примерно такой же вред, как отказ класса B, и они не смогут сохранить основную функцию даже в ухудшенном режиме.

Другие вытекающие правила:

- Оператор класса C, не соответствующий показателю связи, остается под обычными обязанностями своего класса в [Подглава 8-G Duties Обязанности по классу системы](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class), без дополнительных требований **CS-19.305** (*Попечение о критических системах*).
- Если слой класса C стал незаменимым для функции класса A или B, переклассифицируйте систему по [Подглава 8-A §5.2 Класс B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) и примените презумпцию класса A или B.
- Классы L и P сами по себе не делают организацию хранителем.

**Показатели связи.** Любого достаточно для установления связи класса A/B или условного класса C. Ни один не заменяет определения класса системы:

- Она обладает исключительным или сильно сосредоточенным контролем над эксплуатацией, обслуживанием или критическими компонентами.
- Она обладает знаниями, доступом или полномочиями, которых больше никто не может предоставить для непрерывности или восстановления.
- Она является узким местом на путях вмешательства, обхода или восстановления, которое нельзя миновать в требуемый срок.
- Ее отказ создаст риск на уровне системы, сопоставимый с частичным отказом затронутого класса.

**Не каждый поставщик.** Поставщик [Подглава 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) или [Подглава 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) либо другой ограниченный заменимый участник не становится хранителем лишь потому, что входит в цепочку зависимости A/B.
