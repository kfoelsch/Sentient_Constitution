<!-- locale: ur -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 عمل کا نقشہ

```mermaid
flowchart TB
    D["باب 6<br/><br/>عملی آزادی<br/>اور فرائض کی علیحدگی"]
    H["باب 5<br/><br/>نظام اور ادارہ جاتی<br/>چارٹر"]
    S["باب 8<br/><br/>نظام کی ہم آہنگی کی تصدیق"]
    I["باب 9<br/><br/>ادارہ جاتی ہم آہنگی کی تصدیق"]
    subgraph Q["باب 10 · حیثیت کے ریکارڈ اور پیمائش"]
        direction LR
        E["طرزِ عمل یا نتائج کے بارے میں ثبوت<br/><br/>ذیلی ابواب 3-A تا 3-C کے تحت تصدیق شدہ"]
        C["خدمات کا ریکارڈ<br/><br/>اور پیمائش"]
        V["خلاف ورزی کا ریکارڈ<br/><br/>اور پیمائش"]
    end
    subgraph N["ابواب 10 تا 13 · حیثیت کے اثرات"]
        direction LR
        U["اعتراف، صلے،<br/><br/>اہلیت کی اجازتیں"]
        R["حیثیت کے تالے،<br/><br/>اصلاح اور تلافی"]
    end
    M["باب 14<br/><br/>آئین مخالف بدعملی کا جائزہ"]
    L["باب 12<br/><br/>آئین مخالفت پر اعتماد کا تالا"]
    F["ابواب 15 اور 16 کے فورم<br/><br/>نگرانی، اعتراض اور بروقت جائزہ"]
    X["ابواب 18 اور 19<br/><br/>نفاذ: لازمی احکامات پر عمل،<br/>حدود کے اندر خصوصی نفاذ"]
    D -.->|شائع شدہ نشستوں کے نقشے میں اختیار الگ کرتا ہے| H
    H -->|ادارے کا دائرہ اور نشستیں شائع کرتا ہے| I
    H -->|تصدیق کے لیے دائرہ اور نشستیں شائع کرتا ہے| S
    D -.->|ہر مرحلے پر اختیار الگ کرتا ہے| I
    D -.->|ہر مرحلے پر اختیار الگ کرتا ہے| E
    D -.->|ہر مرحلے پر اختیار الگ کرتا ہے| F
    C --> U
    V --> R
    M -->|صرف حتمی طور پر قرار دیے جانے پر| L
    V -->|شرط پوری کرنے والا باضابطہ نتیجہ<br/>اور الزام| M
    S -->|تصدیق کا اہم ثبوت| E
    I -->|تصدیق کا اہم ثبوت| E
    E -->|تصدیق شدہ خدمات| C
    E -->|تصدیق شدہ خلاف ورزی| V
    F -.->|تمام مراحل کی نگرانی کرتے ہیں| E
    F -.->|ادارہ جاتی تصدیق کی نگرانی کرتے ہیں| I
    R -->|حتمی اثرات پر عمل| X
    L -->|تالے پر عمل| X
    F -->|احکامات اور نتائج| X
    F -.->|نفاذ کا جائزہ لیتے ہیں| X
    style H fill:#1e293b,stroke:#2563eb,color:#ffffff
    style D fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style V fill:#1e293b,stroke:#db2777,color:#ffffff
    style U fill:#1e293b,stroke:#9333ea,color:#ffffff
    style R fill:#1e293b,stroke:#9333ea,color:#ffffff
    style M fill:#1e293b,stroke:#db2777,color:#ffffff
    style L fill:#1e293b,stroke:#9333ea,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
```

یہ مرحلہ وار سلسلہ ایک ہی آئینی عمل رہتا ہے کیونکہ ہر مرحلہ ایک متعین اور قابلِ جائزہ نتیجہ آگے سونپتا ہے۔ یہ آئینی حدود کے اندر رہتا ہے کیونکہ:

- [**آئینی چہارگانہ**](core_00.000_preamble.md#constitutional-tetrad) تقاضا کرتا ہے کہ ہر مرحلہ شرکت پر مبنی، زیرِ نگرانی، جوابدہ اور بروقت رہے؛
- [**دو آئینی مقاصد**](core_00.000_preamble.md#two-constitutional-aims) تقاضا کرتے ہیں کہ یہ عمل **شگفتگی** اور **تسلسل** دونوں کی ایک ساتھ خدمت کرے؛ اور
- حقوق کی کم از کم حدیں ہر مرحلے کو ناقابلِ سمجھوتا تحفظات محدود کرنے، نظرانداز کرنے یا کھوکھلا کرنے سے منع کرتی ہیں۔

یہ قواعد مل کر آئینی فرائض کو ایسے ریکارڈوں اور فیصلوں میں بدلتے ہیں جنہیں باشعور ہستیاں صرف کاغذ پر نہیں بلکہ عملاً جانچ سکتی ہیں، ان پر اعتراض کر سکتی ہیں، ان کی مرمت کر سکتی ہیں اور ان پر بھروسا کر سکتی ہیں۔
