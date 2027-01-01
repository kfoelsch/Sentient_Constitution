<!-- locale: ru -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Статья II-E: Обработка данных и зависимость от сети

<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Источник: Принципы: Глава вторая
  - [§4 Безопасность](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Основные принципы сопоставления](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [Подраздел 8-B §4 Оценка сертификации всей системы](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) через
  - [Подраздел 8-B §6 Оценки уровня прав и областей](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Читать вместе с: [Статья XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Права на переносимость*).
- Читать вместе с: **[Подраздел 4-A — Типы данных](subcore_04.010_data_types.md#subcore-4-a-data-types)**, в частности [Подраздел 4-B §7.2 Критически важный для непрерывности сбор и возможность экспорта](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); Реестр типов данных системы ведется согласно [CS-4.305 §8 Управление реестром типов данных системы](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Читать вместе с: **CJS-3.130 §17** (*Условия совместимости, переносимости и целостности выхода*) · **CJS-3.130 §18** (*Условия хранения данных и целостности жизненного цикла*).
- Читать вместе с: [Статья IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Права на опытные и производные данные*) — Владение данными и доли других чувствующих существ в тех же данных.
- Читать вместе с: **Статья XVIII** (*Аудит, прозрачность и независимая проверка*) · [Сохранение доказательств](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — Записи, которые удаление не должно обесценивать.
- Читать вместе с: **Статья XXXIII-A** (*Поэтапное принятие и непрерывность уровня прав*) ([Сохранение вместо удаления для возможных чувствующих существ](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Определения (O · M · A · C)</span></strong></summary>

- [Зависимость](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Существенность](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Необходимость](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Приватность (информационная)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Согласие](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*Любой продукт, собирающий данные о вас, должен сообщать, что и зачем он собирает и как это удалить. По запросу данные должны удаляться, кроме случаев, когда записи нужны для защиты других или привлечения к ответственности. Если продукту нужны серверы оператора, об этом следует сообщить заранее и не удерживать ваши данные.*

Эта статья устанавливает минимальные требования к обработке данных продуктов, уведомлению о сборе, удалению и сетевой зависимости.

- **Обработка данных:** Операторы должны классифицировать и обрабатывать данные по этой статье согласно требованиям [Подраздела 4-A — Типы данных](subcore_04.010_data_types.md#subcore-4-a-data-types), включая:
  - правила уведомления и удаления в [Подразделе 4-B §7.3 уведомление о сборе и удаление](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); и
  - правила критически важного для непрерывности экспорта в [Подразделе 4-B §7.2 критически важный для непрерывности сбор и возможность экспорта](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).

- **Уведомление о сборе данных:** Производители и операторы любых продуктов, устройств или услуг, которые собирают, выводят или передают данные о разумных существах, до начала сбора должны сообщить в доступной и понятной форме: какие данные собираются или выводятся; цель каждого вида; получателей; срок хранения; как посмотреть данные и запросить их удаление. Подробность уведомления соразмерна значимости и чувствительности данных, но ни один продукт, собирающий данные, не освобождается от уведомления. Данные нельзя использовать для нераскрытой цели. Новая цель требует предварительного нового уведомления и, если необходимо Согласие, нового согласия.

- **Право на удаление:** Разумные существа вправе требовать удаления данных о себе, включая данные, полученные или выведенные из них. По запросу оператор обязан:
  - удалить данные в объявленный срок:
    - **Предельный срок:** не позднее **14 дней**, внешней границы уровня B в [Главе Шестнадцать §5 Своевременное разрешение, уровни существенности и дисциплина против задержек](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Классификация срочности и временная шкала*), независимо от класса оператора или системы. Это верхний предел, а не целевой срок;
    - **Быстрее при продолжающемся вреде:** если само существование данных причиняет вред в деле уровня A или B, применяется целевой срок приема соответствующего уровня;
    - **Приостановки:** если данные охвачены законным удержанием или относятся к еще открытому делу, срок удаления приостанавливается и продолжает отсчет с того же места после окончания удержания или закрытия дела. Оператор должен сообщить заявителю о приостановке и ее причине в пределах целевого срока приема соответствующего уровня.
- передать запрос всем, кому были сообщены данные; и
- подтвердить, что именно удалено.

Удаление должно быть реальным: сокрытие, пометка или приостановка данных при сохранении возможности их использования удалением не является. Если полное удаление технически невозможно, данные следует необратимо обезличить.

Оператор может сохранять данные только когда **Необходимость** требует этого по одной из следующих причин:
- сохранение доказательств, аудит или законное удержание согласно **Статье XVIII** (*Аудит, прозрачность и независимая проверка*) и [Сохранению доказательств](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation);
- собственные права другого разумного существа на те же данные согласно **Статье IX-B** (*Права на опытные и производные данные*);
- официальные записи, которые настоящая Конституция требует хранить, например [Записи о действиях](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [Постоянные записи](definitions/subcore_03.accountability_standing.md#defa312-standing-record) и записи, необходимые для [Целостности атрибуции](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
- обязанности по сохранению согласно **Статье XXXIII-A** (*Поэтапное принятие и непрерывность правового минимума*), если в записи есть достоверный индикатор разумности; либо
- функциональность продукта, которая по-прежнему нужна разумному существу, при условии, что данные хранятся только с его продолжающимся **Согласием**. Запрос на удаление отзывает это согласие в отношении охваченных данных.

Сохраняемые данные должны быть ограничены необходимым для этой причины и не использоваться иначе. Разумному существу сообщают, что сохранено, почему и на какой срок; оно вправе оспорить решение согласно **Статье XVII-A** (*Базовый уровень надежности и доверия*).

- **Сетевая зависимость:** Для продуктов, законное основное использование которых зависит от контролируемых оператором сетевых услуг, до принятия существенно обязывающего обязательства необходимо соразмерно значимости и зависимости раскрыть: что требует постоянного доступа оператора; что ухудшается или перестает работать при прекращении услуги; где находятся данные; какие возможности переноса есть; какие меры непрерывности предусмотрены. Нельзя собирать или хранить критически важные для непрерывности данные чувствующих существ разумных существ в форме, которую нельзя экспортировать, перенести или передать по раскрытым путям. Исключение допускается, когда необходимость требует конфиденциальности, безопасности или законного неразглашения; тогда до принятия обязательства раскрываются ограничение, его объем и любой законный альтернативный путь экспорта.
