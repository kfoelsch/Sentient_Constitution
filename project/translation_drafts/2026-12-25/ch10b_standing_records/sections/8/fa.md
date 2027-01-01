<!-- locale: fa -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. رسیدگی به سابقهٔ جایگاه

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- پیشین:
  - **این فایل:**
    - [§۷](#7-record-custody-and-opening-authority) (*چه کسی هر کرسی را در اختیار دارد و چه کسی مستثناست*);
    - [§۴.۲](#42-silence-is-the-default) (*محرک راستی‌آزمایی‌شده؛ آگاهی‌رسانی به موضوع*);
    - [§۶.۱](#61-minimum-record-contents) (*حداقل محتوا؛ وضعیت بازبینی*);
    - [§۶.۴](#64-versioning) (*نسخه‌بندی*);
  - **شواهد:**
    - [حفظ شواهد](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*زنجیرهٔ نگهداری شواهد*).
- پایه(های) چهارگانه: **پاسخگویی** (عامل نام‌برده برای هر مدخل پاسخگوست)؛ **نظارت** (هیچ طرفی ادعای خودش را راستی‌آزمایی نمی‌کند). هدف(های) اصلی: **شکوفایی** و **پیوستگی**.
- همراه با این موارد خوانده شود:
  - **شواهد و حسن نیت:**
    - [زیربخش 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*معیار شواهدی که جایگاه تأیید بر گفته‌های ثبت‌کننده و طرف اعمال می‌کند*)
    - [حسن نیت](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*فرض صراحت، نه دقت*);
  - **اعتراض:**
    - [قابلیت اعتراض](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) و
    - [مادهٔ XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*اعتراض مطرح‌شده بر سابقه پیش از هر دادخواست ثبت و ارجاع می‌شود*)
    - [فصل پانزدهم §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*اعتراض‌های سوابق پس از رسیدن به مجمع*)
  - **زمان و نسخه‌ها:**
    - [فصل شانزدهم §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*مهلت‌های رده که نگهداری نمی‌تواند تمدید کند*) و
    - [مادهٔ XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*تعامل‌پذیری، انتقال‌پذیری و تمامیت خروج*) (*آنچه نسخهٔ سوابق خود موجود می‌تواند حذف کند*)
    - [مادهٔ XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*کف حل به‌موقع و منع تأخیر*)؛ و
    - [زیربخش 16-D §4 رده‌های نگهداری و پشتیبان فیزیکی](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*سوابق ضروری و محل نگهداری پشتیبان فیزیکی*)
- پایین‌دست: [زیربخش 10-D §3 پرسش ۲ فقط سوابق ثبت‌شده طبق §7 و این بخش را می‌سنجد](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it)؛ [زیربخش 10-F یکپارچه‌سازی جایگاه](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*آثار پرسش ۳ به سابقهٔ منتسب بازمی‌گردند*).

</details>

<br>

*به زبان ساده، پس از تعیین نگهداری، پنج قاعده بر نحوهٔ رسیدگی موجودات دارای احساس و دفاتر دارندهٔ سابقه حاکم است. گفتهٔ ثبت‌کنندهٔ پیشین شواهدی برای سنجش است ([§8.1 گفته‌های ثبت‌کننده ورودی‌اند](#81-recorder-statements-are-inputs)). هر تغییر نام عامل، اختیار و درخواست‌کننده را ثبت می‌کند ([§8.2 مدخل منتسب](#82-attributed-entry)). اعتراض در روز وصول ثبت و ارجاع می‌شود ([§8.3 اعتراض دریافت‌شده بر سابقه](#83-challenge-received-on-the-standing-record)). پرسش نگهداری هرگز دلیل انتظار نیست و نگهداری مالکیت نیست ([§8.4 نگهداری تأخیر یا مالکیت نیست](#84-custody-is-not-delay-and-custody-is-not-ownership)). سرانجام سوابق بالاترین جایگاه‌ها پشتیبان فیزیکی در بیش از یک منطقه دارند و هر موجود دارای احساس می‌تواند نسخهٔ فیزیکی گواهی‌شدهٔ سوابق خود را به قیمت تمام‌شده بخواهد ([§8.5 پشتیبان فیزیکی و نسخه‌های گواهی‌شده](#85-physical-backup-and-certified-copies)).*

