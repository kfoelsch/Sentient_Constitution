<!-- locale: fa -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. الزامات قانون اساسی چهار کرسی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادستی: [§1](#1-purpose-role-and-scope)؛ [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties)؛ [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- پایین‌دستی: از [§4](#4-independence-conflict-and-control-lines) تا [§10](#10-relationship-to-later-processes)؛ [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*فهرست جایگاه‌ها — الگوهای نقش فرایند و مرزهای عملیاتی*).
- همراه با: [§7](#7-proportional-scaling-and-merged-hosting) برای تنها مسیر مجاز میزبانی ادغام‌شده.

</details>

<br>

*به زبان ساده: هر عمل الزام‌آور مادی چهار کار دارد: درخواست یا اقدام، بررسی، نگهداری سابقهٔ رسمی و رسیدگی به اعتراض. این کارها حتی زمانی که سازمان کوچکی اجازه دارد یک جفت مجاز را به یک مقام بسپارد، متمایز می‌مانند.*

<details>
<summary><strong><span style="color: #2563eb;">راهنمای خواننده (غیرعملیاتی): نقشهٔ چهار جایگاه</span></strong></summary>

> **نقشهٔ خواننده (غیرعملیاتی).** این نمودار چهار جایگاه و چرخهٔ معمول سابقه را نشان می‌دهد. نمودار جایگاه اجرایی پنجم ایجاد نمی‌کند، پایان بازبینی پیش از هر اقدام را لازم نمی‌داند و قواعد عملیاتی این بخش و §§3–6 را تغییر نمی‌دهد.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["دامنه و اهمیت مادی"]
        direction LR
        A["تصمیم مهم<br/><br/>یا سابقهٔ رسمی"]
        H["قواعد جداسازی یکسان<br/><br/>برای سرپرستان سِنتینت و هوش مصنوعی"]
        M["آسیب بالقوه، وابستگی،<br/><br/>یا گسترهٔ بیشتر، جداسازی قوی‌تری می‌طلبد"]
        A --> M
        H --> M
    end
    X["جایگاه آغازگر نمی‌تواند عمل خود را راستی‌آزمایی کند؛<br/><br/>بازبین نیز نمی‌تواند سابقه را نگه دارد<br/>یا به اعتراض رسیدگی کند"]
    Map["نقشه نقش‌های منشور<br/><br/>جایگاه‌های این عمل را تخصیص می‌دهد"]
    subgraph Seats["چهار جایگاه اصلی"]
        direction TB
        I["جایگاه آغازگر<br/><br/>درخواست، پیشنهاد، اجرا،<br/>ادعا یا آغاز عمل"]
        V["جایگاه راستی‌آزمایی یا مجوزدهی<br/><br/>بررسی شواهد و اختیار؛<br/>اجازه، مشروط‌کردن یا رد"]
        E["جایگاه ثبت<br/><br/>ثبت، نسخه‌بندی، حفظ،<br/>و انتشار سابقهٔ رسمی"]
        C["جایگاه اعتراض<br/><br/>دریافت و بررسی اعتراض؛<br/>اصلاح، محدودسازی یا مسیریابی"]
        I -.->|چرخهٔ معمول سابقه| V
        V -.->|مجوز| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["اجرای یا اعمال<br/><br/>تصمیم مجازشده"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|دامنهٔ ثبت‌شده| Act
    C -.->|نتیجهٔ تأیید یا اصلاح‌شده| Act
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

پیکان‌های نقطه‌چین در جعبهٔ جایگاه‌ها چرخهٔ معمول سابقه را نشان می‌دهند. پیکان‌های متصل به اجرا، پیوندهای ردیابی‌اند و توالی اجباری انتظار برای بازبینی نیستند.

هر عمل الزام‌آور مادی چهار جایگاه متمایز از نظر کارکرد دارد. فصل سه معانی معیار آن‌ها را فراهم می‌کند؛ این بخش قواعد تخصیص و ناسازگاری میان‌فرایندی را بیان می‌کند:

1. **[جایگاه آغازگر](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — عمل را درخواست، پیشنهاد، اجرا، ادعا یا به‌نحوی دیگر آغاز می‌کند.
2. **[جایگاه راستی‌آزمایی یا مجوزدهی](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — شواهد و اختیار را با معیار حاکم می‌سنجد و عمل را راستی‌آزمایی، مجاز، رد یا مشروط می‌کند.
3. **[جایگاه ثبت](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — [سابقهٔ عمل](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) از تصمیم جایگاه راستی‌آزمایی یا مجوزدهی را ثبت، نسخه‌بندی، نگهداری و منتشر می‌کند.
4. **[جایگاه اعتراض](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — اعتراض را دریافت و بررسی می‌کند، هرجا مجاز باشد دستور اصلاح یا محدودیت می‌دهد، و هر موضوع خارج از اختیار خود را مسیریابی می‌کند.

این جایگاه‌ها به‌یکسان بر سرپرستان انسانی و هوش مصنوعی اعمال می‌شوند. اگر سامانه‌ای عملی را اجرا کند، آن را تأیید کند و سپس گزارش خودش را به‌عنوان مدرک به‌کار ببرد، هم‌زمان جایگاه آغازگر، راستی‌آزما و ثبت را در اختیار دارد. خودکارسازی فرایند بررسی را مستقل نمی‌کند.

ترکیب‌های زیر برای یک عمل واحد ممنوع‌اند:

- جایگاه آغازگر نباید عمل خودش را راستی‌آزمایی یا مجاز کند؛
- جایگاه راستی‌آزمایی یا مجوزدهی نباید جایگاه ثبت را در اختیار داشته باشد؛
- جایگاه راستی‌آزمایی یا مجوزدهی نباید جایگاه اعتراض را در اختیار داشته باشد؛ و
- بهره‌بردار یک سامانه نباید عملی دربارهٔ آن سامانه را بررسی یا مجاز کند، و مرجع حاکم یک مؤسسه نیز نباید عملی دربارهٔ آن مؤسسه را بررسی یا مجاز کند.

فصل‌های بعدی یا متن اجراییِ درون‌گنجانده‌شده می‌توانند برای فرایندی خاص، جفت‌های بیشتری را ممنوع کنند. آن‌ها نمی‌توانند جفتِ ممنوع‌شده در اینجا را مجاز کنند.

الزام تفکیک وظایف در همه رده‌ها اعمال می‌شود و چهار جایگاه راه تحقق آن است. پرسشِ متناسب با رده این است که آیا می‌توان این جایگاه‌ها را ادغام کرد یا یک دارنده چند جایگاه را بر عهده بگیرد. برای نهادی یا سامانه‌ای که در محدودهٔ زیر فعالیت می‌کند:
