<!-- locale: ur -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 چار نشستوں کی علیحدگی کا نقشہ

ہر **اہم طور پر لازم کرنے والے فعل** پر لازم ہے کہ اسی فعل کے ان تحفظات کی پابندی کرے:

- لازم ہے کہ آغاز کرنے والی نشست اپنے ہی فعل کی نہ توثیق کرے، نہ اسے اجازت دے۔
- لازم ہے کہ توثیق یا اجازت کی نشست اس فعل کے سرکاری ریکارڈ کی تحویل نہ رکھے۔
- لازم ہے کہ توثیق یا اجازت کی نشست اس فعل پر کسی اعتراض کا جائزہ نہ لے۔
- توثیق یا اجازت اور اعتراض کے جائزے کی نشستوں کا آغاز کرنے والی نشست کی [اہم کنٹرول کی لکیر](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) سے باہر ہونا لازم ہے۔

<details>
<summary><strong><span style="color: #2563eb;">قاری کے لیے رہنمائی (غیر نافذ): چار نشستوں کی علیحدگی کا نقشہ</span></strong></summary>

> یہ نقشہ چار کام اور کسی فعل اور اس کے فعل کے ریکارڈ کا ایک عمومی سفر دکھاتا ہے۔ یہ کوئی پانچویں نشست شامل نہیں کرتا، کوئی آفاقی ترتیب مقرر نہیں کرتا، اور نہ آزادی، نشستوں کی متناسب یکجائی، ہنگامی کارروائی یا اعتراض کی ترسیل سے متعلق باب 6 کے قواعد کو بدلتا ہے۔

</details>

<br>

```mermaid
flowchart TB
    I["آغاز کرنے والی نشست<br/><br/>فعل کی درخواست یا تجویز دیتی ہے، اسے چلاتی ہے،<br/>اس کا دعویٰ کرتی ہے، یا اسے شروع کرتی ہے"]
    V["توثیق یا اجازت کی نشست<br/><br/>ثبوت اور اختیار کی جانچ کرتی ہے؛<br/>توثیق کرتی، اجازت دیتی، انکار کرتی یا شرط لگاتی ہے"]
    R["سرکاری ریکارڈ کی تحویل کی نشست<br/><br/>فعل کا ریکارڈ درج کرتی، اس میں ترمیم کرتی،<br/>اسے محفوظ رکھتی اور شائع کرتی ہے"]
    C["اعتراض کے جائزے کی نشست<br/><br/>اعتراضات وصول کرتی اور ان کا جائزہ لیتی ہے؛<br/>اصلاح کرتی، حد لگاتی یا آگے بھیجتی ہے"]
    I -->|فعل یا درخواست| V
    V -->|تعین| R
    R -->|سرکاری ریکارڈ بنیاد دیتا ہے| C
    C -->|جائزے کا نتیجہ| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
