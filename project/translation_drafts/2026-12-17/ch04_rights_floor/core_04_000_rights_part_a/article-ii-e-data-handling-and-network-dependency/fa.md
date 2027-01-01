<!-- locale: fa -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### مقاله II-E: مدیریت داده و وابستگی شبکه
<details>
<summary><strong><span style="color: #2563eb;">ردگیری</span></strong></summary>

- بالادست: اصول: فصل دوم
  - [§4 ایمنی](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [§12.1 اصول مبادله اصلی](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)، و
  - [زیرساختار 8-B §4 ارزیابی گواهینامه کل سیستم](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) تا
  - [زیرساختار 8-B §6 ارزیابی حقوق طبقه و دامنه](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- بخوانید با: [مقاله XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*حقوق قابل حمل*).
- همراه بخوانید: **[زیرساختار 4-A — انواع داده](subcore_04.010_data_types.md#subcore-4-a-data-types)**, به‌ویژه [زیرساختار 4-B §7.2 گردآوری حیاتی برای تداوم و قابلیت برون‌بری](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); سابقه انواع داده سامانه طبق این بخش نگهداری می‌شود [CS-4.305 §8 حاکمیت سابقه انواع داده سامانه](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- با موارد زیر بخوانید: **CJS-3.130 §17** (*شرایط قابلیت همکاری، قابلیت حمل، و یکپارچگی خروج*) و **CJS-3.130 §18** (*شرایط حفظ داده و یکپارچگی چرخه عمر*).
- با: [مقاله IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*حقوق داده تجربی و مشتق شده*) بخوانید - مالکیت داده و سهم سایر مخاطبان در همان داده ها.
- همراه با: **مقاله شانزدهم** (*حسابرسی، شفافیت، و تأیید مستقل*) و [حفظ شواهد](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) - سوابقی است که حذف نباید از بین برود.
- بخوانید با: **مقاله XXXIII-A** (*پذیرش مرحله ای و حقوق-طبقه پیوستگی*) ([نگهداری بیش از حذف برای افراد محتمل](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعاریف (O · M · A · C)</span></strong></summary>

- [وابستگی](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [اهمیت مادی](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [نیاز](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [حریم خصوصی (اطلاعاتی)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [رضایت](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*به زبان ساده: هر محصولی که داده‌های مربوط به شما را جمع‌آوری می‌کند باید به شما بگوید که چه چیزی را جمع‌آوری می‌کند، چرا، و چگونه آن را حذف می‌کند - و وقتی درخواست می‌کنید باید آن را حذف کند، به استثنای مواردی که باید سوابق برای محافظت از دیگران یا مسئول نگه داشتن شخصی نگهداری شود. هنگامی که یک محصول برای کار کردن به سرورهای اپراتور نیاز دارد، اپراتور باید از قبل این را بگوید و نباید داده های شما را به دام بیندازد.*

این مقاله طبقات مربوط به مدیریت داده های محصول، اطلاعیه جمع آوری، حذف و وابستگی به شبکه را مشخص می کند:

- **مدیریت داده:** بهره‌برداران باید داده‌ها را طبق این ماده و الزامات [زیرساختار 4-A — انواع داده](subcore_04.010_data_types.md#subcore-4-a-data-types) طبقه‌بندی و مدیریت کنند، از جمله:
  - قواعد اطلاع‌رسانی و حذف در [زیرساختار 4-B §7.3 اطلاع‌رسانی گردآوری و حذف](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion)؛ و
  - قواعد برون‌بری حیاتی برای تداوم در [زیرساختار 4-B §7.2 گردآوری حیاتی برای تداوم و قابلیت برون‌بری](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).
- **اطلاعیه جمع آوری داده ها:** تولیدکنندگان و اپراتورهای هر محصول، دستگاه یا سرویسی که داده های مربوط به افراد را جمع آوری، استنباط یا انتقال می دهد، باید قبل از شروع جمع آوری و به شکلی که بتوانند پیدا کنند و بفهمند، به آنها بگویند:
  - چه داده هایی جمع آوری یا استنباط می شود.
  - هدف هر نوع داده؛
  - چه کسی آن را دریافت می کند.
  - چه مدت نگهداری می شود.
  - چگونه آن را ببینیم و چگونه آن را حذف کنیم.

  عمق اعلان با **اهمیت مادی** و حساسیت داده ها مقیاس می شود، اما هیچ محصول جمع آوری داده مستثنی نیست. داده ها نباید برای هدفی استفاده شوند که فاش نشده است. یک هدف جدید ابتدا به اطلاعیه جدید نیاز دارد و در جایی که **رضایت** لازم است، رضایت جدید لازم است.
- **حق حذف:** مخاطبین ممکن است نیاز به حذف داده های مربوط به خود، از جمله داده های مشتق شده یا استنتاج شده از آن داشته باشند. در صورت درخواست، اپراتور باید:
  - داده‌ها را در مهلت اعلام‌شده حذف کند:
    - **سقف:** حداکثر ظرف **۱۴ روز**، یعنی حد بیرونی رده B در [فصل شانزدهم §5 حل‌وفصل به‌موقع، سطوح اهمیت و انضباط ضد تأخیر](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*طبقه‌بندی فوریت و مقیاس زمانی*)، صرف‌نظر از رده بهره‌بردار یا سامانه. این مدت سقف است، نه هدف؛
    - **سریع‌تر در صورت تداوم آسیب:** اگر خودِ ادامه وجود داده در موضوعی از رده A یا B آسیب ایجاد کند، هدف پذیرش رده متناظر اعمال می‌شود؛
    - **توقف‌ها:** اگر نگهداری قانونی شامل داده باشد یا داده به موضوعی باز مربوط باشد، ساعت حذف متوقف می‌شود و پس از پایان نگهداری یا بسته‌شدن موضوع از همان‌جا ادامه می‌یابد. بهره‌بردار باید در مهلت پذیرش رده متناظر، توقف و دلیل آن را به درخواست‌کننده اطلاع دهد.
  - درخواست را به همه کسانی که داده ها را با آنها به اشتراک گذاشته ارسال کنید. و
  - تأیید کنید که چه چیزی حذف شده است.

  حذف باید واقعی باشد: مخفی کردن، پرچم گذاری یا تعلیق داده ها در حالی که قابل استفاده نگه داشتن آنها حذف نیست. در مواردی که حذف کامل از نظر فنی امکان پذیر نیست، داده ها باید به طور غیرقابل برگشت شناسایی شوند.

  یک اپراتور ممکن است داده ها را فقط در جایی که **نیاز** به یکی از این دلایل نیاز داشته باشد نگه دارد:
  - حفظ شواهد، حسابرسی، یا نگهداری قانونی تحت **ماده شانزدهم** (*حسابرسی، شفافیت، و تأیید مستقل*) و [حفظ شواهد](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation).
  - حقوق خود شخص دیگری در همان داده ها تحت **ماده IX-B** (*حقوق داده های تجربی و مشتق شده*)؛
  - سوابق رسمی مورد نیاز این قانون اساسی، مانند [Act Records](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)، [Standing Records](definitions/subcore_03.accountability_standing.md#defa312-standing-record)، و سوابق مورد نیاز برای [Attribution Integrity](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity).
  - وظایف حفظ بر اساس **ماده XXXIII-A** (*پذیرش مرحله ای و حقوق-طبقه پیوستگی*) که در آن یک شاخص احساسی معتبر ثبت شده است. یا
  - عملکرد محصولی که فرد باهوش هنوز می‌خواهد، فقط با **رضایت** مداوم آنها حفظ می‌شود. درخواست حذف آن رضایت را برای داده هایی که پوشش می دهد پس می گیرد.

  باید به چیزی که دلیل نیاز دارد محدود شود و برای هیچ چیز دیگری استفاده نشود. باید به شخص آگاه گفته شود که چه چیزی، چرا و برای چه مدت نگه داشته شده است، و ممکن است تصمیم را بر اساس **ماده سیزدهم-الف** (*پایه قابلیت اطمینان و اعتماد*) به چالش بکشد.
- **وابستگی شبکه:** برای محصولاتی که استفاده اصلی قانونی آنها به خدمات شبکه تحت کنترل اپراتور بستگی دارد، اپراتورها باید قبل از هرگونه تعهد الزام آور مادی، همه موارد زیر را افشا کنند. محدوده مورد نیاز متناسب با **اهمیت مادی** و وابستگی است:
  - آنچه به دسترسی مداوم اپراتور نیاز دارد.
  - در صورت پایان یافتن سرویس، چه چیزی کاهش می یابد یا شکست می خورد.
  - جایی که داده ها در آن قرار دارند.
  - چه قابلیت حمل وجود دارد.
  - اقدامات پیوستگی وجود دارد.

  نباید داده‌های حساس حساس پیوستگی را در اشکالی که نمی‌توان از طریق پیوستگی و مسیرهای صادراتی صادر، انتقال یا انتقال داد جمع‌آوری یا نگهداری کنند. استثنا در مواردی است که **ضرورت** مستلزم محرمانه بودن، امنیت یا عدم افشای قانونی است. در این صورت، محدودیت، دامنه آن، و هر مسیر صادراتی جایگزین قانونی باید قبل از تعهد افشا شود.

