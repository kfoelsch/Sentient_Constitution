<!-- locale: fa -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9431bc9dfd87607870e1ef359e60bd34c21e51880a82db829558af29df5bde03 -->
<!-- source-title: 6. Slot Grammar and Shared Scaling -->
<!-- source-anchor: #6-slot-grammar-and-shared-scaling -->
<!-- translation-status: AI-assisted, unreviewed -->

### 6. دستور زبان جایگاه و مقیاس‌بندی مشترک

<details>
<summary><strong><span style="color: #2563eb;">ردیابی</span></strong></summary>

- بالادست: [§4 ابعاد ورودی اندازه و شدت](#4-magnitude-and-severity-input-dimensions).
- همراه بخوانید: [§8 مقیاس یکپارچهٔ تناسبی LEQU، محورهای مشارکت و تخلف](#8-unified-proportional-lequ-scale--contribution-and-violation-axes).

</details>

<br>

<a id="651-what-the-slot-grammar-does"></a>
<a id="661-what-the-slot-grammar-does"></a>
<a id="671-what-the-slot-grammar-does"></a>
<a id="711-what-the-slot-grammar-does"></a>

*به زبان ساده، این بخش به نه جایگاه ممکن در هر یک از دو محور جدا نام‌های سازگار می‌دهد و مقیاس اثر را توضیح می‌دهد. یک محور مشارکت تأییدشده و دیگری سوابق جایگاه تخلف‌های تأییدشده را ثبت می‌کند. شمارهٔ مشترک محورها را یکی نمی‌کند و کمک، آسیب را جبران نمی‌کند. مقیاس یکپارچهٔ **بخش 8** هر دو محور را بر پایهٔ اثر تناسبی LEQU تعیین می‌کند.*

دستور زبان جایگاه از شمارهٔ `s`، از **1** تا **9**، استفاده می‌کند. هر محور جایگاه خود را دارد:

- **محور مشارکت** ماهیت مثبتِ مشارکت را ثبت می‌کند؛ و
- **محور نقض** یافته‌های نقضِ راستی‌آزمایی‌شده را ثبت می‌کند.

شمارهٔ جایگاه یکسان می‌تواند در هر دو محور بیاید، اما محور‌ها جدا می‌مانند. جایگاه مشارکت، جایگاه نقض نیست و جایگاه نقض هم جایگاه مشارکت نیست.
