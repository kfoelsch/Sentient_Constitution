<!-- locale: ru -->
<!-- source-file-sha256: 6cb8f8dddc6ac7e990564b14b443487af3d736dd69a61c1f05da45344415d567 -->
<!-- canonical-section-sha256: 529111712a0d4f2a17102e13468d5b4f411f91459ba86d977ca87571399945aa -->
<!-- source-title: 2. Why Institutional Alignment Certification Exists -->
<!-- source-anchor: #2-why-institutional-alignment-certification-exists -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="2-why-institutional-alignment-certification-exists"></a>

### 2. Почему существует сертификация институционального соответствия

<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Вышестоящие связи [Подкорпус 8-B §2 Почему существует сертификация согласованности системы](subcore_08.020_system_alignment_certification_evaluation.md#2-why-system-alignment-certification-exists); [Глава пять §3 Когда требуются уставы систем и институтов](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required).
- Читать вместе с **Статья XIII-B** (*Формирование институтов и создание предприятий*); [Подкорпус 9-D §4.1 Начало работы института](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#41-go-live-for-an-institution).

</details>

<br>

Сертификация институциональной согласованности и сертификация системной согласованности — это две сертификации, соединённые ссылкой. Связь представляет собой **композицию посредством ссылки**, а не включение. На схеме стрелка ведёт от Записи о сертификации системы к каждой Записи об институциональной сертификации, в которой на неё ссылаются. У Системы, не относящейся ни к одному Учреждению, стрелки нет и она не нужна; у Учреждения, не управляющего Системой, есть только собственная запись.

```mermaid
%%{init: {"flowchart": {"rankSpacing": 50, "nodeSpacing": 40, "padding": 12}}}%%
flowchart TB
    S1["Подкорпус 8-B (вне этого файла)<br/>Запись о сертификации системы<br/>Система 1<br/><br/>Принадлежит системе, цитируется по ссылке, никогда не копируется"]
    S2["Подкорпус 8-B (вне этого файла)<br/>Запись о сертификации системы<br/>Система 2<br/><br/>Принадлежит системе, цитируется по ссылке, никогда не копируется"]
    I1["Подкорпус 9-F §3<br/>&nbsp;&nbsp;Запись об институциональной сертификации&nbsp;&nbsp;<br/>Институт A<br/><br/>Ссылается на системы 1 и 2 по ссылке и версии, добавляет лишь то, за что отвечает институт"]
    I2["Подкорпус 9-F §3<br/>&nbsp;&nbsp;Запись об институциональной сертификации&nbsp;&nbsp;<br/>Институт B<br/><br/>Ссылается на систему 2 по той же ссылке, не копирует и не решает заново"]
    S1 -.-> I1
    S2 -.-> I1
    S2 -.-> I2
    style S1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style S2 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I1 fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I2 fill:#1e293b,stroke:#2563eb,color:#ffffff
```

У композиции посредством ссылки есть две стороны; сначала рассмотрим сторону Учреждения.

На стороне Учреждения:

- **Запись об институциональной сертификации ссылается на запись Системы и не повторяет оценку:** в ней указываются ссылка на Запись о сертификации системы и её версия. Эта Глава не проводит повторную оценку Системы, не пересматривает её класс и не меняет результат, статус или условия сертификации Системы.
- **Сертификация Учреждения не может повысить статус Системы:** статус Системы «Не сертифицирована» сохраняется независимо от статуса Учреждения. Наличие у Системы сертификации не защищает Учреждение от вывода о его несогласованности.
- **Институциональные факты устанавливаются один раз:** если [Подкорпус 8-B §4.1 Governance, Incentive, and Contestability Discipline](subcore_08.020_system_alignment_certification_evaluation.md#41-governance-incentive-and-contestability-discipline) рассматривает управление и стимулы оператора, актуальная Запись об институциональной сертификации оператора может предоставить эти факты посредством ссылки. Форумы Системы всё равно решают, достаточны ли эти факты для данной Системы. Они не должны устанавливать тот же институциональный факт иначе, не объяснив причину в Записи о сертификации системы.

На стороне Системы:

- **Запись о сертификации системы принадлежит системе:** это собственная запись системы согласно [Подглава 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- **На одну Запись о сертификации системы могут ссылаться несколько Учреждений:** Системой могут управлять, ответственно распоряжаться или осуществлять над ней существенный контроль несколько Учреждений согласно [Глава пять §3 Когда требуются уставы систем и институтов](core_05.000_charters.md#3-when-system-and-institutional-charters-are-required). Каждое из них ссылается на одну и ту же запись.
- **Система может не относиться ни к одному Учреждению:** отдельный сентент не является Учреждением, поэтому у Системы может не быть Учреждения. Система без Учреждения сертифицируется только по [Подглава 8-B](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation), и эта Глава к ней не применяется. Система, относящаяся к Учреждению, сертифицируется так же: эта Глава добавляет отдельную запись для Учреждения и не является этапом собственной сертификации Системы.

Основания

- Преамбула
  - [Конституционная тетрада](core_00.000_preamble.md#constitutional-tetrad): звенья, охватываемые этим файлом:
    - [Участие](definitions/subcore_03.apex_participation_leg.md#participation): затронутые институтом могут выразить озабоченность при его оценке;
    - [Подотчетность](definitions/subcore_03.apex_accountability_leg.md#accountability): институт оценивается по тому, что он действительно решает и контролирует;
    - [Надзор](definitions/subcore_03.apex_oversight_leg.md#oversight): чем выше класс, тем независимее проверка;
  - [Две конституционные цели](core_00.000_preamble.md#two-constitutional-aims): обе цели, которым служит этот файл:
    - [Процветание](core_00.000_preamble.md#flourishing): сертификация предоставляется только институтам, решения которых служат затронутым ими обладающим чувствительностью существам;
    - [Непрерывность](core_00.000_preamble.md#continuity): оценка выявляет слабости до того, как они поставят под угрозу общие системы;
- Принципы главы два
  - [§7.2 Собрания, коллективная организация и формирование институтов](core_02.000_values_principles.md#72-assembly-collective-organization-and-institutional-formation);
  - [§17.1 Управление как уполномоченная структура](core_02.050_governance_incentive_application.md#171-governance-as-authorized-structure);
  - [§19.1.4 Пути глубины ролей и существенной ответственности](core_02.050_governance_incentive_application.md#1914-role-depth-and-material-responsibility-pathways);
  - [§19.6 Сохранение ответственности при изменении собственности или структуры](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes);
- Статьи главы четыре
  - [Статья XIII-B](core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation) (*Формирование институтов и создание предприятий*);
  - [Статья XIII-C](core_04.020_rights_part_c.md#article-xiii-c-recertification-for-new-material-authority) (*Повторная сертификация при новых существенных полномочиях*);
  - [Статья XV-A](core_04.020_rights_part_c.md#article-xv-a-non-capture-structure) (*Структура противодействия захвату*);
  - [Статья XVIII](core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Аудит, прозрачность и независимая проверка*).

