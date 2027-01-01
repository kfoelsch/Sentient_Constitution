<!-- locale: fa -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ماده XIX-A: حکمرانی چرخهٔ عمر و جداسازی محیط‌ها
<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- مبانی بالادستی: اصول فصل دو
  - [§4 ایمنی](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [زیرهستهٔ 8-B §4 ارزیابی گواهی‌سازی کل‌سامانه](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4)، از طریق
  - [زیرهستهٔ 8-B §6 ارزیابی‌های کف حقوق و حوزه‌ای](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)، و
  - [فصل دو §20 کاربرد یکپارچه](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریف‌ها (O · M · A · C)</span></strong></summary>

- [حکمرانی متناسب با طبقه‌بندی](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ریسک](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [پاسخ‌گویی](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*به زبان ساده: هرچه یک سامانه اهمیت بیشتری داشته باشد، نسخه‌هایی که ساخته، آزمایش و در واقعیت استفاده می‌شوند باید سخت‌گیرانه‌تر از هم جدا بمانند. برای سامانه‌های مهم‌تر، این یعنی زنجیره‌ای کامل از محیط‌های جداگانه. برای سامانه‌های محلی کوچک، جداسازی باید آن‌قدر باشد که یک تغییر بد نتواند آنچه مشارکت‌کنندگان در سامانه دارند خراب کند. در هر حال، هیچ چیزی که بیرون از نسخهٔ زنده اجرا می‌شود نباید برای دور زدن تدابیر حفاظتی آن به کار رود.*

این ماده کفِ یکپارچگی محیط‌ها را تعیین می‌کند:

- **سامانه‌های طبقهٔ A، طبقهٔ B و طبقهٔ C — جداسازی کامل:** این سامانه‌ها، بر اساس طبقه‌بندی در **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*سازوکار طبقه‌بندی سامانه‌ها*) و [زیرهستهٔ 8-A — طبقه‌بندی سامانه](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**، باید در محیط‌های جداگانه اجرا شوند؛ برای نمونه:
  - توسعه؛
  - آزمایش؛
  - آماده‌سازی؛
  - استفادهٔ زنده («تولید»); و
  - پایلوت‌ها، در صورت اقتضا.

  این محیط‌ها باید دارای موارد زیر باشند:
  - قواعد مکتوب برای انتقال تغییر از یک محیط به محیط بعدی؛
  - جداسازی واقعی میان محیط‌ها؛ و
  - کنترل‌هایی که مانع شوند چیزی که بیرون از محیط زنده اجرا می‌شود تدابیر حفاظتی محیط زنده را دور بزند.
- **سامانه‌های طبقهٔ L — جداسازی متناسب:** سامانهٔ طبقهٔ L به زنجیرهٔ کامل محیط‌های جداگانه نیاز ندارد. گردانندگان آن می‌توانند سامانه را در همان محل بسازند، آزمایش کنند و تغییر دهند، از جمله تغییرهای مکرر در قواعد، محتوا، تنظیمات و کد. اما باید:
  - هر تغییر را پیش از زنده‌شدن یا هم‌زمان با آن به اندازه‌ای بررسی کنند که آسیبی را که به‌طور معقول برای مشارکت‌کنندگان قابل پیش‌بینی است شناسایی کند؛
  - داده‌ها، هویت‌ها و هر چیز باارزشی را که مشارکت‌کنندگان در سامانه دارند از آسیب ناشی از تغییر بد یا آزمایشی ایمن نگه دارند؛ برای نمونه با پشتیبان‌هایی که قابل بازیابی باشند؛ و
  - از نسخهٔ آزمایشی یا تجربی برای دور زدن تدابیر حفاظتیِ لازم‌الاجرا برای سامانهٔ زنده استفاده نکنند.
- **سامانه‌های طبقهٔ P:** سامانه‌های دارای طبقه‌بندی معتبر **طبقهٔ P** تا زمانی که مهار شده‌اند از **مادهٔ XXIII** (*نوآوری، آزمایش و آزادی خلاق*) پیروی می‌کنند.
