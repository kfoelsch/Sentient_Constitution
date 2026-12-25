<!-- locale: ar -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 عندما يترك ميثاق النظام أو المؤسسة مقعدًا بلا اسم

يتوقف اتجاه سجل المكانة عند تعذر المسار المسمى المعتاد على ثلاثة أسئلة يتناولها الرسم بالترتيب. يغطي هذا القسم ميثاق نظام أو مؤسسة يترك مقعدًا بلا اسم، ويغطي [§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) حالة عدم انطباق أي منهما.

<details>
<summary><strong><span style="color: #2563eb;">Reader guidance (non-operative): how to read the chart</span></strong></summary>

> بعبارة بسيطة، تتولى السجل المكاتب التي يسميها ميثاق النظام أو المؤسسة. إن ترك الميثاق مقعدًا بلا اسم فهو غير صالح حتى تسد الفجوة، ويذهب السجل إلى سلطة السجل الاحتياطية وحافظه الاحتياطي أو إلى منتدى. وإن لم ينطبق أي ميثاق، يحكم تحديد المقاعد المنشور للمؤسسة، وعند غيابه يوجه السجل إلى تحقق مستقل أو إلى الهيئة المعتمدة عليه في العمل غير الرسمي والمحدود.
>
> كل مسار ينتهي في الموضع نفسه: مكتب يتحقق وآخر منفصل يدخل السجل ويحفظه، ثم يحكم [§8 التعامل مع سجل المكانة](#8-handling-a-standing-record) ما يفعله الحافظون به. الأسهم المتصلة هي المسار الرئيسي والمنقطة عمليات إحالة مع بيان القسم الذي ينقلها. الصناديق ذات الجانبين المزدوجين تخص فصولًا أخرى، والأخير يستخلص آثار المكانة من السجل دون إعادة كتابته. لا يضيف الرسم واجبًا أو مقعدًا أو حقلًا.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 يحتاج سجل المكانة<br/>سلطة فتح السجل<br/>وحافظ السجل"])
    Q1{"§7.7, §7.8<br/>هل ينطبق ميثاق النظام أو<br/>المؤسسة على السجل؟"}
    Q2{"§7.7<br/>هل سمي وشغل كل<br/>مقعد مطلوب؟"}
    Q3{"§7.8<br/>هل يوجد تحديد منشور<br/>للمقاعد؟"}
    G["§7.7 مقعد بلا اسم أو شاغر<br/><br/>الميثاق غير صالح حتى يصحح.<br/>تتحقق السلطة الاحتياطية ويحفظ الحافظ<br/>الاحتياطي، أو يتولى منتدى وفق §4.7،<br/>ويبقى السجل كاملًا لدى حافظ واحد"]
    N["§7.2, §7.3 يعمل الشاغلون المسمون<br/><br/>تسميهم خريطة أدوار الميثاق.<br/>تظل استبعادات §7.4 إلى §7.6 سارية"]
    L["§7.8 يحكم تحديد المقاعد المنشور<br/><br/>مقعد التحقق أو الإذن يتحقق<br/>مقعد السجل يحفظ<br/>مقعد المبادرة لا يفعل أيًا منهما"]
    I["§7.8 لا تحديد منشور للمقاعد أيضًا<br/><br/>تحقق مستقل وفق §7.4،<br/>أو الهيئة المعتمدة على السجل وفق §7.9<br/>للعمل غير الرسمي والمحدود"]
    X[["الفصل الخامس §6.7<br/><br/>خارج هذا الملف<br/><br/>سجل الفجوة ومهل الاستجابة<br/>وإعادة الحيازة"]]
    E["§8 إدخال سجل المكانة وحفظه<br/><br/>تحقق منه مكتب ويدخله ويحفظه آخر.<br/>ينسب كل إدخال إلى صاحبه:<br/>يسمي من أجراه وبأي سلطة.<br/>يحكم §8 ما يفعله الحافظون بعد ذلك:<br/>الإدخالات والطعون والتصحيحات"]
    T[["المتن الفرعي 10-F — السؤال 3<br/><br/>خارج هذا الملف<br/><br/>تستخلص آثار المكانة من السجل<br/>ولا تعيد كتابته"]]
    S --> Q1
    Q1 -->|"نعم"| Q2
    Q1 -->|"لا"| Q3
    Q2 -->|"لا"| G
    Q2 -->|"نعم"| N
    Q3 -->|"نعم"| L
    Q3 -->|"لا"| I
    G -.->|"§7.7 إجراءات الفجوة"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 يجب تتبع كل أثر<br/>إلى إدخال منسوب لصاحبه"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

ترد قواعد سجلات المكانة بموجب هذا الميثاق كاملة في [Subcore 10-A §5 Unnamed Seats in a System Charter or Institutional Charter](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). وتضمن ما يلي:

- **غير صالح حتى التصحيح:** ميثاق النظام أو المؤسسة الذي يترك مقعد سجل مطلوبًا أو المسار المستقل بلا اسم غير صالح، ولا يجوز تعديل يؤدي إلى ذلك. يتولى [Chapter Five §6.7 Gaps in the Map for Operator Standing Records](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) إجراءات الفجوة.
- **لا يشغل أحد المقعد جانبًا:** ما دام المقعد المطلوب شاغرًا دون بديل صالح لا يؤدي أحد وظيفته. يذهب السجل إلى سلطة السجل وحافظه الاحتياطيين أو إلى منتدى وفق [§4.7 حدود المنتدى](#47-forum-boundary)، ويبقى كل سجل كاملًا مع حافظ واحد.
- **إذا حفظ داخل الخط انتقل خارجه:** متى وصل إخطار الفجوة إلى منتدى أو مسجل أو سلطة السجل الاحتياطية انتقل السجل الذي يحفظه مكتب داخل خط السيطرة المادية للطرف ذي الميثاق إلى الحافظ الاحتياطي مع مساره الكامل.
- **الوصول ليس سلطة:** يرفض المشرف مقعدًا لم يمنح له، ويسجل الطلب والفجوة ويحيل السجل، ويظل ملتزمًا بالإيقاف والتسجيل والحفظ والإخطار والتصعيد.

