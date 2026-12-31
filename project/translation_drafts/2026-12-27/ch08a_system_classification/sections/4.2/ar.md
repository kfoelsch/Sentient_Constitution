<!-- locale: ar -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 مقارنة فئات النظام

*بعبارة مبسطة: اقرأ نزولًا من الفئة A وتوقف عند أول فئة نظام يتحقق فيها أي اختبار. إن لم يتحقق أي منها فالنظام من الفئة P. ثم اقرأ اختبارها الكامل.*

يلخص هذا الجدول الاختبارات بحسب البعد. وتكون الاختبارات الكاملة في [§5 اختبارات فئات النظام](#5-the-system-class-tests) هي الحاكمة:

| فئة النظام | المخاطر | الأثر | الاعتماد |
|--------------|------|--------|------------|
| **الفئة A** | 25 LEQU سنويًا على الأقل، أو [المخاطر الوجودية](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) موثوقة يستطيع النظام إحداثها بمفرده أو لا يستطيع أي شيء مستقل عنه إيقافها في الوقت المناسب | يؤدي الإخفاق مباشرة إلى فقدان شروط البقاء (يُحسب فقط مع اختبار الاعتماد) | لا بديل قابل للتطبيق ضمن الأطر الزمنية المتعلقة بالبقاء (يُحسب فقط مع اختبار الأثر) |
| **الفئة B** | 5 LEQU سنويًا على الأقل، أو مساهمة جوهرية في [المخاطر الوجودية](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) موثوقة تتطلب أيضًا إخفاقًا مستقلًا آخر ويستطيع إجراء وقائي مستقل إيقافها في الوقت المناسب | يوقف الإخفاق الوظيفة الأساسية للمعتمدين عليه، لكنه لا يسبب وحده فقدانًا فوريًا لشروط البقاء (يُحسب فقط مع اختبار الاعتماد) | مطلوب لعمل المعتمدين عليه بصورة طبيعية، مع بقاء الاستبدال ممكنًا ضمن الأطر الزمنية المتعلقة بالبقاء (يُحسب فقط مع اختبار الأثر) |
| **الفئة C** | 1 LEQU سنويًا على الأقل، أو القدرة على [الإخفاق المتسلسل](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) عابر للمجالات | يشكل التنسيق بصورة جوهرية عبر السكان أو المؤسسات، أو له آثار جوهرية تصل إلى مجتمعات كثيرة | اعتماد واسع ودائم يصعب استبداله عبر مجموعات سكانية أو مؤسسات أو أنظمة أكبر |
| **الفئة L** | 1/5 LEQU سنويًا على الأقل | آثار جوهرية خارج وحدة خاصة، لكنها محلية وقابلة للاحتواء | تعويل خارجي ذو شأن، لكنه محدود وقابل للاستبدال |
| **الفئة P** (يجب تحقق الشروط الثلاثة) | أقل من 1/5 LEQU سنويًا | تبقى الآثار خاصة أو دون كل حدود [الأهمية الخاصة بالمجال](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | لا تعويل خارجي ذو شأن |

<a id="cs-local-systemic-classification-language"></a>
**«نظامي» بالمعنى المحلي (وضع التصنيف):** في فهرس فئات الأثر هذا، تدل **«نظامي»** على القدرة على [الإخفاق المتسلسل](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) عابر للمجالات بين المعتمدين، وتشمل ما يتجاوز مجرد الأثر الواسع النطاق. وتختلف هذه اللغة **عن** أمرين آخرين:

- [نظامي](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) و[الأهمية الجوهرية النظامية](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) في باب الاستمرارية، اللتين تحملان معاني التفاعل والتضخيم؛
- فترات النزاع في **الدرجات A/B/C/L/P** في [الفصل السادس عشر §5 الحسم في الوقت المناسب ودرجات الأهمية وضبط التأخير](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline)، التي تماثل الحروف فقط.
