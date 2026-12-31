<!-- locale: fa -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ماده XVII-F: تاب آوری و پایه خود درمانی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- [§4 ایمنی](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5 حقیقت](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریف‌ها (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [بازگشت پذیری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [قابلیت حسابرسی](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">اجرا (غیرالزام‌آور)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*به زبان ساده: وقتی مشکلی پیش می‌آید، یک سیستم باید متوجه آن شود، از گسترش آسیب جلوگیری کرده و بازیابی شود. اما «اصلاح خود» هرگز نمی‌تواند برای پنهان کردن اشتباه رخ داده، سلب بی‌صدا حقوق هر کسی، یا نادیده گرفتن یافتن دلیل شکست استفاده شود. اگر سیستمی مطمئن نیست تعمیر کار می کند، باید به جای حدس زدن، با خیال راحت متوقف شود.*

این ماده خط پایه بازیابی را از تشخیص تا بسته شدن علت ریشه ای تعیین می کند:

- **آنچه این نیاز دارد:** هر سیستم تحت پوشش این ماده باید بتواند از خرابی ها بازیابی کند. هر چه یک سیستم تأثیر بیشتری داشته باشد، سایرین بیشتر به آن وابسته هستند، و هرچه ریسک بیشتری داشته باشد، بازیابی آن باید قوی‌تر باشد. این در ادامه می آید [**10 طرح تاب آوری و خوددرمانی **](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) در **II** و [**خود درمانی**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) در **III**.
- **به موقع به مشکلات توجه کنید:** یک سیستم باید خطاها، کندی‌ها، خرابی‌های جزئی، و نقض محدودیت‌های قانون اساسی را به اندازه کافی سریع و به اندازه کافی مشهود تشخیص دهد تا استانداردهای ثبت رکورد را برآورده کند. **ماده XVIII-A** (*قابلیت حسابرسی و شواهد قابل مشاهده*) ([قابلیت حسابرسی](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). این در مورد خود فرآیند بازیابی صدق می کند، نه تنها برای عملیات عادی.
- **آسیب را در خود نگه دارید:** بازیابی باید میزان گسترش شکست را محدود کند. در حین بازیابی، یک سیستم نباید:
  - خرابی را به قطعات دیگر یا سیستم های دیگر منتقل کنید (نگاه کنید به [شکست آبشاری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure))
  - تغییر داده های ذخیره شده، اعتبارنامه ها، تعهدات، یا تنظیماتی که متعلق به افراد حساس، اپراتورها یا سایر سیستم ها هستند. **خارج** منطقه ای که اعلام کرده شکسته و در حال تعمیر است.
    - تنها استثنا، تغییری است که ثبت شده و قابل ردیابی برای هر کسی است که آن را تحت آن ایجاد کرده است **ماده XVIII-A** (*قابلیت حسابرسی و شواهد قابل مشاهده*) ([قابلیت حسابرسی](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) و در مواردی که دیگران به طور مادی تحت تأثیر قرار می گیرند، با اخطار متناسب، مجوز، یا انتقالی ارائه می شود که می توانند به چالش بکشند، مطابق با **IV**;
  - اختیارات خود را گسترش دهد - مجوزها، دسترسی یا دامنه اقداماتی که ممکن است انجام دهد - فراتر از آنچه قبل از شکست در اختیار داشت.
- **وقتی مطمئن نیستید، با خیال راحت شکست بخورید:** اگر مشخص نیست که تعمیر خودکار جواب می‌دهد، سیستم باید با خیال راحت متوقف شود، مشکل را جدا کند (قرنطینه) یا کنترل را به روشی منظم تحویل دهد، به جای اینکه تعمیری را که فقط حدس و گمان است انجام دهد. وقتی گزینه‌ها با هم برابر باشند، گزینه‌ای که راحت‌تر خنثی می‌شود، برنده می‌شود [برگشت پذیری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) ترجیح در **ماده XXI-B** (* اولویت حسابرسی، چالش و برگشت پذیری*).
- **بدون پوشش:** بازیابی خودکار نباید شواهد مورد نیاز برای یافتن علت وقوع شکست را پنهان کند، پاک کند یا به تأخیر بیاندازد **ماده XXI** (*تحلیل علت ریشه و پاسخ تطبیقی*).
  - هر اقدام بازیابی، هر تلاش برای بازیابی، و هر تلاش بازیابی که متوقف شده یا مسدود شده است، باید خودش در زیر ثبت شود **ماده XVIII-A** (*قابلیت حسابرسی و شواهد قابل مشاهده*)، و هر کدام را می توان به چالش کشید (نگاه کنید به [قابل رقابت](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **حقوق در حالت کاهش یافته محافظت می شود:** هنگامی که یک سیستم در حالت کاهش یافته یا پشتیبان اجرا می شود، همچنان باید از آن محافظت کند **IV** طبقه حقوق. اگر نمی تواند، باید به جای اینکه بی سر و صدا این حمایت ها را کاهش دهد، مشکل را آشکارا تشدید کند.
  - تضعیف بی سر و صدا حمایت های حقوق بشر به نام "خود درمانی" نقض این قانون اساسی است. چنین مواردی در ذیل است **ماده XVII-C** (*نهی از اعتماد باطل و توکل گمراه کننده*) (نهی از اعتماد باطل) و **ماده XXXIII** (*حکومت گذار، تداوم و پایه گذاری مجدد*) (حکومت گذار).
- **محدودیت های سیستم هایی که به تنهایی عمل می کنند:** وقتی یک سیستم با استقلال بالا خودش را تعمیر می کند، **ماده XVII-E** (*سیستم های با استقلال بالا و یکپارچگی فرآیند با واسطه ابزار*) اعمال می شود.
  - قدرت بازیابی ممکن است هرگز برای دور زدن حق هر کسی برای به چالش کشیدن استفاده نشود (نگاه کنید به [قابل رقابت](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability))، چالش های زیر **ماده XVII-A** (*پایه قابلیت اطمینان و اعتماد*)، یا بررسی مستقل زیر **ماده XVIII** (*حسابرسی، شفافیت و تأیید مستقل*).
- **راه حل یک راه حل نیست:** اگر بازیابی خودکار سیستم را دوباره راه اندازی کند اما یک نقص شناخته شده هنوز وجود دارد، وضعیت سیستم موقت است، نه نهایی. باید حمل کند:
  - یک وظیفه باز برای یافتن علت اصلی در زیر **ماده XXI** (*تحلیل علت ریشه و پاسخ تطبیقی*)؛
  - یک جدول زمانی افشا شده برای زمانی که انتظار می رود نقص برطرف شود، در زیر **ماده XVIII-A** (*قابلیت حسابرسی و شواهد قابل مشاهده*).
- **بدون تاخیر بی پایان:** پایین نگه داشتن حجم کاری اپراتورها (نگاه کنید به [بار قابل اجتناب](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) و [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) نباید به عنوان دلیلی برای به تعویق انداختن، به طور نامحدود، رفع نقص هایی که بر ایمنی یا سطح حقوق تأثیر می گذارد، استفاده شود.
