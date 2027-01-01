<!-- locale: fa -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. نگهداری سابقه و اختیار گشایش

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- پیشین:
  - **اصول:**
    - [فصل ششم §3 *الزام قانون اساسی چهار جایگاه*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*الزام سطح اصول که این بخش بر سوابق اعمال می‌کند و اینجا قابل تحدید نیست*)؛
    - [فصل دوم §19.3 *کشف و بازبینی چندگانه*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3)؛
  - **این پرونده:**
    - [§4.2](#42-silence-is-the-default) (*محرک تأییدشده؛ اطلاع به موضوع*)؛
    - [§6.1](#61-minimum-record-contents) (*حداقل محتوا*)؛
    - [§6.4](#64-versioning) (*نسخه‌بندی*)؛
    - [§4.7](#47-forum-boundary) (*مجمع‌ها می‌توانند بگشایند، روزآمد، اصلاح یا کنار بگذارند*)؛
  - **تعاریف و شواهد:**
    - [زیربخش‌های 3-A تا 3-C](subcore_03.010_definition_structure.md) (*سابقه، راستی‌آزمایی و ردیابی*)؛
    - [حفظ شواهد](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*زنجیرهٔ نگهداری شواهد*).
- پایه(های) چهارگانه: **پاسخگویی** (عامل نام‌برده برای هر مدخل پاسخگوست)؛ **نظارت** (هیچ طرفی ادعای خودش را راستی‌آزمایی نمی‌کند). هدف(های) اصلی: **شکوفایی** و **پیوستگی**.
- همراه با این موارد خوانده شود:
  - **منشورهای سامانه و نهاد:**
    - [*منشور سامانه*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) و
    - [*منشور نهاد*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*اسناد منتشرشدهٔ دامنه که نقشهٔ نقش منشور در آن‌ها مرجع گشایش و متولی را برای دامنهٔ منشورشده نام می‌برد*)؛
    - [فصل پنجم §6 *نقشهٔ نقش منشور و نگهداری سابقهٔ جایگاه*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*محتوای منشور سامانه و نهاد، بازبینی و الگوی تشکیل*) — فیلد نگهداری سابقهٔ جایگاه؛
  - **جایگاه‌ها و نقشه‌های نقش:**
    - [زیربخش 6-A — **زیربخش 6-A §3** *جای‌گذاری جایگاه و جدایی کارکردی*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*جای‌گذاری لازم در نقشهٔ نقش منشور؛ جدایی وظایف*)؛
    - **CI-6.205 §2** (*جدایی کارکردی و جای‌گذاری جایگاه نهادی*)؛
    - **CI-6.205 §3** (*زنجیرهٔ اختیار و کنترل تفویض*)؛
    - [زیربخش 6-A §7 فهرست جایگاه — الگوهای نقش فرایند و مرزهای عملیاتی](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — چهار جایگاه سابقه به عنوان انواع ۱ تا ۴، با قاعدهٔ جایگاه نادرست؛
  - **تحقیق و پشتیبان:**
    - [زیربخش 6-A §9 منع تحقیق از خود](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) و
    - **CF-15.435 §9** (*سوابق، ارجاع‌ها و مسیرهای پشتیبان*) برای تحویل یافتهٔ تأییدشده؛
    - [زیربخش 15-A — §6 حدود پیش‌فرض مرجع اصلی](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*پشتیبان ضد خودداوری*)؛
  - **مدیریت مسئولانه:**
    - [CS-19.305 §10 عمل قابل انتساب و بازرسی](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*چه کسی مجوز داد؛ گزارش سابقهٔ جایگاه نیست*)؛
    - [فصل دوم §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*توقف، امتناع، مستندسازی، ارجاع*).
- پایین‌دست: [§8](#8-handling-a-standing-record) (*کار متولیان پس از تعیین نگهداری*)؛ [زیربخش 10-D §3 پرسش ۲ تنها سوابق ثبت‌شده طبق این بخش و §8 را می‌سنجد](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it)؛ [زیربخش 10-F یکپارچه‌سازی جایگاه](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*آثار پرسش ۳ به سابقهٔ منتسب بازمی‌گردند*).

</details>

<br>

*به زبان ساده: این بخش قاعدهٔ چهار جایگاه [فصل ششم §3 الزام قانون اساسی چهار جایگاه](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) را بر سوابق جایگاه اعمال می‌کند. درخواست تغییر، راستی‌آزمایی واقعیت‌ها، نوشتن و نگهداری سابقه و شنیدن اعتراض کارهای جدا هستند. مرجع تأییدکننده هرگز آن را ثبت نمی‌کند یا اعتراض به آن را نمی‌شنود ([§7.1 جدایی وظایف](#71-separation-of-duties)). منشور سامانه یا نهاد از طریق نقشهٔ نقش منشور در [فصل پنجم §6 نقشهٔ نقش منشور و نگهداری سابقهٔ جایگاه](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) متصدیان هر جایگاه را نام می‌برد. این بخش محرومیت اشخاص از نگهداری سابقه ([§7.4 منع خودنگهداری](#74-no-self-custody))، تفاوت آن برای سوابق بهره‌بردار و ذی‌نفع ([§7.5 دو نوع سابقه برحسب موضوع](#75-two-kinds-of-standing-record-by-subject)) و متولی دارای تعارض در یک سابقه ([§7.6 متولی دارای تعارض در یک سابقه](#76-conflicted-custodian-on-a-single-standing-record)) را مشخص می‌کند. همچنین مسیر سابقه هنگام نامشخص بودن جایگاه ([§7.7 وقتی منشور سامانه یا نهاد جایگاهی را بی‌نام می‌گذارد](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) یا نبود منشور مربوط ([§7.8 مسیر جایگزین هنگام نبود منشور مرتبط با سابقه](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record))، تناسب قواعد برای کار غیررسمی و محدود ([§7.9 سوابق غیررسمی و محدود](#79-informal-and-small-scope-records)) و شرایط متصدیان ([§7.10 چه کسی می‌تواند جایگاه سابقه را داشته باشد](#710-who-may-hold-a-standing-record-seat)) را می‌گوید. سپس [§8 رسیدگی به سابقهٔ جایگاه](#8-handling-a-standing-record) می‌گوید متصدیان پس از تعیین نگهداری با سابقه چه می‌کنند.*

