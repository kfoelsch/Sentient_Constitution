<!-- locale: ur -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. حیثیتی ریکارڈ کو سنبھالنا

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- بالادست:
  - **یہ فائل:**
    - [§7](#7-record-custody-and-opening-authority) (*کون ہر نشست رکھتا ہے اور کس کو خارج کیا جاتا ہے*)؛
    - [§4.2](#42-silence-is-the-default) (*تصدیق شدہ محرک؛ موضوع کو اطلاع*)؛
    - [§6.1](#61-minimum-record-contents) (*کم از کم مواد؛ جائزے کی حیثیت*)؛
    - [§6.4](#64-versioning) (*نسخہ بندی*)؛
  - **شواہد:**
    - [شواہد کا تحفظ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*شواہد کی تحویل کی زنجیر*)۔
- چوکڑی کے ستون: **جوابدہی** (ہر اندراج کے لیے ایک نامزد عامل جواب دہ ہے)؛ **نگرانی** (کوئی فریق اپنے دعوے کی خود تصدیق نہیں کرتا)۔ بنیادی مقاصد: **شگفتگی** اور **استمرار**۔
- ساتھ پڑھیں:
  - **شواہد اور حسن نیت:**
    - [ذیلی باب 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*شہادت کا معیار جو تصدیق نشست اندراج کنندہ اور فریق کے بیانات پر لگاتی ہے*)
    - [نیک نیتی](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*صاف گوئی کا مفروضہ، درستگی کا نہیں*)؛
  - **اعتراض:**
    - [چیلنج پذیری](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) اور
    - [آرٹیکل XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*ریکارڈ پر اٹھایا اعتراض کسی دائر کرنے سے پہلے درج اور آگے بھیجا جاتا ہے*)
    - [سولہواں باب §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*فورم تک پہنچنے پر ریکارڈ کے اعتراضات*)
  - **وقت اور نقول:**
    - [سترھواں باب §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*درجوں کی مدت جسے تحویل بڑھا نہیں سکتی*) اور
    - [آرٹیکل XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*باہمی عمل پذیری، منتقلی اور اخراج کی سالمیت*) (*اپنے ریکارڈ کی نقل سے کیا خارج ہو سکتا ہے*)
    - [آرٹیکل XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*بروقت تصفیے اور تاخیر کی روک تھام کا معیار*)؛ اور
    - [ذیلی باب 15-D §4 حفاظت کے درجے اور جسمانی متبادل](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*ضروری ریکارڈ اور ان کی جسمانی نقول کے مقامات*)
- بعد کا حوالہ: [ذیلی باب 10-D §3 سوال ۲ صرف §7 اور اس حصے کے تحت درج ریکارڈ ناپتا ہے](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it)؛ [ذیلی باب 10-F حیثیت کا انضمام](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*سوال ۳ کے اثرات منسوب ریکارڈ تک پہنچتے ہیں*)۔

</details>

<br>

*سادہ الفاظ میں تحویل طے ہونے کے بعد پانچ قواعد ریکارڈ رکھنے والے صاحبان احساس اور دفاتر کی کارروائی طے کرتے ہیں۔ سابقہ اندراج کنندہ کا بیان جانچنے کے لیے شہادت ہے ([§8.1 اندراج کنندہ کے بیانات مواد ہیں](#81-recorder-statements-are-inputs))۔ ہر تبدیلی میں عامل، اختیار اور درخواست کنندہ کا نام آتا ہے ([§8.2 منسوب اندراج](#82-attributed-entry))۔ اعتراض وصولی کے دن درج اور آگے بھیجا جاتا ہے ([§8.3 حیثیتی ریکارڈ پر موصول اعتراض](#83-challenge-received-on-the-standing-record))۔ تحویل کا سوال انتظار کی وجہ نہیں اور تحویل ملکیت نہیں ([§8.4 تحویل تاخیر یا ملکیت نہیں](#84-custody-is-not-delay-and-custody-is-not-ownership))۔ بلند ترین نشستوں کے ریکارڈ کی ایک سے زیادہ خطوں میں جسمانی نقول ہیں اور ہر صاحب احساس اپنے ریکارڈ کی مصدقہ جسمانی نقل لاگت پر مانگ سکتا ہے ([§8.5 جسمانی متبادل نقل اور مصدقہ نقول](#85-physical-backup-and-certified-copies))۔*

