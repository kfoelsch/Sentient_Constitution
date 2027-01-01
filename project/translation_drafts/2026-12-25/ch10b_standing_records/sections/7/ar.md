<!-- locale: ar -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. حفظ السجل وسلطة فتحه

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- المراجع السابقة:
  - **المبادئ:**
    - [الفصل 6 §3 المتطلبات الدستورية المكونة من أربعة مقاعد](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*متطلب طبقة المبادئ الذي يطبقه القسم على سجلات المكانة ولا يجوز تضييقه هنا*)؛
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3)؛
  - **هذا الملف:**
    - [§4.2](#42-silence-is-the-default) (*محفز متحقق منه وإخطار الموضوع*)؛
    - [§6.1](#61-minimum-record-contents) (*الحد الأدنى للمحتويات*)؛
    - [§6.4](#64-versioning) (*إدارة الإصدارات*)؛
    - [§4.7](#47-forum-boundary) (*يجوز للمنتديات الفتح والتحديث والتصحيح والتنحية*)؛
  - **التعريفات والأدلة:**
    - [المتون الفرعية 3-A إلى 3-C](subcore_03.010_definition_structure.md) (*السجل والتحقق وإمكان التتبع*)؛
    - [حفظ الأدلة](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*سلسلة حيازة الأدلة*).
- أركان الرباعية: **المساءلة** (فاعل مسمى يجيب عن كل إدخال) و**الرقابة** (لا يتحقق طرف من ادعائه). الغايتان الرئيسيتان **الازدهار** و**الاستمرارية**.
- يُقرأ مع:
  - **مواثيق الأنظمة والمؤسسات:**
    - [*System Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) و
    - [*Institutional Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*وثائق نطاق منشورة تسمي خريطة أدوار ميثاقها سلطة فتح السجل وحافظه للنطاق*)؛
    - [الفصل 5 §6 خريطة أدوار الميثاق وحفظ سجلات الوضعية](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6)؛
    - **CI-6.205 §6** (*محتويات ميثاق النظام والمؤسسة ومراجعته وقالب تشكيله*) — حقل حفظ سجل المكانة؛
  - **المقاعد وخرائط الأدوار:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*تحديد المقاعد المطلوب في خريطة الأدوار وفصل الواجبات*)؛
    - **CI-6.205 §2** (*الفصل الوظيفي وتحديد المقاعد المؤسسية*)؛
    - **CI-6.205 §3** (*سلسلة السلطة وضوابط التفويض*)؛
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — مقاعد السجل الأربعة من الأنواع 1–4 مع قاعدة المقعد الخاطئ؛
  - **التحقيق والاحتياط:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) و
    - **CF-15.435 §9** (*السجلات والإحالات والمسارات الاحتياطية*) لتسليم النتائج المتحقق منها؛
    - [Subcore 15-A — §6 Lead-Default Limits](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*احتياط منع الحكم في الأمر الذاتي*)؛
  - **الرعاية:**
    - [CS-19.305 §10 inspectable attributable action](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*من أذن؛ السجل التشغيلي ليس سجل المكانة*)؛
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*الإيقاف والرفض والتوثيق والتصعيد*).
- المراجع اللاحقة: [§8](#8-handling-a-standing-record) (*عمل الحافظين بعد حسم الحيازة*)؛ [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it)؛ [المتن الفرعي 10-F دمج المكانة](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*تتبع آثار السؤال 3 إلى سجل منسوب لصاحبه*).

</details>

<br>

*بعبارة بسيطة، يطبق هذا القسم قاعدة المقاعد الأربعة في [الفصل 6 §3 المتطلبات الدستورية المكونة من أربعة مقاعد](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) على سجلات المكانة. طلب التغيير والتحقق من الوقائع وكتابة السجل وحفظه وسماع الطعن فيه أعمال منفصلة، ولا تدخل سلطة التحقق السجل أو تسمع الطعن فيه ([§7.1 فصل الواجبات](#71-separation-of-duties)). يسمي ميثاق النظام أو المؤسسة شاغلي المقاعد عبر خريطة أدوار الميثاق في [الفصل 5 §6 خريطة أدوار الميثاق وحفظ سجلات الوضعية](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody). يضيف القسم القواعد الخاصة بسجلات المكانة: من يستبعد منها ([§7.4 لا حيازة ذاتية](#74-no-self-custody))، وكيف يختلف الاستبعاد بين سجلات المشغل وأصحاب المصلحة ([§7.5 نوعا سجل المكانة بحسب الموضوع](#75-two-kinds-of-standing-record-by-subject)) ولحافظ متعارض في سجل واحد ([§7.6 تعارض الحافظ في سجل مكانة واحد](#76-conflicted-custodian-on-a-single-standing-record))، وإلى أين يوجه السجل عند غياب اسم شاغل المقعد ([§7.7 عندما يترك ميثاق النظام أو المؤسسة مقعدًا بلا اسم](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) أو عدم انطباق أي ميثاق ([§7.8 عند عدم انطباق ميثاق نظام أو مؤسسة على السجل](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record))، وكيف تتدرج القواعد للعمل غير الرسمي والمحدود ([§7.9 السجلات غير الرسمية والمحدودة النطاق](#79-informal-and-small-scope-records))، ومن يجوز تسميته للمقاعد والاختبارات اللازمة ([§7.10 من يجوز له شغل مقعد سجل المكانة](#710-who-may-hold-a-standing-record-seat)). ثم يبين [§8 التعامل مع سجل المكانة](#8-handling-a-standing-record) عمل الحافظين بعد حسم الحفظ.*

