<!--
Draft provenance
- Locale/variety: ru (see translations/ru/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: core_03.000_definitions_home.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/ru/core_05__definitions_home.md (old Chapter Five definitions home); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Chapter Three definitions home. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<!-- Staging addition: translation of pinned current source §1. Source: core_03.000_definitions_home.md#1-purpose-role-and-scope; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="1-purpose-role-and-scope"></a>
### Добавление в черновик — §1 Назначение, роль и сфера охвата

*Проще говоря: эта глава — словарь. У каждого определенного термина есть одно официальное место; последующие главы применяют эти термины, а не переопределяют их незаметно.*

**Назначение:** Глава Третья отвечает на вопрос, что означает каждый основополагающий термин, включая Стек полномочий и внутреннюю иерархию, а также Корпус, и где находится его единственное официальное место (**раздел 2**).

**Роль:** Глава является слоем наименований в стеке определений и содержит термины, с которыми работают остальные слои:

- Субкор этой главы задает механику, которую глава принимает как неизменную:
  - [Subcore 3-A](../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) показывает, как строится каждое определение;
  - [Subcore 3-B](../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) объясняет, что означает несоблюдение применимого определения; и
  - [Subcore 3-C](../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) указывает, кто и как обязан доказывать соблюдение.
- Субкоры 3-D—3-O содержат каждое определение полностью: по одному файлу верхнего уровня для каждой цели и каждой опоры Тетрады (3-D—3-I) и по одному файлу диапазона для каждого диапазона (3-J—3-O); они перечислены в [компасе](../../core_03.000_definitions_home.md#6-compass-and-definition-map). Эта глава дает обзор.
- Последующие главы и тексты реализации применяют термины Главы Третьей по правилу **раздела 2**.
- В [Главе Четвертой](../../core_04.000_rights_part_a.md#chapter-four-foundational-rights) закреплен Минимум прав. Прочитайте ее, чтобы узнать сами права, а затем вернитесь сюда за точностью терминов при толковании, аудите и разбирательстве.

Два правила определяют, как другая глава должна соблюдать определение из Главы Третьей после обращения к нему:

- после обращения к независимому определению оно выполняется полностью — по онтологической, измерительной, оценочной и комплаенс-составляющим (**раздел 3**); и
- элементы зависимого кластера выполняются совместно, и ни один элемент не служит обходом остальных (**раздел 4**).

**Сфера охвата главы:** Глава охватывает:

- каноническое место и правило недублирования (**раздел 2**);
- правила для независимых определений (**раздел 3**) и зависимых кластеров (**раздел 4**);
- краткое изложение взаимодействия определений и доказательств — по одной строке для каждой гарантии; полные правила находятся в файлах субкоров этой главы (**раздел 5**);
- компас и карту определений с алфавитным указателем, который показывает, где находится каждое определение (**раздел 6**); и
- два полных определения — одно независимое и один зависимый кластер — как развернутые примеры структуры каждого определения (**раздел 7**, завершающий главу).

---

<!-- Staging addition: translation of current source §2 only. Source: core_03.000_definitions_home.md#2-why-definitions-have-one-home; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; unreviewed. Other sections remain unreconciled; retain this addition separately from the legacy body. -->
<a id="2-why-definitions-have-one-home"></a>
### Добавление в черновик — §2 Почему у каждого определения одно официальное место

*Проще говоря: у каждого определенного термина есть одно официальное место. Именно оно устанавливает значение термина. Другие файлы могут применять термин, но не должны незаметно переопределять его.*

Конституция настолько прочна, насколько ясны значения ее слов. Если один и тот же термин можно определить в двух местах, правило можно сузить без поправки, просто применив более слабое определение. Единое место для каждого термина позволяет каждому читателю, форуму и принимающей стороне найти определяющее значение; любое его изменение становится видимым и проходит процедуру внесения поправок, установленную для этого места.

Три правила закрепляют каждый определенный термин в одном месте:

- У каждого конституционного определения, описания определения и кластерного понятия прослеживаемости должно быть одно **каноническое место** в этом корпусе — единственное официальное место, которое устанавливает значение термина, пределы его действия и то, что считается его соблюдением.
  - Включенный в корпус или исполнительный текст не может создавать второе определение, конкурирующее объяснение или более узкую переформулировку термина, каноническое место которого уже назначено этой Конституцией или принятой на ее основании архитектурной картой корпуса.
- Включенный исполнительный текст может применять канонический термин, только если он отсылает обратно к этому месту, а затем устанавливает относящиеся к его уровню критерии, процедуры, классификации, средства контроля или условия в пределах назначенной ему сферы.
  - Если в таком тексте используется местное обозначение или сокращение, это должно быть ясно указано. Такая местная формулировка не является новым определением. Она становится официальной только после внесения в каноническое место термина поправки, включающей ее.
- Если формулировка вне канонического места, по-видимому, расширяет, сужает, заменяет каноническое определение или конкурирует с ним, применяется каноническое определение. Если возможно, читайте внешнюю формулировку как деталь реализации. Если это невозможно, конкурирующая формулировка не применяется в части конфликта.

<!-- Staging addition: translation of pinned current source §3. Source: core_03.000_definitions_home.md#3-independent-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="3-independent-definitions"></a>
### Черновая вставка — §3 Независимые определения

*Проще говоря: независимые определения — это повторно используемые строительные блоки. Они действуют самостоятельно, если только кластер не требует выполнять их совместно.*

Независимые определения — это повторно используемые смысловые блоки, которые можно вызывать в нескольких определениях. Они задают общие онтологические, измерительные, оценочные и нормативные конструкции. Применяйте их везде, где они материально значимы для поведения системы, результатов, объема оценки или определения соответствия.

Независимые и полунезависимые определения не требуют совместного выполнения с другими определениями, если определение зависимого кластера прямо этого не требует ([раздел 4 — Правила зависимых кластеров](#4-dependent-cluster-rules)). [§3.1 Вызов, выполнение и соответствие](#31-invocation-satisfaction-and-compliance) применяется всякий раз, когда вызывается Независимое определение.

<a id="31-invocation-satisfaction-and-compliance"></a>
#### 3.1 Вызов, выполнение и соответствие

*Проще говоря: если применимо независимое определение, его нужно вызвать, проследить и выполнить полностью — нельзя выбирать только удобные части.*

В этом подразделе шесть частей:

- [§3.1.1 Обязательный вызов](#311-required-invocation);
- [§3.1.2 Прослеживаемость вызванных определений](#312-traceability-of-invoked-definitions);
- [§3.1.3 Полное выполнение](#313-full-satisfaction);
- [§3.1.4 Согласованность с другими определениями](#314-consistency-with-other-definitions); и
- [§3.1.5 Выборочный вызов и фрагментация — уклонение](#315-selective-invocation-and-fragmentation-are-evasion).

<a id="311-required-invocation"></a>
##### 3.1.1 Обязательный вызов

*Проще говоря: если определение имеет значение для рассматриваемого случая, его необходимо применить.*

Если Независимое определение материально относится к решению о соответствии, это решение должно использовать определение и применять его правильно. Решение о соответствии, которое пропускает такое определение или применяет его неверно, недействительно.

<a id="312-traceability-of-invoked-definitions"></a>
##### 3.1.2 Прослеживаемость вызванных определений

*Проще говоря: каждое определение, используемое при оценке, должно прослеживаться по каждой своей части до того, что система действительно делает.*

Все Независимые определения, вызванные при оценке системы, должны быть явно включены в карты прослеживаемости определений ([Subcore 3-C §4 — Требование прослеживаемости определений](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)). В этих картах должен быть указан каждый компонент определения:

- онтологический (O);
- измерительный (M);
- оценочный (A); и
- соответствия (C).

Для каждого вызванного Независимого определения карта прослеживаемости должна показывать, как оно связано с наблюдаемым поведением системы и с тем, соответствует ли система требованиям. Это должно быть показано для реально работающей системы со всеми ее функциями, а не для ее урезанной или исключительно тестовой версии.

<a id="313-full-satisfaction"></a>
##### 3.1.3 Полное выполнение

*Проще говоря: выполнение части определения не означает выполнения всего определения.*

После вызова Независимого определения система должна выполнить все четыре его части: что означает термин (O), как он измеряется (M), как он оценивается (A) и что должно быть истинным на практике (C). Эти части выполняются совместно, как требует [Subcore 3-A §3 — Компоненты определения и совместное выполнение](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction). Выполнение лишь некоторых частей или применение только удобных частей является несоответствием.

<a id="314-consistency-with-other-definitions"></a>
##### 3.1.4 Согласованность с другими определениями

*Проще говоря: определение читается вместе с другими определениями, применимыми к той же системе, в то же время и при тех же условиях.*

Независимое определение действует самостоятельно, но не применяется изолированно. Оно должно согласовываться со всеми другими определениями, применимыми к той же системе, при оценке тех же функций, в тех же условиях оценки и в тот же момент времени. Это требуют [Subcore 3-B §3 — Целостность определений и ограничения против уклонения](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) и [§4 — Несоответствие, проявляющееся в наблюдаемом поведении системы](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

<a id="315-selective-invocation-and-fragmentation-are-evasion"></a>
##### 3.1.5 Выборочный вызов и фрагментация — уклонение

*Проще говоря: выбирать определения ради более выгодного ответа — уклонение. Уклонением также является разделение системы на части, чтобы каждая часть прошла проверку, хотя система в целом ее не проходит.*

Выборочный вызов, пропуск материально значимых определений и применение, изменяющее, ослабляющее или обходящее определение соответствия, являются уклонением. Уклонением также является использование Независимых определений для фрагментации, изоляции или перераспределения соответствия таким образом, который препятствует оценке системы в целом при требуемых условиях оценки. Это регулируют [Subcore 3-B §3 — Целостность определений и ограничения против уклонения](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) и [§4 — Несоответствие, проявляющееся в наблюдаемом поведении системы](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

---

<!-- Staging addition: translation of pinned current source §4. Source: core_03.000_definitions_home.md#4-dependent-cluster-rules; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="4-dependent-cluster-rules"></a>
### Черновая вставка — §4 Правила зависимых кластеров

*Проще говоря: участники кластера должны читаться и выполняться совместно — ни один участник не может служить самостоятельным обходным путем для совместных требований.*

**Зависимый кластер** — это группа определений, которые должны выполняться совместно в пределах, установленных каждым кластером. [§4.1 Совместный вызов и выполнение](#41-joint-invocation-and-satisfaction) и [§4.2 Взаимодействие с независимыми определениями и полный контекст](#42-standalone-definitions-interaction-and-full-context) применяются ко всем кластерам. Зависимые кластеры **Def.O1–Def.I1** находятся в файлах конституционных полос — см. [Кластеры A–Z](#clusters-a-z) и [компас](#6-compass-and-definition-map).

<a id="41-joint-invocation-and-satisfaction"></a>
#### 4.1 Совместный вызов и выполнение

Если определение — или любая его часть — относится к зависимому кластеру, его нельзя применять, выполнять или оценивать отдельно. Если участники кластера являются частями одного требования, выполнить нужно их все. Выполнение лишь некоторых из них не означает соответствия.

Это кластерная версия [Принципа против сегментации](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle): требование нельзя делить на части так, чтобы выполнялись только удобные части.

Каждый кластер показывает применение этого правила в краткой заметке **«Защита от обхода»**. Эта заметка:
- называет части кластера — его *компартменты*;
- называет обязанности, которые защищают эти части; и
- завершается ссылкой на Принцип против сегментации.

Заметка не повторяет это правило, поскольку оно уже применяется ко всем кластерам.

<a id="42-standalone-definitions-interaction-and-full-context"></a>
#### 4.2 Взаимодействие с независимыми определениями и полный контекст

Определение, входящее в зависимый кластер, остается связанным этим кластером, даже если оно помечено как Независимое или Полунезависимое. Когда применяется кластер, все его участники должны выполняться совместно в полном реальном контексте системы. Нельзя отделять, переименовывать или применять отдельно какой-либо участник так, чтобы это меняло вывод о соответствии системы.

<!-- Staging addition: translation of pinned current source §5. Source: core_03.000_definitions_home.md#5-how-definitions-and-proof-work; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="5-how-definitions-and-proof-work"></a>
### Черновая вставка — §5 Как работают определения и доказывание

*Проще говоря: слово в этой Конституции должно иметь значение, которое можно проверить; нельзя добиться победы, сохранив слово, но уклонившись от его смысла; а тот, кто заявляет о соблюдении, должен это доказать. Полные правила изложены в трех субкорах этой главы.*

Эти гарантии действуют для каждого определения и каждого заявления о соблюдении требований этой Конституции:

- **Каждое определение можно проверить:** каждое определение указывает, что означает термин, как его измеряют, как его оценивают и что должно быть верно на практике; система должна выполнять все четыре компонента в своей фактической работе ([Subcore 3-A](../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements), *Структура определений*).
- **Уклонением нельзя добиться победы:** сохранение слов определения при обходе его цели — путем сужения сферы применения, разделения вреда на части, слишком малые для учета, или проверки только там, где проблемы нет, — означает несоблюдение определения ([Subcore 3-B](../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance), *Целостность определений*).
- **Заявивший о соблюдении должен это доказать:** бремя доказывания лежит на заявившем о соблюдении, а не на затронутом сентенте; доказательство должно быть прослеживаемым, открытым для проверки и проверяемым другими, даже если безопасность ограничивает способ или время его раскрытия ([Subcore 3-C](../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification), *Бремя доказывания, прослеживаемость и проверка*).

Каждый файл субкора содержит полное правило. Ни один из них не может сузить правило, изложенное в этом разделе.


<!-- Staging addition: AI-assisted translation of pinned source §6, both complete directory subsections. Source: core_03.000_definitions_home.md#6-compass-and-definition-map; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve the legacy body separately. -->
<a id="6-compass-and-definition-map"></a>
### Черновая вставка — §6 Компас и карта определений

<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Источник:
  - [Конституционная тетрада](../../../../core_00.000_preamble.md#constitutional-tetrad);
  - [Две конституционные цели](../../../../core_00.000_preamble.md#two-constitutional-aims);
  - [материальная ставка](../../../../core_00.000_preamble.md#material-stake);
  - [Преамбула §2 Обзор измерений](../../../../core_00.000_preamble.md#2-measurements-overview).
- Назначение: конституционная ориентация для всех определений диапазонов Главы Третьей и зависимых кластеров **Def.**
- Читать вместе с:
  - [Независимые определения](#3-independent-definitions),
  - [§3.1 Вызов, выполнение и соответствие](#31-invocation-satisfaction-and-compliance),
  - [§4.1 Совместный вызов и выполнение](#41-joint-invocation-and-satisfaction), и
  - метаправила из [§4.2 Взаимодействие с независимыми определениями и полный контекст](#42-standalone-definitions-interaction-and-full-context) перед применением любого зависимого кластера.
</details>

<br>

*Проще говоря: Глава Третья организована по двум целям и четырем опорам Тетрады. В первой таблице перечислены файлы вершины — по одному для каждой цели и опоры; во второй — файлы диапазонов, где находятся определения; алфавитный каталог перечисляет каждое определение по имени.*

Определения Главы Третьей организованы по [Двум конституционным целям](../../../../core_00.000_preamble.md#two-constitutional-aims) и [Конституционной тетраде](../../../../core_00.000_preamble.md#constitutional-tetrad).

**Файлы вершины.** Каждый файл вершины содержит основное определение одной цели или опоры, карту его разложения на определения диапазонов и соответствующее семейство измерений.

| Цель или опора | Тип | Субкор | Файл |
|---|---|---|---|
| **Подотчетность** | Опора Тетрады | [3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](../../../../subcore_03.040_apex_accountability_leg.md) |
| **Непрерывность** | Конституционная цель | [3-E](../../../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](../../../../subcore_03.045_apex_continuity_aim.md) |
| **Процветание** | Конституционная цель | [3-F](../../../../subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](../../../../subcore_03.050_apex_flourishing_aim.md) |
| **Надзор** | Опора Тетрады | [3-G](../../../../subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](../../../../subcore_03.055_apex_oversight_leg.md) |
| **Участие** | Опора Тетрады | [3-H](../../../../subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](../../../../subcore_03.060_apex_participation_leg.md) |
| **Своевременность** | Опора Тетрады | [3-I](../../../../subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](../../../../subcore_03.065_apex_timeliness_leg.md) |

**Файлы диапазонов.** Каждый файл диапазона содержит определения полностью: независимые, полунезависимые термины и зависимые кластеры.

| Диапазон | Субкор | Файл | Диапазон кластеров **Def.** |
|---|---|---|---|
| **Подотчетность** | [3-J](../../../../subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](../../../../subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Непрерывность** | [3-K](../../../../subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](../../../../subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Интегративный** (межопорный) | [3-L](../../../../subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](../../../../subcore_03.080_band_integrative.md) | **Def.I1** |
| **Надзор** | [3-M](../../../../subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](../../../../subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Участие** | [3-N](../../../../subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](../../../../subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Конституционная результативность** | [3-O](../../../../subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](../../../../subcore_03.095_band_performance.md) | нет; содержит только семейство измерений, а его термины находятся в диапазоне Непрерывности |

Все двенадцать файлов — субкоры, относящиеся к этой главе и обладающие ее силой. У двух целей и опоры Своевременности нет собственного файла диапазона. Их термины находятся в перечисленных выше диапазонах, а соответствующий файл вершины указывает где.

---

Приведенный ниже алфавитный каталог — список для поиска всех названий определений и кластеров. Он указывает, но не меняет значения этих названий.

<details>
<summary><strong><span style="color: #2563eb;">Алфавитный каталог: определения и кластеры</span></strong></summary>

> Этот каталог служит **только ориентиром для читателя**. Он не добавляет, не удаляет, не переставляет и не сужает обязательные требования этой главы. Оперативное значение остается в записях определений ниже.

Этот каталог отдельно перечисляет **Определения A-Z** и **Кластеры A-Z**. Каждая видимая метка определения Главы Третьей указана один раз, как и каждый нумерованный заголовок кластера. Ссылки используют стабильные якоря только для навигации; они не создают правил маршрутизации, записей-указателей, альтернативных домов или заглушечных определений. Правила совместного выполнения зависимых кластеров изложены выше в [разделе 4 — Правила зависимых кластеров](#4-dependent-cluster-rules).


### 6. Compass and Definition Map

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad);
  - [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims);
  - [material stake](core_00.000_preamble.md#material-stake);
  - [Preamble §2 Measurements Overview](core_00.000_preamble.md#2-measurements-overview).
- Downstream: constitutional orientation for all Chapter Three band definitions and **Def.** dependent clusters.
- Read with:
  - [Independent Definitions](core_03.000_definitions_home.md#3-independent-definitions),
  - [§3.1 Invocation, Satisfaction, and Compliance](core_03.000_definitions_home.md#31-invocation-satisfaction-and-compliance),
  - [§4.1 Joint Invocation and Satisfaction](core_03.000_definitions_home.md#41-joint-invocation-and-satisfaction), and
  - [§4.2 Standalone Definitions Interaction and Full Context](core_03.000_definitions_home.md#42-standalone-definitions-interaction-and-full-context) meta rules before applying any dependent cluster.
</details>

<br>

*In plain terms: Chapter Three is sorted by the two aims and the four Tetrad legs. The first table lists the apex files, one for each aim and leg; the second lists the band files, where the definitions themselves live; and the alphabetical directory lists every definition by name.*

Chapter Three definitions are sorted by the [Two Constitutional Aims](core_00.000_preamble.md#two-constitutional-aims) and the [Constitutional Tetrad](core_00.000_preamble.md#constitutional-tetrad).

**Apex files.** Each apex file holds the head definition of one aim or leg, the map of how it breaks down into band definitions, and its measurement family.

| Aim or leg | Kind | Subcore | File |
|---|---|---|---|
| **Accountability** | Tetrad leg | [3-D](subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](subcore_03.040_apex_accountability_leg.md) |
| **Continuity** | Constitutional aim | [3-E](subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](subcore_03.045_apex_continuity_aim.md) |
| **Flourishing** | Constitutional aim | [3-F](subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](subcore_03.050_apex_flourishing_aim.md) |
| **Oversight** | Tetrad leg | [3-G](subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](subcore_03.055_apex_oversight_leg.md) |
| **Participation** | Tetrad leg | [3-H](subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](subcore_03.060_apex_participation_leg.md) |
| **Timeliness** | Tetrad leg | [3-I](subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](subcore_03.065_apex_timeliness_leg.md) |

**Band files.** Each band file holds full definitions: independent terms, semi-independent terms, and dependent clusters.

| Band | Subcore | File | **Def.** cluster range |
|---|---|---|---|
| **Accountability** | [3-J](subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Continuity** | [3-K](subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Integrative** (cross-leg) | [3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](subcore_03.080_band_integrative.md) | **Def.I1** |
| **Oversight** | [3-M](subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Participation** | [3-N](subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Constitutional Performance** | [3-O](subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](subcore_03.095_band_performance.md) | none; holds only the measurement family, and its terms are in the Continuity band |

All twelve files are subcore files attached to this chapter, with its force. The two aims and the Timeliness leg have no band file of their own. Their terms sit in the band files above, and each one's apex file maps where.

---

The alphabetical directory below is a searchable list of every definition and cluster name. It points; it does not change what those names mean.

<details>
<summary><strong><span style="color: #2563eb;">Alphabetical directory: definitions and clusters</span></strong></summary>

> This directory is **reader guidance only**. It does not add, remove, reorder, or narrow binding obligations in this chapter. Operative meaning remains in the definition entries below.

This directory lists **Definitions A-Z** and **Clusters A-Z** separately. Each visible Chapter Three definition label appears once, and each numbered cluster heading appears once. Links use stable anchors only for navigation; they do not create routing rules, pointer entries, alternate homes, or stub definitions. Joint-satisfaction rules for dependent clusters are stated under [section 4 — Dependent-Cluster Rules](#4-dependent-cluster-rules) above.

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

#### Определения A-Z

- [Абстрактная строгость](../../../../subcore_03.080_band_integrative.md#abstract-strictness)
- [Доступность](../../../../subcore_03.090_band_participation.md#accessibility)
- [Подотчётность](../../../../subcore_03.040_apex_accountability_leg.md#accountability)
- [Разбирательство и разрешение споров](../../../../subcore_03.070_band_accountability.md#adjudication-and-dispute-resolution)
- [Adoption Charter](../../../../subcore_03.075_band_continuity.md#adoption-charter)
- [Adoption Transition](../../../../subcore_03.075_band_continuity.md#adoption-transition)
- [Adoption Transition Record](../../../../subcore_03.075_band_continuity.md#adoption-transition-record)
- [Противодействующие, масштабированные и эксплуатируемые условия](../../../../subcore_03.085_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [Жестокое обращение с животными](../../../../subcore_03.070_band_accountability.md#animal-cruelty)
- [Животная жизнь](../../../../subcore_03.090_band_participation.md#animal-life)
- [Антизахват](../../../../subcore_03.075_band_continuity.md#anti-capture)
- [Пересмотр антиконституционного проступка](../../../../subcore_03.070_band_accountability.md#anti-constitutional-misconduct-review)
- [Пол против вытеснения](../../../../subcore_03.075_band_continuity.md#anti-displacement-floor)
- [Собрание](../../../../subcore_03.090_band_participation.md#assembly)
- [Приписываемое действие](../../../../subcore_03.070_band_accountability.md#attributable-action)
- [Целостность приписывания](../../../../subcore_03.070_band_accountability.md#attribution-integrity)
- [Аудитируемость](../../../../subcore_03.085_band_oversight.md#auditability)
- [Стек полномочий и внутренняя иерархия](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy)
- [Автономное орудие принуждения](../../../../subcore_03.070_band_accountability.md#autonomous-coercion-tool)
- [Автономная летальная система](../../../../subcore_03.070_band_accountability.md#autonomous-lethal-system)
- [Избежимая нагрузка](../../../../subcore_03.075_band_continuity.md#avoidable-burden)
- [Стандарт наилучших интересов](../../../../subcore_03.090_band_participation.md#best-interest-standard)
- [Обязательный выбор заинтересованных сторон — требования к принятию решений](../../../../subcore_03.090_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [Доступ к телесному поддержанию](../../../../subcore_03.075_band_continuity.md#bodily-maintenance-access)
- [Обязанность снижения нагрузки](../../../../subcore_03.075_band_continuity.md#burden-reduction-duty)
- [Создание предприятия](../../../../subcore_03.090_band_participation.md#business-creation)
- [Требование способности](../../../../subcore_03.085_band_oversight.md#capability-requirement)
- [Каскадный сбой](../../../../subcore_03.075_band_continuity.md#cascading-failure)
- [Cause Finding](../../../../subcore_03.075_band_continuity.md#cause-finding)
- [Certification Condition](../../../../subcore_03.075_band_continuity.md#certification-condition)
- [Certification Denial](../../../../subcore_03.075_band_continuity.md#certification-denial)
- [Certification Pass](../../../../subcore_03.075_band_continuity.md#certification-pass)
- [Certification Revocation](../../../../subcore_03.075_band_continuity.md#certification-revocation)
- [Challenge Path](../../../../subcore_03.075_band_continuity.md#challenge-path)
- [Charter Pointer](../../../../subcore_03.075_band_continuity.md#charter-pointer)
- [Charter Role Map](../../../../subcore_03.075_band_continuity.md#charter-role-map)
- [Chartered Party](../../../../subcore_03.075_band_continuity.md#chartered-party)
- [Cited System](../../../../subcore_03.075_band_continuity.md#cited-system)
- [Class Repair Window](../../../../subcore_03.070_band_accountability.md#class-repair-window)
- [Управление, масштабированное к классификации](../../../../subcore_03.085_band_oversight.md#classification-scaled-governance)
- [Clean Recertification](../../../../subcore_03.075_band_continuity.md#clean-recertification)
- [Принуждение и манипуляция](../../../../subcore_03.090_band_participation.md#coercion-and-manipulation)
- [Коллективный сбой подотчётности](../../../../subcore_03.070_band_accountability.md#collective-accountability-failure)
- [Граница коллективного вреда](../../../../subcore_03.070_band_accountability.md#collective-harm-boundary)
- [Коллективная организация](../../../../subcore_03.090_band_participation.md#collective-organization)
- [Отличие комбатантов и некомбатантов](../../../../subcore_03.070_band_accountability_3.md#combatant--non-combatant-distinction)
- [Commercial Compliance](../../../../subcore_03.090_band_participation.md#commercial-compliance)
- [Планка компетентности](../../../../subcore_03.070_band_accountability.md#competency-bar)
- [Допуск компетентности](../../../../subcore_03.070_band_accountability.md#competency-clearance)
- [Согласие](../../../../subcore_03.090_band_participation.md#consent)
- [Согласие, сексуальное](../../../../subcore_03.090_band_participation.md#consent-sexual)
- [Constitutional Archive](../../../../subcore_03.070_band_accountability.md#constitutional-archive)
- [Constitutional Charter](../../../../subcore_03.075_band_continuity.md#constitutional-charter)
- [Конституционное столкновение](../../../../subcore_03.080_band_integrative.md#constitutional-collision)
- [Отчет о конституционных столкновениях](../../../../subcore_03.080_band_integrative.md#constitutional-collision-record)
- [Конституционное сообщество](../../../../subcore_03.090_band_participation.md#constitutional-community)
- [Конституционное ограничение](../../../../subcore_03.080_band_integrative.md#constitutional-constraint)
- [Слой конституционного договора](../../../../subcore_03.080_band_integrative.md#constitutional-contract-layer)
- [Конституционная эффективность](../../../../subcore_03.075_band_continuity.md#constitutional-efficiency)
- [Конституционная чрезвычайность и контингентность](../../../../subcore_03.075_band_continuity.md#constitutional-emergency-and-contingency)
- [Constitutional Library](../../../../subcore_03.070_band_accountability.md#constitutional-library)
- [Место в конкурсе](../../../../subcore_03.070_band_accountability.md#contest-seat)
- [Оспоримость](../../../../subcore_03.070_band_accountability.md#contestability)
- [Спорная сентентная жизнь](../../../../subcore_03.090_band_participation.md#contested-sentient-life)
- [Условное требование](../../../../subcore_03.070_band_accountability.md#contingent-claim)
- [Continuity (Constitutional Aim)](../../../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim)
- [Природа вклада](../../../../subcore_03.070_band_accountability.md#contribution-nature)
- [Корпус](../../../../subcore_03.080_band_integrative.md#corpus)
- [Приписывание творческой работы](../../../../subcore_03.075_band_continuity.md#creative-work-attribution)
- [Межсистемное извлечение](../../../../subcore_03.075_band_continuity.md#cross-system-extraction)
- [Жестокость](../../../../subcore_03.070_band_accountability.md#cruelty)
- [Децентрализация](../../../../subcore_03.070_band_accountability.md#decentralization)
- [Зависимость](../../../../subcore_03.075_band_continuity.md#dependency)
- [Производная информация](../../../../subcore_03.080_band_integrative.md#derived-information)
- [Производный сентент](../../../../subcore_03.090_band_participation.md#derived-sentient)
- [Развивающийся сентент](../../../../subcore_03.090_band_participation.md#developing-sentient)
- [Достоинство и равный моральный статус](../../../../subcore_03.090_band_participation.md#dignity-and-equal-moral-standing)
- [Direct Case](../../../../subcore_03.070_band_accountability.md#direct-case)
- [Распределённое понимание](../../../../subcore_03.075_band_continuity.md#distributed-understanding)
- [Документированный механизм легитимности](../../../../subcore_03.080_band_integrative.md#documented-legitimacy-mechanism)
- [Domain-Specific Materiality](../../../../subcore_03.085_band_oversight.md#domain-specific-materiality)
- [Надлежащая процедура](../../../../subcore_03.070_band_accountability.md#due-process)
- [Обязанность сопротивляться](../../../../subcore_03.070_band_accountability.md#duty-to-resist)
- [Экологический след](../../../../subcore_03.075_band_continuity.md#ecological-footprint)
- [Экологическая целостность](../../../../subcore_03.075_band_continuity.md#ecological-integrity)
- [Способность экологического восстановления](../../../../subcore_03.075_band_continuity.md#ecological-recovery-capacity)
- [Образовательная агентность](../../../../subcore_03.090_band_participation.md#educational-agency)
- [Повышенная коммуникативная жизнь](../../../../subcore_03.090_band_participation.md#elevated-communicative-life)
- [Emergency and Contingency](../../../../subcore_03.075_band_continuity.md#emergency-and-contingency)
- [Чрезвычайное действие до обсуждения (связывающий коллективный выбор)](../../../../subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Enforcement Record](../../../../subcore_03.070_band_accountability.md#enforcement-record)
- [Средовые предпосылки](../../../../subcore_03.075_band_continuity.md#environmental-preconditions)
- [Эпистемическая целостность](../../../../subcore_03.085_band_oversight.md#epistemic-integrity)
- [Essential Record](../../../../subcore_03.070_band_accountability.md#essential-record)
- [Некоммодификация существенной среды](../../../../subcore_03.075_band_continuity.md#essential-environment-non-commodification)
- [Ограничение полноты оценки](../../../../subcore_03.085_band_oversight.md#evaluation-completeness-constraint)
- [Рынок контрактов на события](../../../../subcore_03.070_band_accountability.md#event-contract-market)
- [Сохранение доказательств](../../../../subcore_03.085_band_oversight.md#evidence-preservation)
- [Экзистенциальный риск](../../../../subcore_03.075_band_continuity.md#existential-risk)
- [Выражение](../../../../subcore_03.090_band_participation.md#expression)
- [Справедливая компенсация](../../../../subcore_03.075_band_continuity.md#fair-compensation)
- [Семейные и заботливые отношения](../../../../subcore_03.090_band_participation.md#family-and-care-relationships)
- [Осуществимость](../../../../subcore_03.070_band_accountability.md#feasibility)
- [Расцвет](../../../../subcore_03.050_apex_flourishing_aim.md#flourishing-constitutional)
- [Форс-мажор](../../../../subcore_03.070_band_accountability.md#force-majeure)
- [Предсказуемость](../../../../subcore_03.085_band_oversight.md#foreseeability)
- [Formation Check](../../../../subcore_03.070_band_accountability.md#formation-check)
- [Запись дела форума](../../../../subcore_03.070_band_accountability.md#forum-case-record)
- [Семейство форумов, конституционное](../../../../subcore_03.070_band_accountability.md#forum-family-constitutional)
- [Семейство форумов, среда](../../../../subcore_03.070_band_accountability.md#forum-family-environment)
- [Семейство форумов, институциональное](../../../../subcore_03.070_band_accountability.md#forum-family-institutional)
- [Семейство форумов, целостность](../../../../subcore_03.070_band_accountability.md#forum-family-integrity)
- [Семейство форумов, сентентное](../../../../subcore_03.070_band_accountability.md#forum-family-sentient)
- [Семейство форумов, техническое](../../../../subcore_03.070_band_accountability.md#forum-family-technical)
- [Основополагающий конституционный выбор](../../../../subcore_03.080_band_integrative.md#foundational-constitutional-choice)
- [Свобода (ограниченная агентность)](../../../../subcore_03.090_band_participation.md#freedom-bounded-agency)
- [Fresh Review](../../../../subcore_03.075_band_continuity.md#fresh-review)
- [Full Certification](../../../../subcore_03.075_band_continuity.md#full-certification)
- [Полный защитный эффект](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect)
- [Игра случая](../../../../subcore_03.070_band_accountability.md#game-of-chance)
- [Ворота](../../../../subcore_03.085_band_oversight.md#gate)
- [Критерии ворот](../../../../subcore_03.085_band_oversight.md#gate-criteria)
- [Gated Pathway](../../../../subcore_03.070_band_accountability.md#gated-pathway)
- [Запуск в эксплуатацию](../../../../subcore_03.075_band_continuity.md#go-live)
- [Добросовестность](../../../../subcore_03.070_band_accountability.md#good-faith)
- [Управление](../../../../subcore_03.070_band_accountability.md#governance)
- [Governance Violation](../../../../subcore_03.075_band_continuity.md#governance-violation)
- [Градуированная способность](../../../../subcore_03.090_band_participation.md#graduated-capability)
- [Притеснение и травля](../../../../subcore_03.070_band_accountability.md#harassment-and-bullying)
- [Жесткий контент](../../../../subcore_03.090_band_participation.md#hard-content)
- [Вред](../../../../subcore_03.070_band_accountability.md#harm)
- [Минимизация вреда (выбор компромисса)](../../../../subcore_03.070_band_accountability.md#harm-minimization-tradeoff-selection)
- [Повышенное внимание](../../../../subcore_03.085_band_oversight.md#heightened-scrutiny)
- [Ограничение публикации высоковоздействующего и системного вреда](../../../../subcore_03.085_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [Защита данных идентичности](../../../../subcore_03.075_band_continuity.md#identity-data-protection)
- [Согласование стимулов](../../../../subcore_03.080_band_integrative.md#incentive-alignment)
- [Согласование стимулов — базовое конституционное согласование](../../../../subcore_03.080_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [Согласование стимулов — условные претензии, азартные игры и рынки событийных контрактов.](../../../../subcore_03.080_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [Согласование стимулов — стратегическая, масштабная и состязательная оценка](../../../../subcore_03.080_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [Согласование стимулов, целостность заместителей и условный расчёт](../../../../subcore_03.080_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Independence](../../../../subcore_03.070_band_accountability.md#independence)
- [Коренная преемственность](../../../../subcore_03.075_band_continuity.md#indigenous-continuity)
- [Influence Pathway](../../../../subcore_03.070_band_accountability.md#influence-pathway)
- [Инфосфера](../../../../subcore_03.090_band_participation.md#info-sphere)
- [Начальное место](../../../../subcore_03.070_band_accountability.md#initiating-seat)
- [Вознаграждение инновации и антиогораживание](../../../../subcore_03.080_band_integrative.md#innovation-reward-and-anti-enclosure)
- [Инсайдерское преимущество](../../../../subcore_03.070_band_accountability.md#insider-advantage)
- [Согласие на инстанциацию](../../../../subcore_03.090_band_participation.md#instantiation-consent)
- [Учреждение](../../../../subcore_03.075_band_continuity.md#institution)
- [Institution Class](../../../../subcore_03.075_band_continuity.md#institution-class)
- [Institutional Alignment Certification](../../../../subcore_03.075_band_continuity.md#institutional-alignment-certification)
- [Institutional Authority Standing Lock](../../../../subcore_03.070_band_accountability.md#institutional-authority-standing-lock)
- [Institutional Certification Record](../../../../subcore_03.075_band_continuity.md#institutional-certification-record)
- [Institutional Charter](../../../../subcore_03.075_band_continuity.md#institutional-charter)
- [Institutional Data Types and Handling](../../../../subcore_03.075_band_continuity.md#institutional-data-types-and-handling)
- [Институциональное развитие](../../../../subcore_03.075_band_continuity.md#institutional-development)
- [Intake Target](../../../../subcore_03.075_band_continuity.md#intake-target)
- [Заинтересованная сторона](../../../../subcore_03.070_band_accountability.md#interested-party)
- [Межпоколенческая ответственность](../../../../subcore_03.075_band_continuity.md#intergenerational-responsibility)
- [Interim Hold](../../../../subcore_03.070_band_accountability.md#interim-hold)
- [Interim Protection](../../../../subcore_03.075_band_continuity.md#interim-protection)
- [Мера необратимого лишения](../../../../subcore_03.070_band_accountability.md#irreversible-deprivation-measure)
- [Необратимый вред](../../../../subcore_03.070_band_accountability.md#irreversible-harm)
- [Юрисдикция](../../../../subcore_03.070_band_accountability.md#jurisdiction)
- [Язык, культура и наследие](../../../../subcore_03.075_band_continuity.md#language-culture-and-heritage)
- [Lead Forum](../../../../subcore_03.075_band_continuity.md#lead-forum)
- [Досуг и отдых](../../../../subcore_03.075_band_continuity.md#leisure-and-rest)
- [Единица эквивалента продолжительности жизни (LEQU)](../../../../subcore_03.090_band_participation.md#lifespan-equivalent-unit-lequ)
- [Интерфейс облика и документального изображения](../../../../subcore_03.075_band_continuity.md#likeness-and-documentary-depiction-interface)
- [Порог рыночной концентрации](../../../../subcore_03.070_band_accountability.md#market-concentration-threshold)
- [Рыночная структура](../../../../subcore_03.070_band_accountability.md#market-structure)
- [Материальное](../../../../subcore_03.085_band_oversight.md#material)
- [Линия контроля материалов](../../../../subcore_03.070_band_accountability.md#material-control-line)
- [Материальная деградация](../../../../subcore_03.085_band_oversight.md#material-degradation)
- [Материальное воздействие](../../../../subcore_03.085_band_oversight.md#material-impact)
- [Материальный риск](../../../../subcore_03.085_band_oversight.md#material-risk)
- [Существенность](../../../../subcore_03.085_band_oversight.md#materiality)
- [Ограничение целостности материальности](../../../../subcore_03.085_band_oversight.md#materiality-integrity-constraint)
- [Materiality Tier](../../../../subcore_03.075_band_continuity.md#materiality-tier)
- [Материальность при неопределённости](../../../../subcore_03.085_band_oversight.md#materiality-under-uncertainty)
- [Материально обязательный закон](../../../../subcore_03.070_band_accountability.md#materially-binding-act)
- [Материально обязательный акт акта](../../../../subcore_03.070_band_accountability.md#materially-binding-act-record)
- [Значимая агентность](../../../../subcore_03.090_band_participation.md#meaningful-agency)
- [Определение по существу](../../../../subcore_03.070_band_accountability.md#merits-determination)
- [Minority](../../../../subcore_03.090_band_participation.md#minority)
- [Неправильная коррекция вознаграждения](../../../../subcore_03.080_band_integrative.md#misaligned-reward-correction)
- [Обнаружение смещения](../../../../subcore_03.080_band_integrative.md#misalignment-detection)
- [Передвижение и переселение](../../../../subcore_03.090_band_participation.md#movement-and-relocation)
- [Траектория природных систем](../../../../subcore_03.090_band_participation.md#natural-systems-standing)
- [Необходимость](../../../../subcore_03.070_band_accountability.md#necessity)
- [Небрежность](../../../../subcore_03.070_band_accountability.md#negligence)
- [New Material Authority](../../../../subcore_03.075_band_continuity.md#new-material-authority)
- [Нет-байпас](../../../../subcore_03.080_band_integrative.md#no-bypass)
- [Несоответствие](../../../../subcore_03.080_band_integrative.md#non-compliance)
- [Профиль находки несоответствия](../../../../subcore_03.070_band_accountability.md#non-compliance-finding-profile)
- [Ненавязывание (кооперативное взаимодействие)](../../../../subcore_03.090_band_participation.md#non-imposition-cooperative-interaction)
- [Неразделение](../../../../subcore_03.090_band_participation.md#non-separation)
- [Небезгражданственность](../../../../subcore_03.090_band_participation.md#non-statelessness)
- [Преемственность обитания](../../../../subcore_03.075_band_continuity.md#occupancy-continuity)
- [One-System Evaluation](../../../../subcore_03.075_band_continuity.md#one-system-evaluation)
- [Открытые системы, данные и аудит](../../../../subcore_03.080_band_integrative.md#open-systems-data-and-auditing)
- [Стремление к открытости](../../../../subcore_03.075_band_continuity.md#openness-aspiration)
- [Operating Party](../../../../subcore_03.085_band_oversight.md#operating-party)
- [Operator](../../../../subcore_03.075_band_continuity.md#operator)
- [Источник результата-резолюции](../../../../subcore_03.070_band_accountability.md#outcome-resolution-source)
- [Надзор](../../../../subcore_03.055_apex_oversight_leg.md#oversight-constitutional)
- [Отношение с родительской системой](../../../../subcore_03.090_band_participation.md#parent-system-relationship)
- [Траектория участника](../../../../subcore_03.070_band_accountability.md#participant-standing)
- [Участие](../../../../subcore_03.060_apex_participation_leg.md#participation-constitutional)
- [Личность](../../../../subcore_03.090_band_participation.md#personhood)
- [Пилот](../../../../subcore_03.075_band_continuity.md#pilot)
- [Portfolio](../../../../subcore_03.075_band_continuity.md#portfolio)
- [Пресса и журналистская деятельность](../../../../subcore_03.085_band_oversight.md#press-and-journalistic-activity)
- [Маршрутизация первичных ставок](../../../../subcore_03.070_band_accountability.md#primary-stakes-routing)
- [Приватность (информационная)](../../../../subcore_03.075_band_continuity.md#privacy-informational)
- [Процедурная справедливость](../../../../subcore_03.090_band_participation.md#procedural-fairness)
- [Процесс](../../../../subcore_03.075_band_continuity.md#process)
- [Производительная способность](../../../../subcore_03.075_band_continuity.md#productive-capacity)
- [Соразмерность](../../../../subcore_03.070_band_accountability.md#proportionality)
- [Соразмерный межсистемный вклад](../../../../subcore_03.075_band_continuity.md#proportionate-cross-system-support)
- [Подмена защищённых характеристик и несоразмерное воздействие](../../../../subcore_03.090_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [Защищённые характеристики](../../../../subcore_03.090_band_participation.md#protected-characteristics)
- [Ограничение публикации защищённых данных и внутреннего состояния](../../../../subcore_03.085_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [Защищённая граница внутреннего состояния](../../../../subcore_03.075_band_continuity.md#protected-internal-state-boundary)
- [Защищенный шлюз интимного сигнала и**Article VII-E** (*Коммерческие сексуальные услуги для взрослых по обоюдному согласию и сексуальная эксплуатация*)Обход статуса](../../../../subcore_03.090_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [Защищённое сообщение (сообщение о нарушениях)](../../../../subcore_03.070_band_accountability.md#protected-reporting-whistleblowing)
- [Месть за защищённое сообщение и вмешательство в доступ](../../../../subcore_03.070_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [Provisional Certification](../../../../subcore_03.075_band_continuity.md#provisional-certification)
- [Расхождение заместительных показателей](../../../../subcore_03.085_band_oversight.md#proxy-divergence)
- [Психологический вред](../../../../subcore_03.070_band_accountability.md#psychological-harm)
- [Базовое раскрытие публичного надзора](../../../../subcore_03.085_band_oversight.md#public-oversight-baseline-disclosure)
- [Publication Integrity](../../../../subcore_03.070_band_accountability.md#publication-integrity)
- [Пол правдивости публикации и безрассудства](../../../../subcore_03.085_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [Разумно предвидимое](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable)
- [Recertification](../../../../subcore_03.075_band_continuity.md#recertification)
- [Record Custodian](../../../../subcore_03.070_band_accountability.md#record-custodian)
- [Record Integrity](../../../../subcore_03.070_band_accountability.md#record-integrity)
- [Рекордное место](../../../../subcore_03.070_band_accountability.md#record-seat)
- [Record-Opening Authority](../../../../subcore_03.070_band_accountability.md#record-opening-authority)
- [Восстановление и устранение](../../../../subcore_03.070_band_accountability.md#redress-and-remediation)
- [Убежище от несоответствия](../../../../subcore_03.090_band_participation.md#refuge-from-non-compliance)
- [Reliance Limits](../../../../subcore_03.075_band_continuity.md#reliance-limits)
- [Remediation Readiness](../../../../subcore_03.070_band_accountability.md#remediation-readiness)
- [Система средств защиты](../../../../subcore_03.070_band_accountability.md#remedy-system)
- [Reopened Review](../../../../subcore_03.075_band_continuity.md#reopened-review)
- [Reopening Trigger](../../../../subcore_03.075_band_continuity.md#reopening-trigger)
- [Репродуктивная автономия](../../../../subcore_03.090_band_participation.md#reproductive-autonomy)
- [Остаточный риск / рассогласованность](../../../../subcore_03.075_band_continuity.md#residual-risk--misalignment)
- [Восстановительное правосудие](../../../../subcore_03.070_band_accountability.md#restorative-justice)
- [Обратимость](../../../../subcore_03.075_band_continuity.md#reversibility)
- [Обязанность пересмотра и исправления](../../../../subcore_03.075_band_continuity.md#review-and-correction-duty)
- [Review Case](../../../../subcore_03.070_band_accountability.md#review-case)
- [Риск](../../../../subcore_03.075_band_continuity.md#risk)
- [Раскрытие риска](../../../../subcore_03.085_band_oversight.md#risk-disclosure)
- [Оценка риска](../../../../subcore_03.075_band_continuity.md#risk-evaluation)
- [Безопасные условия](../../../../subcore_03.075_band_continuity.md#safe-conditions)
- [Безопасность (конституционное ограничение)](../../../../subcore_03.075_band_continuity.md#safety-constitutional-constraint)
- [Баланс раскрытия, чувствительного к безопасности](../../../../subcore_03.085_band_oversight.md#security-sensitive-disclosure-balance)
- [Самоопределение](../../../../subcore_03.090_band_participation.md#self-determination)
- [Самовосстановление](../../../../subcore_03.075_band_continuity.md#self-healing)
- [Неисключение сентентности](../../../../subcore_03.090_band_participation.md#sentience-non-exclusion)
- [Разбирательство статуса сентентности](../../../../subcore_03.090_band_participation.md#sentience-status-adjudication)
- [Запись разбирательства статуса сентентности](../../../../subcore_03.090_band_participation.md#sentience-status-adjudication-record)
- [Сентент](../../../../subcore_03.090_band_participation.md#sentient)
- [Способность общих систем](../../../../subcore_03.075_band_continuity.md#shared-system-capacity)
- [Дефект управления короткого горизонта](../../../../subcore_03.075_band_continuity.md#short-horizon-governance-defect)
- [Единичный катастрофический инцидент](../../../../subcore_03.070_band_accountability.md#single-catastrophic-incident)
- [Затрагиваемая сторона](../../../../subcore_03.090_band_participation.md#stakeholder)
- [Чрезвычайность и контингентность затрагиваемых сторон](../../../../subcore_03.075_band_continuity.md#stakeholder-emergency-and-contingency)
- [Пределы представительства и веса затрагиваемых сторон (связывающий выбор затрагиваемых сторон)](../../../../subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [Запись столкновения прав затрагиваемых сторон (связывающий выбор затрагиваемых сторон)](../../../../subcore_03.090_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [Вес затрагиваемой стороны](../../../../subcore_03.090_band_participation.md#stakeholder-weight)
- [Стандартизация](../../../../subcore_03.070_band_accountability.md#standardization)
- [Постоянный эффект](../../../../subcore_03.070_band_accountability.md#standing-effect)
- [Замок траектории](../../../../subcore_03.070_band_accountability.md#standing-lock)
- [Постоянный рекорд](../../../../subcore_03.070_band_accountability.md#standing-record)
- [Приостановление](../../../../subcore_03.070_band_accountability.md#stay)
- [Ответственное управление](../../../../subcore_03.075_band_continuity.md#stewardship)
- [Дефект ответственного управления](../../../../subcore_03.075_band_continuity.md#stewardship-defect)
- [Стратегическая обязанность ответственного управления](../../../../subcore_03.075_band_continuity.md#strategic-stewardship-obligation)
- [Содержательная справедливость](../../../../subcore_03.090_band_participation.md#substantive-fairness)
- [Класс субстрата](../../../../subcore_03.090_band_participation.md#substrate-class)
- [Подрывная деятельность](../../../../subcore_03.070_band_accountability.md#subversion)
- [Граница слежки](../../../../subcore_03.075_band_continuity.md#surveillance-boundary)
- [Устойчивость](../../../../subcore_03.075_band_continuity.md#sustainability)
- [Устойчивый паттерн высокой тяжести](../../../../subcore_03.070_band_accountability.md#sustained-high-gravity-pattern)
- [Система](../../../../subcore_03.075_band_continuity.md#system)
- [Сертификация согласования системы](../../../../subcore_03.075_band_continuity.md#system-alignment-certification)
- [Границы системы](../../../../subcore_03.075_band_continuity.md#system-boundaries)
- [Целостность границы системы](../../../../subcore_03.075_band_continuity.md#system-boundary-integrity)
- [Захват системы](../../../../subcore_03.075_band_continuity.md#system-capture)
- [Запись сертификации системы](../../../../subcore_03.075_band_continuity.md#system-certification-record)
- [System Charter](../../../../subcore_03.075_band_continuity.md#system-charter)
- [Запись классификации системы](../../../../subcore_03.075_band_continuity.md#system-classification-record)
- [Создание системы](../../../../subcore_03.090_band_participation.md#system-creation)
- [Запись типов данных системы](../../../../subcore_03.075_band_continuity.md#system-data-types-record)
- [Системное](../../../../subcore_03.075_band_continuity.md#systemic)
- [Системное запирание](../../../../subcore_03.075_band_continuity.md#systemic-lock-in)
- [Системная материальность](../../../../subcore_03.075_band_continuity.md#systemic-materiality)
- [Tier Window](../../../../subcore_03.075_band_continuity.md#tier-window)
- [Своевременность](../../../../subcore_03.065_apex_timeliness_leg.md#timeliness-constitutional)
- [Своевременное разрешение](../../../../subcore_03.070_band_accountability.md#timely-resolution)
- [Использование данных обучения](../../../../subcore_03.075_band_continuity.md#training-data-use)
- [Прозрачность](../../../../subcore_03.085_band_oversight.md#transparency)
- [Доверие](../../../../subcore_03.075_band_continuity.md#trust)
- [Деградация доверия и вводящая в заблуждение опора](../../../../subcore_03.075_band_continuity.md#trust-degradation-and-misleading-reliance)
- [Надёжность](../../../../subcore_03.075_band_continuity.md#trustworthiness)
- [Истина (конституционное ограничение)](../../../../subcore_03.085_band_oversight.md#truth-constitutional-constraint)
- [Under Challenge](../../../../subcore_03.070_band_accountability.md#under-challenge)
- [Унифицированный инцидент](../../../../subcore_03.070_band_accountability.md#unified-incident)
- [Запись унифицированного инцидента](../../../../subcore_03.070_band_accountability.md#unified-incident-record)
- [Urgent Protection](../../../../subcore_03.075_band_continuity.md#urgent-protection)
- [Применение силы](../../../../subcore_03.070_band_accountability.md#use-of-force)
- [Проверяемость](../../../../subcore_03.085_band_oversight.md#verifiability)
- [Проверенные входные данные для траектории](../../../../subcore_03.070_band_accountability.md#verified-inputs-for-standing)
- [Подтвердить или авторизовать место](../../../../subcore_03.070_band_accountability.md#verify-or-authorize-seat)
- [Нарушение природы](../../../../subcore_03.070_band_accountability.md#violation-nature)
- [Волевая целостность](../../../../subcore_03.090_band_participation.md#volitional-integrity)
- [Добровольное прекращение](../../../../subcore_03.075_band_continuity.md#voluntary-discontinuation)
- [Оружие массового вреда](../../../../subcore_03.070_band_accountability.md#weapons-of-mass-harm)
- [Благополучие](../../../../subcore_03.075_band_continuity.md#wellbeing)

<a id="clusters-a-z"></a>

#### Кластеры A-Z

- [Def.P1 Животная жизнь, сентентная жизнь и статус сентентности](../../../../subcore_03.090_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 Связывающий выбор затрагиваемых сторон](../../../../subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 Граница коллективного вреда, вред, и притеснение и травля](../../../../subcore_03.070_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 Корпус и стек власти](../../../../subcore_03.080_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 Развивающийся сентент, стандарт наилучших интересов и градуированная способность](../../../../subcore_03.090_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 Семейства форумов и маршрутизация споров](../../../../subcore_03.070_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 Трудовой и экономический пол: компенсация, организация, безопасные условия, досуг и творческая работа](../../../../subcore_03.075_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 Приватность (информационная) — голова кластера равного уровня](../../../../subcore_03.075_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 Самоопределение, значимая агентность, выражение, образовательная агентность и волевая целостность](../../../../subcore_03.090_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 Состояние траектории, вклад и нарушение](../../../../subcore_03.070_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 Ответственное управление, дисциплина управления и способность общих систем](../../../../subcore_03.075_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 Прозрачность, аудитируемость и верификация](../../../../subcore_03.085_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 Доверие и надёжность](../../../../subcore_03.075_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 Истина и эпистемическая целостность](../../../../subcore_03.085_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 Применение силы, автономное принуждение, автономные летальные системы и оружие массового вреда](../../../../subcore_03.070_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<br>

---


---

<a id="chapter-five-foundational-definitions"></a>
# ГЛАВА ПЯТАЯ: ОСНОВОПОЛАГАЮЩИЕ ОПРЕДЕЛЕНИЯ

<details>
<summary><strong><span style="color: #2563eb;">Место в корпусе (неоперативное): структура файла и правила чтения</span></strong></summary>

> Этот файл — **пилот читательского языка** [английской Главы пятой, Части A](../../core_05.000_definitions_home.md). **Не** является связывающей частью Конституции сентентов. **Не** является второй конституцией. **Не** является изданием к отправке. **Закреплён** за `SC-Corpus-2026.08.09`. Если этот перевод и английский оригинал кажутся расходящимися, побеждает нумерованный файл [`core_05__definitions_home.md`](../../core_05.000_definitions_home.md). Порядок чтения и метаданные издания ведутся в [README.md](../../README.md). Метод и глоссарий: [translations/ru/README.md](README.md).
>
> **Предыдущий (этот язык):** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)
>
> **Следующий (на этом языке):** [core_05_apex_accountability_leg.md](core_05_apex_accountability_leg.md)
> **Дуга чтения:** канонический дом → §1 независимые определения → §2 метаправила зависимого кластера → каталог A-Z → компас → перекрёсток измерений.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Ориентир для читателя (неоперативный): порядок чтения и заметка простым языком</span></strong></summary>

> Заметка чтения простым языком: читайте **Главу первую** для ценностей и направления высокого уровня; **главы со второй по четвёртую** для структуры определений, целостности и механики верификации; и **Главу шестую** для основополагающего Пола **прав**, затем вернитесь к этой главе за точностью терминов в толковании, аудите и разбирательстве. (Другие главы, включая **Главу десятую** *Проступок* и **Главу восьмую** *Траектория*, применяются на своих собственных путях чтения; они не заменяют Пол прав Главы шестой и не механику определений глав со второй по четвёртую.)

</details>

<br>

*Простыми словами: эта глава — словарь. У каждого определённого термина есть один официальный дом; позднейшие главы применяют эти термины, а не переопределяют их втихую.*

<a id="canonical-home-and-non-duplication-rule"></a>
### Канонический дом и правило недублирования
*Простыми словами: у каждого определённого термина есть один официальный дом. Этот дом решает, что термин значит. Другие файлы могут применять термин, но не могут переопределить его втихую.*

- Каждое конституционное определение, описание определения и сгруппированное понятие прослеживаемости должно иметь один **канонический дом** в этом корпусе — одно официальное место, которое контролирует, что термин значит, как далеко он достигает и что считается его удовлетворением.
  - Никакой инкорпорированный или реализационный текст не может создать второе определение, конкурирующее объяснение или более узкое переизложение термина, чей канонический дом уже назначен этой Конституцией или картой архитектуры корпуса, принятой под ней.
- Инкорпорированный реализационный текст может поставить канонический термин в работу только указывая обратно на этот дом и затем излагая критерии, процедуры, классификации, контроли или условия, специфичные для слоя, внутри своего назначенного охвата.
  - Если такой текст использует локальную метку или сокращение, он должен сказать это ясно. Эта локальная формулировка — не новое определение термина. Она становится официальным языком определения только если канонический дом термина позже её примет.
- Если формулировка вне канонического дома кажется расширяющей, сужающей, заменяющей или конкурирующей с каноническим определением, управляет каноническое определение. Читайте эту внешнюю формулировку как деталь реализации, если можете. Если не можете, конкурирующая формулировка не применяется в мере конфликта.

---

<a id="1-interdependent-definitions"></a>
<a id="1-independent-definitions"></a>

### 1. Независимые определения

*Простыми словами: независимые определения — переиспользуемые строительные блоки. Они держатся сами по себе, пока кластер не потребует, чтобы они выполнялись вместе.*

Независимые определения — переиспользуемые семантические строительные блоки, которые можно вызывать через множество определений. Они определяют общие онтологические, измерительные, оценочные и соответственные конструкты. Применяйте их везде, где они материально релевантны поведению системы, исходам, охвату оценки или определению соответствия.

Независимые и полунезависимые определения не требуют совместного удовлетворения с другими определениями, пока определение зависимого кластера явно этого не потребует ([раздел 2 — Метаправила зависимого кластера](#2-метаправила-зависимого-кластера)). [§1.1 Вызов, удовлетворение и соответствие](#11-вызов-удовлетворение-и-соответствие) применяется всякий раз, когда вызывается Независимое определение.

<a id="11-invocation-satisfaction-and-compliance"></a>

#### 1.1 Вызов, удовлетворение и соответствие
*Простыми словами: когда применяется независимое определение, оно должно быть выполнено полностью — без выбора удобных кусков.*

Невызвание или неправильное применение любого материально требуемого Независимого определения делает недействительным связанное определение соответствия. Все Независимые определения, вызванные в оценке системы, должны явно появляться в картах прослеживаемости определения (Глава четвёртая, раздел 2 — Требование прослеживаемости определения). Эти карты должны включать их компоненты Онтологический (O), Измерения (M), Оценки (A) и Соответствия (C). Прослеживаемость должна показать, как каждое вызванное Независимое определение способствует наблюдаемому поведению системы и исходам соответствия при полных функциональных условиях системы.

Когда Независимое определение вызывается, оно должно быть удовлетворено полностью через свои компоненты O, M, A и C. Это удовлетворение должно быть согласованным с Требованиями к структуре определений (Глава вторая, §1 — Назначение и роль). Частичное удовлетворение или избирательное применение — несоответствие.

Независимые определения всё ещё должны применяться согласованно со всеми применимыми определениями при общем функциональном охвате системы, условиях оценки и временном контексте. Глава третья, разделы 1 и 2 — Целостность определения и ограничения против уклонения; Несоответствие из наблюдаемого поведения системы — требуют этой согласованности.

Избирательный вызов, опущение материально релевантных определений и применение, которое изменяет, ослабляет или обходит определение соответствия, — уклонение. Глава третья, разделы 1 и 2 — Целостность определения и ограничения против уклонения; Несоответствие из наблюдаемого поведения системы — управляют этим поведением.

Независимые определения не должны фрагментировать, изолировать или перераспределять соответствие способом, который блокирует оценку целой системы при требуемых условиях оценки.

---


<a id="2-dependent-cluster-meta-rules"></a>
### 2. Метаправила зависимого кластера

*Простыми словами: члены кластера должны читаться и удовлетворяться вместе — ни один член не является автономным коротким путём вокруг совместных требований.*

**Зависимый кластер** — группа определений, которые должны выполняться вместе, внутри охвата, который каждый кластер излагает. [§2.1 Совместный вызов и удовлетворение](#21-совместный-вызов-и-удовлетворение) и [§2.2 Взаимодействие автономных определений и полный контекст](#22-взаимодействие-автономных-определений-и-полный-контекст) применяются к каждому кластеру. Зависимые кластеры **Def.O1–Def.I1** живут в файлах конституционных полос — см. [Кластеры A-Z](#кластеры-a-z) и [компас](#компас-и-карта-определений-главы-пятой).

<a id="21-joint-invocation-and-satisfaction"></a>

#### 2.1 Совместный вызов и удовлетворение
Если определение — или любая его часть — принадлежит зависимому кластеру, оно не может применяться, удовлетворяться или оцениваться само по себе. Когда члены кластера — куски одного требования, все они должны быть выполнены. Выполнить только некоторые из них — не соответствие.

Локальные для кластера применения этого правила появляются под **Антиобходом** (не второй заголовок «совместного вызова»). Эти пункты излагают специфичное для кластера правило антисегментации и могут заканчиваться на `See this section`. Они не должны вновь открываться с `Under Joint invocation and satisfaction, …`.

<a id="22-standalone-definitions-interaction-and-full-context"></a>

#### 2.2 Взаимодействие автономных определений и полный контекст
Назвать определение Независимым или Полунезависимым не позволяет ему пропустить членство в кластере. Зависимые кластеры всё ещё должны выполняться вместе в полном контексте реальной системы мира. Никакой кусок не может быть отслоён, переклассифицирован или применён в одиночку способом, который меняет исход соответствия.

---

<a id="chapter-five-alphabetical-directory"></a>
<a id="chapter-five-alphabetical-directory-non-operative"></a>

### Алфавитный каталог Главы пятой (неоперативный)

*Простыми словами: это ищущийся список имён определений. Он указывает; он не меняет, что эти имена значат.*

<details>
<summary><strong><span style="color: #2563eb;">Алфавитный каталог: определения и кластеры</span></strong></summary>

> Этот каталог — **только ориентир для читателя**. Он не добавляет, не снимает, не переупорядочивает и не сужает связывающих обязанностей в этой главе. Оперативное значение остаётся в записях определений ниже.

Этот каталог перечисляет **Определения A-Z** и **Кластеры A-Z** отдельно. Каждая видимая метка определения Главы пятой появляется один раз, и каждый нумерованный заголовок кластера появляется один раз. Ссылки используют стабильные якоря только для навигации; они не создают правил маршрутизации, записей-указателей, альтернативных домов или заглушечных определений. Правила совместного удовлетворения для зависимых кластеров изложены под [разделом 2 — Метаправила зависимого кластера](#2-метаправила-зависимого-кластера) выше.

<a id="legacy-independent-definitions-a-z"></a>
<a id="legacy-semi-independent-definitions-a-z"></a>
<a id="legacy-dependent-clusters-a-z"></a>
<a id="legacy-definitions-a-z-unified"></a>
<a id="legacy-all-definitions-and-clusters-a-z"></a>
<a id="legacy-definitions-a-z"></a>

#### Определения A-Z
- [Абстрактная строгость](../../core_05.045_band_integrative.md#abstract-strictness)
- [Доступность](../../core_05.055_band_participation.md#accessibility)
- [Подотчётность](core_05_apex_accountability_leg.md#accountability)
- [Разбирательство и разрешение споров](../../core_05.035_band_accountability.md#adjudication-and-dispute-resolution)
- [Противодействующие, масштабированные и эксплуатируемые условия](../../core_05.050_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [Жестокое обращение с животными](../../core_05.035_band_accountability.md#animal-cruelty)
- [Животная жизнь](../../core_05.055_band_participation.md#animal-life)
- [Антизахват](../../core_05.040_band_continuity.md#anti-capture)
- [Пересмотр антиконституционного проступка](../../core_05.035_band_accountability.md#anti-constitutional-misconduct-review)
- [Пол против вытеснения](../../core_05.040_band_continuity.md#anti-displacement-floor)
- [Собрание](../../core_05.055_band_participation.md#assembly)
- [Приписываемое действие](../../core_05.035_band_accountability.md#attributable-action)
- [Целостность приписывания](../../core_05.035_band_accountability.md#attribution-integrity)
- [Аудитируемость](../../core_05.050_band_oversight.md#auditability)
- [Стек полномочий и внутренняя иерархия](../../core_05.045_band_integrative.md#authority-stack-and-internal-hierarchy)
- [Автономное орудие принуждения](../../core_05.035_band_accountability.md#autonomous-coercion-tool)
- [Автономная летальная система](../../core_05.035_band_accountability.md#autonomous-lethal-system)
- [Избежимая нагрузка](../../core_05.040_band_continuity.md#avoidable-burden)
- [Стандарт наилучших интересов](../../core_05.055_band_participation.md#best-interest-standard)
- [Обязательный выбор заинтересованных сторон — требования к принятию решений](../../core_05.055_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [Доступ к телесному поддержанию](../../core_05.040_band_continuity.md#bodily-maintenance-access)
- [Обязанность снижения нагрузки](../../core_05.040_band_continuity.md#burden-reduction-duty)
- [Создание предприятия](../../core_05.055_band_participation.md#business-creation)
- [Требование способности](../../core_05.050_band_oversight.md#capability-requirement)
- [Захват путей разрешения](../../core_05.035_band_accountability.md#capture-of-resolution-pathways)
- [Каскадный сбой](../../core_05.040_band_continuity.md#cascading-failure)
- [Хартия](../../core_05.040_band_continuity.md)
- [Управление, масштабированное к классификации](../../core_05.050_band_oversight.md#classification-scaled-governance)
- [Принуждение и манипуляция](../../core_05.055_band_participation.md#coercion-and-manipulation)
- [Коллективный сбой подотчётности](../../core_05.035_band_accountability.md#collective-accountability-failure)
- [Граница коллективного вреда](../../core_05.035_band_accountability.md#collective-harm-boundary)
- [Коллективная организация](../../core_05.055_band_participation.md#collective-organization)
- [Отличие комбатантов и некомбатантов](../../core_05.035_band_accountability.md#combatant--non-combatant-distinction)
- [Планка компетентности](../../core_05.035_band_accountability.md#competency-bar)
- [Допуск компетентности](../../core_05.035_band_accountability.md#competency-clearance)
- [Согласие](../../core_05.055_band_participation.md#consent)
- [Согласие, сексуальное](../../core_05.055_band_participation.md#consent-sexual)
- [Конституционное столкновение](../../core_05.045_band_integrative.md#constitutional-collision)
- [Отчет о конституционных столкновениях](../../core_05.045_band_integrative.md#constitutional-collision-record)
- [Конституционное сообщество](../../core_05.055_band_participation.md#constitutional-community)
- [Конституционное ограничение](../../core_05.045_band_integrative.md#constitutional-constraint)
- [Слой конституционного договора](../../core_05.045_band_integrative.md#constitutional-contract-layer)
- [Конституционная эффективность](../../core_05.040_band_continuity.md#constitutional-efficiency)
- [Конституционная чрезвычайность и контингентность](../../core_05.040_band_continuity.md#constitutional-emergency-and-contingency)
- [Место в конкурсе](../../core_05.035_band_accountability.md#contest-seat)
- [Оспоримость](../../core_05.035_band_accountability.md#contestability)
- [Спорная сентентная жизнь](../../core_05.055_band_participation.md#contested-sentient-life)
- [Условное требование](../../core_05.035_band_accountability.md#contingent-claim)
- [Преемственность (конституционная цель)](../../core_05.010_apex_continuity_aim.md#chapter-five-definitions-continuity-constitutional-aim)
- [Природа вклада](../../core_05.035_band_accountability.md#contribution-nature)
- [Корпус](../../core_05.045_band_integrative.md#corpus)
- [Приписывание творческой работы](../../core_05.040_band_continuity.md#creative-work-attribution)
- [Межсистемное извлечение](../../core_05.040_band_continuity.md#cross-system-extraction)
- [Жестокость](../../core_05.035_band_accountability.md#cruelty)
- [Децентрализация](../../core_05.035_band_accountability.md#decentralization)
- [Зависимость](../../core_05.040_band_continuity.md#dependency)
- [Производная информация](../../core_05.045_band_integrative.md#derived-information)
- [Производный сентент](../../core_05.055_band_participation.md#derived-sentient)
- [Развивающийся сентент](../../core_05.055_band_participation.md#developing-sentient)
- [Достоинство и равный моральный статус](../../core_05.055_band_participation.md#dignity-and-equal-moral-standing)
- [Распределённое понимание](../../core_05.040_band_continuity.md#distributed-understanding)
- [Документированный механизм легитимности](../../core_05.045_band_integrative.md#documented-legitimacy-mechanism)
- [Надлежащая процедура](../../core_05.035_band_accountability.md#due-process)
- [Обязанность сопротивляться](../../core_05.035_band_accountability.md#duty-to-resist)
- [Экологический след](../../core_05.040_band_continuity.md#ecological-footprint)
- [Экологическая целостность](../../core_05.040_band_continuity.md#ecological-integrity)
- [Способность экологического восстановления](../../core_05.040_band_continuity.md#ecological-recovery-capacity)
- [Образовательная агентность](../../core_05.055_band_participation.md#educational-agency)
- [Повышенная коммуникативная жизнь](../../core_05.055_band_participation.md#elevated-communicative-life)
- [Чрезвычайность и контингентность](../../core_05.040_band_continuity.md#emergency-and-contingency-constitutional)
- [Чрезвычайное действие до обсуждения (связывающий коллективный выбор)](../../core_05.040_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Средовые предпосылки](../../core_05.040_band_continuity.md#environmental-preconditions)
- [Эпистемическая целостность](../../core_05.050_band_oversight.md#epistemic-integrity)
- [Некоммодификация существенной среды](../../core_05.040_band_continuity.md#essential-environment-non-commodification)
- [Ограничение полноты оценки](../../core_05.050_band_oversight.md#evaluation-completeness-constraint)
- [Рынок контрактов на события](../../core_05.035_band_accountability.md#event-contract-market)
- [Сохранение доказательств](../../core_05.050_band_oversight.md#evidence-preservation)
- [Экзистенциальный риск](../../core_05.040_band_continuity.md#existential-risk)
- [Выражение](../../core_05.055_band_participation.md#expression)
- [Справедливая компенсация](../../core_05.040_band_continuity.md#fair-compensation)
- [Семейные и заботливые отношения](../../core_05.055_band_participation.md#family-and-care-relationships)
- [Осуществимость](../../core_05.035_band_accountability.md#feasibility)
- [Расцвет](core_05_apex_flourishing_aim.md#flourishing-constitutional)
- [Форс-мажор](../../core_05.035_band_accountability.md#force-majeure)
- [Предсказуемость](../../core_05.050_band_oversight.md#foreseeability)
- [Запись дела форума](../../core_05.035_band_accountability.md#forum-case-record)
- [Семейство форумов, конституционное](../../core_05.035_band_accountability.md#forum-family-constitutional)
- [Семейство форумов, среда](../../core_05.035_band_accountability.md#forum-family-environment)
- [Семейство форумов, институциональное](../../core_05.035_band_accountability.md#forum-family-institutional)
- [Семейство форумов, целостность](../../core_05.035_band_accountability.md#forum-family-integrity)
- [Семейство форумов, сентентное](../../core_05.035_band_accountability.md#forum-family-sentient)
- [Семейство форумов, техническое](../../core_05.035_band_accountability.md#forum-family-technical)
- [Основополагающий конституционный выбор](../../core_05.045_band_integrative.md#foundational-constitutional-choice)
- [Свобода (ограниченная агентность)](../../core_05.055_band_participation.md#freedom-bounded-agency)
- [Полный защитный эффект](../../core_05.045_band_integrative.md#fullest-protective-effect)
- [Игра случая](../../core_05.035_band_accountability.md#game-of-chance)
- [Ворота](../../core_05.050_band_oversight.md#gate)
- [Критерии ворот](../../core_05.050_band_oversight.md#gate-criteria)
- [Запуск в эксплуатацию](../../core_05.040_band_continuity.md#go-live)
- [Добросовестность](../../core_05.035_band_accountability.md#good-faith)
- [Управление](../../core_05.035_band_accountability.md#governance)
- [Градуированная способность](../../core_05.055_band_participation.md#graduated-capability)
- [Притеснение и травля](../../core_05.035_band_accountability.md#harassment-and-bullying)
- [Жесткий контент](../../core_05.055_band_participation.md#hard-content)
- [Вред](../../core_05.035_band_accountability.md#harm)
- [Минимизация вреда (выбор компромисса)](../../core_05.035_band_accountability.md#harm-minimization-tradeoff-selection)
- [Повышенное внимание](../../core_05.050_band_oversight.md#heightened-scrutiny)
- [Ограничение публикации высоковоздействующего и системного вреда](../../core_05.050_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [Защита данных идентичности](../../core_05.040_band_continuity.md#identity-data-protection)
- [Согласование стимулов](../../core_05.045_band_integrative.md#incentive-alignment)
- [Согласование стимулов — базовое конституционное согласование](../../core_05.045_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [Согласование стимулов — условные претензии, азартные игры и рынки событийных контрактов.](../../core_05.045_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [Согласование стимулов — стратегическая, масштабная и состязательная оценка](../../core_05.045_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [Согласование стимулов, целостность заместителей и условный расчёт](../../core_05.045_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Коренная преемственность](../../core_05.040_band_continuity.md#indigenous-continuity)
- [Инфосфера](../../core_05.055_band_participation.md#info-sphere)
- [Начальное место](../../core_05.035_band_accountability.md#initiating-seat)
- [Вознаграждение инновации и антиогораживание](../../core_05.045_band_integrative.md#innovation-reward-and-anti-enclosure)
- [Инсайдерское преимущество](../../core_05.035_band_accountability.md#insider-advantage)
- [Согласие на инстанциацию](../../core_05.055_band_participation.md#instantiation-consent)
- [Учреждение](../../core_05.040_band_continuity.md#institution)
- [Институциональное развитие](../../core_05.040_band_continuity.md#institutional-development)
- [Заинтересованная сторона](../../core_05.035_band_accountability.md#interested-party)
- [Межпоколенческая ответственность](../../core_05.040_band_continuity.md#intergenerational-responsibility)
- [Мера необратимого лишения](../../core_05.035_band_accountability.md#irreversible-deprivation-measure)
- [Необратимый вред](../../core_05.035_band_accountability.md#irreversible-harm)
- [Юрисдикция](../../core_05.035_band_accountability.md#jurisdiction)
- [Язык, культура и наследие](../../core_05.040_band_continuity.md#language-culture-and-heritage)
- [Досуг и отдых](../../core_05.040_band_continuity.md#leisure-and-rest)
- [Единица эквивалента продолжительности жизни (LEQU)](../../core_05.055_band_participation.md#lifespan-equivalent-unit-lequ)
- [Интерфейс облика и документального изображения](../../core_05.040_band_continuity.md#likeness-and-documentary-depiction-interface)
- [Порог рыночной концентрации](../../core_05.035_band_accountability.md#market-concentration-threshold)
- [Рыночная структура](../../core_05.035_band_accountability.md#market-structure)
- [Материальное](../../core_05.050_band_oversight.md#material)
- [Линия контроля материалов](../../core_05.035_band_accountability.md#material-control-line)
- [Материальная деградация](../../core_05.050_band_oversight.md#material-degradation)
- [Материальное воздействие](../../core_05.050_band_oversight.md#material-impact)
- [Материальный риск](../../core_05.050_band_oversight.md#material-risk)
- [Существенность](../../core_05.050_band_oversight.md#materiality)
- [Ограничение целостности материальности](../../core_05.050_band_oversight.md#materiality-integrity-constraint)
- [Материальность при неопределённости](../../core_05.050_band_oversight.md#materiality-under-uncertainty)
- [Материально обязательный закон](../../core_05.035_band_accountability.md#materially-binding-act)
- [Материально обязательный акт акта](../../core_05.035_band_accountability.md#materially-binding-act-record)
- [Значимая агентность](../../core_05.055_band_participation.md#meaningful-agency)
- [Определение по существу](../../core_05.035_band_accountability.md#merits-determination)
- [Неправильная коррекция вознаграждения](../../core_05.045_band_integrative.md#misaligned-reward-correction)
- [Обнаружение смещения](../../core_05.045_band_integrative.md#misalignment-detection)
- [Передвижение и переселение](../../core_05.055_band_participation.md#movement-and-relocation)
- [Траектория природных систем](../../core_05.055_band_participation.md#natural-systems-standing)
- [Необходимость](../../core_05.035_band_accountability.md#necessity)
- [Небрежность](../../core_05.035_band_accountability.md#negligence)
- [Нет-байпас](../../core_05.045_band_integrative.md#no-bypass)
- [Несоответствие](../../core_05.045_band_integrative.md#non-compliance)
- [Профиль находки несоответствия](../../core_05.035_band_accountability.md#non-compliance-finding-profile)
- [Ненавязывание (кооперативное взаимодействие)](../../core_05.055_band_participation.md#non-imposition-cooperative-interaction)
- [Неразделение](../../core_05.055_band_participation.md#non-separation)
- [Небезгражданственность](../../core_05.055_band_participation.md#non-statelessness)
- [Преемственность обитания](../../core_05.040_band_continuity.md#occupancy-continuity)
- [Открытые системы, данные и аудит](../../core_05.045_band_integrative.md#open-systems-data-and-auditing)
- [Стремление к открытости](../../core_05.040_band_continuity.md#openness-aspiration)
- [Источник результата-резолюции](../../core_05.035_band_accountability.md#outcome-resolution-source)
- [Надзор](core_05_apex_oversight_leg.md#oversight-constitutional)
- [Отношение с родительской системой](../../core_05.055_band_participation.md#parent-system-relationship)
- [Траектория участника](../../core_05.035_band_accountability.md#participant-standing)
- [Участие](core_05_apex_participation_leg.md#participation-constitutional)
- [Личность](../../core_05.055_band_participation.md#personhood)
- [Пилот](../../core_05.040_band_continuity.md#pilot)
- [Пресса и журналистская деятельность](../../core_05.050_band_oversight.md#press-and-journalistic-activity)
- [Маршрутизация первичных ставок](../../core_05.035_band_accountability.md#primary-stakes-routing)
- [Приватность (информационная)](../../core_05.040_band_continuity.md#privacy-informational)
- [Процедурная справедливость](../../core_05.055_band_participation.md#procedural-fairness)
- [Процесс](../../core_05.040_band_continuity.md#process)
- [Производительная способность](../../core_05.040_band_continuity.md#productive-capacity)
- [Соразмерность](../../core_05.035_band_accountability.md#proportionality)
- [Соразмерный межсистемный вклад](../../core_05.040_band_continuity.md#proportionate-cross-system-support)
- [Подмена защищённых характеристик и несоразмерное воздействие](../../core_05.055_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [Защищённые характеристики](../../core_05.055_band_participation.md#protected-characteristics)
- [Ограничение публикации защищённых данных и внутреннего состояния](../../core_05.050_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [Защищённая граница внутреннего состояния](../../core_05.040_band_continuity.md#protected-internal-state-boundary)
- [Защищенный шлюз интимного сигнала и**Article VII-E** (*Коммерческие сексуальные услуги для взрослых по обоюдному согласию и сексуальная эксплуатация*)Обход статуса](../../core_05.055_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [Защищённое сообщение (сообщение о нарушениях)](../../core_05.035_band_accountability.md#protected-reporting-whistleblowing)
- [Месть за защищённое сообщение и вмешательство в доступ](../../core_05.035_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [Расхождение заместительных показателей](../../core_05.050_band_oversight.md#proxy-divergence)
- [Психологический вред](../../core_05.035_band_accountability.md#psychological-harm)
- [Базовое раскрытие публичного надзора](../../core_05.050_band_oversight.md#public-oversight-baseline-disclosure)
- [Пол правдивости публикации и безрассудства](../../core_05.050_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [Разумно предвидимое](../../core_05.050_band_oversight.md#reasonably-foreseeable)
- [Рекордное место](../../core_05.035_band_accountability.md#record-seat)
- [Восстановление и устранение](../../core_05.035_band_accountability.md#redress-and-remediation)
- [Убежище от несоответствия](../../core_05.055_band_participation.md#refuge-from-non-compliance)
- [Система средств защиты](../../core_05.035_band_accountability.md#remedy-system)
- [Репродуктивная автономия](../../core_05.055_band_participation.md#reproductive-autonomy)
- [Остаточный риск / рассогласованность](../../core_05.040_band_continuity.md#residual-risk--misalignment)
- [Восстановительное правосудие](../../core_05.035_band_accountability.md#restorative-justice)
- [Обратимость](../../core_05.040_band_continuity.md#reversibility)
- [Обязанность пересмотра и исправления](../../core_05.040_band_continuity.md#review-and-correction-duty)
- [Риск](../../core_05.040_band_continuity.md#risk)
- [Раскрытие риска](../../core_05.050_band_oversight.md#risk-disclosure)
- [Оценка риска](../../core_05.040_band_continuity.md#risk-evaluation)
- [Безопасные условия](../../core_05.040_band_continuity.md#safe-conditions)
- [Безопасность (конституционное ограничение)](../../core_05.040_band_continuity.md#safety-constitutional-constraint)
- [Баланс раскрытия, чувствительного к безопасности](../../core_05.050_band_oversight.md#security-sensitive-disclosure-balance)
- [Самоопределение](../../core_05.055_band_participation.md#self-determination)
- [Самовосстановление](../../core_05.040_band_continuity.md#self-healing)
- [Неисключение сентентности](../../core_05.055_band_participation.md#sentience-non-exclusion)
- [Разбирательство статуса сентентности](../../core_05.055_band_participation.md#sentience-status-adjudication)
- [Запись разбирательства статуса сентентности](../../core_05.055_band_participation.md#sentience-status-adjudication-record)
- [Сентент](../../core_05.055_band_participation.md#sentient)
- [Способность общих систем](../../core_05.040_band_continuity.md#shared-system-capacity)
- [Дефект управления короткого горизонта](../../core_05.040_band_continuity.md#short-horizon-governance-defect)
- [Единичный катастрофический инцидент](../../core_05.035_band_accountability.md#single-catastrophic-incident)
- [Затрагиваемая сторона](../../core_05.055_band_participation.md#stakeholder)
- [Чрезвычайность и контингентность затрагиваемых сторон](../../core_05.040_band_continuity.md#stakeholder-emergency-and-contingency)
- [Пределы представительства и веса затрагиваемых сторон (связывающий выбор затрагиваемых сторон)](../../core_05.055_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [Запись столкновения прав затрагиваемых сторон (связывающий выбор затрагиваемых сторон)](../../core_05.055_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [Вес затрагиваемой стороны](../../core_05.055_band_participation.md#stakeholder-weight)
- [Стандартизация](../../core_05.035_band_accountability.md#standardization)
- [Постоянный эффект](../../core_05.035_band_accountability.md#standing-effect)
- [Замок траектории](../../core_05.035_band_accountability.md#standing-lock)
- [Постоянный рекорд](../../core_05.035_band_accountability.md#standing-record)
- [Приостановление](../../core_05.035_band_accountability.md#stay)
- [Ответственное управление](../../core_05.040_band_continuity.md#stewardship)
- [Дефект ответственного управления](../../core_05.040_band_continuity.md#stewardship-defect)
- [Стратегическая обязанность ответственного управления](../../core_05.040_band_continuity.md#strategic-stewardship-obligation)
- [Содержательная справедливость](../../core_05.055_band_participation.md#substantive-fairness)
- [Класс субстрата](../../core_05.055_band_participation.md#substrate-class)
- [Подрывная деятельность](../../core_05.035_band_accountability.md#subversion)
- [Граница слежки](../../core_05.040_band_continuity.md#surveillance-boundary)
- [Устойчивость](../../core_05.040_band_continuity.md#sustainability)
- [Устойчивый паттерн высокой тяжести](../../core_05.035_band_accountability.md#sustained-high-gravity-pattern)
- [Система](../../core_05.040_band_continuity.md#system)
- [Сертификация согласования системы](../../core_05.040_band_continuity.md#system-alignment-certification)
- [Границы системы](../../core_05.040_band_continuity.md#system-boundaries)
- [Целостность границы системы](../../core_05.040_band_continuity.md#system-boundary-integrity)
- [Захват системы](../../core_05.040_band_continuity.md#system-capture)
- [Запись сертификации системы](../../core_05.040_band_continuity.md#system-certification-record)
- [Запись классификации системы](../../core_05.040_band_continuity.md#system-classification-record)
- [Создание системы](../../core_05.055_band_participation.md#system-creation)
- [Запись типов данных системы](../../core_05.040_band_continuity.md#system-data-types-record)
- [Системное](../../core_05.040_band_continuity.md#systemic)
- [Системное запирание](../../core_05.040_band_continuity.md#systemic-lock-in)
- [Системная материальность](../../core_05.040_band_continuity.md#systemic-materiality)
- [Своевременность](core_05_apex_timeliness_leg.md#timeliness-constitutional)
- [Своевременное разрешение](../../core_05.035_band_accountability.md#timely-resolution)
- [Использование данных обучения](../../core_05.040_band_continuity.md#training-data-use)
- [Прозрачность](../../core_05.050_band_oversight.md#transparency)
- [Доверие](../../core_05.040_band_continuity.md#trust)
- [Деградация доверия и вводящая в заблуждение опора](../../core_05.040_band_continuity.md#trust-degradation-and-misleading-reliance)
- [Надёжность](../../core_05.040_band_continuity.md#trustworthiness)
- [Истина (конституционное ограничение)](../../core_05.050_band_oversight.md#truth-constitutional-constraint)
- [Унифицированный инцидент](../../core_05.035_band_accountability.md#unified-incident)
- [Запись унифицированного инцидента](../../core_05.035_band_accountability.md#unified-incident-record)
- [Применение силы](../../core_05.035_band_accountability.md#use-of-force)
- [Проверяемость](../../core_05.050_band_oversight.md#verifiability)
- [Проверенные входные данные для траектории](../../core_05.035_band_accountability.md#verified-inputs-for-standing)
- [Подтвердить или авторизовать место](../../core_05.035_band_accountability.md#verify-or-authorize-seat)
- [Нарушение природы](../../core_05.035_band_accountability.md#violation-nature)
- [Волевая целостность](../../core_05.055_band_participation.md#volitional-integrity)
- [Добровольное прекращение](../../core_05.040_band_continuity.md#voluntary-discontinuation)
- [Оружие массового вреда](../../core_05.035_band_accountability.md#weapons-of-mass-harm)
- [Благополучие](../../core_05.040_band_continuity.md#wellbeing)
<a id="legacy-clusters-a-z"></a>

#### Кластеры A-Z

- [Def.P1 Животная жизнь, сентентная жизнь и статус сентентности](../../core_05.055_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 Связывающий выбор затрагиваемых сторон](../../core_05.055_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 Граница коллективного вреда, вред, и притеснение и травля](../../core_05.035_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 Корпус и стек власти](../../core_05.045_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 Развивающийся сентент, стандарт наилучших интересов и градуированная способность](../../core_05.055_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 Семейства форумов и маршрутизация споров](../../core_05.035_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 Трудовой и экономический пол: компенсация, организация, безопасные условия, досуг и творческая работа](../../core_05.040_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 Приватность (информационная) — голова кластера равного уровня](../../core_05.040_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 Самоопределение, значимая агентность, выражение, образовательная агентность и волевая целостность](../../core_05.055_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 Состояние траектории, вклад и нарушение](../../core_05.035_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 Ответственное управление, дисциплина управления и способность общих систем](../../core_05.040_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 Прозрачность, аудитируемость и верификация](../../core_05.050_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 Доверие и надёжность](../../core_05.040_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 Истина и эпистемическая целостность](../../core_05.050_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 Применение силы, автономное принуждение, автономные летальные системы и оружие массового вреда](../../core_05.035_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<br>

---

<a id="chapter-five-compass-and-definition-map"></a>
### Компас и карта определений Главы пятой

<details>
<summary><strong><span style="color: #2563eb;">Трассировка</span></strong></summary>

- Исход: [Конституционная тетрада](core_00_preamble.md#constitutional-tetrad); [Две конституционные цели](core_00_preamble.md#two-constitutional-aims); [материальная ставка](core_00_preamble.md#material-stake); [Преамбула §2 Обзор измерений](core_00_preamble.md#2-measurements-overview).
- Назначение: конституционная ориентация для всех определений полос Главы пятой и зависимых кластеров **Def.**
- Читать вместе с: метаправилами [Независимых определений](core_05__definitions_home.md#1-независимые-определения), [§1.1 Вызов, удовлетворение и соответствие](core_05__definitions_home.md#11-вызов-удовлетворение-и-соответствие), [§2.1 Совместный вызов и удовлетворение](core_05__definitions_home.md#21-совместный-вызов-и-удовлетворение) и [§2.2 Взаимодействие автономных определений и полный контекст](core_05__definitions_home.md#22-взаимодействие-автономных-определений-и-полный-контекст) перед применением любого зависимого кластера.

</details>

<br>

*Простыми словами: Глава пятая упорядочена по двум целям и четырём ногам Тетрады; эта таблица говорит, какой файл держит какой диапазон кластеров.*

Определения Главы пятой упорядочены по [Двум конституционным целям](core_00_preamble.md#two-constitutional-aims) и [Конституционной тетраде](core_00_preamble.md#constitutional-tetrad):

**Конституционные полосы**

| Полоса | Файл | Диапазон кластеров **Def.** |
|---|---|---|
| **Цель Расцвет** | [core_05_apex_flourishing_aim.md](core_05_apex_flourishing_aim.md) | только карта иерархии цели — листовые определения в файлах полос |
| **Цель Преемственность** | [core_05_apex_continuity_aim.md](core_05_apex_continuity_aim.md) | только карта иерархии цели — листовые определения в файлах полос |
| **Нога надзора** | [core_05_band_oversight.md](../../core_05.050_band_oversight.md) | **Def.O1–Def.O2** |
| **Нога участия** | [core_05_band_participation.md](../../core_05.055_band_participation.md) | **Def.P1–Def.P4** |
| **Нога подотчётности** | [core_05_band_accountability.md](../../core_05.035_band_accountability.md) | **Def.A1–Def.A4** |
| **Полоса Преемственности** | [core_05_band_continuity.md](../../core_05.040_band_continuity.md) | **Def.C1–Def.C4** |
| **Интегративный межножный срез** | [core_05_band_integrative.md](../../core_05.045_band_integrative.md) | **Def.I1** |

---

<a id="measurement-crosswalk-reader-guidance"></a>
### Перекрёсток измерений (ориентир для читателя)

*Простыми словами: Преамбула §2 задаёт семь категориальных вопросов; эта таблица сопоставляет каждый вопрос с домами Главы пятой, которые на него отвечают.*

<a id="chapter-five-measurement-crosswalk"></a>

<details>
<summary><strong><span style="color: #2563eb;">Ориентир для читателя (неоперативный): перекрёсток измерений Преамбулы</span></strong></summary>

> [Преамбула §2](core_00_preamble.md#2-measurements-overview) перечисляет семь конституционных **категорий измерения** — вопросы, которые задают операторы, оценивая системы. Глава пятая организует **канонические определения** по ноге Тетрады, цели **Преемственности** и **интегративному** межножному владению. Таблица ниже сопоставляет каждую категорию измерения с её домами Главы пятой. Категория может охватывать более чем один файл полосы; канонические дома не двигаются, когда категории измерения перекрываются.
>
> **Материальность** ([Определение материальности](../../core_05.050_band_oversight.md#materiality)) — интегративная — сквозная пороговая дверь, которая масштабирует все семьи измерений под [материальной ставкой](core_00_preamble.md#material-stake); она не отдельная категория в таблице ниже.

| Категория Ch00 | Простой вопрос | Дома полос Главы пятой | Заметки о раздельном размещении |
|---|---|---|---|
| [Семья измерений Расцвета](core_05_apex_flourishing_aim.md#flourishing-measurement-family) | Действительно ли сентенты поддерживаются в жизни, безопасности и доступе к необходимому? | [Цель Расцвет](core_05_apex_flourishing_aim.md), [Участие](../../core_05.055_band_participation.md), [Преемственность](../../core_05.040_band_continuity.md), [Подотчётность](../../core_05.035_band_accountability.md) | **Расцвет** — конституционная **цель**, не нога Тетрады — [карта декомпозиции конституционной цели](core_05_apex_flourishing_aim.md#flourishing-aim-decomposition); конкретные меры на листовых первичных: [Благополучие](../../core_05.040_band_continuity.md#wellbeing) (первичный исход), [Безопасность (ограничение)](../../core_05.040_band_continuity.md#safety-constitutional-constraint), термины пола выживания, [Вред](../../core_05.035_band_accountability.md#harm) |
| [Семья измерений Преемственности](core_05_apex_continuity_aim.md#continuity-measurement-family) | Могут ли сентенты и системы длиться — экологически, надёжно и сквозь сбой? | [Цель Преемственность](core_05_apex_continuity_aim.md), [Преемственность](../../core_05.040_band_continuity.md) | **Преемственность** — конституционная **цель**, не нога Тетрады — [карта декомпозиции конституционной цели](core_05_apex_continuity_aim.md#continuity-aim-decomposition); конкретные меры на листовых первичных полосы **Преемственности**: [Экологический след](../../core_05.040_band_continuity.md#ecological-footprint), [Зависимость](../../core_05.040_band_continuity.md#dependency), [Обратимость](../../core_05.040_band_continuity.md#reversibility), [Устойчивость](../../core_05.040_band_continuity.md#sustainability), [Соразмерный межсистемный вклад](../../core_05.040_band_continuity.md#proportionate-cross-system-support) |
| [Семья измерений Участия](core_05_apex_participation_leg.md#participation-measurement-family) | Могут ли затронутые сентенты участвовать справедливо — голос, доступ, обучение и приватность? | [Участие](../../core_05.055_band_participation.md), [Преемственность](../../core_05.040_band_continuity.md) | Термины справедливости, доступа и агентности в полосе **Участия**; кластер [Приватность (информационная)](../../core_05.040_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head) в полосе **Преемственности**, потому что приватность распределена по статьям прав |
| [Семья измерений Надзора](core_05_apex_oversight_leg.md#oversight-measurement-family) | Могут ли сентенты видеть, проверять и опираться на то, что системы представляют? | [Надзор](../../core_05.050_band_oversight.md), [Преемственность](../../core_05.040_band_continuity.md) | Первичные истины и эпистемической целостности в полосе **Надзора** (свёртка головы ноги только-ссылка [Надзор](core_05_apex_oversight_leg.md#oversight-constitutional)); [Надёжность](../../core_05.040_band_continuity.md#trustworthiness) и [Деградация доверия и вводящая в заблуждение опора](../../core_05.040_band_continuity.md#trust-degradation-and-misleading-reliance) в полосе **Преемственности** (**Def.C4**) |
| [Семья измерений Подотчётности](core_05_apex_accountability_leg.md#accountability-measurement-family) | Держат ли структуры вознаграждения, рыночная власть и отвечаемость обязанности реальными? | [Подотчётность](../../core_05.035_band_accountability.md), [Интегративный](../../core_05.045_band_integrative.md) | Первичные рыночной структуры и оспариваемости в полосе **Подотчётности** (свёртка головы ноги только-ссылка [Подотчётность](core_05_apex_accountability_leg.md#accountability)); первичный ярус [Согласование стимулов, целостность заместителей и условный расчёт](../../core_05.045_band_integrative.md#incentive-alignment-semi-independent) в полосе **Интегративной**, потому что стимулы пересекают ноги Тетрады |
| [Семья измерений Своевременности](core_05_apex_timeliness_leg.md#timeliness-measurement-family) | Разрешаются ли споры, исправления и восстановления, пока средство защиты ещё имеет значение? | [Подотчётность](../../core_05.035_band_accountability.md) | Свёртка головы ноги только-ссылка [Своевременность](core_05_apex_timeliness_leg.md#timeliness-constitutional); конкретные меры на [Своевременном разрешении](../../core_05.035_band_accountability.md#timely-resolution) и [Захвате путей разрешения](../../core_05.035_band_accountability.md#capture-of-resolution-pathways) — Своевременность — нога Тетрады, чьи реализующие листья сегодня живут в полосе Подотчётности |
| [Семья измерений конституционной результативности](../../core_05.060_band_performance.md#measuring-constitutional-performance-preamble-measurement-family) | Доставляются ли конституционные исходы эффективно, без бессмысленной растраты? | [Преемственность](../../core_05.040_band_continuity.md) | Дом семьи в [`core_05_band_performance.md`](../../core_05.060_band_performance.md); все листовые тела сегодня в **Преемственности**, потому что они члены кластера полосы Преемственности (ответственное управление / способность общих систем / соразмерность–нагрузка–эффективность) — инструментальны для обеих целей; не нога Тетрады. Параллель к Своевременности: дом семьи ≠ дом листа |

</details>

<br>

---

**Предыдущий файл:** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)

**Следующий файл (на этом языке):** [core_05_apex_accountability_leg.md](core_05_apex_accountability_leg.md)

**Связывающий оригинал:** [core_05__definitions_home.md](../../core_05.000_definitions_home.md)
<!-- Staging addition: translation of pinned current source §7. Source: core_03.000_definitions_home.md#7-two-complete-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. The two complete examples remain verbatim in English to preserve their identity with the canonical texts, as the source requires. -->
<a id="7-two-complete-definitions"></a>
### 7. Два полных определения

*Проще говоря: два настоящих определения, приведенных целиком, чтобы показать, как выглядит каждое определение в этой Конституции. Краткой версии определения не существует: оно применяется только как полный текст.*

В этом разделе представлены два определения точно в том виде, в каком они содержатся в своих канонических источниках: одно независимое определение и один зависимый кластер. Это примеры для чтения, а не отдельный текст. Каждая копия остается идентичной своему каноническому источнику, который имеет преимущественную силу.

**У определения нет сокращенной формы.** Название определения, строка с изложением простыми словами или краткое изложение в другом месте никогда не заменяют само определение. Определение вызывается, выполняется и оценивается только по полному тексту со всеми его частями ([раздел 3](#3-independent-definitions) и [раздел 4](#4-dependent-cluster-rules)).

Все определения состоят из одинаковых частей:

- **Прослеживаемость** указывает, откуда взято определение и с чем его следует читать;
- строка ***Проще говоря*** помогает читателю, но никогда не сужает определение;
- **Что это такое** — онтологическая часть (O), определяющая, что входит в объем и что исключено;
- **Как измерять и оценивать** — части измерения (M) и оценки (A), устанавливающие, как проверяется определение; и
- **Что должно соблюдаться** — часть соответствия (C), определяющая, что считается невыполнением.

Зависимый кластер добавляет заголовок перед своими членами. В заголовке указано, когда применяется кластер, перечислены его члены и названы под меткой **Антиобход** части, которые нельзя выполнять по отдельности.

<a id="71-an-independent-definition-no-bypass"></a>
#### 7.1 Независимое определение: No-Bypass

[No-Bypass](subcore_03.080_band_integrative.md#no-bypass) — одно из самых коротких независимых определений. Его канонический источник — [Subcore 3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions).

<!-- ch3-example:start subcore_03.080_band_integrative.md#no-bypass #### No-Bypass -->

---

##### No-Bypass

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Downstream: Principles: [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) (2.030 §14.1); [Article XXVIII-B](core_04.040_rights_part_e.md#article-xxviii-b-periodic-revalidation-and-transparent-change) (*Periodic Revalidation and Transparent Change*) (anti-bypass floor on constitutional change).
- Read with:
  - [Authority Stack and Internal Hierarchy](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy),
  - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability),
  - [Auditability](subcore_03.085_band_oversight.md#auditability), and
  - [Contestability](subcore_03.070_band_accountability.md#contestability). Cluster-local **Anti-bypass** rules apply this definition inside their own cluster.

</details>

<br>

*In plain terms: a constitutional requirement follows the act, not its packaging. Changing the label, route, owner, forum, document, or timing of the same act does not lift the requirement. Emergency, contract, certification, and similar framings are allowed only when the step itself follows this Constitution. Whether a requirement was met is judged on checkable evidence of what the act does, not on its own label or paperwork.*

- **What it is**
  - **In scope:** A constitutional requirement attaches to the substantive act.
    - **No escape by repackaging:** The requirement cannot be avoided by changing any of these for the same act:
      - its label;
      - its route;
      - its owner, including a supplier, partner, or other system that performs or bears the act;
      - its forum;
      - its document; or
      - its timing.
      Packaging the act as a special process does not skip it either.
    - **Judged on substance:** Whether a requirement was met is judged on what the act substantively is and does, shown by evidence that can be checked, not on the actor's own label, self-report, or paperwork.
    - **Special framings:** The following framings, and comparable ones, are allowed only if the step itself follows this Constitution:
      - emergency designation;
      - Adoption Transition planning;
      - implementation detail;
      - custody transfer;
      - certification;
      - contract;
      - standing consequence;
      - institutional restructuring;
      - efficiency, cost, innovation, or scale justification; and
      - administrative convenience.
    - **What they may never bypass:** No framing may be used to bypass:
      - Rights-Floor minimums;
      - the rules for lawfully changing the Constitution;
      - [Contestability](subcore_03.070_band_accountability.md#contestability);
      - [Auditability](subcore_03.085_band_oversight.md#auditability);
      - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability); or
      - functional independence and separation of duties.
  - **Out of scope:** an ordinary choice of form, route, or timing that leaves every constitutional requirement for the act in force.
- **How to measure and assess**
  - **Primary measure:** [Accountability measurement family](subcore_03.040_apex_accountability_leg.md#measuring-accountability) — *Do reward structures, market power, and answerability keep duties real?* Use it here to ask whether the same substantive act still carries every constitutional requirement after its label, route, owner, forum, document, or timing has changed.

    **Primary assessment:** Compare the act as framed with the act as it substantively is. A requirement counts as bypassed if it would have applied under the plain framing and does not apply under the chosen one, with no change in what the act does.
- **What must hold**
  - **Primary failure:** Any of these is non-compliant:
    - avoiding a constitutional requirement by changing the label, route, owner, forum, document, or timing of the same act;
    - using an allowed framing whose own step does not follow this Constitution;
    - a no-bypass statement or review step that leaves the act's actual treatment unchanged; or
    - accepting the actor's own label, self-report, or paperwork as proof that a requirement was met.
<!-- ch3-example:end -->



<a id="72-a-dependent-cluster-binding-stakeholder-choice"></a>
#### 7.2 Зависимый кластер: Binding Stakeholder Choice

[Binding Stakeholder Choice](subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice) — наименьший зависимый кластер, состоящий из трех членов. Его канонический источник — [полоса Participation](subcore_03.090_band_participation.md).

<!-- ch3-example:start subcore_03.090_band_participation.md#binding-stakeholder-choice-cluster #### Def.P2 Binding Stakeholder Choice -->

---

##### Def.P2 Binding Stakeholder Choice

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Owner floor: [Chapter Twenty-One §6.3](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) (21.000 §6.3) (*Decision-Resolution Requirements for Binding Stakeholder Choice*).
- Read with:
  - [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers);
  - [System Charter](subcore_03.075_band_continuity.md#system-charter),
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter);
  - [Stakeholder Status and Weight](subcore_03.090_band_participation.md#stakeholder-status-and-weight),
  - [Governance](subcore_03.070_band_accountability.md#governance),
  - [Constitutional Contract Layer](subcore_03.080_band_integrative.md#constitutional-contract-layer),
  - [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice),
  - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight),
  - [Article XII](core_04.010_rights_part_b.md#article-xii-stakeholder-system-participation-representation-and-due-process) (*Stakeholder System Participation, Representation, and Due Process*),
  - [Article XXVII-B: Rights-Collision Procedure and Restorative Alignment](core_04.040_rights_part_e.md#article-xxvii-b-rights-collision-procedure-and-restorative-alignment), and
  - [Chapter Two §12.1.5](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test) (2.020 §12.1.5).
- Layer: **Stakeholder System Participation (SSP)** — voice inside already-authorized systems. Distinct from **Constitutional Contract Layer (CCL)** authorization.
- Constitutional frame: **Participation** leg; **Flourishing** aim (primary); scales with [material stake](core_00.000_preamble.md#material-stake) via [Materiality](subcore_03.085_band_oversight.md#materiality).
- Cross-leg note: integrative with **Accountability** procedural integrity.
- Chapter Two basis: Chapter Two §14.1, §5.2, §17.4, §14, §16 (see [Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000) map).
- Implementation publication: institutional
  - **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) /
  - **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) files carry local process and weighting substance;
  - [System Charter](subcore_03.075_band_continuity.md#system-charter) or
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) /
  - **CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 10 points to those files without absorbing them.

</details>

<br>

*In plain terms: when sentients who are affected by a system disagree about a decision that will stick, there must be a published fair process — who gets a say, how much influence anyone may have, how the decision gets made and challenged, and how conflicts among rights get written down — not back-room power.*

**Admission scope.** This cluster applies when a real disagreement requires a binding stakeholder choice inside a system, institution, or decision domain that is already authorized — especially where any of these is at issue:

- who may take part;
- how they are represented;
- how much influence they get;
- rights-affecting outcomes; or
- rights-collision records.

Outside that cluster's scope, the individual pieces may still guide procedure without pulling in the whole compound requirement.

Where admission scope is met, this cluster is the place those rules live together inside the **Stakeholder System Participation** layer. It covers:

- **how the decision gets made** — a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence;
- **who gets how much say** — published, bounded weighting by impact, dependency, standing, or similar factors, open to contest and revalidation; and
- **what the Stakeholder Rights-Collision Record must show when rights collide** — the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.

It does not replace:

- [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice);
- equal-weight authorization rules under **[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**; or
- emergency exception controls under [Emergency Pre-Deliberation Action (Binding Collective Choice)](subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice).

When any of those stakeholder-choice questions is in play, read the cluster members together rather than treating one as enough on its own.

**System Charter and Institutional Charter relationship:**

- **The System Charter or Institutional Charter points to the rules:** A governing [System Charter](subcore_03.075_band_continuity.md#system-charter) or [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) states operated scope and, where this cluster's admission scope applies, **points to** the published process rules that satisfy this cluster. The System Charter or Institutional Charter does not itself carry:
  - the decision sequence;
  - the weighting model; or
  - the rights-collision record.
- **Where the pointers lead for institutions:** Those [Charter Pointers](subcore_03.075_band_continuity.md#charter-pointer) ordinarily resolve to:
  - the **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) participation-window / decision-path materials; and
  - the **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) weighting publication file (**CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 9).
- **Failure:** Either of these fails both the System Charter or Institutional Charter duty and this cluster:
  - dead Charter Pointers; or
  - System Charter or Institutional Charter text offered as a substitute for those rules.

**Cluster members.** This cluster comprises:

- [Binding Stakeholder Choice — Decision-Resolution Requirements](subcore_03.090_band_participation.md#binding-collective-choice-decision-resolution-process);
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice);
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#rights-collision-record-binding-stakeholder-choice);
- [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice), as the governance owner floor for the compound requirement.

**Anti-bypass.** Compartments: deliberation, representation, weighting, record, and rights-collision. Checking one while the others fail is non-compliant; none of these counts as compliance on its own:

- a published sequence without meaningful stakeholder representation;
- a weighting model that cannot be contested or revalidated; or
- a binding rights-affecting outcome without the required rights-collision record.

See **Anti-Segmentation Principle**.

*Measurements (family routing):* Measured under the Participation measurement family. Find the concrete measures on the member definitions below.

###### Binding Stakeholder Choice — Decision-Resolution Requirements

*In plain terms: when material disagreement requires a binding stakeholder choice inside an already-authorized domain, there must be a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence — not ad hoc power.*

- **What it is**
  - **In scope:** A **Stakeholder System Participation** layer requirement: when material disagreement requires a binding stakeholder choice within an already-authorized:
    - system;
    - institution; or
    - bounded decision domain,
    the process must provide a published, transparent, and auditable sequence for:
      - affected-party participation;
      - representation;
      - contestability; and
      - any proportional influence.
      The sequence must not substitute ad hoc power for recorded process.
  - **Out of scope:**
    - informal straw polls;
    - unilateral operator decrees; or
    - Foundational Constitutional Choice equal-weight voting rules used inside already-authorized Stakeholder System Participation decisions.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether the full published sequence is real — deliberation, plural evaluation where stakes rise, and lawful reopening — not a rubber stamp.

    **Primary assessment:**
    - **Structured sequence:** verify the full sequence is:
      - pre-published; and
      - audit-equipped.
    - **Local deliberation first:** verify the sequence opens with meaningful opportunity for affected participants to:
      - deliberate;
      - submit reasons; and
      - preserve materially different views.
    - **Plural evaluation where stakes rise:** when any of the following rises:
      - impact;
      - irreversibility;
      - [Dependency](subcore_03.075_band_continuity.md#dependency); or
      - uncertainty,
      verify plural and appropriately independent evaluation rather than:
      - sole-authority lock-in; or
      - unchallengeable interpretation lock-in.
    - **Review and divergence reopening:** verify materially binding outcomes remain challengeable. Verify reopening through applicable lawful challenge and review routes consistent with [Contestability](subcore_03.070_band_accountability.md#contestability) when any of the following arises:
      - results turned out meaningfully different from what was expected;
      - important new evidence comes to light; or
      - the process itself is shown to have been defective.
- **What must hold**
  - **Primary failure:**
    - skipping the published sequence;
    - sham deliberation;
    - rubber-stamp plural review; or
    - foreclosing challenge or lawful reopening where required.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)

*In plain terms: within already-authorized governance, weighting by impact, dependency, standing, or similar factors must be published, bounded against single-factor dominance, and open to contest and revalidation — and must not replace foundational equal-weight authorization rules.*

- **What it is**
  - **In scope:** Limits on how much say affected sentients may have — **weighting** — in binding stakeholder choices *inside* already-authorized [Governance](subcore_03.070_band_accountability.md#governance). How much say a stakeholder gets may track:
    - [Material Impact](subcore_03.085_band_oversight.md#material-impact);
    - [Dependency](subcore_03.075_band_continuity.md#dependency);
    - **standing**; or
    - similar factors.
    These limits do **not** replace one-person-one-vote [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice) rules. Read [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers) to tell which set of rules applies (**[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**).
  - **Out of scope:**
    - foundational constitutional choice equal-weight rules; or
    - informal straw polls that do not set binding stakeholder weights.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether weighting rules are published, bounded against single-factor dominance, and subject to contest and periodic revalidation.

    **Primary assessment:** Weighting rules must be:
    - published;
    - bounded against single-factor dominance; and
    - subject to contest and periodic revalidation.
    Cross-check against:
    - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight); and
    - **Article XII** (*Stakeholder System Participation, Representation, and Due Process*)
    where applicable.
- **What must hold**
  - **Primary failure:**
    - unpublished weights;
    - unchecked single-factor dominance; or
    - absent contest or revalidation where periodic review is required for the mechanism class.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Rights-Collision Record (Binding Stakeholder Choice)

*In plain terms: when a binding stakeholder choice turns on a material conflict among rights or structural duties, the Stakeholder Rights-Collision Record must show the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.*

- **What it is**
  - **In scope:** The Stakeholder Rights-Collision Record elements required when a binding stakeholder choice **turns on material conflict** among:
    - constitutional Rights Floors;
    - protections; or
    - structural duties —
    the **Stakeholder System Participation** record discipline read together with:
    - [Chapter Two §12.1.5 Rights-Collision Procedure](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test); and
    - **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*).
  - This Stakeholder Rights-Collision Record is the Stakeholder System Participation instance of the [Constitutional Collision Record](subcore_03.080_band_integrative.md#constitutional-collision-record). Its elements map to the required Collision Record elements, and do not narrow them:
    - rights in tension → the operative rule and triggering facts;
    - feasible alternatives → alternatives considered;
    - least-restrictive rationale and accepted trade-offs → the basis for selection;
    - uncertainty treatment → evidence and uncertainty; and
    - review or reversal triggers → review triggers.
  - **Out of scope:**
    - ordinary meeting minutes; or
    - the Chapter Two rights-collision procedure itself when no binding stakeholder choice turns on the conflict.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether binding rights-affecting stakeholder choices carry a usable rights-collision record — not silent or opaque trade-offs.

    **Primary assessment:** The Stakeholder Rights-Collision Record must identify:
    - rights in tension;
    - feasible alternatives;
    - least-restrictive rationale;
    - accepted trade-offs;
    - uncertainty treatment; and
    - review or reversal triggers —
    consistent with **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) and Chapter Two §12.3 (*Minimization of Avoidable Burden*). Do not treat this list as narrowing **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) where that article imposes additional duties.
- **What must hold**
  - **Primary failure:**
    - a binding stakeholder choice is finalized without a clear written account of how colliding rights were resolved, when those rights effects matter; or
    - the required Stakeholder Rights-Collision Record pieces are missing when a real rights conflict is in play.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).
<!-- ch3-example:end -->

---

