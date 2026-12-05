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

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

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
<a id="clusters-a-z"></a>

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
