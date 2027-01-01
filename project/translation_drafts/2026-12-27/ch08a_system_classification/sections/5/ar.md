<!-- locale: ar -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. اختبارات فئات النظام

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- **توجيه الموضوع:**
  - [§3](#3-how-to-classify-a-system) (*كيفية تصنيف نظام*).
  - [§6](#6-dependency-types-dep-ap) (*أنواع الاعتماد*، التي تتوافق غالبًا مع فئة النظام).
  - [§3.3 الأطر الزمنية للبقاء](#33-survival-timeframes)، و[القسم الفرعي 8-G §9.1 الإخفاق والقدرة على الصمود](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience)، و[القسم الفرعي 8-G §9.2 الاستمرارية](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*حوكمة التصنيف والإفصاح والطعن*).
- **يُقرأ مع:**
  - **مصطلحات التنفيذ:**
    - **قابلية الفهم والإفصاح:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*رعاية قابلية الفهم والتعقيد*)؛ **المادة XX** (*رعاية قابلية الفهم والتعقيد*)؛
      - **CJS-3.120 §8** (*المشاركة: مصطلحات قابلية الفهم وإمكانية الوصول المعرفي*)–
      - **CJS-3.120 §10** (*المشاركة: مصطلحات كفاية الإفصاح وقابلية الرصد*)،
    - **التحقق (الفئة C):** **CJS-3.110 §5** (*الإشراف: مصطلحات التحقق المستقل ونزاهة الادعاءات*)؛
    - **الاستمرارية:**
      - **CJS-3.130 §16** (*الاستمرارية: مصطلحات نزاهة الاعتماد والإفصاح*)،
      - **CJS-3.130 §19** (*الاستمرارية: مصطلحات التراجع التدريجي ونزاهة أنماط الإخفاق*)،
      - **CJS-3.130 §21** (*الاستمرارية: مصطلحات المتانة أمام الخصومة ومقاومة سوء الاستخدام*).
  - [CS-19.305 §11 حوكمة المخاطر المتكاملة (الفئة A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab)؛ **CJS-3.125 §15** (*صدق سجل التصنيف الجوهري*).
  - [المخاطر الوجودية](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk)؛ [الإخفاق المتسلسل](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure)؛ [§4 معنى «نظامي» المحلي](#cs-local-systemic-classification-language).

</details>

<br>

*بعبارة مبسطة: هذا هو الاختبار الكامل لكل فئة نظام، من الفئة A نزولًا إلى الفئة P. جدول المقارنة في القسم السابق هو النسخة المختصرة.*

يحدد هذا القسم فقط فئة النظام المنطبقة. وتبين الجداول اللاحقة ما يأتي بعد ذلك لكل فئة من A إلى P:

- [§6 أنواع الاعتماد (Dep-A–P)](#6-dependency-types-dep-ap): النتيجة الثانية التي تُسجل بجانب فئة النظام
- [القسم الفرعي 8-G الواجبات حسب فئة النظام](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): الواجبات التي يجب على الطرف المشغّل الوفاء بها للنظام في كل فئة ومدى صرامتها
- [§8 إعادة التصنيف](#8-reclassification): متى يجب اختبار النظام مجددًا وكيف ينتقل إلى فئة أعلى
