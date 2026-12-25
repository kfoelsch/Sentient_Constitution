<!-- locale: fa -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. پرسش ۱ — چه رخ داد؟

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§3](#3-the-three-questions) (*چارچوب سه پرسش*)؛ [زیربخش‌های 3-A تا 3-C](subcore_03.010_definition_structure.md) (*سابقه، راستی‌آزمایی و ردیابی تعاریف تا نتایج*).
- پایه‌های چهارگانه **مشارکت** و **نظارت** (قابلیت اعتراض و مسیرهای چالش). اهداف اصلی **شکوفایی** و **پیوستگی** (سوابق قابل ردیابی که یافته‌های جداگانهٔ مشارکت و تخلف را برای اندازه‌گیری بعدی حفظ می‌کنند).
- پایین‌دست:
  - [§4.2](#42-silence-is-the-default) تا [§4.7](#47-forum-boundary) (*قواعد پرسش ۱*)؛
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) تا [§8](#8-handling-a-standing-record) (*انواع رویداد، الزامات سابقه، نگهداری و رسیدگی*)؛
  - [زیربخش 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) تا [زیربخش 10-D §8 اندازه‌گیری پرسش ۲](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes)؛ و
  - [زیربخش 10-F یکپارچه‌سازی جایگاه](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*پرسش ۳*).

</details>

<br>

*به زبان ساده: پرسش ۱ گزارشی محدود و قابل اعتراض از رخداد را برقرار می‌کند. موضوع، رویداد یا الگو، دورهٔ زمانی، واقعیت‌های تأییدشده و وضعیت سابقه را پیش از بررسی رتبه یا پیامد مشخص می‌کند. کمک و تخلف راستی‌آزمایی‌شده سوابق جدا دارند تا یکی دیگری را پاک نکند. این سوابق نمرهٔ محبوبیت یا برچسب مبهم نیستند.*

**سابقهٔ جایگاه** سابقهٔ محدود مورد استفادهٔ این پرونده برای موضوع، دامنهٔ کارکردی، بازهٔ سابقه، وضعیت بازبینی و زمینهٔ تصمیم مشخص است. پیش از آغاز اندازه‌گیری باید روشن کند:

- **موضوع و زمان:**
  - سابقه دربارهٔ چه کسی یا چه چیزی است؛
  - آیا رویداد محدود یا الگوی تعریف‌شده را در بر می‌گیرد؛
  - رفتار و آثار مرتبط چه زمان و کجا رخ داده‌اند؛
- **واقعیت‌ها و وضعیت:**
  - کدام واقعیت‌ها تأیید شده و کدام مورد اختلاف مانده‌اند؛
  - چه شواهد، انتساب و مسیر اعتراضی از یافته‌ها پشتیبانی می‌کنند؛ و
  - وضعیت کنونی بازبینی، اصلاح و جایگزینی سابقهٔ جایگاه.

نمودار رویداد را دنبال می‌کند تا ببیند آیا سابقهٔ جایگاه را فعال می‌کند و سپس سابقه چه چیزهایی دارد. زیربخش‌های بعد هر قاعده را بیان می‌کنند. شاخهٔ «نه» از مسیر اصلی به راست می‌رود.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Event<br/><br/>A bounded event, or a defined pattern<br/>of repeated conduct"])
    D{"§4.3, §4.5, §6<br/>Verified trigger?"}
    O["§7 گشایش سابقه<br/><br/>مرجع نام‌برده گشایش را تأیید می‌کند.<br/>متولی جداگانه آن را ثبت می‌کند.<br/>§4.2 موضوع مطلع می‌شود"]
    C["§4 هر سابقه چه می‌گوید<br/><br/>موضوع، دامنه و بازهٔ زمانی<br/>یک رویداد محدود یا الگوی تعریف‌شده<br/>واقعیت‌های تأییدشده و مورد اختلاف<br/>شواهد، انتساب و مسیر اعتراض<br/>وضعیت بازبینی، اصلاح و جایگزینی"]
    subgraph K["§4.1 دو نوع سابقه، هرگز در نمرهٔ خالص ادغام نمی‌شوند"]
        Con["§4.1 Contribution Standing Record<br/><br/>Verified help<br/>Subcore 10-D §4.2 Measured on the Contribution Axis"]
        Vio["§4.1 Violation Standing Record<br/><br/>Verified harm, including accountability failures<br/>Subcore 10-D §4.2 Measured on the Violation Axis"]
        Con ~~~ Vio
    end
    L["§4.4 سوابق مرتبط<br/><br/>یک موضوع در طول زمان چند سابقه دارد.<br/>سوابق مرتبط ارجاع متقابل دارند ولی یکدیگر را خنثی نمی‌کنند"]
    X[["زیربخش 10-F — پرسش ۳<br/><br/>بیرون این پرونده<br/><br/>پیامدها از سوابق به دست می‌آیند<br/>و هرگز آن‌ها را بازنویسی نمی‌کنند"]]
    N["§4.3 محرک نیستند<br/><br/>ادعا، محبوبیت<br/>یا مخالفت حفاظت‌شده"]
    S(["§4.2 Silence is the default<br/><br/>No record. Having none is the ordinary state<br/>and says nothing about anyone"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|بله| O
    D -->|نه| N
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

