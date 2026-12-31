<!-- locale: ur -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. نظام کی جماعت کے امتحانات

<details>
<summary><strong><span style="color: #2563eb;">حوالہ جاتی سلسلہ</span></strong></summary>

- **موضوع کی رہنمائی:**
  - [§3](#3-how-to-classify-a-system) (*نظام کی درجہ بندی کیسے کریں*)۔
  - [§6](#6-dependency-types-dep-ap) (*انحصار کی اقسام* — اکثر نظام کی جماعت سے ملتی ہیں)۔
  - [§3.3 بقا کی مدتیں](#33-survival-timeframes)، [ذیلی باب 8-G §9.1 ناکامی اور لچک](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience)، اور [ذیلی باب 8-G §9.2 تسلسل](subcore_08.070_duties_by_system_class.md#92-continuity)۔
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*درجہ بندی کی حکمرانی، افشا اور چیلنج*)۔
- **اس کے ساتھ پڑھیں:**
  - **نفاذ کی اصطلاحات:**
    - **قابل فہم ہونا اور افشا:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*قابل فہم ہونے اور پیچیدگی کی امانت داری*)؛ **آرٹیکل XX** (*قابل فہم ہونے اور پیچیدگی کی امانت داری*)؛
      - **CJS-3.120 §8** (*شرکت: قابل فہم ہونے اور ذہنی رسائی کی اصطلاحات*)–
      - **CJS-3.120 §10** (*شرکت: افشا کی کفایت اور مشاہدہ پذیری کی اصطلاحات*)،
    - **تصدیق (جماعت C):** **CJS-3.110 §5** (*نگرانی: آزاد تصدیق اور دعووں کی دیانت کی اصطلاحات*)؛
    - **تسلسل:**
      - **CJS-3.130 §16** (*تسلسل: انحصار کی سالمیت اور افشا کی اصطلاحات*)،
      - **CJS-3.130 §19** (*تسلسل: تدریجی زوال اور ناکامی کی صورتوں کی سالمیت کی اصطلاحات*)،
      - **CJS-3.130 §21** (*تسلسل: مخالفت کے مقابل مضبوطی اور غلط استعمال کی مزاحمت کی اصطلاحات*)۔
  - [CS-19.305 §11 مربوط خطرے کی حکمرانی (جماعت A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab)؛ **CJS-3.125 §15** (*اہم درجہ بندی ریکارڈ کی دیانت*)۔
  - [وجودی خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk)؛ [مسلسل پھیلنے والی ناکامی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure)؛ [§4 مقامی ”نظامی“](#cs-local-systemic-classification-language)۔

</details>

<br>

*سادہ الفاظ میں: جماعت A سے P تک ہر نظامی جماعت کا مکمل امتحان یہ ہے۔ پچھلے حصے کا موازنہ جدول اس کا مختصر بیان ہے۔*

یہ حصہ صرف طے کرتا ہے کہ کون سی نظامی جماعت موزوں ہے۔ بعد کے جدول بتاتے ہیں کہ A سے P تک ہر جماعت کے لیے آگے کیا ہے:

- [§6 انحصار کی اقسام (Dep-A–P)](#6-dependency-types-dep-ap): نظام کی جماعت کے ساتھ درج کیا جانے والا دوسرا نتیجہ
- [ذیلی باب 8-G نظامی جماعت کے مطابق فرائض](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): ہر جماعت میں نظام کے لیے منتظم فریق کے فرائض اور ان کی سختی
- [§8 دوبارہ درجہ بندی](#8-reclassification): نظام کو دوبارہ کب جانچنا ہے اور وہ اونچی جماعت میں کیسے جاتا ہے
