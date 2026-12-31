<!-- locale: ar -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. أنواع الاعتماد (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- في المنبع: [القسم الفرعي 8-B تقييم اعتماد مواءمة النظام](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- يُقرأ مع: [سجل تصنيف النظام](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*بعبارة مبسطة: تبين فئة النظام حجم ما هو على المحك فيه. ويبين نوع الاعتماد مقدار تعويل الآخرين عليه وصعوبة استبداله. سجّل الأمرين.*

يحصل كل نظام على نوع واحد أو أكثر من أنواع الاعتماد التالية:

| نوع الاعتماد | كيف يعتمد عليه الآخرون | هل يمكنهم استبداله؟ |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — اعتماد مطلق** | يؤدي فقدانه إلى زوال شروط البقاء فورًا أو شبه فورًا | لا، فلا بديل احتياطي أو تكرار أو استبدال قابل للتطبيق ضمن الأطر الزمنية **المتعلقة بالبقاء** |
| <a id="dep-b-operational-dependency"></a>**Dep-B — اعتماد تشغيلي** | يحتاجون إليه للعمل **بصورة طبيعية** | نعم، ضمن الأطر الزمنية المتعلقة بالبقاء |
| <a id="dep-c-broad-dependency"></a>**Dep-C — اعتماد واسع** | يشكل بصورة جوهرية التنسيق أو التفاعل أو النتائج عبر المشاركين أو الأنظمة، أو تعتمد عليه أعداد أكبر من السكان أو المؤسسات أو الأنظمة بصورة **واسعة ودائمة** | قد يصعب استبداله، لكن يمكنهم الحفاظ على وظيفتهم الأساسية دونه |
| <a id="dep-l-limited-dependency"></a>**Dep-L — اعتماد محدود** | يعتمدون عليه فقط في سياقات **محدودة** | نعم، بوقت وجهد معقولين ودون أثر نظامي |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — لا اعتماد خارجي ذو شأن** | لا يعتمد عليه أحد خارج وحدة خاصة أو مشاركين طوعيين | لا حاجة إلى بديل |

حدد نوع الاعتماد وسجله كما يلي:

- **استخدم أقوى اعتماد تجده:** انظر في الظروف الطبيعية والمتدهورة والخصامية. أدرج الاعتماد الممتد عبر سلاسل الاعتماد أو الناشئ عن عمل الأنظمة معًا أو المتراكم عبر أنظمة كثيرة.
- **سجله بجانب فئة النظام:** يجب أن يذكر [سجل تصنيف النظام](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) الأمرين. كثيرًا ما تتطابق الحروف، لكن لا تحل نتيجة محل الأخرى. فمثلًا قد يكون مصنع كبير جدًا من الفئة A بسبب مخاطره وحدها بينما يعتمد عليه المشترون عند Dep-L فقط.
- **أين يُستخدم:** يساعد نوع الاعتماد في تحديد من يكون أمينًا على نظام حرج ([القسم الفرعي 9-A §6 التصنيف بصفة أمين](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) وما إذا كان يمكن إخضاع مكوّن لواجبات أخف ([CS-8.305 §7 حوكمة التصنيف والإفصاح والطعن](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
