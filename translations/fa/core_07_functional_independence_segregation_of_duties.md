<a id="chapter-seven-functional-independence-and-segregation-of-duties"></a>
# فصل هفتم: استقلال کارکردی و تفکیک وظایف

<details>
<summary><strong><span style="color: #2563eb;">جایگاه در پیکره (غیرعملیاتی): ساختار فایل و قواعد خواندن</span></strong></summary>

> این فایل **بخشی از قانون اساسی سِنتینت** است و تنها **در کنار** سایر فایل‌های شماره‌دار `core_*` که به‌عنوان یک سند واحد خوانده می‌شوند الزام‌آور است. این فایل شامل **فصل هفتم** است: کفِ میان‌فرایندی برای استقلال کارکردی و تفکیک وظایف. این فصل پس از کف حقوق فصل ششم و پیش از فصل‌های فرایند قانون اساسی قرار می‌گیرد که با [گواهی هم‌راستایی سامانه در فصل هشتم](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification) آغاز می‌شوند.
>
> - **متولی قانون اساسی:** کفِ جایگاه‌های متمایز برای اعمال الزام‌آور مادی؛ حداقل محتوای همگانی هر [سابقهٔ عمل الزام‌آور مادی](../../core_05.035_band_accountability.md#materially-binding-act-record)؛ استقلال از کنشگر و [خط کنترل مادی](../../core_05.035_band_accountability.md#material-control-line) کنشگر؛ انتشار عمومی تخصیص مسیر و نقش؛ مسیریابی تعارض، جای خالی، جانشینی و جایگاه نادرست؛ میزبانی ادغام‌شدهٔ متناسب؛ تحویل‌های قابل انتساب؛ و حداقل شرایط استقلالی که هر فرایند قانون اساسی بعدی باید اعمال کند.
> - **منبع در لایهٔ اصول:** [فصل یکم §18.3](core_01_c_stewardship_capacity_principles.md#183-separation-of-duties) از حکمرانی می‌خواهد استقلال کارکردی را حفظ کند و معماری عملیاتی جایگاه‌ها را به اینجا ارجاع می‌دهد.
> - **متولی اجرا:** [CJS-5.125 §11](../../corpus_joint_structure/cjs_05.125_accountability_operations.md#constitutional-lane-and-functional-separation) (*مسیر قانون اساسی و تفکیک کارکردی*)، [CI-8.205 §2](../../corpus_institutions/ci_08.205_institutional_design_separation_of_powers.md#ci-8205-2-functional-separation-lanes) و [CI-16.205 §6](../../corpus_institutions/ci_16.205_appointment_competency_rotation_removal.md#ci-16205-6-seat-catalog--process-role-archetypes-and-operational-boundaries) جایگاه‌ها را تعیین و عملیاتی می‌کنند. می‌توانند سخت‌گیرانه‌تر باشند و انواع محدودِ جایگاه با اختیار ویژه بیفزایند؛ اما نمی‌توانند این فصل را محدود کنند.
> - **کاربرد ویژهٔ هر فرایند در فصل‌های بعدی باقی می‌ماند:** فصل نهم این الزام را دربارهٔ گواهی هم‌راستایی سیستم و گواهی هم‌راستایی نهادی اعمال می‌کند؛ [فصل یازدهم §5.1](../../core_11.000_standing_assessment.md#51-separation-of-duties) آن را دربارهٔ سوابق ردپا به کار می‌برد؛ فصل پانزدهم و [corpus_forum.md](../../corpus_forum.md) آن را دربارهٔ فرایند مجمع اعمال می‌کنند. این فصل‌ها می‌توانند تضمین‌های لازم برای موضوع خود را بیفزایند؛ اما نمی‌توانند جایگزینی ضعیف‌تر بسازند.
>
> ترتیب خواندن: §1 هدف و دامنه → §2 کف چهار جایگاه → §3 استقلال و تعارض‌ها → §4 مسیریابی جایگاه نادرست → §5 تخصیص منتشرشده و جایگزین‌ها → §6 مقیاس‌بندی متناسب → §7 وضعیت اضطراری → §8 سوابق عمل و تحویل‌های قابل انتساب → §9 کاربردهای بعدی.

</details>

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادستی: [چهارگانهٔ قانون اساسی](core_00_preamble.md#constitutional-tetrad) — به‌ویژه **نظارت** و **پاسخ‌گویی**؛ [ذی‌نفعی مادی](core_00_preamble.md#material-stake)؛ [استاندارد سرپرستی مشترک فصل یکم §17.1](core_01_c_stewardship_capacity_principles.md#171-shared-stewardship-standard)؛ [حکمرانی تحت انضباط سرپرستی فصل یکم §18](core_01_c_stewardship_capacity_principles.md#18-governance-under-stewardship-discipline)؛ [مادهٔ شانزدهم](core_06_rights_part_c.md#article-xvi-audit-transparency-and-independent-verification) (*ممیزی، شفافیت و راستی‌آزمایی مستقل*).
- زیربخش‌ها: [§1](#1-purpose-scope-and-owner-boundary)؛ [§2](#2-four-seat-constitutional-requirement)؛ [§3](#3-independence-conflict-and-control-lines)؛ [§4](#4-wrong-seat-routing)؛ [§5](#5-published-placement-vacancy-and-substitution)؛ [§6](#6-proportional-scaling-and-merged-hosting)؛ [§7](#7-emergency-and-urgent-action)؛ [§8](#8-act-records-and-attributable-handoffs)؛ [§9](#9-relationship-to-later-processes).
- پایین‌دستی: [فصل هشتم](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)؛ [فصل نهم](../../core_10_standing_assessment.md#chapter-ten-contribution-violation-and-standing-model--measurement)؛ [فصل دوازدهم](../../core_13_forum.md#chapter-thirteen-forums-and-jurisdiction)؛ [فصل سیزدهم](../../core_14_governance.md#chapter-fourteen-constitutional-contract-legitimacy-authorization-and-stewardship)؛ متن اجرایی مشخص‌شده در بالا.
- همراه با: [کشف ناهم‌راستایی فصل یکم §19.3](core_01_c_stewardship_capacity_principles.md#193-misalignment-detection) (*کشف و بازبینی چندگانه*)؛ [اقدام قابل انتساب](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#attributable-action)؛ [یکپارچگی انتساب](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#attribution-integrity)؛ [ممیزی‌پذیری](definitions/subcore_03.oversight_transparency_and_audit.md#auditability)؛ [اعتراض‌پذیری](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#contestability)؛ [تناسب](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality).

</details>

<br>

فصل هفتم متولی قانون اساسیِ **کف استقلال کارکردی و تفکیک وظایف برای اعمال الزام‌آور مادی** است.

<a id="1-purpose-scope-and-owner-boundary"></a>
### 1. هدف، دامنه و مرز متولی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادستی: ادعای متولی در آغاز فصل؛ [فصل یکم §18](core_01_c_stewardship_capacity_principles.md#18-governance-under-stewardship-discipline)؛ [نظارت](definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional)؛ [پاسخ‌گویی](definitions/subcore_03.apex_accountability_leg.md#accountability).
- پایین‌دستی: از [§2](#2-four-seat-constitutional-requirement) تا [§9](#9-relationship-to-later-processes)؛ هر فرایند بعدی که عمل الزام‌آور مادی را ایجاد یا تغییر می‌دهد.
- همراه با: [فصل چهارم](core_04_burden_traceability_verification.md#chapter-four-burden-of-proof-traceability-and-verification) برای بستر راستی‌آزمایی؛ [مادهٔ XIII-A](core_06_rights_part_c.md#article-xiii-a-reliability-and-trustworthiness-baseline) (*کف قابلیت اتکا و اعتمادپذیری*) و [مادهٔ XIII-B](core_06_rights_part_c.md#article-xiii-b-right-to-redress-and-remedy) (*حق جبران و راهکار*) برای اعتراض و جبران؛ [مادهٔ شانزدهم](core_06_rights_part_c.md#article-xvi-audit-transparency-and-independent-verification) (*ممیزی، شفافیت و راستی‌آزمایی مستقل*) برای کف‌های حقوق راستی‌آزمایی مستقل.

</details>

<br>

*به زبان ساده: پیش از آنکه بتوان به یک فرایند قانون اساسی — یا تصمیمی در سطح ذی‌نفع درون یک سامانه، نهاد یا حوزهٔ تصمیم‌گیری محدود و ازپیش‌مجاز — اعتماد کرد، کارهای درون آن باید از هم جدا باشند. این کف هم بر [لایهٔ قرارداد قانون اساسی](definitions/subcore_03.integrative_corpus_and_authority.md#constitutional-contract-layer) و هم بر [مشارکت ذی‌نفع در سامانه](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#stakeholder-status-and-weight) اعمال می‌شود. یک سِنتینت، مقام، سامانهٔ هوش مصنوعی، بدنهٔ ذی‌نفعان یا نماینده‌ای که در پی نتیجه است نمی‌تواند هم‌زمان بررسیِ ظاهراً مستقل را فراهم کند، سابقهٔ رسمی آن بررسی را کنترل کند یا اعتراض به آن را تصمیم‌گیری کند.*

این فصل بر هر [عمل الزام‌آور مادی](../../core_05.035_band_accountability.md#materially-binding-act) طبق تعریف فصل پنجم اعمال می‌شود، از جمله:

- یک تصمیم؛
- یک مجوز یا گواهی؛
- یک یافته؛
- ثبت در سابقه یا تغییر مادی نسخه؛
- انتشار، استقرار، ادامه یا پس‌گرفتن؛
- پرداخت یا تخصیص؛ و
- رسیدگی به اعتراض.

جایگاه‌های این فصل مشخص می‌کنند چه کسی برای یک اقدام خاص مجاز به انجام چه کاری است؛ آن‌ها عنوان شغلی نیستند. یک کائن هوشمند، دفتر یا سامانه می‌تواند در اقدامات مختلف جایگاه‌های متفاوتی داشته باشد. عنوان، تفویض اختیار، توانایی فنی یا توانایی انجام یک مرحله، جایگاهِ دارنده برای آن اقدام را گسترش نمی‌دهد.

این فصل کف میان‌فرایندی تفکیک وظایف را بیان می‌کند. این فصل موارد زیر را جابه‌جا نمی‌کند:

- بار اثبات، قابلیت ردیابی یا روش راستی‌آزمایی از فصل چهارم؛
- معانی معیار از فصل پنجم؛
- کف‌های حقوق از فصل ششم؛
- محتوای سوابق ویژهٔ هر فرایند از فصل‌های هشتم تا دوازدهم؛ یا
- فهرست جایگاه‌های عملیاتی، روش‌های نیرویابی و سازوکارهای نقشهٔ مسیر از متن اجرایی مشخص‌شده.

<a id="2-four-seat-constitutional-requirement"></a>
### 2. الزامات قانون اساسی چهار کرسی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادستی: [§1](#1-purpose-scope-and-owner-boundary)؛ [فصل یکم §18.3](core_01_c_stewardship_capacity_principles.md#183-separation-of-duties)؛ [فصل یکم §17.1](core_01_c_stewardship_capacity_principles.md#171-shared-stewardship-standard).
- پایین‌دستی: از [§3](#3-independence-conflict-and-control-lines) تا [§9](#9-relationship-to-later-processes)؛ [CI-4.6](../../corpus_institutions/ci_16.205_appointment_competency_rotation_removal.md#ci-16205-6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*فهرست جایگاه‌ها — الگوهای نقش فرایند و مرزهای عملیاتی*).
- همراه با: [§6](#6-proportional-scaling-and-merged-hosting) برای تنها مسیر مجاز میزبانی ادغام‌شده.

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
    Map["نقشهٔ نقشِ منتشرشده<br/><br/>جایگاه‌ها را برای این عمل تخصیص می‌دهد"]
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
    style A fill:none,stroke:#64748b,color:#ffffff
    style H fill:none,stroke:#0f766e,color:#ffffff
    style M fill:none,stroke:#64748b,color:#ffffff
    style X fill:none,stroke:#ea580c,color:#ffffff
    style Map fill:none,stroke:#2563eb,color:#ffffff
    style I fill:none,stroke:#64748b,color:#ffffff
    style V fill:none,stroke:#ea580c,color:#ffffff
    style E fill:none,stroke:#2563eb,color:#ffffff
    style C fill:none,stroke:#ea580c,color:#ffffff
    style Act fill:none,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

پیکان‌های نقطه‌چین در جعبهٔ جایگاه‌ها چرخهٔ معمول سابقه را نشان می‌دهند. پیکان‌های متصل به اجرا، پیوندهای ردیابی‌اند و توالی اجباری انتظار برای بازبینی نیستند.

هر عمل الزام‌آور مادی چهار جایگاه متمایز از نظر کارکرد دارد. فصل پنجم معانی معیار آن‌ها را فراهم می‌کند؛ این بخش قواعد تخصیص و ناسازگاری میان‌فرایندی را بیان می‌کند:

1. **[جایگاه آغازگر](../../core_05.035_band_accountability.md#initiating-seat)** — عمل را درخواست، پیشنهاد، اجرا، ادعا یا به‌نحوی دیگر آغاز می‌کند.
2. **[جایگاه راستی‌آزمایی یا مجوزدهی](../../core_05.035_band_accountability.md#verify-or-authorize-seat)** — شواهد و اختیار را با معیار حاکم می‌سنجد و عمل را راستی‌آزمایی، مجاز، رد یا مشروط می‌کند.
3. **[جایگاه ثبت](../../core_05.035_band_accountability.md#record-seat)** — [سابقهٔ عمل](../../core_05.035_band_accountability.md#materially-binding-act-record) از تصمیم جایگاه راستی‌آزمایی یا مجوزدهی را ثبت، نسخه‌بندی، نگهداری و منتشر می‌کند.
4. **[جایگاه اعتراض](../../core_05.035_band_accountability.md#contest-seat)** — اعتراض را دریافت و بررسی می‌کند، هرجا مجاز باشد دستور اصلاح یا محدودیت می‌دهد، و هر موضوع خارج از اختیار خود را مسیریابی می‌کند.

این جایگاه‌ها به‌یکسان بر سرپرستان انسانی و هوش مصنوعی اعمال می‌شوند. اگر سامانه‌ای عملی را اجرا کند، آن را تأیید کند و سپس گزارش خودش را به‌عنوان مدرک به‌کار ببرد، هم‌زمان جایگاه آغازگر، راستی‌آزما و ثبت را در اختیار دارد. خودکارسازی فرایند بررسی را مستقل نمی‌کند.

ترکیب‌های زیر برای یک عمل واحد ممنوع‌اند:

- جایگاه آغازگر نباید عمل خودش را راستی‌آزمایی یا مجاز کند؛
- جایگاه راستی‌آزمایی یا مجوزدهی نباید جایگاه ثبت را در اختیار داشته باشد؛
- جایگاه راستی‌آزمایی یا مجوزدهی نباید جایگاه اعتراض را در اختیار داشته باشد؛ و
- بهره‌بردار یک سامانه نباید عملی دربارهٔ آن سامانه را راستی‌آزمایی یا مجاز کند.

فصل‌های بعدی یا متن اجراییِ درون‌گنجانده‌شده می‌توانند برای فرایندی خاص، جفت‌های بیشتری را ممنوع کنند. آن‌ها نمی‌توانند جفتِ ممنوع‌شده در اینجا را مجاز کنند.

الزام تفکیک وظایف در همه رده‌ها اعمال می‌شود و چهار جایگاه راه تحقق آن است. پرسشِ متناسب با رده این است که آیا می‌توان این جایگاه‌ها را ادغام کرد یا یک دارنده چند جایگاه را بر عهده بگیرد. برای نهادی یا سامانه‌ای که در محدودهٔ زیر فعالیت می‌کند:

<a id="3-independence-conflict-and-control-lines"></a>
### ۳. استقلال، تعارض و خطوط کنترل

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§2](#2-four-seat-constitutional-requirement)؛ [پاسخ‌گویی متناسب با اختیار](core_01_c_stewardship_capacity_principles.md#181-governance-as-authorized-structure)؛ [مادهٔ XXIV](core_06_rights_part_d.md) (*تفسیر قانون اساسی، بازبینی و تضمین‌های ضدتسخیر*).
- پایین‌دست: [§4](#4-wrong-seat-routing)؛ [§5](#5-published-placement-vacancy-and-substitution)؛ [§8](#8-act-records-and-attributable-handoffs)؛ نقش‌های مؤلفهٔ گواهی فصل هشتم؛ نگهداری سوابق فصل نهم؛ منع داوری دربارهٔ خود در مراجع فصل دوازدهم.
- همراه با این بخش بخوانید: [خط کنترل مادی](../../core_05.035_band_accountability.md#material-control-line)؛ [CI-5](../../corpus_institutions/ci_08.210_conflict_integrity_anti_capture_anti_corruption.md) (*یکپارچگی تعارض، ضدتسخیر و ضدفساد*) و [CF-7](../../z_corpus_forum/cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md) (*تضمین‌های یکپارچگی، عملیات ضدتسخیر و پشتیبانی ضدداوری دربارهٔ خود*) برای تضمین‌های عملیاتیِ تعارض و منع داوری دربارهٔ خود.

</details>

<br>

*به زبان ساده: تغییر نامِ جایگاه استقلال ایجاد نمی‌کند. مرجع راستی‌آزمایی یا بازبین مستقل نیست اگر موجودِ صاحب‌احساس یا دفتری که در پی نتیجه است بتواند در آن اقدام او را هدایت کند، برکنار کند، پاداش دهد، مجازات کند یا بی‌سروصدا تصمیمش را نقض کند.*

استقلال کارکردی بر اساس اختیار و کنترل واقعی سنجیده می‌شود، نه عنوان‌ها. در مورد یک عمل واحد:

- جایگاه راستی‌آزمایی یا مجوزدهی و جایگاه اعتراض باید بیرون از [خط کنترل مادی](../../core_05.035_band_accountability.md#material-control-line) جایگاه آغازگر باشند؛
- طرفی که منفعت خود او با آن عمل تعیین می‌شود نباید جایگاه راستی‌آزمایی یا مجوزدهی یا جایگاه اعتراض را در اختیار داشته باشد؛
- دارندهٔ متعارض جایگاه ثبت باید آن سابقه را همراه با مسیر کامل ممیزی به جانشینِ منتشرشده بسپارد، نه اینکه تعارض را خود حل کند یا نگهداری سابقه را رها کند؛ و
- کناره‌گیری اختیار نسبت به عمل را برمی‌دارد؛ جایگاه را به درخواست‌کننده، خط گزارش‌دهی او یا نزدیک‌ترین فرد منتقل نمی‌کند.

برای عمل موردنظر، [Material Control Line](../../core_05.035_band_accountability.md#material-control-line) را ردیابی کنید. زیرساخت مشترک، پشتیبانی اداری یا سابقه انتصاب به‌تنهایی این خط را برقرار نمی‌کند، اما این ترتیبات نباید در عمل قضاوت مستقل را تضعیف کنند.

استقلال با امضای دوم، کمیته‌ای صوری، برچسبی داخلی یا گواهی تولیدشده با ابزار محقق نمی‌شود، اگر مرجعِ ظاهراً بررسی‌کننده اختیار، دسترسی به شواهد، رهایی از کنترل مادی یا توان واقعی برای رد کردن و ارجاع دادن را نداشته باشد.

<a id="4-wrong-seat-routing"></a>
### ۴. ارجاع به جایگاه نادرست

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§2](#2-four-seat-constitutional-requirement)؛ [§3](#3-independence-conflict-and-control-lines).
- پایین‌دست: [§5](#5-published-placement-vacancy-and-substitution)؛ [§8](#8-act-records-and-attributable-handoffs)؛ [قواعد جایگاه مشترک CI-4.6](../../corpus_institutions/ci_16.205_appointment_competency_rotation_removal.md#ci-46-shared-seat-rules).
- همراه با این بخش بخوانید: [فصل یکم §17.5 وظیفهٔ مقاومت](core_01_c_stewardship_capacity_principles.md#175-duty-to-resist).

</details>

<br>

*به زبان ساده: اگر گامی در حوزه مسئولیت شما نیست، بی‌سروصدا آن را بر عهده نگیرید و صرفاً کنار نکشید. شکاف را ثبت کنید و موضوع را به جای درست بسپارید. بهتر آن است که فرایند طوری طراحی شود که هر گام، بی‌نیاز از تشخیص کسی، به محل درست برسد.*

سرپرستی که از او خواسته می‌شود گامی بیرون از جایگاه خود بردارد باید:

1. آن گام را بدون ادعای تصمیم‌گیری دربارهٔ ماهیت موضوع رد کند؛
2. جایگاهی را که می‌تواند آن را انجام دهد و، در صورت انتشار، دارنده یا جانشین آن را نام ببرد؛
3. درخواست، جایگاه در اختیار، خلأ یا تعارض و مسیر استفاده‌شده را ثبت کند؛
4. شواهد و یکپارچگی هر سابقه‌ای را که دریافت کرده حفظ کند؛ و
5. بدون تأخیر قابل‌اجتناب ارجاع دهد.

این پاسخ انجام وظیفه است، نه رها کردن عمل. عمل از جایگاه درست ادامه می‌یابد. برداشتن گام صرفاً به این دلیل که سرپرست نزدیک‌تر، سریع‌تر، ارشدتر یا تنها فردِ آگاه است، جای خالیِ یک جایگاه را برطرف نمی‌کند.

<a id="5-published-placement-vacancy-and-substitution"></a>
### ۵. تعیین جایگاه منتشرشده، خلأ و جانشینی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§2](#2-four-seat-constitutional-requirement)؛ [§3](#3-independence-conflict-and-control-lines)؛ [شفافیت](definitions/subcore_03.oversight_transparency_and_audit.md#transparency)؛ [ممیزی‌پذیری](definitions/subcore_03.oversight_transparency_and_audit.md#auditability).
- پایین‌دست: [§8](#8-act-records-and-attributable-handoffs)؛ [CI-3.2](../../corpus_institutions/ci_08.205_institutional_design_separation_of_powers.md#ci-8205-2-functional-separation-lanes) (*مسیرهای جداسازی کارکردی*)؛ [CI-4.5](../../corpus_institutions/ci_16.205_appointment_competency_rotation_removal.md#ci-16205-5-authorized-roles-and-accountability-chains) (*نقش‌های مجاز و زنجیره‌های پاسخ‌گویی*)؛ سوابق فصل هشتم و نهم.
- همراه با این بخش بخوانید: [منشور](../../core_03.000_definitions_home.md#continuity-band) و [فصل سیزدهم §5](core_12_governance.md#5-authorized-roles-competency-development-and-contribution).

</details>

<br>

*به زبان ساده: سازمان باید پیش از رسیدن پروندهٔ دشوار اعلام کند چه کسی هر وظیفه را بر عهده دارد، از جمله اینکه هنگام غیبت یا تعارض دارندهٔ معمول چه کسی جایگزین می‌شود.*

هر پذیرنده‌ای که اعمال الزام‌آور مادی انجام می‌دهد باید نقشه‌ای منتشرشده، ممیزی‌پذیر و قابل‌اعتراض نگهداری کند که موارد زیر را مشخص کند:

- هر جایگاه در کدام مسیر، دفتر، نقش یا فرایند قرار دارد؛
- آن جایگذاری برای کدام اعمال و دامنه‌ها اعمال می‌شود؛
- هر ترتیب مجازِ میزبانیِ ادغام‌شده و تضمین استقلال آن؛
- جانشینِ دارندهٔ غایب، کنارگذاشته‌شده، تسخیرشده یا دچار تعارض؛ و
- مسیر مستقل در صورت در دسترس نبودن جانشین واجد صلاحیت.

جایگاهِ تعیین‌نشده، خالی یا دچار تعارض، نقصی در حکمرانی است که باید ثبت و اصلاح شود. این جایگاه خودبه‌خود به جایگاه آغازگر، طرف ذی‌نفع، بهره‌بردار یا مافوقی در [خط کنترل مادی](../../core_05.035_band_accountability.md#material-control-line) او منتقل نمی‌شود. تا زمان اصلاح، عمل به جانشین منتشرشده یا مسیر مستقل ارجاع می‌شود. صرف عجله مجوز دورزدن الزام استقلال نیست.

تفویض، همان مرز جایگاه، وظایف مربوط به شواهد، سابقه و مهلت را حفظ می‌کند و همچنان تابع [خط کنترل مادی](../../core_05.035_band_accountability.md#material-control-line) است. تفویض جایگاه تازه‌ای ایجاد یا جایگاه‌ها را ادغام نمی‌کند و به نماینده اجازه نمی‌دهد کاری را انجام دهد که جایگاه تفویض‌کننده نمی‌توانست انجام دهد؛ از جمله تبدیل توصیه یا الزام متناسب با طبقه برای جداسازی کامل چهار جایگاه به اجازهٔ ادغام.

<a id="6-proportional-scaling-and-merged-hosting"></a>
### ۶. تناسب مقیاس و میزبانی ادغام‌شده

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§2](#2-four-seat-constitutional-requirement)؛ [ذی‌نفعی مادی](core_00_preamble.md#material-stake)؛ [ضرورت](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#necessity)؛ [تناسب](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality).
- پایین‌دست: [فصل نهم §3.7](core_11_standing_assessment.md#59-informal-and-small-scope-records)؛ [CJS-2.4](../../corpus_joint_structure/cjs_20.110_specific_joint_interlocks.md#cjs-20110-4-class-scaled-lane-staffing-and-competency-redundancy) (*نیروی انسانی مسیر و افزونگی صلاحیت متناسب با طبقه*)؛ [CI-3.2](../../corpus_institutions/ci_08.205_institutional_design_separation_of_powers.md#ci-8205-2-functional-separation-lanes) (*مسیرهای جداسازی کارکردی*).
- همراه با این بخش بخوانید: [بار قابل‌اجتناب](../../core_05.040_band_continuity.md#avoidable-burden) و [فصل یکم §3.3 فرایند ضدتحقیر](core_01_a_values_principles.md#33-anti-degrading-process).

</details>

<br>

*به زبان ساده: گروه‌های کوچک و غیررسمی به چهار ادارهٔ بزرگ نیاز ندارند. اما به بررسی مستقل واقعی، سابقهٔ قابل‌استفاده و مسیر اعتراض نیاز دارند. مقیاس روش تأمین نیرو را تغییر می‌دهد، نه جداسازیِ مورد حمایت را.*

شدت جداسازی، نیروی انسانی، افزونگی و رسمیت آن متناسب با ذی‌نفعی مادی، طبقهٔ سامانه، وابستگی و زیانِ به‌طور معقول قابل‌پیش‌بینی است.

پذیرندهٔ کوچک یا غیررسمی فقط در صورت تحقق همهٔ موارد زیر می‌تواند دو جایگاه را در یک دفتر یا نزد یک ذی‌شعور قرار دهد:

- ادغام با دامنه ضروری و متناسب باشد؛
- ادغام منتشر، ممیزی‌پذیر و قابل‌اعتراض باشد و در سابقهٔ عمل افشا شود؛
- تضمین استقلال به خطرهای ناشی از ادغام بپردازد؛
- جایگاه آغازگر عمل خود را راستی‌آزمایی یا مجاز نکند؛
- ادغام راستی‌آزمایی با ثبت و راستی‌آزمایی با اعتراض همچنان ممنوع بماند؛ و
- هنگام فراتررفتن تعارض، زیان مادی یا اعتراض از مرز قانونی دارندهٔ ادغام‌شده، مسیر مستقلی در دسترس باشد.

کارهای غیررسمی، بدون دستمزد، یاری متقابل، مراقبتی، تعمیراتی، آموزشی، تعاونی و سرپرستی اجتماعی می‌توانند برای بررسی مربوط از نهادِ اتکای بی‌طرفی استفاده کنند که اختیارش منتشر شده باشد. هرجا مسیر واقعاً بی‌طرف و پاسخ‌گو وجود دارد، قانون اساسی رسمیت نهادی‌ای را که دامنه به‌طور معقول نمی‌تواند فراهم کند الزام نمی‌کند.

کمبود نیرو، سرعت، راحتی یا تمرکز تخصص به‌تنهایی ادغام را توجیه نمی‌کند. موضع متناسب با طبقه در [§2 کف قانون اساسی چهار جایگاه](#2-four-seat-constitutional-requirement) حاکم است: برای طبقهٔ A هیچ انحرافی مجاز نیست و هر انحراف در دامنهٔ طبقهٔ B یا C باید الزامات بالا را برآورده کند. هرچه ذی‌نفعی مادی بیشتر باشد، فرضِ وجود دفترهای جداگانه، افزونگی صلاحیت و جانشینان مستقل قوی‌تر است.

<a id="7-emergency-and-urgent-action"></a>
### ۷. اقدام اضطراری و فوری

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§2](#2-four-seat-constitutional-requirement)؛ [§6](#6-proportional-scaling-and-merged-hosting)؛ [فصل دوازدهم §6.1 اقدامات اضطراری و بار ادامه‌دادن](../../core_15.000_forum.md#61-emergency-measures-and-continuation-burden)؛ [موضع موقت پیش‌فرض](core_01_b_interaction_interpretation.md#default-interim-posture).
- پایین‌دست: فرایندهای رخداد، مهار، انتشار، ادامه و بازبینی پس از رخداد در متن اجراییِ تعیین‌شده.
- همراه با این بخش بخوانید: [به‌موقع‌بودن](definitions/subcore_03.apex_timeliness_leg.md#timeliness-constitutional)، [حفظ شواهد](definitions/subcore_03.oversight_transparency_and_audit.md#evidence-preservation) و [فهرست جایگاه CI-4.6 — گونه‌های نقش فرایندی و مرزهای عملیاتی](../../corpus_institutions/ci_16.205_appointment_competency_rotation_removal.md#ci-46-seat-containment).

</details>

<br>

*به زبان ساده: اضطرار واقعی ممکن است اقدام پیش از پایان بررسی معمول را توجیه کند. این وضعیت توالی را عوض می‌کند، نه مالکیت جایگاه یا موضع جداسازی متناسب با طبقه را. عامل را مجاز نمی‌کند ادامهٔ اقدام خودش را تأیید کند، ردپا را پاک کند یا بعداً بازبین نهایی شود.*

هرگاه تأخیر خطرِ قابل‌پیش‌بینیِ معقولِ آسیب جدی و قریب‌الوقوع ایجاد کند، جایگاه آغازگر یا مهارِ مجاز می‌تواند پیش از تکمیل راستی‌آزمایی پیشینی معمول، حداقل اقدام برگشت‌پذیر لازم را انجام دهد، اما فقط در صورتی که:

- اختیار اضطراری، دامنه، زمان آغاز، انقضا و دلیل آن فوراً یا در نخستین زمان ممکن از نظر فیزیکی ثبت شود؛
- شواهد و اعتراض‌ها حفظ شوند؛
- اطلاع‌رسانی و مشارکت در مهلت قانون اساسیِ مربوط دوباره برقرار شوند؛
- جایگاه مستقل راستی‌آزمایی یا اجازه‌دهی هر ادامه‌ای فراتر از حد فوری را بررسی کند؛ و
- عمل پس از رخداد مستقلاً بازبینی شود.

اقدام اضطراری:

- به کنشگر اجازه نمی‌دهد ادامهٔ اقدام خود را راستی‌آزمایی کند؛
- عامل را متولیِ سابقهٔ متعارض نمی‌کند؛
- به کنشگر اجازه نمی‌دهد به اعتراض نسبت به اقدام خود رسیدگی کند؛
- ضرورت موقت را به اختیار دائمی تبدیل نمی‌کند؛
- اجازهٔ ادغام هیچ‌یک از چهار جایگاه را در یک نهاد یا سامانهٔ ردهٔ A نمی‌دهد.

هیچ‌یک از موارد زیر به‌تنهایی وضعیت اضطراری نیست:

- مهلت;
- هدف انتشار;
- کمبود نیروی انسانی؛ یا
- نگرانی اعتباری.

<a id="8-act-records-and-attributable-handoffs"></a>
### ۸. سوابق عمل و واگذاری‌های قابل‌انتساب

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: از [§2](#2-four-seat-constitutional-requirement) تا [§7](#7-emergency-and-urgent-action)؛ [سابقهٔ عمل الزام‌آور مادی](../../core_05.035_band_accountability.md#materially-binding-act-record)؛ [اقدام قابل‌انتساب](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#attributable-action)؛ [یکپارچگی انتساب](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#attribution-integrity).
- پایین‌دست: [CS-4 §10 اقدام قابل‌انتسابِ قابل‌بازرسی](../../corpus_systems/cs_16.305_critical_system_stewardship.md#cs-16305-103-inspectable-attributable-action)؛ [قواعد جایگاه مشترک CI-4.6](../../corpus_institutions/ci_16.205_appointment_competency_rotation_removal.md#ci-46-shared-seat-rules)؛ هر سابقهٔ فرایندی که §8 بر آن حاکم است؛ [`materially_binding_act_record.schema.json`](../../implementation/schemas/materially_binding_act_record.schema.json) (*قالب پایهٔ قابل‌بررسی ماشینی؛ پشتیبانی فرایندی، نه تعریفی دوم*).
- همراه با این بخش بخوانید: [§4 ارجاع به جایگاه نادرست](#4-wrong-seat-routing) و [فصل چهارم §5](core_04_burden_traceability_verification.md#5-compliance-evidence-standard).

</details>

<br>

*به زبان ساده: هر عمل الزام‌آور مادی سابقهٔ عملی دارد که نشان می‌دهد چه رخ داده، چه کسی هر جایگاه را در اختیار داشته، چه چیزی تصمیم‌گیری شده و اعتراض به کجا می‌رود.*

هر عمل الزام‌آور مادی باید [Materially Binding Act Record](../../core_05.035_band_accountability.md#materially-binding-act-record) (**سابقهٔ عمل**) قابل‌شناسایی داشته باشد. سابقهٔ عمل می‌تواند در یک سابقهٔ رسمیِ خاصِ فرایند مربوط یا در مجموعه‌ای از سوابق رسمیِ مرتبط، قابل‌انتساب و حافظ یکپارچگی ثبت شود. اگر سابقهٔ رسمی موجود یا مجموعهٔ پیوندخورده همهٔ عناصر لازم را روشن مشخص کند، پیوندها و تاریخچهٔ نسخه‌ها را حفظ کند و از مسیر رسمی مجاز در دسترس بماند، سند تکراری جداگانه لازم نیست.

سابقهٔ عمل باید دست‌کم موارد زیر را مشخص کند:

- شناسهٔ پایدار سابقه، نسخهٔ جاری و زمان‌مهرهای مهم ایجاد و تغییر؛
- عمل، دامنهٔ مادی، وضعیت و اختیار حاکم بر آن؛
- جایگاه آغازگر، دارنده و اختیار؛
- جایگاه راستی‌آزمایی یا اجازه‌دهی، دارنده، معیار حاکم، تصمیم، شروط یا دلایل مهم و زمان تصمیم؛
- جایگاه ثبت، دارنده، اختیار نگهداری و نسخهٔ ثبت‌شده؛
- جایگاه اعتراض یا مسیر منتشرشدهٔ چالش و وضعیت فعلی چالش یا اصلاح؛
- هر تفویض، کناره‌گیری، جایگزینی، ادغام مجاز یا عدول اضطراری؛ و
- شواهد و پیوندهای مهم سوابق، تحویل‌ها، ردها، شروط، اعتراض‌های حل‌نشده، مهلت‌ها، نسخه‌های جایگزین‌شده و اصلاحات لازم برای بازسازی عمل.

سوابق ویژهٔ فرایند می‌توانند فیلدهای سخت‌گیرانه‌تر یا مختص حوزه اضافه کنند. نباید این حداقل را حذف یا نقض کنند یا بازسازی آن را ناممکن سازند. کنترل‌های قانونیِ حریم خصوصی، محرمانگی و امنیت بر نحوهٔ دسترسی یا افشای مواد حفاظت‌شده حاکم‌اند؛ اما اجازه نمی‌دهند ردپای رسمی پاک شود یا برای راستی‌آزمایی، اعتراض، اصلاح یا جبرانِ مجاز بی‌استفاده گردد.

گزارش‌ها نشان می‌دهند چه کسی چه کاری انجام داده است، اما به‌تنهایی ثابت نمی‌کنند که اقدام معتبر بوده است. گزارش، امضا، ردپای مدل، فهرست بررسی یا گواهی‌ای که توسط کائن هوشمند یا سامانهٔ انجام‌دهندهٔ اقدام ایجاد شده باشد، نقشی محدود دارد:

- این موارد می‌توانند مدرک ارائه کنند یا به Act Record پیوند داده شوند.
- این موارد نمی‌توانند جایگزین بررسی و تصمیم مستقل یا خودِ Act Record رسمی شوند.

<a id="9-relationship-to-later-processes"></a>
### ۹. رابطه با فرایندهای بعدی

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: از [§1](#1-purpose-scope-and-owner-boundary) تا [§8](#8-act-records-and-attributable-handoffs).
- پایین‌دست: [فصل هشتم](../../core_09.000_system_alignment_certification_evaluation.md#chapter-nine-system-alignment-certification)؛ [فصل نهم](../../core_10_standing_assessment.md#chapter-ten-contribution-violation-and-standing-model--measurement)؛ [فصل دوازدهم](../../core_13_forum.md#chapter-thirteen-forums-and-jurisdiction)؛ [فصل سیزدهم](../../core_14_governance.md#chapter-fourteen-constitutional-contract-legitimacy-authorization-and-stewardship).
- همراه با این بخش بخوانید: [سلسله‌مراتب داخلی و پشتهٔ اختیارات](definitions/subcore_03.integrative_corpus_and_authority.md#owner-non-relocation) و [دفتر ثبت مالکیت دیباچه](core_00_preamble.md#4-principles-definitions-and-rights).

</details>

<br>

*به زبان ساده: فصل‌های بعدی می‌گویند هر فرایند چه چیزی را ارزیابی، ثبت، تعیین تکلیف و جبران کند. این فصل می‌گوید هنگام انجام این کارها قدرت چگونه باید جدا بماند.*

هر فرایند قانون اساسیِ بعدی باید توضیح دهد چهار جایگاه را چگونه تعیین و به‌کار می‌گیرد و چگونه از این فصل پیروی می‌کند. در عمل:

- سابقهٔ خود فرایند می‌تواند سابقهٔ عمل باشد یا جزئیات مختص فرایند را به آن بیفزاید.
- اگر یک سابقهٔ فرایندی چند عمل الزام‌آور مادی را پوشش دهد، می‌تواند به سابقهٔ عمل جداگانهٔ هر عمل پیوند دهد.
- اگر مسیر سابقهٔ رسمی کامل و قابل‌ردیابی بماند، سابقهٔ تکراری جداگانه لازم نیست.
- نام‌گذاری متفاوت برای یک فرایند، آن را از [§4 ارجاع به جایگاه نادرست](#4-wrong-seat-routing) یا [§8 سوابق عمل و واگذاری‌های قابل‌انتساب](#8-act-records-and-attributable-handoffs)، از جمله قواعد واگذاری و جایگاه نادرست، معاف نمی‌کند.

به‌ویژه:

- **فصل هشتم — گواهی هم‌راستایی سامانه:** بهره‌بردار سامانه یا پیشنهاددهندهٔ گواهی جایگاه آغازگر است، نه راستی‌آزمای خود؛ یافته‌های محدود به مؤلفه، یکپارچه‌سازی سابقهٔ گواهی، نگهداری و اعتراض‌ها باید در جایگاه‌های قانونی و مسیرهای منع داوری دربارهٔ خود باقی بمانند.
- **فصل نهم — سوابق وضعیت:** درخواست‌کننده، مرجع گشایش سابقه، متولی سابقه و مسیر اعتراض، کف چهار جایگاه را همراه با قواعد سخت‌گیرانه‌تر فصل نهم دربارهٔ نگهداری، مدعی، سوابق غیررسمی و منع نگهداری سابقه توسط خود به‌کار می‌گیرند.
- **فصل دوازدهم — مراجع رسیدگی:** ثبت دادخواست، تحقیق، بررسی ماهوی، نگهداری سابقه، تجدیدنظر و بررسی ادعای جانبداری یا سوءاستفادهٔ فرایندیِ خود مرجع باید مرزهای قابل‌اعمال جایگاه و منع داوری دربارهٔ خود را حفظ کند.
- **فصل سیزدهم — حکمرانی:** تعریف نقش‌ها، برنامه‌های صلاحیت، تفویض، جانشینی و طراحی نهادی باید جایگاه‌ها را مستقر و پایدار کنند، نه اینکه فقط نامشان را تکرار کنند.

یک فصل بعدی می‌تواند به‌دلیل خطر بیشتر یا متفاوت در فرایند خود، الزامات قوی‌تری برای استقلال، کناره‌گیری، تفکیک، نگهداری، هیئت یا بازبینی بیفزاید. اما نمی‌تواند الزامات این فصل را محدودتر کند؛ و جایگاهی که تعیین نشده، طبق [§5.3 جایگاهی که نقشه بدون متصدی می‌گذارد، یا متصدری که نمی‌تواند خدمت کند](../../core_08.000_functional_independence_separation_of_duties.md#53-a-seat-the-map-leaves-unplaced-or-a-holder-who-cannot-serve) به کنشگر منتقل نمی‌شود.

---

**فایل پیشین:** [core_07.000_charters.md](core_07_charters.md)

**فایل بعدی:** [core_09.000_system_alignment_certification_evaluation.md](core_09.000_system_alignment_certification_evaluation.md#chapter-nine-part-a-certification-evaluation)
