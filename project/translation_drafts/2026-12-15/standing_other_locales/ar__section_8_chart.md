<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["استخدم الجدول 2 بعد اكتمال الثلاثة فقط"]
        direction LR
        P1["السؤال 1: تأكيد ما حدث"]
        P2["§3–§5، §6.2 السؤال 2: قياس المنفعة أو الخسارة المتحقق منها"]
        P3["§7 المصادر الدستورية: تحديد المصادر المطلوبة"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["أبعاد القياس: العمق ونطاق الكائنات ذات الإحساس والهشاشة<br/>والمدة والدوام أو عدم القابلية للعكس والمدى والأهمية<br/>الدستورية"]
    K["تقييم النتائج المتحقق منها بالكامل عبر الأبعاد: الإصابة<br/>البدنية والصدمة النفسية والإكراه والحرمان من الحرية أو<br/>تعريضها للخطر والضرر التراكمي وسائر المنفعة أو الخسارة<br/>المعترف بها"]
    E["تطبيق التناسب لتقدير أثر LEQU المتكامل. تشكل الأبعاد<br/>التقدير ولا تمنح زيادات مستقلة للخانة"]
    A["تعيين خانة واحدة من التقدير المتكامل باستخدام الجدول 2.<br/>شرح أثر كل بعد جوهري ولماذا لم تتحكم الأبعاد المستبعدة"]
    M["كل تعيين قابل للتتبع والتدقيق والطعن ويلتزم الحد الأدنى<br/>للحقوق. المساهمة لا تنقل الأعباء إلى الغير وتتسق مع<br/>الدستور"]
    D["تسجيل طبيعة السلوك في أوصاف مستقلة قابلة للتتبع. قد تحكم<br/>الإسناد وشدة المراجعة والضمانات والعلاج أو تعيين الفصل<br/>الثالث عشر"]
    G["لا تغير الخانة لمجرد الواجب أو الإهمال أو القصد أو الإخفاء<br/>أو التكرار أو التفـاقم أو الإكراه أو العنف أو خطر الحرية<br/>أو قابلية التصحيح أو النتيجة المفضلة. لا تستنتج الطبيعة من<br/>المقدار ولا تستبدل بها المقدار المتحقق منه"]
    Q{"هل تغير النتائج المتحقق منها أثر LEQU المتكامل؟"}
    Y(["تتحرك الخانة بقدر تغير التقدير فقط"])
    N(["طبيعة السلوك لا تغير الخانة"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|نعم| Y
    Q -->|لا| N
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
