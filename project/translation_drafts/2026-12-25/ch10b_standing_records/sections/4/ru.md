<!-- locale: ru -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Вопрос 1 — Что произошло?

<details>
<summary><strong><span style="color: #2563eb;">Прослеживаемость</span></strong></summary>

- Выше по цепочке: [§3](#3-the-three-questions) (*рамка трёх вопросов*); [Подкорпуса 3-A–3-C](subcore_03.010_definition_structure.md) (*запись, проверка и прослеживаемость определений до результатов*).
- Составляющие тетрады: **участие**; **надзор** (оспоримость и пути обжалования). Основные цели: **Процветание** и **Непрерывность** (прослеживаемые записи раздельных выводов для последующего измерения).
- Ниже по цепочке:
  - [§4.2](#42-silence-is-the-default) до [§4.7](#47-forum-boundary) (*the Вопрос 1 rules*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) до [§8](#8-handling-a-standing-record) (*типы событий, требования, хранение и обработка*);
  - [Подкорпус 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) до [Подкорпус 10-D §8 измерение Вопроса 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); и
  - [Подкорпус 10-F Интеграция статуса](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Вопрос 3*).

</details>

<br>

*Проще говоря, Вопрос 1 устанавливает ограниченное и оспоримое описание случившегося. До оценки и последствий он определяет субъекта, событие или схему, период, проверенные факты и состояние записи. Помощь и нарушения имеют отдельные Реестры, чтобы одно не стирало другое. Это не баллы популярности и не расплывчатые ярлыки.*

**Реестр статуса** — ограниченная запись для конкретного субъекта, функциональной области, периода, состояния проверки и контекста решения. До измерения он устанавливает:

- **Субъект и время:**
  - кого или чего касается Реестр;
  - касается ли он ограниченного события или определённой схемы;
  - когда и где произошли соответствующие действия и эффекты;
- **Факты и состояние:**
  - какие факты проверены и какие спорны;
  - какие доказательства, атрибуция и путь оспаривания поддерживают выводы; ve
  - нынешнее состояние проверки, исправления и замены Реестра.

Схема показывает, вызывает ли событие Реестр и что он содержит; подразделы излагают правила. Ветвь «нет» отходит вправо от основного пути.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Событие<br/><br/>Ограниченное событие или определённая схема<br/>повторного поведения"])
    D{"§4.3, §4.5, §6<br/>Основание проверено?"}
    O["§7 Открыть реестр<br/><br/>Назначенный уполномоченный одобряет.<br/>Отдельный хранитель вносит запись.<br/>§4.2 Субъект уведомлён"]
    C["§4 Что указывает каждый реестр<br/><br/>Субъект, область и период<br/>Событие или определённая схема<br/>Проверенные и спорные факты<br/>Доказательства, атрибуция и оспаривание<br/>Состояние проверки, исправления и замены"]
    subgraph K["§4.1 Два вида реестра, без слияния в балл"]
        Con["§4.1 Реестр вклада<br/><br/>Проверенная помощь<br/>Подкорпус 10-D §4.2 Измерено по оси Вклада"]
        Vio["§4.1 Реестр нарушения<br/><br/>Проверенный вред, включая сбои подотчётности<br/>Подкорпус 10-D §4.2 Измерено по оси Нарушения"]
        Con ~~~ Vio
    end
    L["§4.4 Связанные реестры<br/><br/>У субъекта может быть несколько записей со временем.<br/>Они ссылаются друг на друга без компенсации"]
    X[["Подкорпус 10-F — Вопрос 3<br/><br/>Вне файла<br/><br/>Последствия выводятся из реестров<br/>и никогда их не переписывают"]]
    N["§4.3 Не основания<br/><br/>Обвинение, популярность<br/>или защищённое несогласие"]
    S(["§4.2 По умолчанию — молчание<br/><br/>Нет записи. Это обычное состояние<br/>и ничего ни о ком не говорит"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Да| O
    D -->|Нет| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — каждое последствие<br/>ссылается на реестр"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

