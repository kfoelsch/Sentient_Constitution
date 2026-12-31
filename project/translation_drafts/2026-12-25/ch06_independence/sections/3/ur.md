<!-- locale: ur -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. چار نشستوں کی آئینی ضرورت

<details>
<summary><strong><span style="color: #2563eb;">سراغ رسانی</span></strong></summary>

- ماقبل: [§1](#1-purpose-role-and-scope)؛ [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties)؛ [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard)۔
- مابعد: [§4](#4-independence-conflict-and-control-lines) سے [§10](#10-relationship-to-later-processes) تک؛ [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*نشستوں کی فہرست — کارروائی کے کرداروں کی اقسام اور عملی حدود*)۔
- واحد مجاز مشترکہ میزبانی کے راستے کے لیے [§7](#7-proportional-scaling-and-merged-hosting) پڑھیں۔

</details>

<br>

*سادہ الفاظ میں: ہر مادی طور پر پابند عمل میں چار کام ہوتے ہیں—درخواست یا اقدام، جانچ، سرکاری ریکارڈ رکھنا، اور چیلنج سننا۔ چھوٹی تنظیم کو ایک مجاز جوڑا ایک دفتر میں رکھنے کی اجازت ہو تب بھی کام الگ رہتے ہیں۔*

<details>
<summary><strong><span style="color: #2563eb;">قارئین کے لیے رہنمائی (غیر عملی): چار نشستوں کا نقشہ</span></strong></summary>

> **قارئین کا نقشہ (غیر عملی)۔** یہ خاکہ چار نشستیں اور ریکارڈ کے ایک عام دورانیے کو دکھاتا ہے۔ یہ پانچویں نفاذی نشست شامل نہیں کرتا، ہر اقدام سے پہلے جائزہ مکمل ہونے کی شرط نہیں لگاتا، اور اس حصے اور §§3–6 کے عملی قواعد تبدیل نہیں کرتا۔

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["دائرہ اور مادی اہمیت"]
        direction LR
        A["اہم فیصلہ<br/><br/>یا سرکاری ریکارڈ"]
        H["باشعور اور AI نگہبانوں کے لیے<br/><br/>علیحدگی کے یکساں قواعد"]
        M["ممکنہ نقصان، انحصار،<br/><br/>یا رسائی بڑھنے پر زیادہ مضبوط علیحدگی لازم"]
        A --> M
        H --> M
    end
    X["ابتدائی نشست اپنے عمل کی تصدیق نہیں کر سکتی؛<br/><br/>تصدیق کنندہ ریکارڈ بھی نہیں رکھ سکتا<br/>یا چیلنج نہیں سن سکتا"]
    Map["چارٹر کردار نقشہ<br/><br/>اس عمل کے لیے نشستیں مختص کرتا ہے"]
    subgraph Seats["چار بنیادی نشستیں"]
        direction TB
        I["ابتدائی نشست<br/><br/>عمل کی درخواست، تجویز، کارروائی،<br/>دعویٰ یا آغاز"]
        V["تصدیق یا اجازت کی نشست<br/><br/>ثبوت اور اختیار کی جانچ؛<br/>اجازت، شرط عائد کرنا یا انکار"]
        E["ریکارڈ کی نشست<br/><br/>سرکاری ریکارڈ درج، ورژن بندی،<br/>محفوظ اور شائع کرنا"]
        C["چیلنج کی نشست<br/><br/>چیلنج وصول اور اس کا جائزہ؛<br/>درست، محدود یا آگے بھیجنا"]
        I -.->|ریکارڈ کا عام دورانیہ| V
        V -.->|اجازت| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["مجاز فیصلے<br/><br/>پر عمل یا اس کا اطلاق"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|ریکارڈ شدہ دائرہ| Act
    C -.->|تصدیق شدہ یا درست نتیجہ| Act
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

نشستوں کے خانے کے اندر نقطہ دار تیر ریکارڈ کے عام دورانیے کو دکھاتے ہیں۔ نفاذ کی طرف تیر سراغ رسانی کے روابط ہیں، جائزہ مکمل ہونے تک انتظار کی لازمی ترتیب نہیں۔

ہر مادی طور پر پابند عمل میں چار فعلی طور پر الگ نشستیں ہوتی ہیں۔ باب سوم ان کے مستند معانی فراہم کرتا ہے؛ یہ حصہ کارروائیوں کے درمیان ان کی جگہ بندی اور عدم مطابقت کے قواعد بیان کرتا ہے:

1. **[ابتدائی نشست](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — عمل کی درخواست، تجویز، کارروائی یا دعویٰ کرتی ہے، یا کسی اور طریقے سے عمل شروع کرتی ہے۔
2. **[تصدیق یا اجازت کی نشست](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — حاکم معیار کے مطابق ثبوت اور اختیار کی جانچ کرتی ہے اور عمل کی تصدیق، اجازت، تردید یا اس پر شرائط عائد کرتی ہے۔
3. **[ریکارڈ کی نشست](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — [عمل کا ریکارڈ](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) درج، ورژن بند، اپنے پاس، محفوظ اور شائع کرتی ہے، جس میں تصدیق یا اجازت کی نشست کا فیصلہ درج ہوتا ہے۔
4. **[چیلنج کی نشست](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — چیلنج وصول کرتی اور اس کا جائزہ لیتی ہے، مجاز ہونے پر اصلاح یا حدود کا حکم دیتی ہے، اور اپنے اختیار سے باہر کے مسئلے کو آگے بھیجتی ہے۔

یہ نشستیں انسانی اور AI نگہبانوں دونوں پر یکساں لاگو ہوتی ہیں۔ اگر کوئی نظام عمل کرے، اس کی منظوری دے، پھر اپنے ہی لاگ کو ثبوت کے طور پر استعمال کرے، تو وہ بیک وقت ابتدائی، تصدیقی اور ریکارڈ کی نشست پر بیٹھا ہے۔ عمل کو خودکار کرنے سے جانچ آزاد نہیں ہو جاتی۔

اسی عمل میں درج ذیل مجموعے ممنوع ہیں:

- ابتدائی نشست اپنے عمل کی تصدیق یا اجازت نہیں دے گی؛
- تصدیق یا اجازت کی نشست ریکارڈ کی نشست نہیں سنبھالے گی؛
- تصدیق یا اجازت کی نشست چیلنج کی نشست نہیں سنبھالے گی؛ اور
- کسی نظام کا آپریٹر اس نظام سے متعلق عمل کی تصدیق یا اجازت نہ دے، اور کسی ادارے کا حکمرانی اختیار اس ادارے سے متعلق عمل کی تصدیق یا اجازت نہ دے۔

بعد کے ابواب یا شامل کردہ نفاذی متن کسی مخصوص کارروائی کے لیے مزید جوڑوں کو ممنوع قرار دے سکتے ہیں۔ وہ یہاں ممنوع جوڑے کی اجازت نہیں دے سکتے۔

فعلی چار نشستوں کا معیار ہر طبقے میں لاگو ہوتا ہے۔ طبقے کے مطابق سوال یہ ہے کہ آیا نشستوں کو ملایا جا سکتا ہے یا ایک ہی حامل انہیں سنبھال سکتا ہے: طبقہ C کے دائرے میں کام کرنے والے ادارے یا نظام کے لیے چاروں نشستوں کی مکمل علیحدگی ہمیشہ مستحسن ہے؛ طبقہ B کے لیے اسے تقریباً ہمیشہ لازم ہونا چاہیے؛ اور طبقہ A کے لیے یہ ہمیشہ لازم ہے۔ دائرہ مخلوط ہو یا درجہ بندی غیر یقینی ہو تو کم تر درجے کی حمایت ریکارڈ سے ملنے تک اعلیٰ ترین قابل اطلاق معیار لاگو کریں۔
