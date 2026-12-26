<!-- locale: fa -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 9f64b9fe3559ef55702c4a99188b4d92e1ba41effeadf1f0ade9e0562e410025 -->
<!-- source-title: 3.2.5 What Every Lock Must Meet -->
<!-- source-anchor: #325-what-every-lock-must-meet -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="325-what-every-lock-must-meet"></a>
##### 3.2.5 الزامات هر قفل

به زبان ساده، هر قفل باید ضروری، متناسب، حسابرسی‌پذیر، قابل اعتراض، محدود به حد لازم و در صورت امکان زمان‌دار باشد. به یافته نقض تأییدشده متصل است و نه به هویت، وضعیت، اتهام یا شهرت.

هر قفل باید الزامات [§4 طراحی و اجرای قفل](#4-lock-design-and-enforcement) را برآورده کند.

- [§۴.۱ تعریف و اعمال](#41-definition-and-attachment) (*شرط یافته تأییدشده، حدود اثر شخصیت و فیلدهای اتصال*)؛
- [§۴.۲ تناسب و سنجش](#42-proportionality-and-calibration) (*ضروری، متناسب، محدود به حد لازم و زمان‌دار*)؛
- [§۴.۳ رؤیت‌پذیری سابقه و ارجاع بالاتر](#43-record-visibility-and-escalation) (*قابل حسابرسی و اعتراض*)؛ و
- [§۴.۴ قواعد ویژه نقض](#44-special-violation-rules) و [§۴.۵ قفل‌های ویژه](#45-special-locks)، با همان فیلدهای اتصال بیان شده‌اند.

عدم تهاتر و رؤیت‌پذیری مشارکت همچنان تابع [زیرمتن ۱۰-B §۴.۴ سوابق پیوندی جایگاه و پیوند منع تهاتر](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) است؛ این فصل هنگام طراحی و اجرای قفل‌ها آن قاعده را اعمال می‌کند.
