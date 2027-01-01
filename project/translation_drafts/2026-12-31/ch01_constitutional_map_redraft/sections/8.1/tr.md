<!-- locale: tr -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 Süreç Haritası

```mermaid
flowchart TB
    D["Bölüm 6<br/><br/>İşlevsel bağımsızlık<br/>ve görevlerin ayrılığı"]
    H["Bölüm 5<br/><br/>Sistem ve Kurum<br/>Tüzükleri"]
    S["Bölüm 8<br/><br/>Sistem uyum sertifikasyonu"]
    I["Bölüm 9<br/><br/>Kurumsal uyum sertifikasyonu"]
    subgraph Q["Bölüm 10 · Statü Kayıtları ve ölçüm"]
        direction LR
        E["Davranış veya sonuçlara ilişkin kanıt<br/><br/>Alt bölüm 3-A ila 3-C uyarınca doğrulanmış"]
        C["Katkı kaydı<br/><br/>ve ölçümü"]
        V["İhlal kaydı<br/><br/>ve ölçümü"]
    end
    subgraph N["Bölüm 10 ila 13 · statü etkileri"]
        direction LR
        U["Takdir, ödüller,<br/><br/>yetkinlik izinleri"]
        R["Statü kilitleri,<br/><br/>düzeltme ve telafi"]
    end
    M["Bölüm 14<br/><br/>Anayasa karşıtı görevi kötüye kullanma incelemesi"]
    L["Bölüm 12<br/><br/>Anayasa Karşıtı Güven Kilidi"]
    F["Bölüm 15 ve 16 forumları<br/><br/>Denetim, itiraz ve zamanında inceleme"]
    X["Bölüm 18 ve 19<br/><br/>Yaptırım: bağlayıcı kararların yerine getirilmesi,<br/>sınırlar içinde özel yaptırım"]
    D -.->|yayımlanmış makam haritasında yetkiyi ayırır| H
    H -->|kurumsal kapsamı ve makamları yayımlar| I
    H -->|sertifikasyon için kapsamı ve makamları yayımlar| S
    D -.->|her aşamada yetkiyi ayırır| I
    D -.->|her aşamada yetkiyi ayırır| E
    D -.->|her aşamada yetkiyi ayırır| F
    C --> U
    V --> R
    M -->|yalnızca nihai tespit| L
    V -->|koşulları karşılayan bulgu<br/>ve iddia| M
    S -->|esaslı sertifikasyon kanıtı| E
    I -->|esaslı sertifikasyon kanıtı| E
    E -->|doğrulanmış katkı| C
    E -->|doğrulanmış ihlal| V
    F -.->|tüm aşamaları denetler| E
    F -.->|kurumsal sertifikasyonu denetler| I
    R -->|nihai etkiler yerine getirilir| X
    L -->|kilit uygulanır| X
    F -->|kararlar ve sonuçlar| X
    F -.->|yaptırımı inceler| X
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

Süreç zinciri tek bir anayasal süreç olarak kalır, çünkü her aşama tanımlanmış ve incelenebilir bir sonucu bir sonrakine aktarır. Anayasal sınırlar içinde kalır, çünkü:

- [**Anayasal Dörtlü**](core_00.000_preamble.md#constitutional-tetrad), her aşamanın katılıma açık, gözetim altında, hesap verebilir ve zamanında olmasını gerektirir;
- [**İki Anayasal Amaç**](core_00.000_preamble.md#two-constitutional-aims), sürecin **Gelişim** ve **Süreklilik** amaçlarına birlikte hizmet etmesini gerektirir; ve
- Hak Tabanları, her aşamanın pazarlığa kapalı korumaları daraltmasını, dolanmasını veya içini boşaltmasını yasaklar.

Bu kurallar birlikte, anayasal yükümlülükleri duyarlı varlıkların yalnızca kâğıt üzerinde değil, uygulamada da denetleyebileceği, itiraz edebileceği, onarabileceği ve dayanabileceği kayıtlara ve kararlara dönüştürür.
