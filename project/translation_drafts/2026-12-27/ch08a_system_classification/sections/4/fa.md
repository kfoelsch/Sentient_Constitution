<!-- locale: fa -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. تعیین رده سامانه

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- **ارجاع موضوعی:**
  - [§3](#3-how-to-classify-a-system) (*چگونه یک سامانه را رده‌بندی کنیم* — فصل سوم (*تعاریف بنیادین*) مرجع معانی است و این زیرمجموعه آن‌ها را اعمال می‌کند).
  - [§6](#6-dependency-types-dep-ap) (*انواع وابستگی* — محوری دوگانه با این فهرست).
- **پیامدها:**
  - **قواعد هر رده سامانه:** [§5 آزمون‌های رده سامانه](#5-the-system-class-tests).
  - **آنچه از رده سامانه نتیجه می‌شود:** [§7 وظایف هر رده سامانه](#7-duties-for-each-system-class)؛ [§8 رده‌بندی مجدد](#8-reclassification).
- **همراه با این بخوانید:**
  - **تعاریف:**
    - [اثر بااهمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [اهمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [حکمرانی متناسب با رده‌بندی](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **اصطلاحات اجرا:**
      - [خطر](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [وابستگی](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [شکست آبشاری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [خطر وجودی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [سیستمی](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [اهمیت سیستمی](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [سابقه رده‌بندی سامانه](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **بخش‌های مرتبط:**
    - [فصل شانزدهم §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*سطوح اهمیت در مجمع A/B/C/L/P — تنها همسانی حروف*).
    - [زیرمجموعه 9-A §6 رده‌بندی به‌عنوان امانت‌دار](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS از رده اثر و Dep-A / Dep-B پیروی می‌کند؛ رده C مشروط است).

</details>

<br>

*به زبان ساده: این گام 2 رده‌بندی سامانه است. از نتیجه خطر آغاز کنید، سامانه را با هر رده مقایسه کنید و بالاترین رده منطبق را برگزینید.*

این بخش خطر، اثر و وابستگی ارزیابی‌شده طبق [§3 چگونه سامانه را رده‌بندی کنیم](#3-how-to-classify-a-system) را می‌گیرد و **رده اثر** سامانه را تعیین می‌کند، یعنی شدت و ساختاری بودن آثار آن و وظایف مشترک متناسب با رده که بر عهده دارد. به این ترتیب پیش بروید:

1. **نخست خطر را بیازمایید:** LEQU سالانه در معرض خطر پایین‌ترین رده ممکن سامانه را تعیین می‌کند ([§4.1 خط خطر](#41-risk-line)).
2. **آزمون‌های دیگر را اعمال کنید:** از رده A ([§5.1 رده A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) شروع کنید و تا رده P ([§5.5 رده P](#55-class-p-personal-private-use-isolated-and-experimental-systems)) پایین بروید.
3. **بالاترین رده قابل اعمال را بگیرید:** اگر بیش از یک رده ممکن باشد، رده **بالاترِ قابل اعمال** حاکم است. آن را جایی به کار برید که خطر معتبر به هر یک از موارد زیر مربوط است:
   - سامانه‌های **حیاتی برای بقا**
   - زیرساخت **بنیادین**
   - رفاه **گسترده** موجودات دارای احساس
4. **در صورت عدم قطعیت:** تا زمان رفع آن، بر اساس بالاترین رده محتمل سامانه حکمرانی کنید ([CS-8.305 §1.2 رده‌بندی و خطر وجودی](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
