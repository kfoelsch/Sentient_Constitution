<!-- locale: ar -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. التعامل مع سجل المكانة

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- المراجع السابقة:
  - **هذا الملف:**
    - [§7](#7-record-custody-and-opening-authority) (*من يحفظ كل مقعد ومن يستبعد*)؛
    - [§4.2](#42-silence-is-the-default) (*محفز متحقق منه وإخطار الموضوع*)؛
    - [§6.1](#61-minimum-record-contents) (*المحتويات الدنيا وحالة المراجعة*)؛
    - [§6.4](#64-versioning) (*إدارة الإصدارات*)؛
  - **الأدلة:**
    - [حفظ الأدلة](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*سلسلة حيازة الأدلة*).
- أركان الرباعية: **المساءلة** (فاعل مسمى يجيب عن كل إدخال) و**الرقابة** (لا يتحقق طرف من ادعائه). الغايتان الرئيسيتان **الازدهار** و**الاستمرارية**.
- يُقرأ مع:
  - **الأدلة وحسن النية:**
    - [Subcore 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*معيار الأدلة الذي يطبقه مقعد التحقق على أقوال المسجل والأطراف*)؛
    - [Good Faith](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*افتراض الصراحة لا الدقة*)؛
  - **الطعن:**
    - [قابلية الطعن](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) و
    - [المادة XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*الطعن المقدم على السجل يسجل ويوجه قبل أي إيداع*)؛
    - [Chapter Fifteen §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*الطعن في السجلات بعد وصولها إلى المنتدى*)؛
  - **الوقت والنسخ:**
    - [Chapter Sixteen §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*مهل الفئات التي لا يجوز للحافظ تمديدها*) و
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*قابلية التشغيل البيني والنقل وسلامة الخروج*) (*ما يجوز حذفه من نسخة سجلات الكائن الواعي*)؛
    - [Article XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*حد الحسم في الوقت ومناهضة التأخير*)؛ و
    - [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*السجلات الأساسية ومكان حفظ نسخها المادية*).
- المراجع اللاحقة: [Subcore 10-D §3 Question 2 measures only Standing Records entered under §7 and this section](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it)؛ [المتن الفرعي 10-F دمج المكانة](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*تتبع آثار السؤال 3 إلى سجل منسوب لصاحبه*).

</details>

<br>

*بعبارة بسيطة، بعد حسم الحفظ تحكم خمس قواعد تعامل الكائنات الواعية والمكاتب مع السجل. أقوال المسجل السابق أدلة توزن وليست حكمًا ([§8.1 أقوال المسجلين مدخلات](#81-recorder-statements-are-inputs)). كل تغيير يسمي من أجراه وبأي سلطة وبطلب من ([§8.2 الإدخال المنسوب لصاحبه](#82-attributed-entry)). يسجل الطعن ويوجه يوم وصوله ([§8.3 الطعن الوارد على سجل المكانة](#83-challenge-received-on-the-standing-record)). سؤال الحفظ ليس مبررًا للانتظار، وحفظ السجل لا يعني ملكيته ([§8.4 الحفظ ليس تأخيرًا ولا ملكية](#84-custody-is-not-delay-and-custody-is-not-ownership)). وتحصل سجلات الخانات الأعلى على نسخ احتياطية مادية في أكثر من منطقة، ويجوز لأي كائن واعٍ طلب نسخة مادية مصدقة من سجلاته بكلفة إعدادها ([§8.5 النسخ الاحتياطي المادي والنسخ المصدقة](#85-physical-backup-and-certified-copies)).*

