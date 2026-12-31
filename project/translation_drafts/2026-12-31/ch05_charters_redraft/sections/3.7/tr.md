<!-- locale: tr -->
<!-- source-file-sha256: 933a76109b8a6e3f6b316017c2942cd00ff97da69ea7546470e20e4e5cac633f -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 Bir Bakışta Süreç

Şema, bir İşleten Taraf'ı, başkaları için esaslı olup olmadığı sorusundan Sistem Tüzüğü'nü veya Kurum Tüzüğü'nü yayımlamaya ve onu doğru tutmaya kadar izler. Bir sorun çözüm süresi içinde giderilmezse, tüzük süreci onu bu bölümün dışında düzenlenen bir incelemeye gönderir. Bundan sonraki kısımlar her adımı aynı sırayla açıklar.

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (bağlayıcı değildir): şema nasıl okunur</span></strong></summary>

> Yalın dille: Sistem Tüzüğü veya Kurum Tüzüğü'nü kimse bahşetmez ve kurulmak için kimsenin iznine gerek yoktur. Faaliyeti başkaları için esaslı olan bir Tüzüklü Taraf, neyi yapmaya yetkili olduğunu öne sürdüğünü ve her makamda kimin bulunduğunu yayımlar; kilit görevlerindeki makam sahipleri de denetlenir. Denetimden geçemeyen bir makam sahibi değiştirilir veya sorunun nedeni giderilir ve Tüzüklü Taraf yoluna devam eder. Çözüm süresi sona erdiğinde eksiklik hâlâ giderilmemişse, bir forum başkalarını koruyan en hafif adımdan başlayarak Tüzüklü Taraf kuruluşu inceleyebilir. Tüzüklü Taraf kuruluşu L Sınıfının altına küçülmeye zorlamak veya feshetmek ancak daha hafif adımlar başarısız olursa gündeme gelir. Feshedilmiş bir Tüzüklü Taraf, üzerindeki kilit sürdüğü sürece geri dönemez.
>
> Düz oklar ana yoldur. Noktalı oklar istisnalar ve devirlerdir; her birinde onu öngören kısım yazılıdır. Yan kenarları çift çizgili kutular başka bir bölüme veya dahil edilmiş uygulama metnine aittir. Şema hiçbir yükümlülük, makam veya alan eklemez ve üzerindeki hiçbir adım bir izin verilmesi değildir.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Yaptığınız şey başkalarını esaslı biçimde etkileyebilir mi?<br/>(L Sınıfı veya üstü)"}
    C["§5, §6 Sistem Tüzüğü veya<br/>Kurum Tüzüğü yayımlayın<br/><br/>Amaç, sınırlar, ona kimin bağlı olduğu,<br/>onu kimin değiştirdiği, her makamda kimin bulunduğu"]
    H["§7 Görev sahibi beyanını yayımlayın<br/><br/>Kilit görevlerde kim var, onları kim<br/>kontrol ediyor, nasıl ödüllendiriliyorlar"]
    K["§9 Doğru tutun<br/><br/>Takvime göre gözden geçirin<br/>Her uyumsuzluğu açıkça giderin"]
    X[["Bölüm 8 — Uyum sertifikasyonu<br/><br/>Kapsamı gerçek işleyişle karşılaştırır<br/><br/>Bu bölümün dışında"]]
    P["P Sınıfı: Sistem Tüzüğü veya<br/>Kurum Tüzüğü gönüllüdür<br/><br/>Yayımlamak bu bölüm kapsamında<br/>hiçbir yükümlülük doğurmaz<br/><br/>§4 Başlamak için kimsenin iznine gerek yok"]
    D{"§7 Kuruluş denetimi geçildi mi?"}
    F["§8 Bir makam sahibi kuruluş denetiminden geçemiyor<br/><br/>Tüzüklü Taraf kuruluşu değil, eksikliği giderin:<br/>makam sahibini değiştirin veya nedeni giderin<br/>Yanıt için kısa bir süre,<br/>çözüm için daha uzun bir süre"]
    W{"§8 Çözüm süresi hâlâ açık mı?"}
    R[["Alt bölüm 12-C — Yapısal inceleme<br/><br/>Yalnızca bir forum karar verir<br/>Başkalarını koruyan en hafif adım<br/><br/>Bölüm 12 alt bölümü"]]
    E[["Alt bölüm 12-C — L Sınıfının altına küçültme veya fesih<br/><br/>Fesih yalnızca son adım olarak<br/>§7.5 Feshedilmiş bir Tüzüklü Taraf,<br/>kilit sürerken geri dönemez<br/><br/>Bölüm 12 alt bölümü"]]
    Q -->|"Evet"| C
    Q -->|"Hayır"| P
    P -.->|"Esaslı hâle gelirse veya uygunluk iddia ederse — §3"| C
    C --> H
    H --> D
    D -->|"Evet"| K
    D -.->|"Hayır"| F
    F --> W
    W -.->|"Evet: çözüldü, yeniden denetle"| D
    W -.->|"Hayır: hâlâ çözülmedi — §8.7"| R
    R -.->|"Daha hafif adımlar başarısız olursa"| E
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
