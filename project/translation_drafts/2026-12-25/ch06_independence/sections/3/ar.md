<!-- locale: ar -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. المتطلبات الدستورية المكونة من أربعة مقاعد

<details>
<summary><strong><span style="color: #2563eb;">مسار الإحالات</span></strong></summary>

- الأساس السابق: [§1](#1-purpose-role-and-scope)؛ [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties)؛ [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- اللاحق: من [§4](#4-independence-conflict-and-control-lines) إلى [§10](#10-relationship-to-later-processes)؛ [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*كتالوج المقاعد — نماذج أدوار العملية وحدود التشغيل*).
- يُقرأ مع: [§7](#7-proportional-scaling-and-merged-hosting) لمسار الاستضافة المدمجة الوحيد المسموح.

</details>

<br>

*بعبارة بسيطة: لكل فعل ملزم مادياً أربع مهام — الطلب أو الفعل، والفحص، وحفظ السجل الرسمي، وسماع الاعتراض. وتظل المهام منفصلة حتى حين يسمح لمنظمة صغيرة بوضع زوج مسموح به في مكتب واحد.*

<details>
<summary><strong><span style="color: #2563eb;">إرشاد للقراء (غير تشغيلي): خريطة المقاعد الأربعة</span></strong></summary>

> **خريطة القارئ (غير تشغيلية).** يبين الرسم المقاعد الأربعة ودورة حياة نموذجية للسجل. ولا يضيف مقعد تنفيذ خامساً، ولا يشترط اكتمال المراجعة قبل كل فعل، ولا يغيّر القواعد التشغيلية في هذا القسم وفي §§3–6.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["النطاق والأهمية المادية"]
        direction LR
        A["قرار مهم<br/><br/>أو سجل رسمي"]
        H["قواعد الفصل نفسها<br/><br/>للكائنات الواعية والمشرفين من الذكاء الاصطناعي"]
        M["تتطلب الأضرار أو التبعية<br/><br/>أو النطاق المحتمل الأكبر فصلاً أقوى"]
        A --> M
        H --> M
    end
    X["لا يجوز لمقعد البدء التحقق من فعله؛<br/><br/>ولا يجوز للمتحقق حفظ السجل أيضاً<br/>أو سماع الاعتراض"]
    Map["خريطة أدوار الميثاق<br/><br/>يخصص المقاعد لهذا الفعل"]
    subgraph Seats["المقاعد الأساسية الأربعة"]
        direction TB
        I["مقعد البدء<br/><br/>طلب الفعل أو اقتراحه أو تشغيله،<br/>أو الادعاء به أو الشروع فيه"]
        V["مقعد التحقق أو التفويض<br/><br/>فحص الأدلة والصلاحية؛<br/>التفويض أو الاشتراط أو الرفض"]
        E["مقعد السجل<br/><br/>إدخال السجل الرسمي وتحديث إصداره<br/>وحفظه ونشره"]
        C["مقعد الاعتراض<br/><br/>تلقي الاعتراض ومراجعته؛<br/>التصحيح أو التقييد أو الإحالة"]
        I -.->|دورة حياة نموذجية للسجل| V
        V -.->|التفويض| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["تنفيذ القرار المصرح به<br/><br/>أو تطبيقه"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|النطاق المسجل| Act
    C -.->|النتيجة المؤكدة أو المصححة| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

تُظهر الأسهم المنقطة داخل صندوق المقاعد دورة حياة نموذجية للسجل. أما الأسهم المتجهة إلى التنفيذ فهي روابط تتبع، وليست تسلسلاً إلزامياً ينتظر فيه الفعل انتهاء المراجعة.

لكل فعل ملزم مادياً أربعة مقاعد متمايزة وظيفياً. ويحدد الفصل الثالث معانيها المعيارية؛ أما هذا القسم فيبين قواعد توزيعها وعدم الجمع بينها عبر العمليات:

1. **[مقعد البدء](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — يطلب الفعل أو يقترحه أو يشغله أو يدعيه أو يشرع فيه على نحو آخر.
2. **[مقعد التحقق أو التفويض](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — يفحص الأدلة والصلاحية وفق المعيار الحاكم، ويتحقق من الفعل أو يفوضه أو يرفضه أو يضع شروطاً له.
3. **[مقعد السجل](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — يدخل [سجل الفعل](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) الذي حدده مقعد التحقق أو التفويض، ويحدّث إصداره ويحوزه ويحفظه وينشره.
4. **[مقعد الاعتراض](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — يتلقى الاعتراض ويراجعه، ويأمر بالتصحيح أو القيود عند التصريح له، ويحيل المسائل الخارجة عن صلاحياته.

تنطبق هذه المقاعد على المشرفين البشر ومشرفي الذكاء الاصطناعي على السواء. فإذا نفذ النظام فعلاً وأقره ثم استخدم سجله الخاص دليلاً، فقد جلس في الوقت نفسه على مقاعد البدء والتحقق والسجل. ولا تجعل أتمتة العملية الفحص مستقلاً.

تُحظر التركيبات الآتية في الفعل نفسه:

- لا يجوز لمقعد البدء التحقق من فعله أو تفويضه؛
- لا يجوز لمقعد التحقق أو التفويض أن يشغل مقعد السجل؛
- لا يجوز لمقعد التحقق أو التفويض أن يشغل مقعد الاعتراض؛ و
- لا يجوز لمشغل نظام التحقق من فعل يتعلق بذلك النظام أو تفويضه، ولا للسلطة الحاكمة لمؤسسة التحقق من فعل يتعلق بتلك المؤسسة أو تفويضه.

يجوز للفصول اللاحقة أو لنصوص التنفيذ المدمجة حظر اقترانات إضافية لعملية معينة، ولا يجوز لها السماح باقتران محظور هنا.

تنطبق أرضية المقاعد الأربعة الوظيفية في كل فئة. والسؤال المتدرج بحسب الفئة هو ما إذا كان يجوز دمج تلك المقاعد أو إسنادها إلى حامل واحد: في المؤسسة أو النظام العامل ضمن نطاق الفئة C، يوصى دائماً بالفصل الكامل للمقاعد الأربعة؛ وفي نطاق الفئة B، ينبغي اشتراطه في جميع الحالات تقريباً؛ أما في نطاق الفئة A فهو مطلوب دائماً. وإذا كان النطاق مختلطاً أو التصنيف غير مؤكد، فتُطبق الوضعية الأعلى ذات الصلة حتى يدعم السجل وضعية أدنى.
