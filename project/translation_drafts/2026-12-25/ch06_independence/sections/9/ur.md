<!-- locale: ur -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. عمل کے ریکارڈز اور قابل انتساب حوالگیاں

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">سراغ رسانی</span></strong></summary>

- سابقہ بنیادیں:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [مادی طور پر پابند عمل کا ریکارڈ](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [قابل انتساب عمل](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [انتساب کی سالمیت](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [ریکارڈ کی سالمیت](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- بعد کے استعمال: [CS-19.305 §10 قابل معائنہ قابل انتساب عمل](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — مشترکہ نشستوں کے قواعد](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*مشین سے جانچی جانے والی بنیادی شکل، عمل کی مدد، دوسری تعریف نہیں*).
- ساتھ پڑھیں: [§5 غلط نشست کو معاملہ بھیجنا](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*سادہ الفاظ میں: ہر مادی طور پر پابند عمل کا ایک عمل ریکارڈ ہوتا ہے جو دکھاتا ہے کہ کیا ہوا، ہر نشست پر کون تھا، کیا فیصلہ ہوا اور چیلنج کہاں بھیجا جائے۔*

ہر مادی طور پر پابند عمل کا قابل شناخت [مادی طور پر پابند عمل کا ریکارڈ](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) (**عمل کا ریکارڈ**) ہونا لازم ہے۔ عمل کا ریکارڈ کسی ایک قابل اطلاق کارروائی کے مخصوص سرکاری ریکارڈ میں شامل ہو سکتا ہے یا قابل انتساب، سالمیت محفوظ رکھنے والے باہم مربوط سرکاری ریکارڈز کے مجموعے میں۔ اگر موجودہ سرکاری ریکارڈ یا منسلک مجموعہ تمام مطلوبہ عناصر واضح طور پر شناخت کرے، ان کے روابط اور ورژن کی تاریخ محفوظ رکھے، اور مجاز سرکاری ریکارڈ کے راستے سے دستیاب ہو تو الگ نقل درکار نہیں۔

عمل کے ریکارڈ میں کم از کم یہ شناخت ہونا ضروری ہے:

- مستقل ریکارڈ شناخت، موجودہ ورژن، اور تخلیق و تبدیلی کے اہم وقت کے نشانات؛
- عمل، اس کا مادی دائرہ، حیثیت اور حاکم اختیار؛
- ابتدائی نشست، حامل اور اختیار؛
- تصدیق یا اجازت کی نشست، حامل، حاکم معیار، تعین، اہم شرائط یا وجوہات اور تعین کا وقت؛
- ریکارڈ کی نشست، حامل، تحویل کا اختیار اور درج شدہ ورژن؛
- چیلنج کی نشست یا شائع شدہ چیلنج کا راستہ اور موجودہ چیلنج یا اصلاح کی حالت؛
- ہر تفویض، دستبرداری، متبادل، مجاز یکجائی یا ہنگامی انحراف؛ اور
- عمل کی ازسرنو تشکیل کے لیے ضروری مادی ثبوت اور ریکارڈ روابط، حوالگیاں، انکار، شرائط، غیر حل شدہ اعتراضات، مدتیں، منسوخ شدہ ورژن اور اصلاحات۔

کوئی عمل اس کم از کم معیار سے زیادہ تقاضے رکھ سکتا ہے، مثلاً اپنے کام کی نوعیت کے مطابق اضافی یا زیادہ سخت خانے۔ وہ اوپر دی گئی کسی چیز کو چھوڑ یا اس سے متصادم نہیں ہو سکتا، اور ریکارڈ ایسی صورت میں نہیں رکھ سکتا جس سے عمل کی بازتعمیر ممکن نہ رہے۔

رازداری، محرمانگی اور سلامتی کے جائز قواعد طے کرتے ہیں کہ محفوظ مواد کون دیکھ سکتا ہے اور اسے کس طرح بانٹا جائے گا۔ جب کسی مجاز جائزہ کار کو اقدام کی جانچ، چیلنج، اصلاح یا تلافی کے مطالبے کے لیے سرکاری ریکارڈ درکار ہو، تو یہ قواعد کبھی بھی سرکاری ریکارڈ مٹانے یا اسے ناقابلِ استعمال بنانے کا جواز نہیں بنتے۔

لاگز بتاتے ہیں کہ کس نے کیا کیا، مگر وہ بذات خود یہ ثابت نہیں کرتے کہ اقدام درست تھا۔ عمل کرنے والی باشعور ہستی یا نظام کا بنایا ہوا لاگ، دستخط، ماڈل ٹریس، جانچ فہرست یا توثیق محدود کردار رکھتی ہے:

- یہ مواد ثبوت فراہم کر سکتا ہے یا عمل کے ریکارڈ سے منسلک کیا جا سکتا ہے۔
- یہ مواد آزاد جائزے اور فیصلے یا خود سرکاری عمل کے ریکارڈ کی جگہ نہیں لے سکتا۔
