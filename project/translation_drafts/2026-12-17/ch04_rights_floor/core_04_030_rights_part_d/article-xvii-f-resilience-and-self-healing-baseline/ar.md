<!-- locale: ar -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### المادة XVII-F: خط الأساس للمرونة والتعافي الذاتي

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- [§4 السلامة](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5 الحقيقة](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">التعريفات (O · M · A · C)</span></strong></summary>

- [الإصلاح الذاتي](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [إمكانية الرجوع](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [إمكانية التدقيق](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [قابلية الطعن](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">التنفيذ غير الملزم</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*بعبارة بسيطة: عندما يحدث خلل، يجب أن يلاحظه النظام ويمنع انتشار الضرر ويتعافى. لكن لا يجوز مطلقًا استخدام «إصلاح نفسه» لإخفاء ما حدث أو سلب حقوق أي شخص بهدوء أو تجاوز معرفة سبب العطل. وإذا لم يكن النظام واثقًا من نجاح الإصلاح، فعليه التوقف بأمان بدلًا من التخمين.*

تقرر هذه المادة خط أساس التعافي، من الكشف حتى إغلاق تحليل السبب الجذري:

- **ما تقتضيه هذه المادة:** يجب أن يكون كل نظام مشمول بها قادرًا على التعافي من الإخفاقات. وكلما زاد أثر النظام واعتماد الآخرين عليه ومخاطره، وجب أن يكون تعافيه أقوى. ويتبع ذلك [**10 المرونة وتصميم التعافي الذاتي**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) في **II** و[**التعافي الذاتي**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) في **III**.
- **رصد المشكلات في الوقت المناسب:** يجب أن يكتشف النظام الأعطال والتباطؤ والانهيارات الجزئية وتجاوز الحدود الدستورية بسرعة ووضوح كافيين للوفاء بمعيار حفظ السجلات في **المادة XVIII-A** (*قابلية التدقيق والأدلة القابلة للرصد*) ([قابلية التدقيق](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). وينطبق ذلك على عملية التعافي نفسها، لا على التشغيل المعتاد وحده.
- **حصر الضرر:** يجب أن يحد التعافي من مدى انتشار الإخفاق. وأثناء التعافي، لا يجوز للنظام:
  - نقل الإخفاق إلى أجزاء أو أنظمة أخرى (انظر [الإخفاق المتسلسل](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure))؛
  - تغيير البيانات المخزنة أو بيانات الاعتماد أو الالتزامات أو الإعدادات التي تخص كائنات واعية أو مشغلين أو أنظمة أخرى **خارج** المنطقة التي أعلن أنها معطلة وتخضع للإصلاح؛
    - الاستثناء الوحيد هو تغيير مسجل ويمكن تتبعه إلى من أجراه بموجب **المادة XVIII-A** (*قابلية التدقيق والأدلة القابلة للرصد*) ([قابلية التدقيق])، ويصحبه، حيث يتأثر الآخرون ماديًا، إشعار أو إذن أو تسليم متناسب يمكنهم الطعن فيه، بما يتسق مع **IV**؛ [XVIII-A](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)
  - توسيع سلطته الذاتية — أذوناته أو صلاحيات وصوله أو نطاق الإجراءات التي يمكنه اتخاذها — عما كان عليه قبل الإخفاق.
- **التوقف الآمن عند الشك:** إذا لم يكن واضحًا أن الإصلاح الآلي سينجح، يجب أن يتوقف النظام بأمان أو يعزل المشكلة (الحجر) أو ينقل السيطرة بطريقة منظمة بدلًا من تجربة إصلاح قائم على التخمين وحده. وعندما تتساوى الخيارات من النواحي الأخرى، يُفضّل الخيار الأسهل إلغاءً بموجب تفضيل [قابلية الرجوع](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) في **المادة XXI-B** (*تفضيل قابلية التدقيق والطعن والرجوع*).
- **حظر التستّر:** يجب ألا يخفي التعافي الآلي أو يمحو أو يؤخر الأدلة اللازمة لمعرفة سبب الإخفاق بموجب **المادة XXI** (*تحليل السبب الجذري والاستجابة التكيفية*).
  - يجب تسجيل كل إجراء تعافٍ وكل محاولة تعافٍ وكل محاولة حُجبت أو مُنعت، بموجب **المادة XVIII-A** (*قابلية التدقيق والأدلة القابلة للرصد*)، ويجوز الطعن في كل منها (انظر [قابلية الاعتراض](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **تظل الحقوق محمية في الوضع المخفّض:** عندما يعمل النظام في وضع مخفّض أو احتياطي، يجب أن يظل حاميًا **لأرضية الحقوق في الفصل السادس**. وإذا تعذر عليه ذلك، فعليه تصعيد المشكلة علنًا بدلًا من تقليص تلك الحماية بهدوء.
  - إن الإضعاف الهادئ لحماية أرضية الحقوق بحجة «التعافي الذاتي» انتهاك لهذا الدستور. وتندرج هذه الحالات تحت **المادة XVII-C** (*حظر الثقة الزائفة والاعتماد المضلل*) (حظر الثقة الزائفة) و**المادة XXXIII** (*حوكمة الانتقال والاستمرارية وإعادة تحديد خط الأساس*) (حوكمة الانتقال).
- **قيود الأنظمة التي تتصرف من تلقاء نفسها:** عندما يصلح نظام عالي الاستقلالية نفسه، تنطبق **المادة XVII-E** (*الأنظمة عالية الاستقلالية ونزاهة العمليات بوساطة الأدوات*).
  - لا يجوز استخدام صلاحية التعافي مطلقًا للالتفاف على حق أي شخص في الطعن (انظر [قابلية الاعتراض](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)) أو الطعون بموجب **المادة XVII-A** (*خط الأساس للموثوقية والجدارة بالثقة*) أو الفحص المستقل بموجب **المادة XVIII** (*التدقيق والشفافية والتحقق المستقل*).
- **الحل الالتفافي ليس إصلاحًا:** إذا أعاد التعافي الآلي تشغيل النظام مع بقاء عيب معروف، تكون حالة النظام مؤقتة لا نهائية. ويجب أن يظل عليه:
  - واجب مفتوح لمعرفة السبب الجذري بموجب **المادة XXI** (*تحليل السبب الجذري والاستجابة التكيفية*)؛
  - جدول زمني معلن للوقت المتوقع لإصلاح العيب، بموجب **المادة XVIII-A** (*قابلية التدقيق والأدلة القابلة للرصد*).
- **لا تأخير بلا نهاية:** لا يجوز اتخاذ تقليل عبء عمل المشغلين سببًا لتأجيل إصلاح العيوب إلى أجل غير مسمى إذا كانت تؤثر ماديًا في السلامة أو أرضية الحقوق (انظر [العبء الممكن تجنبه](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) و[II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)).
