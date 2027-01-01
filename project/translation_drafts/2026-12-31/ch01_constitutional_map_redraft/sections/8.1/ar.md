<!-- locale: ar -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 خريطة الإجراءات

```mermaid
flowchart TB
    D["الفصل 6<br/><br/>الاستقلال الوظيفي<br/>والفصل بين الواجبات"]
    H["الفصل 5<br/><br/>مواثيق الأنظمة<br/>والمؤسسات"]
    S["الفصل 8<br/><br/>منح شهادة توافق النظام"]
    I["الفصل 9<br/><br/>منح شهادة التوافق المؤسسي"]
    subgraph Q["الفصل 10 · سجلات الوضعية والقياس"]
        direction LR
        E["أدلة بشأن السلوك أو النتائج<br/><br/>متحقَّق منها بموجب الأبواب الفرعية 3-A إلى 3-C"]
        C["سجل المساهمة<br/><br/>وقياسها"]
        V["سجل الانتهاك<br/><br/>وقياسه"]
    end
    subgraph N["الفصول 10 إلى 13 · آثار الوضعية"]
        direction LR
        U["التقدير والمكافآت<br/><br/>وأذونات الكفاءة"]
        R["أقفال الوضعية<br/><br/>والتصحيح والانتصاف"]
    end
    M["الفصل 14<br/><br/>مراجعة السلوك المناهض للدستور"]
    L["الفصل 12<br/><br/>قفل الثقة بشأن السلوك المناهض للدستور"]
    F["منتديات الفصلين 15 و16<br/><br/>الإشراف والاعتراض والمراجعة في حينها"]
    X["الفصلان 18 و19<br/><br/>الإنفاذ: تنفيذ الأوامر المُلزِمة،<br/>والإنفاذ الخاص ضمن حدود"]
    D -.->|يفصل السلطة في خريطة المقاعد المنشورة| H
    H -->|ينشر نطاق المؤسسة ومقاعدها| I
    H -->|ينشر النطاق والمقاعد لمنح الشهادة| S
    D -.->|يفصل السلطة في كل مرحلة| I
    D -.->|يفصل السلطة في كل مرحلة| E
    D -.->|يفصل السلطة في كل مرحلة| F
    C --> U
    V --> R
    M -->|التصنيف النهائي فقط| L
    V -->|استنتاج رسمي مستوفٍ للشروط<br/>وادعاء| M
    S -->|أدلة جوهرية من منح الشهادة| E
    I -->|أدلة جوهرية من منح الشهادة| E
    E -->|مساهمة متحقَّق منها| C
    E -->|انتهاك متحقَّق منه| V
    F -.->|يشرف على جميع المراحل| E
    F -.->|يشرف على منح شهادة المؤسسة| I
    R -->|تنفيذ الآثار النهائية| X
    L -->|تنفيذ القفل| X
    F -->|الأوامر والنتائج| X
    F -.->|يراجع الإنفاذ| X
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

يظل المسار المتسلسل عملية دستورية واحدة لأن كل مرحلة تسلّم إلى ما بعدها نتيجة محددة قابلة للمراجعة. ويظل مقيّدًا بالدستور للأسباب الآتية:

- تشترط [**الرباعية الدستورية**](core_00.000_preamble.md#constitutional-tetrad) أن تظل كل مرحلة قائمة على المشاركة، وخاضعة للرقابة والمساءلة، وفي حينها؛
- ويشترط [**الهدفان الدستوريان**](core_00.000_preamble.md#two-constitutional-aims) أن تخدم العملية **الازدهار** و**الاستمرارية** معًا؛
- وتمنع أرضيات الحقوق كل مرحلة من تضييق الحمايات غير القابلة للتفاوض أو الالتفاف عليها أو تفريغها من مضمونها.

تحوّل هذه القواعد مجتمعةً الواجباتِ الدستورية إلى سجلات وقرارات تستطيع الكائنات الواعية أن تتحقق منها وتعترض عليها وتصلحها وتعتمد عليها في الواقع، لا على الورق فقط.
