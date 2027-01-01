<!-- locale: ar -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. تحديد فئة النظام

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- **توجيه الموضوع:**
  - [§3](#3-how-to-classify-a-system) (*كيفية تصنيف نظام* — يحدد الفصل الثالث (*التعريفات الأساسية*) المعاني ويطبقها هذا القسم الفرعي).
  - [§6](#6-dependency-types-dep-ap) (*أنواع الاعتماد* — محور مزدوج مع هذا الفهرس).
- **ما يترتب:**
  - **قواعد كل فئة من فئات النظام:** [§5 اختبارات فئات النظام](#5-the-system-class-tests).
  - **ما يترتب على فئة النظام:** [§7 واجبات كل فئة من فئات النظام](#7-duties-for-each-system-class)؛ [§8 إعادة التصنيف](#8-reclassification).
- **يُقرأ مع:**
  - **التعريفات:**
    - [الأثر الجوهري](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [الأهمية الجوهرية](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [الحوكمة المتدرجة حسب التصنيف](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **مصطلحات التنفيذ:**
      - [المخاطر](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [الاعتماد](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [الإخفاق المتسلسل](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [المخاطر الوجودية](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [نظامي](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [الأهمية الجوهرية النظامية](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [سجل تصنيف النظام](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **أقسام ذات صلة:**
    - [الفصل السادس عشر §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*درجات الأهمية في المنتدى A/B/C/L/P — تماثل في الحروف فقط*).
    - [القسم الفرعي 9-A §6 التصنيف بوصفه أمانة](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (يتبع CSS فئة الأثر وDep-A / Dep-B؛ للفئة C شروط).

</details>

<br>

*بعبارة مبسطة: هذه الخطوة 2 من تصنيف النظام. ابدأ بنتيجة المخاطر، وقارن النظام بكل فئة، وخذ أعلى فئة تنطبق عليه.*

يأخذ هذا القسم المخاطر والأثر والاعتماد المقدرة بموجب [§3 كيفية تصنيف نظام](#3-how-to-classify-a-system) ويحدد **فئة أثر** النظام، أي شدة آثاره وطابعها البنيوي والواجبات المشتركة المتدرجة التي يتحملها. اتبع هذا الترتيب:

1. **اختبر المخاطر أولًا:** تحدد LEQU السنوية المعرضة للخطر أدنى فئة للنظام ([§4.1 خط المخاطر](#41-risk-line)).
2. **طبّق الاختبارات الأخرى:** ابدأ بالفئة A ([§5.1 الفئة A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) وانزل إلى الفئة P ([§5.5 الفئة P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **خذ أعلى فئة تنطبق:** حيث يمكن أن تنطبق أكثر من فئة، يحكم التصنيف **الأعلى انطباقًا**. استخدمه حيث تمس المخاطر ذات المصداقية أيًا مما يلي:
   - أنظمة **حرجة للبقاء**
   - بنية تحتية **تأسيسية**
   - رفاه الكائنات الواعية **على نطاق واسع**
4. **عند عدم اليقين:** احكم وفق أعلى فئة معقولة إلى أن يُحسم الأمر ([CS-8.305 §1.2 التصنيف والمخاطر الوجودية](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
