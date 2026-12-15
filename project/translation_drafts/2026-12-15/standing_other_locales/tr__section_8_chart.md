<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["Tablo 2'yi yalnız üçü tamamlandıktan sonra kullanın"]
        direction LR
        P1["Soru 1: olanı doğrula"]
        P2["§3–§5, §6.2 Soru 2: doğrulanmış yarar veya kaybı ölç"]
        P3["§7 Anayasal kaynaklar: gerekenleri belirle"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Boyutlar: derinlik, duyarlı varlık kapsamı, kırılganlık,<br/>süre, kalıcılık veya geri döndürülemezlik, erişim ve<br/>anayasal önem"]
    K["Doğrulanmış sonuçları boyutlarla tam değerlendirin.<br/>Bedensel yaralanma, psikolojik travma, zorlama,<br/>özgürlükten yoksunluk veya tehlike, birikimli zarar ve<br/>diğer tanınan yarar veya kayıp"]
    E["Orantılılıkla bütünleşik LEQU etkisini tahmin edin.<br/>Boyutlar tahmini biçimlendirir, bağımsız düzey bonusu<br/>değildir"]
    A["Tablo 2 ile bütünleşik tahminden tek düzey atayın. Her<br/>önemli boyutun etkisini ve atlananların neden belirleyici<br/>olmadığını açıklayın"]
    M["Her atama izlenebilir, denetlenebilir, itiraza açık olmalı<br/>ve Hak Tabanını karşılamalı. Katkı yükü dışsallaştırmamalı<br/>ve Anayasayla uyumlu olmalı"]
    D["Davranış niteliğini ayrı izlenebilir tanımlayıcılarla<br/>kaydedin. Atıf, inceleme yoğunluğu, koruma, giderim veya<br/>Bölüm On Üç belirlemesini yönetebilirler"]
    G["Yalnız görev, ihmal, niyet, gizleme, tekrar, ağırlaştırma,<br/>zorlama, şiddet, özgürlük tehlikesi, düzeltilebilirlik<br/>veya tercih edilen sonuç nedeniyle düzeyi değiştirmeyin.<br/>Büyüklükten nitelik çıkarmayın veya doğrulanmış büyüklüğün<br/>yerine koymayın"]
    Q{"Doğrulanmış sonuçlar bütünleşik LEQU etkisini değiştiriyor<br/>mu?"}
    Y(["Düzey yalnız tahmin değiştiği ölçüde değişir"])
    N(["Davranış niteliği düzeyi değiştirmez"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Evet| Y
    Q -->|Hayır| N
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
