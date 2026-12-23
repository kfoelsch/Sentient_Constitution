<!-- locale: ar -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: d9586b80d3a99e83e751f58194ac9aad075c63f315060271ec6c5235009115b2 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### المادة XIX-A: حوكمة دورة الحياة وفصل البيئات
<details>
<summary><strong><span style="color: #2563eb;">التتبّع</span></strong></summary>

- المنبع: مبادئ الفصل الثاني
  - [§4 السلامة](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [التقييم الشامل للنظام §4 من النواة الفرعية 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) عبر
  - [تقييمات أرضية الحقوق والمجالات §6 من النواة الفرعية 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)، و
  - [§20 التطبيق المتكامل من الفصل الثاني](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">التعريفات (O · M · A · C)</span></strong></summary>

- [الحوكمة المتدرجة بحسب التصنيف](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/materiality_and_scrutiny.md#classification-scaled-governance-c)
- [المخاطر](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [المساءلة](definitions/apex_accountability_leg.md#accountability) · [O](definitions/apex_accountability_leg.md#accountability) · [M](definitions/apex_accountability_leg.md#accountability-m) · [A](definitions/apex_accountability_leg.md#accountability-a) · [C](definitions/apex_accountability_leg.md#accountability-c)

</details>

<br>

*بعبارة مبسطة: كلما زادت أهمية النظام، وجب فصل الإصدارات الجاري بناؤها واختبارها واستخدامها فعليًا بصرامة أكبر. وبالنسبة إلى الأنظمة الأهم، يعني ذلك سلسلة كاملة من البيئات المنفصلة. أما الأنظمة المحلية الصغيرة، فيلزمها قدر كافٍ من الفصل كي لا يؤدي تغيير ضار إلى إفساد ما لدى المشاركين في النظام. وفي جميع الأحوال، لا يجوز استخدام أي شيء يعمل خارج الإصدار الحي للتحايل على ضماناته.*

تحدد هذه المادة الحد الأدنى لنزاهة البيئات:

- **أنظمة الفئات A وB وC — فصل كامل:** يجب أن تعمل هذه الأنظمة، المصنفة بموجب **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*آلية تصنيف الأنظمة*) و[النواة الفرعية 8-A — تصنيف الأنظمة](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**، في بيئات منفصلة، مثل:
  - التطوير؛
  - الاختبار؛
  - التجهيز؛
  - الاستخدام الحي («الإنتاج»)؛ و
  - التجارب الأولية عند الاقتضاء.

  ويجب أن تتضمن تلك البيئات:
  - قواعد مكتوبة توضّح انتقال التغيير من بيئة إلى التالية؛
  - عزلًا فعليًا بين البيئات؛ و
  - ضوابط تمنع أي شيء يعمل خارج البيئة الحية من تجاوز ضماناتها.
- **أنظمة الفئة L — فصل متناسب:** لا يلزم نظام الفئة L سلسلة كاملة من البيئات المنفصلة. يجوز لمشغليه بناؤه واختباره وتغييره في مكانه، بما في ذلك التغييرات المتكررة في القواعد والمحتوى والإعدادات والشفرة. لكن عليهم:
  - فحص كل تغيير بالقدر الكافي، قبل تشغيله أو عند تشغيله، لاكتشاف الضرر المتوقع بصورة معقولة للمشاركين؛
  - حماية بيانات المشاركين وهوياتهم وكل ما له قيمة لديهم داخل النظام من ضرر تغيير سيئ أو تجريبي، مثل الاحتفاظ بنسخ احتياطية قابلة للاستعادة؛ و
  - عدم استخدام إصدار اختباري أو تجريبي للتحايل على الضمانات المطبقة على النظام الحي.
- **أنظمة الفئة P:** تتبع أنظمة الفئة P الصحيحة **المادة XXIII** (*الابتكار والتجريب والحرية الإبداعية*) ما دامت محصورة.
