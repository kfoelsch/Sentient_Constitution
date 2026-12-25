<!-- locale: ar -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. السؤال 1 — ماذا حدث؟

<details>
<summary><strong><span style="color: #2563eb;">التتبع</span></strong></summary>

- المراجع السابقة: [§3](#3-the-three-questions) (*إطار الأسئلة الثلاثة*)؛ [المتون الفرعية 3-A إلى 3-C](subcore_03.010_definition_structure.md) (*تسجيل التعريفات والتحقق منها وتتبعها إلى النتائج*).
- أركان الرباعية: **المشاركة** و**الرقابة** (قابلية الطعن ومساراته). الغايتان الرئيسيتان **الازدهار** و**الاستمرارية** (سجلات قابلة للتتبع تحفظ نتائج المساهمة والانتهاك منفصلة للقياس اللاحق).
- المراجع اللاحقة:
  - من [§4.2](#42-silence-is-the-default) إلى [§4.7](#47-forum-boundary) (*قواعد السؤال 1*)؛
  - من [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) إلى [§8](#8-handling-a-standing-record) (*أنواع الأحداث ومتطلبات السجل والحفظ والتعامل*)؛
  - من [المتن الفرعي 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) إلى [المتن الفرعي 10-D §8 قياس السؤال 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes)؛ و
  - [المتن الفرعي 10-F دمج المكانة](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*السؤال 3*).

</details>

<br>

*بعبارة بسيطة، يحدد السؤال 1 رواية محدودة قابلة للطعن لما حدث. يحدد الموضوع والحدث أو النمط والفترة والوقائع المتحقق منها وحالة السجل قبل النظر في أي تقييم أو نتيجة. تستخدم المنافع والانتهاكات المتحقق منها سجلات مكانة منفصلة فلا يمحو أحدها الآخر. هذه السجلات ليست درجات شعبية أو تسميات غامضة.*

**سجل المكانة** هو السجل المحدود الذي يستخدمه هذا الملف لموضوع ونطاق وظيفي ومدة سجل وحالة مراجعة وسياق قرار معين. قبل القياس يجب أن يحدد:

- **الموضوع والزمن:**
  - من أو ما الذي يتعلق به سجل المكانة؛
  - هل يتعلق بحدث محدد أم بنمط محدد؛
  - متى وأين وقع السلوك والآثار المعنية؛
- **الوقائع والحالة:**
  - أي الوقائع متحقق منها وأيها لا يزال محل نزاع؛
  - ما الأدلة والإسناد ومسار الطعن التي تدعم تلك النتائج؛ و
  - حالة سجل المكانة الحالية من حيث المراجعة والتصحيح والاستبدال.

يتتبع الرسم حدثًا لمعرفة ما إذا كان يفتح سجل مكانة وما الذي يتضمنه السجل بعد ذلك؛ وتبين الأقسام الفرعية التالية كل قاعدة. يتفرع مسار «لا» عن المسار الرئيسي إلى اليمين.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["حدث<br/><br/>حدث محدد، أو نمط محدد<br/>من السلوك المتكرر"])
    D{"§4.3, §4.5, §6<br/>محفز متحقق منه؟"}
    O["§7 فتح السجل<br/><br/>توافق سلطة مسماة لفتح السجل.<br/>يدخل حافظ سجل مستقل القيد.<br/>§4.2 يُخطر الموضوع"]
    C["§4 ما يبينه كل سجل<br/><br/>الموضوع والنطاق والمدة<br/>حدث محدد أو نمط محدد<br/>الوقائع المتحقق منها والمتنازع عليها<br/>الأدلة والإسناد ومسار الطعن<br/>حالة المراجعة والتصحيح والاستبدال"]
    subgraph K["§4.1 نوعان من السجلات لا يدمجان في درجة صافية"]
        Con["§4.1 سجل مكانة المساهمة<br/><br/>عون متحقق منه<br/>المتن الفرعي 10-D §4.2 القياس على محور المساهمة"]
        Vio["§4.1 سجل مكانة الانتهاك<br/><br/>ضرر متحقق منه، بما فيه إخفاقات المساءلة<br/>المتن الفرعي 10-D §4.2 القياس على محور الانتهاك"]
        Con ~~~ Vio
    end
    L["§4.4 سجلات مترابطة<br/><br/>قد تكون للموضوع سجلات متعددة عبر الزمن.<br/>تحيل السجلات ذات الصلة بعضها إلى بعض دون مقاصة"]
    X[["المتن الفرعي 10-F — السؤال 3<br/><br/>خارج هذا الملف<br/><br/>تستخلص النتائج من السجلات<br/>ولا تعيد كتابتها"]]
    N["§4.3 ليست محفزات<br/><br/>ادعاء أو شعبية<br/>أو معارضة محمية"]
    S(["§4.2 الصمت هو الأصل<br/><br/>لا سجل. عدم وجوده هو الحالة العادية<br/>ولا يقول شيئًا عن أحد"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|نعم| O
    D -->|لا| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — every consequence<br/>must trace back to a record"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

