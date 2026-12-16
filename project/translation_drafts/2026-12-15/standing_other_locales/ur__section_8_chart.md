<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["جدول 2 صرف تینوں مکمل ہونے پر استعمال کریں"]
        direction LR
        P1["سوال 1: جو ہوا اس کی تصدیق"]
        P2["§3–§5، §6.2 سوال 2: تصدیق شدہ فائدہ یا نقصان ناپیں"]
        P3["§7 آئینی ماخذ: مطلوبہ ماخذ شناخت کریں"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["پیمائشی جہتیں: گہرائی، حساس مخلوق کا دائرہ، کمزوری، مدت،<br/>پائیداری یا ناقابل واپسی ہونا، رسائی اور آئینی اہمیت"]
    K["جہتوں سے تصدیق شدہ نتائج کا مکمل جائزہ لیں۔ جسمانی چوٹ،<br/>نفسیاتی صدمہ، جبر، آزادی سے محرومی یا خطرہ، مجموعی ضرر اور<br/>دیگر تسلیم شدہ فائدہ یا نقصان"]
    E["تناسب سے مربوط LEQU اثر کا تخمینہ لگائیں۔ جہتیں تخمینہ<br/>بناتی ہیں، الگ اضافی درجے نہیں"]
    A["جدول 2 سے مربوط تخمینے پر ایک درجہ دیں۔ ہر اہم جہت کا اثر<br/>اور چھوڑی گئی جہتیں کیوں فیصلہ کن نہیں تھیں بتائیں"]
    M["ہر تعیین قابل سراغ، آڈٹ اور اعتراض کے قابل ہو اور حقوق کی<br/>کم از کم حد پوری کرے۔ شراکت بوجھ باہر نہ ڈالے اور آئین سے<br/>ہم آہنگ ہو"]
    D["طرز عمل کی نوعیت الگ قابل سراغ اوصاف میں درج کریں۔ یہ<br/>نسبت، جائزے کی شدت، تحفظ، تدارک یا باب تیرہ کی نامزدگی کو<br/>قابو کر سکتے ہیں"]
    G["صرف فرض، غفلت، ارادہ، چھپاؤ، تکرار، شدت، جبر، تشدد، آزادی<br/>کا خطرہ، اصلاح پذیری یا پسندیدہ نتیجے سے درجہ نہ بدلیں۔<br/>مقدار سے نوعیت اخذ یا تصدیق شدہ مقدار کی جگہ نہ رکھیں"]
    Q{"کیا تصدیق شدہ نتائج مربوط LEQU اثر بدلتے ہیں؟"}
    Y(["درجہ صرف تخمینے کی تبدیلی جتنا بدلے"])
    N(["طرز عمل کی نوعیت درجہ نہیں بدلتی"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|ہاں| Y
    Q -->|نہیں| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```
