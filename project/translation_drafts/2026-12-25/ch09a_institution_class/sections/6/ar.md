<!-- locale: ar -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>

### 6. التصنيف راعياً

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- المرجع السابق:
  - **المواد والأدوار:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*المواد والأدوار*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*المواد والأدوار*);
    - [راعي النظام الحرج](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [دور الرعاية](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **الفئات:**
    - [الفرع 8-A §6 أنواع التبعية](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [الفرع 8-A §4 تحديد فئة النظام](subcore_08.010_system_classification.md#4-finding-the-system-class).
- المرجع اللاحق: [§7 مستويات حرجية الرعاية](#7-stewardship-criticality-levels); [العلاقة بفئات الأنظمة](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- يقرأ مع:
  - [الفرع 8-A §3.3 أطر زمن البقاء](subcore_08.010_system_classification.md#33-survival-timeframes), [الفرع 8-G §9.1 الإخفاق والمرونة](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience)، و[الفرع 8-G §9.2 الاستمرارية](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*الفئات*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*مستويات حرجية الرعاية*).

</details>

<br>

*بعبارة واضحة: تتبع صفة الراعي فئة النظام الذي تشغله أو تستعيده أو تتحكم في الوصول إليه فعلياً. الفئة A أو B، أو تبعية Dep-A أو Dep-B لإحداهما، تجعلك راعياً لنظام حرج. أما الفئة C فلا تنطبق إلا إذا أصبحت نقطة اختناق. تثبت الاختبارات الأربعة التالية هذه العلاقة ولا تنشئ مخطط تصنيف ثانياً.*

يحدد دور [راعي النظام الحرج](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) من يُعد راعياً. يضيف هذا القسم الاختبارات على مستوى النظام التي تخصص ذلك الدور. ويحدد [مستويات حرجية الرعاية](#7-stewardship-criticality-levels) مدى صعوبة الواجبات.

تستخدم الاختبارات [سجل تصنيف النظام](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) للنظام المتأثر، أي **فئة أثره** ([تحديد فئة النظام](subcore_08.010_system_classification.md#4-finding-the-system-class)) و**أنواع تبعيته** ([أنواع التبعية](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). ولا تنشئ مقياساً منفصلاً لفئات الأنظمة. وترد قواعد الملكية والسلسلة في [العلاقة بفئات الأنظمة](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

تكون المنظمة **راعية لنظام حرج** إذا صح أي مما يلي:

- **ترعى نظاماً من الفئة A أو B:** رعاية النظام تعني تشغيله أو حوكمته أو استعادته أو حيازة سلطة مادية عليه.
- **ترعى تبعية Dep-A أو Dep-B لنظام من الفئة A أو B:** يشمل ذلك مكوناً مركزاً أو طبقة بنية تحتية أو مسار استعادة لا تستطيع تلك الأنظمة العمل أو التعافي أو الخضوع للحوكمة بدونه. انظر [تبعية Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) و[تبعية Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **ترعى نظاماً أو تبعية من الفئة C وتحقق مؤشراً واحداً على الأقل للعلاقة أدناه:** هذه حالة الفئة C المشروطة.
  - **نقاط الاختناق:** تكون المنظمة عادة نقطة اختناق للمعتمدين من الفئة A أو B، أو لتنسيق الفئة C الذي لا يستطيع الكائنون الواعون استبداله عملياً في الوقت المطلوب.
  - **ضرر مماثل:** ينطبق ذلك أيضاً حين يضر إخفاق المنظمة أو انسحابها بالمعتمدين بقدر إخفاق الفئة B تقريباً، بحيث لا يستطيعون إبقاء الوظيفة الأساسية حتى في الأنماط المتدهورة.

قواعد أخرى تترتب على ذلك:

- يبقى مشغل الفئة C الذي لا يحقق مؤشر العلاقة خاضعاً للواجبات العادية لفئة نظامه في [الواجبات حسب فئة النظام](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class)، دون إضافة **CS-19.305** (*رعاية الأنظمة الحرجة*).
- إذا أصبحت طبقة من الفئة C مما لا تستطيع وظيفة من الفئة A أو B الاستغناء عنه، فأعد تصنيف النظام بموجب [الفئة B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) وطبق افتراض الفئة A أو B.
- الفئتان L وP لا تجعل أي منهما المنظمة راعياً بذاتها.

**مؤشرات العلاقة.** يكفي أي منها لإظهار علاقة الفئة A/B أو الفئة C المشروطة، ولا يحل أي منها محل تحديد فئة النظام:

- لها تحكم حصري أو شديد التركيز في التشغيل أو الصيانة أو المكونات الحرجة.
- لديها خبرة أو وصول أو سلطة لا يستطيع غيرها توفيرها للاستمرارية أو الاستعادة.
- هي نقطة اختناق في مسارات التدخل أو التجاوز أو الاستعادة التي لا يمكن تخطيها في الوقت المطلوب.
- يخلق إخفاقها خطراً على مستوى النظام يماثل الإخفاق الجزئي لفئة النظام المتأثرة.

**ليس كل مورّد.** لا يصبح مورّد [تبعية Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) أو [تبعية Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency)، أو أي مساهم محدود قابل للاستبدال، راعياً لمجرد ظهوره في سلسلة تبعية A/B.
