<!-- locale: ru -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. Хранение записи и полномочия открытия

<details>
<summary><strong><span style="color: #2563eb;">Прослеживаемость</span></strong></summary>

- Выше по цепочке:
  - **Принципы:**
    - [Глава Шесть §3 Конституционное требование четырёх мест](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*принцип, применяемый к Реестрам; здесь не сужается*);
    - [Глава Два §19.3 Множественное выявление и проверка](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **Этот файл:**
    - [§4.2](#42-silence-is-the-default) (*проверенное основание; уведомление субъекта*);
    - [§6.1](#61-minimum-record-contents) (*минимальное содержание*);
    - [§6.4](#64-versioning) (*версии*);
    - [§4.7](#47-forum-boundary) (*форумы могут открыть, обновить, исправить или отложить*);
  - **Определения и доказательства:**
    - [Подкорпуса 3-A–3-C](subcore_03.010_definition_structure.md) (*запись, проверка и прослеживаемость*);
    - [Сохранение доказательств](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*цепочка хранения доказательств*).
- Составляющие тетрады: **подотчётность** (за каждую запись отвечает названный участник); **надзор** (никто не проверяет собственное заявление). Цели: **Процветание** и **Непрерывность**.
- Читать вместе с:
  - **Уставы систем и учреждений:**
    - [*Устав Системы*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) и
    - [*Устав Института*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*опубликованные документы области, карта ролей которых называет уполномоченного и хранителя*);
    - [Глава Пять §6 Карта ролей Устава и хранение Реестров](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*Содержание, проверка и шаблон формирования уставов*) — поле хранения Реестров.
  - **Места и карты ролей:**
    - [Подкорпус 6-A — **Подкорпус 6-A §3** *Размещение мест и функциональное разделение*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*обязательное размещение на карте ролей; разделение обязанностей*);
    - **CI-6.205 §2** (*Функциональное разделение и размещение мест учреждения*);
    - **CI-6.205 §3** (*цепь полномочий и контроль делегирования*);
    - [Подкорпус 6-A §7 Каталог мест — типы ролей и операционные границы](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — четыре места записи как типы 1–4 с правилом неверного места.
  - **Расследование и резерв:**
    - [Подкорпус 6-A §9 Без саморасследования](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) и
    - **CF-15.435 §9** (*Записи, направления и резервные пути*) для передачи проверенных выводов;
    - [Подкорпус 15-A — §6 Пределы исходной компетенции](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*резерв против самосуда*);
  - **Попечение:**
    - [CS-19.305 §10 Проверяемое атрибутируемое действие](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*кто разрешил; журнал не является Реестром статуса*);
    - [Глава Два §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*остановить, отказаться, документировать, передать выше*).
- Ниже: [§8](#8-handling-a-standing-record) (*работа держателей после определения хранения*); [Подкорпус 10-D §3 Вопрос 2 измеряет лишь Реестры по этому разделу и §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Подкорпус 10-F Интеграция статуса](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*эффекты Вопроса 3 прослеживаются до записи с атрибуцией*).

</details>

<br>

*Проще говоря, раздел применяет к Реестрам правило четырёх мест из [Глава Шесть §3 Конституционное требование четырёх мест](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement). Запрос, проверка фактов, внесение и хранение, рассмотрение оспаривания разделены. Проверяющий орган никогда не вносит запись и не рассматривает спор ([§7.1 Разделение обязанностей](#71-separation-of-duties)). Устав системы или учреждения называет держателей через карту ролей [Глава Пять §6 Карта ролей Устава и хранение Реестров](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody). Здесь определены исключение субъекта ([§7.4 Запрет самохранения](#74-no-self-custody)), различие для операторов и заинтересованных лиц ([§7.5 Два вида Реестра по субъекту](#75-two-kinds-of-standing-record-by-subject)), конфликт хранителя по одному Реестру ([§7.6 Конфликт хранителя по одному Реестру](#76-conflicted-custodian-on-a-single-standing-record)), неназванное место ([§7.7 Когда Устав системы или учреждения не называет место](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) или отсутствие применимого устава ([§7.8 Резерв при отсутствии применимого Устава](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)), масштабирование для малой неформальной работы ([§7.9 Неформальные записи малого охвата](#79-informal-and-small-scope-records)) и проверки держателей ([§7.10 Кто может занимать место Реестра](#710-who-may-hold-a-standing-record-seat)). [§8 Обработка Реестра статуса](#8-handling-a-standing-record) описывает работу после определения хранения.*

