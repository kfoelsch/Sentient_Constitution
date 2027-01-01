<!-- locale: fa -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 نقشه تفکیک چهار جایگاه

هر **اقدام دارای الزام اساسی** باید این تضمین‌ها را در مورد همان اقدام رعایت کند:

- جایگاه آغازکننده نباید اقدام خود را راستی‌آزمایی یا مجاز کند.
- جایگاه راستی‌آزمایی یا اجازه نباید نگهداری سابقه رسمیِ آن اقدام را بر عهده داشته باشد.
- جایگاه راستی‌آزمایی یا اجازه نباید اعتراض به آن اقدام را بازبینی کند.
- جایگاه‌های راستی‌آزمایی یا اجازه و بازبینی اعتراض باید بیرون از [زنجیره کنترل اساسیِ](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) جایگاه آغازکننده باشند.

<details>
<summary><strong><span style="color: #2563eb;">راهنمای خواننده (غیرالزام‌آور): نقشه تفکیک چهار جایگاه</span></strong></summary>

> این نقشه چهار کارکرد و مسیر معمول یک اقدام و سابقه آن را نشان می‌دهد. جایگاه پنجمی نمی‌افزاید، ترتیبی همگانی تجویز نمی‌کند و قواعد فصل 6 درباره استقلال، ادغام متناسب چند جایگاه در یک نهاد، اقدام اضطراری یا مسیردهی اعتراض را تغییر نمی‌دهد.

</details>

<br>

```mermaid
flowchart TB
    I["جایگاه آغازکننده<br/><br/>اقدام را درخواست یا پیشنهاد می‌کند، اداره می‌کند،<br/>ادعا می‌کند یا آغاز می‌کند"]
    V["جایگاه راستی‌آزمایی یا اجازه<br/><br/>شواهد و اختیار را بررسی می‌کند؛<br/>راستی‌آزمایی می‌کند، اجازه می‌دهد، رد می‌کند یا مشروط می‌کند"]
    R["جایگاه نگهداری رسمی سوابق<br/><br/>سابقه اقدام را وارد، اصلاح، حفظ<br/>و منتشر می‌کند"]
    C["جایگاه بازبینی اعتراض<br/><br/>اعتراض‌ها را دریافت و بازبینی می‌کند؛<br/>اصلاح، محدود یا ارجاع می‌کند"]
    I -->|اقدام یا درخواست| V
    V -->|تشخیص| R
    R -->|سابقه رسمی پشتوانه بازبینی است| C
    C -->|نتیجه بازبینی| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
