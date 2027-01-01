<!-- locale: fa -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>

### 6. طبقه‌بندی به‌عنوان متولی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست:
  - **تدوین و نقش‌ها:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*تدوین و نقش‌ها*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*تدوین و نقش‌ها*);
    - [متولی سامانه حیاتی](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [نقش تولیت](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **طبقات:**
    - [زیربخش 8-A §6 انواع وابستگی](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [زیربخش 8-A §4 تعیین طبقه سامانه](subcore_08.010_system_classification.md#4-finding-the-system-class).
- پایین‌دست: [§7 سطوح اهمیت تولیت](#7-stewardship-criticality-levels); [رابطه با طبقات سامانه](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- همراه با:
  - [زیربخش 8-A §3.3 بازه‌های زمانی بقا](subcore_08.010_system_classification.md#33-survival-timeframes), [زیربخش 8-G §9.1 شکست و تاب‌آوری](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience)، و [زیربخش 8-G §9.2 تداوم](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*طبقات*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*سطوح اهمیت تولیت*).

</details>

<br>

*به زبان ساده: جایگاه متولی از طبقه سامانه‌ای پیروی می‌کند که عملاً اداره یا بازیابی می‌کنید یا دسترسی به آن را کنترل می‌کنید. طبقه A یا B یا وابستگی Dep-A یا Dep-B آن‌ها شما را متولی سامانه حیاتی می‌کند. طبقه C فقط وقتی صدق می‌کند که به گلوگاه تبدیل شده باشید. چهار آزمون زیر این رابطه را اثبات می‌کنند و طرح طبقه‌بندی دومی نیستند.*

نقش [متولی سامانه حیاتی](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) تعیین می‌کند چه کسی متولی محسوب می‌شود. این بخش آزمون‌های سطح سامانه را برای تعیین جزئیات آن نقش می‌افزاید. میزان وظایف در [سطوح اهمیت تولیت](#7-stewardship-criticality-levels) تعیین می‌شود.

آزمون‌ها از [سابقه طبقه‌بندی سامانه](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) سامانه متأثر، یعنی **طبقه اثر** آن ([تعیین طبقه سامانه](subcore_08.010_system_classification.md#4-finding-the-system-class)) و **انواع وابستگی** آن ([انواع وابستگی](subcore_08.010_system_classification.md#6-dependency-types-dep-ap))، استفاده می‌کنند. این‌ها مقیاس جداگانه‌ای برای طبقه سامانه نمی‌سازند. قواعد مالکیت و زنجیره در [رابطه با طبقات سامانه](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes) است.

سازمان در صورت درستی هر یک از موارد زیر **متولی سامانه حیاتی** است:

- **متولی سامانه طبقه A یا B است:** تولیت یعنی اداره، حکمرانی، بازیابی یا داشتن اختیار ماهوی بر سامانه.
- **متولی وابستگی Dep-A یا Dep-B سامانه طبقه A یا B است:** این شامل جزء متمرکز، لایه زیرساخت یا مسیر بازسازی است که سامانه بدون آن نمی‌تواند کار کند، بازیابی یا اداره شود. بنگرید به [وابستگی Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) و [وابستگی Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **متولی سامانه یا وابستگی طبقه C است و دست‌کم یک شاخص رابطه زیر را دارد:** این مورد طبقه C مشروط است.
  - **گلوگاه‌ها:** سازمان معمولاً برای وابستگان طبقه A یا B، یا هماهنگی طبقه C که موجودات آگاه نمی‌توانند در زمان لازم عملاً جایگزین کنند، گلوگاه است.
  - **آسیب قابل مقایسه:** این مورد همچنین زمانی صدق می‌کند که شکست یا کناره‌گیری سازمان به وابستگان تقریباً به اندازه شکست طبقه B آسیب بزند و نتوانند حتی در حالت‌های تنزل‌یافته کارکرد اصلی را حفظ کنند.

قواعد دیگر:

- بهره‌بردار طبقه C که شاخص رابطه را ندارد تابع وظایف عادی طبقه سامانه در [وظایف بر حسب طبقه سامانه](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) می‌ماند و **CS-19.305** (*تولیت سامانه حیاتی*) بر آن افزوده نمی‌شود.
- اگر لایه طبقه C برای کارکرد طبقه A یا B ضروری شده باشد، سامانه را طبق [طبقه B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) دوباره طبقه‌بندی و فرض طبقه A یا B را اعمال کنید.
- طبقات L و P به‌تنهایی سازمانی را متولی نمی‌کنند.

**شاخص‌های رابطه.** هر یک برای نشان دادن رابطه A/B یا C مشروط کافی است. هیچ‌یک جای تعیین طبقه سامانه را نمی‌گیرد:

- کنترل انحصاری یا بسیار متمرکز بر عملیات، نگهداری یا اجزای حیاتی دارد.
- دانش، دسترسی یا اختیاری دارد که هیچ‌کس دیگر برای تداوم یا بازیابی نمی‌تواند فراهم کند.
- گلوگاه مسیرهای مداخله، غلبه بر کنترل یا بازسازی است که در زمان لازم نمی‌توان از آن گذشت.
- شکست آن خطر سطح سامانه‌ای قابل مقایسه با شکست جزئی طبقه سامانه متأثر ایجاد می‌کند.

**نه هر عرضه‌کننده.** عرضه‌کننده [وابستگی Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) یا [وابستگی Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) یا هر مشارکت‌کننده محدود و جایگزین‌پذیر دیگری صرف حضور در زنجیره وابستگی A/B متولی نمی‌شود.
