<!-- locale: fa -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 ترتیب رسیدگی به اختلاف

<a id="dispute-sequencing"></a>
درون نظام، نهاد یا حوزه تصمیم‌گیری از پیش مجاز، اختلاف عادی در دو گام پیش می‌رود:

- نخست از مسیر منتشرشده اعتراض و دادرسی منصفانه [مشارکت ذی‌نفعان در نظام](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) استفاده می‌کند.
- این فصل طبق **بخش ۴**، هنگامی که آن مسیر شرایط زیر را دارد، موضوع را به مرجع متناسب با موضوع اصلی می‌فرستد:
  - نتیجه را همچنان مورد اعتراض باقی بگذارد؛
  - وجود نداشته باشد؛
  - تسخیر شده باشد؛ یا
  - نتواند قانوناً جبران لازم را بدهد.

سه قاعده مانع تبدیل این ترتیب به وسیله تأخیر می‌شوند:

- مراجع **یکپارچگی**، **حوزه‌های فنی**، **محیط زیست** و **قانون اساسی** هنگامی که حوزه‌شان موضوع اصلی است به‌طور پیش‌فرض رهبری می‌کنند. این ترتیب معمول است و استثنایی برای دور زدن توالی نیست.
- فرایند داخلی ناتمام، برچسب «طی مراحل»، یا ادعای ناتمام بودن بازبینی داخلی نباید مراجع اصلی را معطل کند، تصمیم ماهوی آن‌ها را کنار بزند یا مهلت‌های **ماده XXX-C** (*کف حل‌وفصل به‌موقع و منع تأخیر*) را مصرف کند.
- دسترسی مستقیم هنگامی باز می‌ماند که انتظار به حقوق، شواهد، استقلال یا راه عملی بازگرداندن آنچه از دست رفته به‌طور اساسی آسیب بزند.

```mermaid
flowchart TB
  dispute["اختلاف عادی در نظام از پیش مجاز"]
  challengePath[["مسیر منتشرشده اعتراض مشارکت نظام ذی‌نفعان<br/><br/>بیرون از این فصل"]]
  stillOpen["هنوز مورد اعتراض، غایب، تسخیرشده یا ناتوان از جبران"]
  route["فصل پانزدهم بر پایه نفع اصلی ارجاع می‌دهد"]
  lead["خانواده اصلی: احساس‌مندان، فنی، نهادی، محیط زیست، سلامت یا قانون اساسی"]
  direct["دسترسی مستقیم اگر تأخیر حقوق، شواهد، استقلال یا ترمیم را به خطر اندازد"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
