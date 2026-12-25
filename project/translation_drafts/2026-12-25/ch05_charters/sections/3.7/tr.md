<!-- locale: tr -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 Bir bakışta süreç

Grafik, Sistem Şartını veya Kurumsal Şartını yayınlayarak ve doğru tutarak, bir Operasyon Tarafının diğerleri için önemli olup olmadığı sorusunu takip etmektedir. Çözüm penceresi içinde bir sorun çözülmezse, kiralama süreci sorunu bu bölümün dışında ele alınan bir incelemeye gönderir. Bundan sonraki bölümlerde her adım aynı sırayla açıklanmaktadır.

<details>
<summary><strong><span style="color: #2563eb;">Okuyucu rehberliği (çalışmıyor): grafiğin nasıl okunacağı</span></strong></summary>

> Basit bir ifadeyle: hiç kimse bir Sistem Sözleşmesi veya Kurumsal Sözleşme vermez ve hiç kimsenin oluşturmak için izne ihtiyacı yoktur. Faaliyetleri başkaları için önemli olan bir Sözleşmeli Taraf, yapma yetkisine sahip olduğunu iddia ettiği şeyleri ve her koltuğun kimin elinde olduğunu yayınlar ve kilit makamların sahipleri kontrol edilir. Başarısız olan sahibi değiştirilir veya nedeni giderilir ve Chartered Party yoluna devam eder. Çözüm penceresi sona erdiğinde hata hala giderilmemişse bir forum, diğerlerini koruyan en hafif adımdan başlayarak Sözleşmeli Tarafı inceleyebilir. Chartered Party'nin L sınıfının altına küçülmesi veya feshedilmesi ancak daha hafif adımlar başarısız olursa mümkün olur. Feshetilmiş bir Sözleşmeli Parti, üzerindeki kilit devam ettiği sürece geri gelmeyebilir.
>
> Düz oklar ana yoldur. Noktalı oklar, onları oluşturan bölümle etiketlenmiş istisnalar ve aktarmalardır. Çift yan çubuklu kutular başka bir bölüme veya birleştirilmiş uygulama metnine aittir. Tablo hiçbir görev, koltuk veya alan eklemez ve üzerinde hiçbir adım atılması izin verilmesi anlamına gelmez.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Yaptığınız şey diğer insanları maddi olarak etkileyebilir mi?<br/>(Sınıf L veya üstü)"}
    C["§5, §6 Sistem Şartını Yayınlayın veya<br/>Kurumsal Tüzük<br/><br/>Amaç, sınırlar, ona güvenen,<br/>onu kim değiştiriyor, her koltuğu kim tutuyor"]
    H["§7 Ofis sahibinin beyanını yayınlayın<br/><br/>Kilit ofisler kimin elinde, kim kontrol ediyor?<br/>nasıl ödüllendiriliyorlar"]
    K["§9 Doğru tutun<br/><br/>Plana uygun inceleme<br/>Açıktaki herhangi bir uyumsuzluğu düzeltin"]
    X[["Sekizinci Bölüm — Uyum belgelendirmesi<br/><br/>Kapsamı gerçek işleyişle karşılaştırır<br/><br/>Bu bölümün dışında"]]
    P["P Sınıfı: Sistem Şartı veya<br/>Kurumsal Tüzük isteğe bağlıdır<br/><br/>Birini yayınlamak görev yaratmaz<br/>bu bölüm altında<br/><br/>§4 Başlamak için kimsenin iznine ihtiyacınız yok"]
    D{"§7 Formasyon kontrolü başarılı mı?"}
    F["§8 Bir hamil formasyon kontrolünde başarısız olur<br/><br/>Arızayı Chartered Party'yi değil düzeltin:<br/>tutucuyu değiştirin veya nedeni düzeltin<br/>Cevaplamak için kısa bir pencere,<br/>çözmek için daha uzun bir süre"]
    W{"§8 Çözüm penceresi hala açık mı?"}
    R[["Alt çekirdek 12-C — Yapısal inceleme<br/><br/>Yalnız forum karar verir<br/>Başkalarını koruyan en hafif adım<br/><br/>On İkinci Bölüm alt çekirdeği"]]
    E[["Alt çekirdek 12-C — Class L altına küçültme veya fesih<br/><br/>Fesih son çare<br/>§8.5 Feshedilen taraf kilit sürerken dönemez<br/><br/>On İkinci Bölüm alt çekirdeği"]]
    Q -->|"Evet"| C
    Q -->|"HAYIR"| P
    P -.->|"Maddi hale gelir veya uyumluluk iddiasında bulunur - §3"| C
    C --> H
    H --> D
    D -->|"Evet"| K
    D -.->|"HAYIR"| F
    F --> W
    W -.->|"Evet: çözüldü, tekrar kontrol edin"| D
    W -.->|"Hayır: hâlâ çözümlenmedi — §8.7"| R
    R -.->|"Daha küçük adımlar başarısız olur"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```
