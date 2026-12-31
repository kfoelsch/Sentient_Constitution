<!-- locale: ar -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. الغرض والدور والنطاق

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- في المنبع: [الفصل الثامن اعتماد مواءمة النظام](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000)؛ [القسم الفرعي 8-B تقييم اعتماد مواءمة النظام](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- يُقرأ مع:
  - [المخاطر](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [الأثر الجوهري](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [الاعتماد](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)؛ و
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*آلية تصنيف الأنظمة*).

</details>

<br>

*بعبارة مبسطة: يبين هذا الملف حجم ما هو على المحك في النظام. لكل نظام فئة أثر ونوع اعتماد بحسب آثاره الواقعية، وتحدد فئته مقدار التدقيق والواجبات ورعاية الأمانة التي يتحملها في سائر الدستور.*

**الغرض:** يضع القسم الفرعي 8-A معيارًا دستوريًا موحدًا لتصنيف الأنظمة بحسب المخاطر والأثر والاعتماد الفعلي، لتتناسب الواجبات والإشراف والرعاية مع ما هو على المحك.

**الدور:** موضعه:

- يطبق [الفصل الثامن اعتماد مواءمة النظام](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) و[القسم الفرعي 8-B — اعتماد مواءمة النظام — التقييم](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) تصنيف الأنظمة على الاعتماد والمراجعة.
- يختص [التعريفات الأساسية للفصل الثالث](core_03.000_definitions_home.md#chapter-three-foundational-definitions) بالتعريفات المعتمدة لـ*المخاطر* و*الأثر الجوهري* و*الاعتماد*، ويختص هذا القسم الفرعي بكيفية تصنيف الأنظمة باستخدام تلك المعاني.
- يختص [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*آلية تصنيف الأنظمة*) بإجراءات تسجيل التصنيف والإفصاح عنه وتدقيقه والطعن فيه. ويحدد §9 (*إجراء الطعن المبسط في التصنيف*) كيفية سير الطعن بشأن [الأهمية الخاصة بالمجال](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) في هذا المسار.
- يختص [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*رعاية الأنظمة الحرجة*) بالتزامات الأمناء. ويقرر [القسم الفرعي 9-A §6 التصنيف بصفة أمين](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) من يكون أمينًا.

**نطاق القسم الفرعي:** يشمل هذا القسم:

- **تصنيف نظام:**
  - يحدد [§3 كيفية تصنيف نظام](#3-how-to-classify-a-system) الخطوات وحدود النظام والأبعاد الأساسية (المخاطر والأثر والاعتماد والآثار الإجمالية) والأطر الزمنية للبقاء والأهمية التشغيلية الحرجة والديناميات الزمنية والخصامية؛
  - يحدد [§4 تحديد فئة النظام](#4-finding-the-system-class) ترتيب الاختبارات وقاعدة أعلى فئة منطبقة وخط المخاطر، ويقارن فئات الأثر الخمس وفق المخاطر والأثر والاعتماد؛
  - يبين [§5 اختبارات فئات النظام](#5-the-system-class-tests) الاختبار الكامل لـ**الفئة A** و**الفئة B** و**الفئة C** و**الفئة L** و**الفئة P**؛
  - يحدد [§6 أنواع الاعتماد (Dep-A–P)](#6-dependency-types-dep-ap) فئات التعويل المعيارية (**Dep-A** إلى **Dep-P**)؛
- **الواجبات وإعادة التصنيف:**
  - يشير [§7 واجبات كل فئة من فئات النظام](#7-duties-for-each-system-class) إلى الواجبات المتدرجة التي يحددها [القسم الفرعي 8-G الواجبات حسب فئة النظام](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)؛
  - يحدد [§8 إعادة التصنيف](#8-reclassification) متى يعاد تقييم النظام ومدى عمق التقييم وما يرفعه إلى فئة أعلى وكيف يبلغ العاملون داخله عن تجاوز حد؛
- **الطعون والأمثلة:**
  - يحدد [§9 إجراء الطعن المبسط في التصنيف](#9-light-classification-challenge-procedure) كيفية الطعن في التصنيف دون إيقاف أي طرف؛ و
  - يبين [§10 أمثلة التطبيق المعتاد](#10-ordinary-application-examples) كيفية تطبيق الاختبارات على الأسواق والمنصات والوسطاء الآخرين.
