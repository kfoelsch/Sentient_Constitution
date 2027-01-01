<!-- locale: fa -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### ماده XIX-B: استقرار تدریجی و برگشت‌پذیری
<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- اصول بالادستی: فصل دوم
  - [§4 ایمنی](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [§12.1 اصول بنیادین موازنه](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)، و
  - [زیرمجموعه 8-B §4 ارزیابی گواهی کل سامانه](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) از طریق
  - [زیرمجموعه 8-B §6 ارزیابی‌های کف حقوق و حوزه‌ها](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریف‌ها (O · M · A · C)</span></strong></summary>

- [برگشت‌پذیری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [خطر](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [تناسب](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*به زبان ساده: سامانه‌های مهم باید تغییرات را مرحله‌به‌مرحله منتشر کنند، هر گام را ثبت کنند و راهی برای بازگرداندن آن داشته باشند. سامانه‌های محلی کوچک می‌توانند مکرر و یک‌باره تغییر کنند، به شرط آنکه به مشارکت‌کنندگان اطلاع داده شود، تغییر بد به‌سرعت برگشت‌پذیر باشد و آنچه مشارکت‌کنندگان به دست آورده‌اند بی‌هشدار از دست نرود. اگر بازگرداندن کامل ممکن نیست، باید برنامه‌ای برای مهار زیان یا جبران آن وجود داشته باشد.*

برای سامانه‌های **رده A، رده B و رده C**، تغییری که دامنه اثر سامانه را گسترش دهد یا افراد بیشتری را به آن وابسته کند، باید در گام‌های ثبت‌شده پیش برود. هر گام باید توجیه و مکتوب شود، از **[CS-4.345 — چرخه عمر سامانه](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** پیروی کند و هر جا شدنی است راهی برای بازگرداندن و مهار تغییر دربر داشته باشد.

- **تغییرهای مکرر (رده L):** سامانه رده L می‌تواند تغییرها را پی‌درپی — حتی روزانه — منتشر کند و لازم نیست آنها را مرحله‌ای اجرا کند، به شرط آنکه:
  - تغییرهایی که به‌طور مادی بر مشارکت‌کنندگان اثر می‌گذارند — بر کارهایی که می‌توانند انجام دهند، دارایی‌هایشان یا قواعد بازی و کارشان — حداکثر تا زمان اجرایی‌شدن به آنان اعلام شود (معمولاً ثبت عمومی تغییرها کافی است)؛
  - تغییر بد به‌سرعت قابل بازگرداندن یا اصلاح باشد؛
  - تغییر، دستاورد یا چیزی را که مشارکت‌کنندگان ساخته‌اند — مانند پیشرفت، جایگاه، اقلام ارزشمند یا اعتبار — بدون اطلاع و راهی برای طرح اختلاف از آنان نگیرد؛ و
  - تغییری که آثار سامانه را از دامنه محدودش فراتر ببرد یا مشارکت‌کنندگان را به شیوه‌ای دشوار برای ترک، وابسته کند، بازبینی رده سامانه را طبق **CS-8.305** (*سازوکار طبقه‌بندی سامانه*) و **زیرمجموعه 8-A** (*طبقه‌بندی سامانه*) فعال کند. تا پایان بازبینی، تغییر تابع قواعد رده بالاتر است.
- **راه‌های بازگرداندن (همه رده‌ها):** سامانه‌ها باید متناسب با زیانی که ممکن است ایجاد کنند، راه‌هایی برای بازگرداندن زیان داشته باشند. این راه‌ها شامل موارد زیر است:
  - بازگرداندن نسخه یا وضعیت پیشین؛
  - مهار؛ و
  - بازسازی یا جبران آنچه از دست رفته، هرگاه بازگردانی کامل شدنی نباشد.

  برای سامانه رده L، نگه‌داشتن نسخه پیشین یا نسخه پشتیبانی که قابل بازیابی باشد، اغلب کافی است.
- **وقتی انتشار ممکن است تعمیر را ناممکن کند (همه رده‌ها):** اگر انتشار بتواند [زیان برگشت‌ناپذیر](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) ایجاد کند یا بازیابی کف حقوق یا الزام قانون اساسی دیگری را برای همیشه ناممکن سازد، نباید بدون احتیاط‌های تشدیدشده پیش از انتشار انجام شود — اثبات ضرورت، توضیح اینکه چرا هیچ گزینه برگشت‌پذیری کارساز نیست و چه حفاظ‌هایی خطر را مهار می‌کنند — و دلایل مکتوب باید پیش از انتشار به ذی‌نفعان متأثر اعلام شود؛ مطابق با [فصل دوم §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*اصول بنیادین موازنه*) و [برگشت‌پذیری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) در فصل سوم.
