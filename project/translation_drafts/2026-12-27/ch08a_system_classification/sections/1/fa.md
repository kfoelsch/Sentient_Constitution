<!-- locale: fa -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. هدف، نقش و دامنه

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [فصل هشتم گواهی هم‌راستایی سامانه](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000)؛ [زیرمجموعه 8-B ارزیابی گواهی هم‌راستایی سامانه](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- همراه با این بخوانید:
  - [خطر](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [اثر بااهمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [وابستگی](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)؛ و
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*سازوکار رده‌بندی سامانه*).

</details>

<br>

*به زبان ساده: این پرونده نشان می‌دهد چه میزان از منافع و پیامدها به یک سامانه وابسته است. هر سامانه بر پایه آثار واقعی یک رده اثر و یک نوع وابستگی می‌گیرد و رده آن میزان بررسی، وظایف و مراقبت امانت‌دارانه‌اش را در سراسر قانون اساسی تعیین می‌کند.*

**هدف:** زیرمجموعه 8-A یک معیار قانون اساسی برای رده‌بندی سامانه‌ها بر پایه خطر، اثر و وابستگی واقعی تعیین می‌کند تا وظایف، نظارت و مراقبت امانت‌دارانه متناسب با آنچه در معرض خطر است باشند.

**نقش:** جایگاه آن:

- [فصل هشتم گواهی هم‌راستایی سامانه](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) و [زیرمجموعه 8-B — گواهی هم‌راستایی سامانه — ارزیابی](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) رده‌بندی سامانه را در گواهی‌دهی و بازبینی به کار می‌برند.
- [تعاریف بنیادین فصل سوم](core_03.000_definitions_home.md#chapter-three-foundational-definitions) مرجع تعاریف رسمی *خطر*، *اثر بااهمیت* و *وابستگی* است؛ این زیرمجموعه تعیین می‌کند سامانه‌ها با استفاده از آن معانی چگونه رده‌بندی شوند.
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*سازوکار رده‌بندی سامانه*) مرجع رویه‌های ثبت، افشا، حسابرسی و اعتراض به رده‌بندی است. §9 (*رویه ساده اعتراض به رده‌بندی*) نحوه رسیدگی به اعتراض درباره [اهمیت خاص حوزه](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) را در این مسیر تعیین می‌کند.
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*امانت‌داری سامانه حیاتی*) وظایف امانت‌دار را تعیین می‌کند. [زیرمجموعه 9-A §6 رده‌بندی به‌عنوان امانت‌دار](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) مشخص می‌کند چه کسی امانت‌دار است.

**دامنه زیرمجموعه:** این زیرمجموعه شامل موارد زیر است:

- **رده‌بندی سامانه:**
  - [§3 چگونه سامانه را رده‌بندی کنیم](#3-how-to-classify-a-system) گام‌ها، مرزهای سامانه، ابعاد اصلی (خطر، اثر، وابستگی و آثار تجمیعی)، بازه‌های بقا، اهمیت حیاتی عملیاتی و پویایی‌های زمانی و خصمانه را تعیین می‌کند؛
  - [§4 تعیین رده سامانه](#4-finding-the-system-class) ترتیب آزمون‌ها، قاعده بالاترین رده قابل اعمال و خط خطر را تعیین می‌کند و پنج رده اثر را بر اساس خطر، اثر و وابستگی مقایسه می‌کند؛
  - [§5 آزمون‌های رده سامانه](#5-the-system-class-tests) آزمون کامل **رده A**، **رده B**، **رده C**، **رده L** و **رده P** را بیان می‌کند؛
  - [§6 انواع وابستگی (Dep-A–P)](#6-dependency-types-dep-ap) دسته‌های استاندارد اتکا (**Dep-A** تا **Dep-P**) را تعریف می‌کند؛
- **وظایف و رده‌بندی مجدد:**
  - [§7 وظایف هر رده سامانه](#7-duties-for-each-system-class) به وظایف متناسب با رده اشاره می‌کند که [زیرمجموعه 8-G وظایف بر پایه رده سامانه](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) آن‌ها را تعیین می‌کند؛
  - [§8 رده‌بندی مجدد](#8-reclassification) تعیین می‌کند سامانه چه زمانی دوباره ارزیابی شود، ارزیابی تا چه حد عمیق باشد، چه چیزی آن را به رده بالاتر ببرد و افراد درون آن چگونه عبور از یک حد را گزارش کنند؛
- **اعتراض‌ها و نمونه‌ها:**
  - [§9 رویه ساده اعتراض به رده‌بندی](#9-light-classification-challenge-procedure) تعیین می‌کند چگونه بدون تعطیل کردن کسی به رده‌بندی اعتراض شود؛ و
  - [§10 نمونه‌های کاربرد عادی](#10-ordinary-application-examples) نشان می‌دهد آزمون‌ها چگونه بر بازارها، سکوها و دیگر واسطه‌ها اعمال می‌شوند.
