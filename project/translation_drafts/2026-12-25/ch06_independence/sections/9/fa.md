<!-- locale: fa -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 645f0ce578a4dddf051cf5bc2cf5d264dbdd2a9a0a2ab4fc6b10753f86787091 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. سوابق عمل و واگذاری‌های قابل‌انتساب

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- پیشینه:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [سابقهٔ عمل الزام‌آور مادی](definitions/governance_architecture.md#defa-s34-materially-binding-act-record);
  - [اقدام قابل‌انتساب](definitions/accountability_and_redress.md#defa-s12-attributable-action);
  - [یکپارچگی انتساب](definitions/accountability_and_redress.md#defa-s13-attribution-integrity);
  - [یکپارچگی رکورد](definitions/accountability_and_redress.md#defa-s118-record-integrity).
- پیامدها: [CS-20.305 §10 اقدام قابل‌انتسابِ قابل‌بازرسی](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action); [S6-A §6 — قواعد مشترک جایگاه‌ها](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*قالب پایه قابل بررسی ماشینی، پشتیبان فرایند و نه تعریف دوم*).
- همراه بخوانید: [§5 ارجاع به جایگاه نادرست](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*به زبان ساده: هر عمل الزام‌آور مادی سابقهٔ عملی دارد که نشان می‌دهد چه رخ داده، چه کسی هر جایگاه را در اختیار داشته، چه چیزی تصمیم‌گیری شده و اعتراض به کجا می‌رود.*

هر عمل الزام‌آور مادی باید [Materially Binding Act Record](definitions/governance_architecture.md#defa-s34-materially-binding-act-record) (**سابقهٔ عمل**) قابل‌شناسایی داشته باشد. سابقهٔ عمل می‌تواند در یک سابقهٔ رسمیِ خاصِ فرایند مربوط یا در مجموعه‌ای از سوابق رسمیِ مرتبط، قابل‌انتساب و حافظ یکپارچگی ثبت شود. اگر سابقهٔ رسمی موجود یا مجموعهٔ پیوندخورده همهٔ عناصر لازم را روشن مشخص کند، پیوندها و تاریخچهٔ نسخه‌ها را حفظ کند و از مسیر رسمی مجاز در دسترس بماند، سند تکراری جداگانه لازم نیست.

سابقهٔ عمل باید دست‌کم موارد زیر را مشخص کند:

- شناسهٔ پایدار سابقه، نسخهٔ جاری و زمان‌مهرهای مهم ایجاد و تغییر؛
- عمل، دامنهٔ مادی، وضعیت و اختیار حاکم بر آن؛
- جایگاه آغازگر، دارنده و اختیار؛
- جایگاه راستی‌آزمایی یا اجازه‌دهی، دارنده، معیار حاکم، تصمیم، شروط یا دلایل مهم و زمان تصمیم؛
- جایگاه ثبت، دارنده، اختیار نگهداری و نسخهٔ ثبت‌شده؛
- جایگاه اعتراض یا مسیر منتشرشدهٔ چالش و وضعیت فعلی چالش یا اصلاح؛
- هر تفویض، کناره‌گیری، جایگزینی، ادغام مجاز یا عدول اضطراری؛ و
- شواهد و پیوندهای مهم سوابق، تحویل‌ها، ردها، شروط، اعتراض‌های حل‌نشده، مهلت‌ها، نسخه‌های جایگزین‌شده و اصلاحات لازم برای بازسازی عمل.

سوابق ویژهٔ فرایند می‌توانند فیلدهای سخت‌گیرانه‌تر یا مختص حوزه اضافه کنند. نباید این حداقل را حذف یا نقض کنند یا بازسازی آن را ناممکن سازند. کنترل‌های قانونیِ حریم خصوصی، محرمانگی و امنیت بر نحوهٔ دسترسی یا افشای مواد حفاظت‌شده حاکم‌اند؛ اما اجازه نمی‌دهند ردپای رسمی پاک شود یا برای راستی‌آزمایی، اعتراض، اصلاح یا جبرانِ مجاز بی‌استفاده گردد.

گزارش‌ها نشان می‌دهند چه کسی چه کاری انجام داده است، اما به‌تنهایی ثابت نمی‌کنند که اقدام معتبر بوده است. گزارش، امضا، ردپای مدل، فهرست بررسی یا گواهی‌ای که توسط کائن هوشمند یا سامانهٔ انجام‌دهندهٔ اقدام ایجاد شده باشد، نقشی محدود دارد:

- این موارد می‌توانند مدرک ارائه کنند یا به Act Record پیوند داده شوند.
- این موارد نمی‌توانند جایگزین بررسی و تصمیم مستقل یا خودِ Act Record رسمی شوند.
