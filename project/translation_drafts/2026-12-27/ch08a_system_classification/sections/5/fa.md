<!-- locale: fa -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. آزمون‌های رده سامانه

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- **ارجاع موضوعی:**
  - [§3](#3-how-to-classify-a-system) (*چگونه سامانه را رده‌بندی کنیم*).
  - [§6](#6-dependency-types-dep-ap) (*انواع وابستگی*، که اغلب با رده سامانه منطبق‌اند).
  - [§3.3 بازه‌های زمانی بقا](#33-survival-timeframes)، [زیرمجموعه 8-G §9.1 شکست و تاب‌آوری](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) و [زیرمجموعه 8-G §9.2 تداوم](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*حکمرانی رده‌بندی، افشا و اعتراض*).
- **همراه با این بخوانید:**
  - **اصطلاحات اجرا:**
    - **فهم‌پذیری و افشا:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*امانت‌داری فهم‌پذیری و پیچیدگی*)؛ **ماده XX** (*امانت‌داری فهم‌پذیری و پیچیدگی*)؛
      - **CJS-3.120 §8** (*مشارکت: اصطلاحات فهم‌پذیری و دسترس‌پذیری شناختی*)–
      - **CJS-3.120 §10** (*مشارکت: اصطلاحات کفایت افشا و مشاهده‌پذیری*)،
    - **راستی‌آزمایی (رده C):** **CJS-3.110 §5** (*نظارت: اصطلاحات راستی‌آزمایی مستقل و صداقت ادعا*)؛
    - **تداوم:**
      - **CJS-3.130 §16** (*تداوم: اصطلاحات سلامت وابستگی و افشا*)،
      - **CJS-3.130 §19** (*تداوم: اصطلاحات افت تدریجی و سلامت شیوه شکست*)،
      - **CJS-3.130 §21** (*تداوم: اصطلاحات استحکام در برابر خصومت و مقاومت در برابر سوءاستفاده*).
  - [CS-19.305 §11 حکمرانی یکپارچه خطر (رده A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab)؛ **CJS-3.125 §15** (*صداقت سابقه رده‌بندی بااهمیت*).
  - [خطر وجودی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk)؛ [شکست آبشاری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure)؛ [§4 معنای محلی «سیستمی»](#cs-local-systemic-classification-language).

</details>

<br>

*به زبان ساده: این آزمون کامل هر رده سامانه، از رده A تا رده P است. جدول مقایسه بخش پیشین نسخه کوتاه آن است.*

این بخش فقط تعیین می‌کند کدام رده سامانه مناسب است. جدول‌های بعدی نشان می‌دهند پس از آن برای هر رده، از A تا P، چه می‌آید:

- [§6 انواع وابستگی (Dep-A–P)](#6-dependency-types-dep-ap): دومین یافته‌ای که باید کنار رده سامانه ثبت شود
- [زیرمجموعه 8-G وظایف بر پایه رده سامانه](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): وظایفی که طرف بهره‌بردار باید برای سامانه در هر رده انجام دهد و میزان سخت‌گیری آن‌ها
- [§8 رده‌بندی مجدد](#8-reclassification): زمان آزمون مجدد سامانه و چگونگی رفتن آن به رده بالاتر
