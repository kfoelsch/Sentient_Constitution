<!-- locale: ar -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### المادة II-E: معالجة البيانات والتبعية للشبكة
<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- المنبع: المبادئ: الفصل الثاني
  - [§4 السلامة](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [الفقرة 12.1 مبادئ المقايضة الأساسية](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)، و
  - [القاعدة الفرعية 8-B §4 تقييم شهادة النظام الكامل](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) حتى
  - [القاعدة الفرعية 8-B الفقرة 6 - تقييمات أرضية الحقوق والمجال](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- اقرأ مع: [المادة الحادية والعشرون-أ](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*حقوق النقل*).
- اقرأ مع: **[أنواع البيانات في القاعدة الفرعية 4-أ](subcore_04.010_data_types.md#subcore-4-a-data-types)**, وخاصة [القاعدة الفرعية 4-ب §7.2 بشأن الجمع الحاسم للاستمرارية وقابلية التصدير](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); ويُحفظ سجل أنواع بيانات النظام بموجب [CS-4.305 §8 حوكمة سجل أنواع بيانات النظام](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- اقرأ مع: **CJS-3.130 §17** (*مصطلحات قابلية التشغيل البيني وقابلية النقل وتكامل الخروج*) و **CJS-3.130 §18** (*مصطلحات الاحتفاظ بالبيانات وتكامل دورة الحياة*).
- اقرأ مع: [المادة IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*حقوق البيانات التجريبية والمشتقة*) — ملكية البيانات وحصص الحساسين الآخرين في نفس البيانات.
- اقرأ مع: **المادة السادسة عشر** (*التدقيق والشفافية والتحقق المستقل*) و[حفظ الأدلة](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — السجلات التي يجب ألا يؤدي الحذف إلى إلغائها.
- اقرأ مع: **المادة XXXIII-A** (*التبني المرحلي وطابق الحقوق الاستمرارية*) ([الحفظ قبل الحذف للمؤثرات المحتملة](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">التعريفات (O · M · A · C)</span></strong></summary>

- [التبعية](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [المادة](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [الضرورة](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [الخصوصية (معلوماتية)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [موافقة](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*بعبارات بسيطة: أي منتج يجمع بيانات عنك يجب أن يخبرك بما يجمعه ولماذا وكيفية حذفه - ويجب حذفه عندما تسأل، باستثناء الحالات التي يجب فيها الاحتفاظ بالسجلات لحماية الآخرين أو محاسبة شخص ما. عندما يحتاج المنتج إلى تشغيل خوادم المشغل، يجب على المشغل أن يقول ذلك مقدمًا ويجب ألا يحجز بياناتك.*

تحدد هذه المقالة الحدود الدنيا لمعالجة بيانات المنتج وإشعار التجميع والحذف والتبعية للشبكة:

- **معالجة البيانات:** يجب على المشغلين تصنيف البيانات ومعالجتها وفقًا لهذه المادة كما يقتضي [أنواع البيانات في القاعدة الفرعية 4-أ](subcore_04.010_data_types.md#subcore-4-a-data-types)، بما في ذلك:
  - قواعد الإشعار والحذف في [القاعدة الفرعية 4-ب §7.3 بشأن إشعار الجمع والحذف](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion)؛ و
  - قواعد التصدير الضروري للاستمرارية في [القاعدة الفرعية 4-ب §7.2 بشأن الجمع الحاسم للاستمرارية وقابلية التصدير](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).
- **إشعار جمع البيانات:** يجب على المنتجين والمشغلين لأي منتج أو جهاز أو خدمة تقوم بجمع بيانات حول المرسلين أو استنتاجها أو نقلها إخبارهم، قبل بدء التجميع وفي نموذج يمكنهم العثور عليه وفهمه:
  - ما هي البيانات التي يتم جمعها أو استنتاجها؛
  - الغرض من كل نوع من البيانات؛
  - من يستلمها؛
  - مدة الاحتفاظ به؛
  - كيفية رؤيته وكيفية حذفه.

  عمق مقاييس الإشعارات مع **الأهمية النسبية** وحساسية البيانات، ولكن لا يوجد منتج لجمع البيانات معفى. ويجب عدم استخدام البيانات لغرض لم يتم الكشف عنه. يتطلب الغرض الجديد إشعارًا جديدًا أولاً، وحيثما تكون **الموافقة** مطلوبة، موافقة جديدة.
- **الحق في الحذف:** قد يطلب الموجهون حذف البيانات المتعلقة بهم، بما في ذلك البيانات المشتقة أو المستنتجة منها. عند الطلب، يجب على المشغل:
  - حذف البيانات خلال مدة معلنة:
    - **الحد الأقصى:** خلال **14 يومًا** على الأكثر، وهو الحد الخارجي للفئة ب في [الفصل السادس عشر §5 بشأن الحل في الوقت المناسب ودرجات الأهمية والانضباط ضد التأخير](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*تصنيف الإلحاح والمقياس الزمني*)، أيًا كانت فئة المشغل أو النظام. هذه المدة حد أقصى وليست هدفًا؛
    - **أسرع عند استمرار الضرر:** إذا كان استمرار وجود البيانات نفسه يسبب ضررًا في مسألة من الفئة أ أو ب، يُطبق بدلًا من ذلك هدف الاستلام للفئة المطابقة؛
    - **التجميد:** إذا شمل البيانات تجميد قانوني، أو تعلقت بمسألة لا تزال مفتوحة، تتوقف مهلة الحذف وتستأنف من حيث توقفت عند انتهاء التجميد أو إغلاق المسألة. يجب أن يبلغ المشغل مقدم الطلب بتوقف المهلة وسببه ضمن هدف الاستلام للفئة المطابقة للمسألة.
  - قم بتمرير الطلب إلى كل شخص شاركت البيانات معه؛ و
  - تأكيد ما تم حذفه.

  يجب أن يكون الحذف حقيقيًا: إخفاء البيانات أو وضع علامة عليها أو تعليقها مع إبقائها قابلة للاستخدام لا يعد حذفًا. عندما لا يكون الحذف الكامل ممكنًا من الناحية الفنية، يجب بدلاً من ذلك إلغاء تعريف البيانات بشكل لا رجعة فيه.

  يجوز للمشغل الاحتفاظ بالبيانات فقط عندما تتطلبها **الضرورة** وذلك لأحد الأسباب التالية:
  - الحفاظ على الأدلة أو تدقيقها أو الاحتفاظ بها قانونيًا بموجب **المادة السادسة عشرة** (*التدقيق والشفافية والتحقق المستقل*) و[الحفاظ على الأدلة](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation)؛
  - حقوق حساس آخر في نفس البيانات بموجب **المادة التاسعة-ب** (*حقوق البيانات التجريبية والمشتقة*)؛
  - السجلات الرسمية التي يتطلب هذا الدستور الاحتفاظ بها، مثل [سجلات القانون](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)، [السجلات الدائمة](definitions/subcore_03.accountability_standing.md#defa312-standing-record)، والسجلات اللازمة لـ [نزاهة الإسناد](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity)؛
  - واجبات الحفظ بموجب **المادة 28-أ** (*التبني المرحلي وطابق الحقوق الاستمرارية*) حيث يوجد مؤشر موثوق للوعي في السجل؛ أو
  - وظيفة المنتج التي لا يزال الواعي يريدها، ويتم الاحتفاظ بها فقط من خلال **موافقته** المستمرة. يؤدي طلب الحذف إلى سحب تلك الموافقة على البيانات التي يغطيها.

  يجب أن تقتصر البيانات المحفوظة على ما يحتاجه هذا السبب وأن تستخدم في أي شيء آخر. يجب إخبار المرسل بما تم الاحتفاظ به ولماذا وإلى متى، ويمكنه الطعن في القرار بموجب **المادة الثالثة عشر-أ** (*خط الأساس للموثوقية والجدارة بالثقة*).
- **تبعية الشبكة:** بالنسبة للمنتجات التي يعتمد استخدامها الأساسي القانوني على خدمات الشبكة التي يتحكم فيها المشغل، يجب على المشغلين الكشف عن كل ما يلي قبل أي التزام ملزم ماديًا. النطاق المطلوب يتناسب مع **المادية** والتبعية:
  - ما الذي يتطلب الوصول المستمر للمشغل؛
  - ما يتدهور أو يفشل إذا انتهت الخدمة؛
  - مكان وجود البيانات؛
  - ما هي قابلية النقل الموجودة؛
  - ما هي تدابير الاستمرارية المطبقة.

  عدم جمع أو الاحتفاظ بالبيانات الحساسة الاستمرارية في نماذج لا يمكن تصديرها أو ترحيلها أو نقلها من خلال الاستمرارية ومسارات التصدير التي تم الكشف عنها. الاستثناء هو عندما تتطلب **الضرورة** السرية أو الأمان أو عدم الإفصاح القانوني. وفي هذه الحالة، يجب الكشف عن القيد ونطاقه وأي مسار تصدير بديل قانوني قبل الالتزام.

