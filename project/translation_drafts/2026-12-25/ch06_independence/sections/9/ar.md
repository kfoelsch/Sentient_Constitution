<!-- locale: ar -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 645f0ce578a4dddf051cf5bc2cf5d264dbdd2a9a0a2ab4fc6b10753f86787091 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. سجلات الأفعال وعمليات التسليم القابلة للإسناد

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">مسار الإحالات</span></strong></summary>

- المصادر السابقة:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [سجل الفعل الملزم مادياً](definitions/governance_architecture.md#defa-s34-materially-binding-act-record);
  - [الفعل القابل للإسناد](definitions/accountability_and_redress.md#defa-s12-attributable-action);
  - [نزاهة الإسناد](definitions/accountability_and_redress.md#defa-s13-attribution-integrity);
  - [سلامة السجل](definitions/accountability_and_redress.md#defa-s118-record-integrity).
- المخرجات اللاحقة: [الفعل القابل للفحص والمنسوب، CS-20.305 §10](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action); [S6-A §6 — قواعد المقاعد المشتركة](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*نموذج أساسي قابل للتحقق آلياً، يدعم العملية ولا يقدم تعريفاً ثانياً*).
- يُقرأ مع: [§5 الإحالة من المقعد الخطأ](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*بعبارة بسيطة: لكل فعل ملزم مادياً سجل فعل يبين ما حدث، ومن شغل كل مقعد، وما تقرر، وإلى أين يذهب الاعتراض.*

يجب أن يكون لكل فعل ملزم مادياً [سجل فعل ملزم مادياً](definitions/governance_architecture.md#defa-s34-materially-binding-act-record) قابل للتحديد (**سجل الفعل**). ويجوز أن يتجسد سجل الفعل في سجل رسمي واحد خاص بالعملية، أو في مجموعة مترابطة من السجلات الرسمية القابلة للإسناد والحافظة للنزاهة. ولا تلزم وثيقة مكررة منفصلة إذا كان السجل الرسمي القائم أو المجموعة المترابطة تحدد بوضوح جميع العناصر المطلوبة وتحفظ روابطها وتاريخ إصداراتها وتظل متاحة عبر مسار السجل الرسمي المصرح به.

يجب أن يحدد سجل الفعل، كحد أدنى:

- هوية سجل ثابتة وإصداره الحالي والطوابع الزمنية الجوهرية للإنشاء والتغيير؛
- الفعل ونطاقه المادي وحالته والصلاحية الحاكمة؛
- مقعد البدء وحامله وصلاحيته؛
- مقعد التحقق أو التفويض وحامله والمعيار الحاكم والقرار والشروط أو الأسباب الجوهرية ووقت القرار؛
- مقعد السجل وحامله وصلاحية الحيازة والإصدار المدخل؛
- مقعد الاعتراض أو مسار الاعتراض المنشور وحالة الاعتراض أو التصحيح الحالية؛
- كل تفويض أو تنحٍ أو استبدال أو دمج مسموح أو خروج طارئ؛ و
- الأدلة الجوهرية وروابط السجل وعمليات التسليم والرفض والشروط والاعتراضات غير المحسومة والمواعيد والإصدارات المستبدلة والتصحيحات اللازمة لإعادة بناء الفعل.

يجوز لسجلات العملية إضافة حقول أشد أو خاصة بمجال معين. ولا يجوز لها حذف هذا الحد الأدنى أو مناقضته أو جعل إعادة بنائه مستحيلة. وتنظم ضوابط الخصوصية والسرية والأمن المشروعة كيفية الوصول إلى المواد المحمية أو الإفصاح عنها؛ لكنها لا تسمح بمحو الأثر الرسمي أو جعله غير صالح للتحقق أو الاعتراض أو التصحيح أو الإنصاف المصرح به.

تُظهر السجلات من فعل ماذا، لكنها لا تثبت بمفردها صحة الفعل. ويؤدي السجل أو التوقيع أو مسار النموذج أو قائمة التحقق أو الإفادة التي أنشأها الكائن الواعي أو النظام الذي ينفذ الفعل دوراً محدوداً:

- يجوز لهذه المواد أن تقدم أدلة أو أن ترتبط بسجل الفعل.
- ولا يجوز لهذه المواد أن تحل محل المراجعة والقرار المستقلين أو سجل الفعل الرسمي نفسه.
