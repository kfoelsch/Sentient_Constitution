<!-- locale: ar -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### المادة XIX-B: النشر التدريجي وقابلية العكس
<details>
<summary><strong><span style="color: #2563eb;">التتبّع</span></strong></summary>

- المصدر: مبادئ الفصل الثاني
  - [§4 السلامة](core_02.000_values_principles.md#4-safety-harm-constraint)،
  - [§12.1 مبادئ المفاضلة الأساسية](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)، و
  - [§4 تقييم اعتماد النظام بأكمله في البنية الفرعية 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) عبر
  - [§6 تقييمات أرضية الحقوق والمجالات في البنية الفرعية 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">التعريفات (O · M · A · C)</span></strong></summary>

- [قابلية العكس](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [المخاطر](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [التناسب](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*بعبارات بسيطة: يجب أن تطرح الأنظمة المهمة التغييرات على مراحل، وأن توثّق كل خطوة، وأن تحتفظ بطريقة للتراجع عنها. ويجوز للأنظمة المحلية الصغيرة أن تتغير كثيرًا دفعة واحدة، ما دام المشاركون يُبلَّغون، ويمكن عكس التغييرات الضارة سريعًا، ولا يفقد المشاركون ما بنوه دون إنذار. وإذا تعذر التراجع الكامل، فيلزم وجود خطة لاحتواء الضرر أو التعويض عنه.*

بالنسبة إلى أنظمة **الفئة A والفئة B والفئة C**، يجب أن ينتقل أي تغيير يوسّع أثر النظام أو يزيد اعتماد الآخرين عليه عبر مراحل موثقة. ويجب تبرير كل خطوة وتسجيلها، واتباع **[CS-4.345 — دورة حياة النظام](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**، وإتاحة وسيلة للتراجع عن التغيير واحتوائه حيثما كان ذلك ممكنًا.

- **التغييرات المتكررة (الفئة L):** يجوز لنظام من الفئة L إصدار تغييرات متكررة، حتى يوميًا، دون طرحها على مراحل، شريطة أن:
  - يُبلَّغ المشاركون بالتغييرات التي تؤثر فيهم تأثيرًا جوهريًا — في ما يمكنهم فعله، أو ما يملكونه، أو القواعد التي يعملون أو يلعبون وفقها — في موعد لا يتجاوز وقت سريان التغيير (ويكفي عادة سجل تغييرات علني)؛
  - يمكن عكس التغيير الضار أو إصلاحه سريعًا؛
  - لا يسلب التغيير المشاركين شيئًا اكتسبوه أو بنوه — مثل التقدم أو المكانة أو العناصر ذات القيمة أو السمعة — دون إشعار وإتاحة سبيل للاعتراض؛ و
  - يؤدي أي تغيير يوسّع آثار النظام إلى ما يتجاوز نطاقه المحدد، أو يجعل المشاركين يعتمدون عليه على نحو يصعب الانسحاب منه، إلى إعادة تقييم فئته بموجب **CS-8.305** (*آلية تصنيف الأنظمة*) و**البنية الفرعية 8-A** (*تصنيف الأنظمة*). وإلى حين إتمام تلك المراجعة، يخضع التغيير لقواعد الفئة الأعلى.
- **وسائل التراجع (كل الفئات):** يجب أن تتوافر للأنظمة وسائل لعكس الضرر بما يتناسب مع مقدار الضرر المحتمل. وتشمل:
  - التراجع عن التغيير؛
  - الاحتواء؛ و
  - الاستعادة أو التعويض عما فُقد، عندما يتعذر التراجع الكامل.

  وغالبًا ما يكفي لنظام من الفئة L الاحتفاظ بالإصدار السابق أو بنسخة احتياطية قابلة للاستعادة.
- **عندما قد يجعل الإصدار الإصلاح مستحيلًا (كل الفئات):** إذا كان من الممكن أن يتسبب إصدار ما في [ضرر لا رجعة فيه](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm)، أو أن يمنع نهائيًا استعادة أرضية الحقوق أو أي متطلب دستوري آخر، فلا يجوز إصداره دون احتياطات مشددة قبل الإصدار — تشمل إثبات الضرورة، وبيان سبب عدم صلاحية أي خيار قابل للعكس، وتحديد الضمانات التي تحتوي المخاطر — مع كشف الأسباب المكتوبة لأصحاب المصلحة المتأثرين قبل الإصدار، وفقًا لـ[§12.1 من الفصل الثاني](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*مبادئ المفاضلة الأساسية*) و[قابلية العكس](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) في الفصل الثالث.
