# Def.A-S3.6 امین سابقه

ترجمه با کمک هوش مصنوعی، پیش‌نویس بازبینی‌نشده. منبع انگلیسی `definitions/governance_architecture.md`، SHA-256 `78f73d7ee05bc71cacdc70b544bc29c433ddf04c353ee06225b3dff6ac5d7ad1`.

#### Def.A-S3.6 امین سابقه

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- منابع پایین‌دستی:
  - [زیرمجموعه 10-B §7 نگهداری سوابق و اختیار گشودن](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority) (S10-B §7)؛
  - [فصل پنج §6 نقشه نقش منشور و نگهداری سابقه دائمی](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6)؛
  - **CI-6.205 §6** (*محتوا، بازبینی و الگوی تشکیل منشورهای سامانه‌ای و نهادی*)؛ و
  - [زیرمجموعه 10-B §9.4 امین پشتیبان سابقه](../subcore_10.020_standing_assessment.md#94-backup-record-custodian).
- مؤلفه خوشه: [معماری حکمرانی، تمرکززدایی و تمرکز قدرت](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- همراه با این موارد خوانده شود:
  - [جایگاه سابقه](governance_architecture.md#defa-s37-record-seat)،
  - [مرجع گشودن سابقه](governance_architecture.md#defa-s38-record-opening-authority)،
  - [سابقه دائمی](standing.md#defa312-standing-record)،
  - [جایگاه اعتراض](governance_architecture.md#defa-s31-contest-seat)،
  - [خط کنترل مادی](governance_architecture.md#defa-s48-material-control-line)،
  - [نقشه نقش منشور](systems_institutions_charters.md#defc-s92-charter-role-map)، و
  - [حفاظت از شواهد](transparency_and_audit.md#defo13-evidence-preservation).
- لایه: طبق [مقدمه §3.2](../core_00.000_preamble.md#32-governance-layers)، هم در **لایه قرارداد قانون اساسی (CCL)** و هم در **مشارکت در سامانه ذی‌نفعان (SSP)** اعمال می‌شود.

</details>

<br>

*به زبان ساده: امین سابقه نهادی است که پس از مجاز شدن یک سابقه دائمی از سوی مرجع، آن را ثبت، نگهداری و اصلاح می‌کند. آنچه راستی‌آزمایی شده نگه می‌دارد؛ خود راستی‌آزمایی نمی‌کند و به اعتراض رسیدگی نمی‌کند. امین نمی‌تواند موضوع سابقه رسمی، مدعی، معترض یا شخصی باشد که آنها را کنترل می‌کند یا تحت کنترل آنهاست.*

- **چیستی**
  - **در دامنه:**
    - **شامل:** نهادی که [جایگاه سابقه](governance_architecture.md#defa-s37-record-seat) را برای یک [سابقه دائمی](standing.md#defa312-standing-record) در اختیار دارد: هر نسخه مجاز را ثبت و نگهداری می‌کند، نسخه‌بندی را کنترل می‌کند، مسیر اعتراض را منتشر می‌کند و پاسخگوی تداوم سابقه رسمی است. ممکن است [نقشه نقش منشور](systems_institutions_charters.md#defc-s92-charter-role-map) آن را تعیین کند، دارنده جایگزین یک سابقه رسمی باشد یا امین پشتیبان سابقه باشد ([زیرمجموعه 10-B §9.4 امین پشتیبان سابقه](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)).
    - **قاعده:** نهاد مسئول جایگاه سابقه برای سابقه دائمی را تعیین کنید.
    - **دفاع محسوب نمی‌شود:** صرف نگهداری یک نسخه یا ثبت آن، جایگاه سابقه را ایجاد نمی‌کند.
  - **خارج از دامنه:** [مرجع گشودن سابقه](governance_architecture.md#defa-s38-record-opening-authority) که راستی‌آزمایی و مجاز می‌کند؛ جایگاه اعتراض؛ ثبت‌کننده‌ای که اسناد را بایگانی و رسید صادر می‌کند؛ نگهداری اتفاقی یا نسخه‌ای که بدون اختیار بر سابقه رسمی نگهداری می‌شود.
<a id="record-custodian-a"></a>
- **سنجش و ارزیابی**
  - **سنجش اصلی:** [خانواده سنجش پاسخگویی](apex_accountability_leg.md#measuring-accountability) و [خانواده سنجش نظارت](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) با هم به‌کار می‌روند تا معلوم شود هر سابقه دائمی نزد نهادی نام‌برده و مستقل از موضوع، مدعیان و معترضان آن، با ردپای کامل حسابرسی نگهداری می‌شود.

    **ارزیابی اصلی:** متصدی هر سابقه رسمی و هر نسخه را شناسایی کنید. بررسی کنید امین پیش از اقدام نام‌گذاری شده، بیرون از [خط کنترل مادی](governance_architecture.md#defa-s48-material-control-line) موضوع و مدعی و معترض است، مرجع همان سابقه رسمی نیست و تاریخچه نسخه‌ها و مسیر منتشرشده اعتراض را نگه می‌دارد.
  - **سنجش ثانویه:** [حفاظت از شواهد](transparency_and_audit.md#defo13-evidence-preservation)، [درستی انتساب](accountability_and_redress.md#defa-s13-attribution-integrity)، [حسابرسی‌پذیری](transparency_and_audit.md#defo11-auditability) و [اعتراض‌پذیری](accountability_and_redress.md#defa-s16-contestability)—سنجش‌های مکمل برای درستی، بازسازی و اصلاح.

    **ارزیابی ثانویه:** بررسی کنید اعتراض هنگام دریافت ثبت شده باشد، هنگام بروز تعارض یا خلأ، نگهداری همراه با ردپای کامل منتقل شده باشد و امین نه اثری اعمال کرده و نه مسیری را پنهان کرده باشد.
<a id="record-custodian-c"></a>
- **الزامات**
  - **شکست اصلی:** هر یک از این موارد برقرار باشد:
    - امین خودِ موضوع، مدعی یا معترض باشد یا در خط کنترل مادی آنها قرار گیرد؛
    - همان سابقه رسمی را نیز راستی‌آزمایی کند یا به اعتراض آن رسیدگی کند؛
    - نسخه‌ای را ثبت کند که هیچ مرجعی مجاز نکرده است.
  - **شکست ثانویه:** نگهداری دچار وقفه شود، اعتراض هنگام دریافت ثبت نشود، ردپای حسابرسی در انتقال از دست برود، امین ثبت را به همکاری موضوع مشروط کند، یا طرف منشور از راهی که کنترل می‌کند امین پشتیبان را انتخاب، منصوب یا تأمین مالی کند.
