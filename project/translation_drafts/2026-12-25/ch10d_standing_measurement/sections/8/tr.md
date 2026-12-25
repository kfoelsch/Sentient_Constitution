<!-- locale: tr -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. Birleşik orantılı LEQU ölçeği — Katkı ve İhlal Eksenleri

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (işlemsel değil) — beş katlı ilerleme</span></strong></summary>

> Ölçek `s` = 7 = bir LEQU noktasına dayanan beş katlı ilerleme kullanır. İki eksende de `s` konumunun asgari büyüklüğü 2–9 konumları için `5^(s−7)` LEQU’dur. Konum 1 sıfırdan başlar. Benimsenen uygulama sayısal eşikleri ve kalibrasyon örneklerini yayımlayabilir. Konum 1, Katkı Ekseninde doğrulanmış anayasal temeli, İhlal Ekseninde ilk olumlu eşiğin altındaki doğrulanmış kaybı içerir. Katkı veya ihlalin yokluğu tek başına `s` = 1 kaydı değildir.
>
> **Okunabilir dayanak.** Kalibrasyon örneği olarak 80 yıllık insan yaşamını kullanarak orta sütunu yukarı doğru tam yaşam eşdeğeri yarar, kullanılabilir zaman veya eklenen haklarla uyumlu kaynak ve kapasite olarak okuyun. Aşağı doğru eşdeğer kayıp, yoksunluk, israf veya olanakların kapanmasıdır. Kaynak miktarı tek başına sayılmaz. Üretilen veya önlenen anayasal sonuç belirleyicidir.

</details>

<details>
<summary><strong><span style="color: #2563eb;">İzlenebilirlik</span></strong></summary>

- Önceki bağlantılar: [§6 Koltuk Kuralları ve Ortak Ölçekleme](#6-slot-grammar-and-shared-scaling).
- Birlikte okuyun: [§7 Eksen Atamasına Anayasal Girdiler](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*Basitçe **Tablo 2** doğrulanmış katkı ve ihlali aynı orantılı etki ölçeğine yerleştirir. Üst konumlar daha büyük bütünleşik anayasal yarar veya kayıp demektir. Kayıtlar ve eksenler ayrı kalır. Ölçek ahlaki değeri değil büyüklüğü karşılaştırır ve yardımla zararın dengelenmesine izin vermez.*

Şema bir konum atamasını baştan sona izler. Adımların işlem sırasını gösterir. Bu sıra, her kuralı belirten aşağıdaki listeden farklıdır.

```mermaid
flowchart TB
    subgraph PRE["Tablo 2’yi yalnızca üç adım tamamlanınca kullanın"]
        direction LR
        P1["Soru 1<br/><br/>Olanı doğrular"]
        P2["§3–§5, §6.2 Soru 2<br/><br/>Doğrulanmış yarar veya kaybı ölçer"]
        P3["§7 Anayasal kaynaklar<br/><br/>Gerekli kaynaklar belirlendi"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Ölçek boyutları<br/><br/>Derinlik, duyarlı varlık kapsamı,<br/>kırılganlık, süre,<br/>kalıcılık veya geri döndürülemezlik,<br/>erişim ve anayasal önem"]
    K["Doğrulanmış sonuçlar<br/><br/>Ölçek boyutlarıyla tam değerlendirme<br/>Bedensel yaralanma, psikolojik travma, zorlama, özgürlükten yoksunluk veya tehlike, birikimli zarar ve diğer tanınan yarar veya kayıp"]
    E["Orantılılığı uygulayın<br/><br/>Bütünleşik LEQU etkisini tahmin edin<br/>Boyutlar tahmini biçimlendirir, bağımsız ek puan değildir"]
    A["Bir konum atayın<br/><br/>Bütünleşik tahmin ve Tablo 2 ile<br/>Her önemli boyutun etkisini ve dışarıda kalanların neden belirleyici olmadığını açıklayın"]
    M["Her atama şunları sağlamalı<br/><br/>İzlenebilirlik, denetlenebilirlik, itiraz edilebilirlik ve geçerli Haklar Tabanı<br/>Katkı ayrıca dışsallaştırmama ve anayasal uyum gerektirir"]
    D["Davranış niteliğini kaydedin<br/><br/>Ayrı izlenebilir tanımlayıcılar olarak<br/>Atfı, inceleme yoğunluğunu, güvenceleri, giderimi veya On Üçüncü Bölüm nitelemesini belirleyebilir"]
    G["Konumu yükseltmeyin veya düşürmeyin<br/><br/>Yalnızca görev, ihmal, niyet, gizleme, tekrar, ağırlaştırma, zorlama, şiddet, özgürlük tehlikesi, düzeltilebilirlik veya tercih edilen sonuç nedeniyle<br/>Niteliği büyüklükten çıkarmayın ya da doğrulanmış büyüklüğün yerine koymayın"]
    Q{"Doğrulanmış sonuçlar bütünleşik LEQU etkisini değiştiriyor mu?"}
    Y(["Konum yalnızca değişen tahmin kadar değişir"])
    N(["Davranış niteliği konumu değiştirmez"])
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

Orantılılığı uygulayarak derinlik, algılayan kapsamı, kırılganlık, süre, kalıcılık veya geri döndürülemezlik, erişim ve anayasal kritiklik üzerinden bütünleşik LEQU etkisini tahmin edin. Bu boyutlar LEQU tahminini biçimlendirir; bağımsız yuva bonusları değildir.

- **Sıra ve konum:**
  - **Tablo 2’yi** Soru 1 olayı doğruladıktan, Soru 2 doğrulanmış yarar veya kaybı ölçtükten, **3–5 ve 6.2 bölümleri** uygulandıktan ve **7. bölüm** kaynakları belirlendikten sonra kullanın.
  - Bütünleşik LEQU tahmininden tek bir yuva atayın.
    - Her maddi ölçeklendirme boyutunun tahmini nasıl etkilediğini ve dışarıda bırakılan boyutların neden belirleyici olmadığını açıklayın.
    - Her atama şunları karşılamalıdır:
      - izlenebilirlik;
      - denetlenebilirlik;
      - itiraz edilebilirlik; ve
      - uygulanabilir Hak Tabanı.
    - Katkı ayrıca dışsallaştırmama ve anayasal uyum koşullarını karşılamalıdır.
- **Nitelik ve sonuçlar:**
  - Davranış niteliği olgularını konum değişikliği olarak değil ayrı izlenebilir tanımlayıcılar olarak kaydedin. Kural [§4.2.2 Zararın Oluşma Şeklinin Kaydı](#422-how-the-way-a-harm-was-caused-is-recorded) içindedir.
  - Eylemin veya davranış dizisinin doğrulanmış sonuçlarını maddi ölçeklendirme boyutları üzerinden bütünüyle değerlendirin. Buna şunlar dâhildir:
    - **Bedensel ve zihinsel:**
      - bedensel yaralanma;
      - psikolojik travma;
    - **Zorlama ve özgürlük:**
      - zorlayıcı etkiler;
      - özgürlüğün kısıtlanması veya özgürlüğe yönelik tehlike;
    - **Birikimli ve diğer:**
      - birikimli zarar; ve
      - anayasal bakımdan tanınabilir diğer yarar veya kayıplar.
  - Davranışın niteliğini büyüklükten çıkarsamayın ve doğrulanmış büyüklüğün yerine davranışın niteliğini koymayın.

**Tablo 2** dokuz konumu sıralar. Her satır `s` numarasını, o konuma ulaşan ek yarar veya yüklenen kaybı (80 yıllık insan ömrü kalibrasyon örneğiyle) ve her eksendeki adı verir. Eşikler aynıdır, adlar ayrıdır. Katkı ve ihlal konumları ayrı kayıtlardır ve mahsuplaşmaz.

| `s` | 80 yıllık insan yaşamı ayarlaması — eklenen yarar / yüklenen kayıp | Katkı Ekseni | İhlal Ekseni |
| ---: | --- | --- | --- |
| 1 | Yaklaşık **9 günden az** | **Küçük Taban Katkısı** — değerlendirilen kapsam için anayasal tabanın doğrulanmış biçimde karşılanması; ölçülebilir her artış `s` = 2'nin altında kalır. | **Küçük Anayasal Etki** — kanıtlanmış maddi zarar olmasa bile resmî bir kusur dâhil, `s` = 2'nin altındaki doğrulanmış kayıp veya işlevsel bozulma. |
| 2 | Yaklaşık **9–47 gün** | **Düşük Taban Katkısı** — bu etki düzeyinde asgari tabanın üzerinde güvenilir ve sınırlı performans. | **Düşük Anayasal Etki** — bu etki düzeyinde doğrulanmış sınırlı kayıp. |
| 3 | Yaklaşık **47 gün–8 ay** | **Önemli Olumlu Katkı** — bu etki düzeyinde tabanın ötesine geçen gösterilebilir yarar. | **Önemli Anayasal Etki** — bu etki düzeyinde doğrulanmış önemli kayıp. |
| 4 | Yaklaşık **8 ay–3,2 yıl** | **Kayda Değer Olumlu Katkı** — doğrulanmış daha derin, kalıcı, yinelenen, kırılganlıklara duyarlı veya daha geniş yarar. | **Kayda Değer Anayasal Etki** — doğrulanmış kayda değer anayasal kayıp. |
| 5 | Yaklaşık **3,2–16 yıl** | **Ciddi Sorumlu Yönetim Olumlu Katkısı** — kalıcı sorumlu yönetim, eşgüdüm, bakım, onarım veya benzer süreğen yarar. | **Ciddi Anayasal Etki** — doğrulanmış ciddi anayasal kayıp. |
| 6 | Yaklaşık **16–80 yıl** | **Büyük Sorumlu Yönetim Olumlu Katkısı** — bir LEQU'ya yaklaşan büyük doğrulanmış yarar. | **Büyük Anayasal Etki** — bir LEQU'ya yaklaşan büyük doğrulanmış kayıp. |
| 7 | Yaklaşık **1–5 yaşam süresi** (**80–400 yıl**) | **Tanınmış Öncü** — en az bir LEQU tutarında doğrulanmış ve Anayasayla uyumlu yarar. | **Ağır Anayasal Etki** — en az bir LEQU tutarında doğrulanmış anayasal kayıp. |
| 8 | Yaklaşık **5–25 yaşam süresi** (**400–2.000 yıl**) | **Seçkin Öncü** — `s` = 7'yi maddi ölçüde aşan doğrulanmış yarar. | **Çok Ağır Anayasal Etki** — `s` = 7'yi maddi ölçüde aşan doğrulanmış kayıp. |
| 9 | En az **25 yaşam süresi** (**2.000+ yıl**) | **Örnek Öncü** — `s` = 8'i maddi ölçüde aşan doğrulanmış yarar. | **Felaket Boyutunda Anayasal Etki** — `s` = 8'i maddi ölçüde aşan doğrulanmış kayıp. |

<details>
<summary><strong><span style="color: #2563eb;">Uygulama birlikte işlerlik notu</span></strong></summary>

> Bu araç uygulamaya yönelik birlikte işlerlik malzemesi içerir. Dosyanın işlemsel kategorilerini destekler ve paralel kategori sistemi oluşturmaz.

Yuva gösterimi (`sub_tier`, `sub_tier_display` ve ilgili gösterim alanları) için makinece okunabilir alanlar [CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md) ve [ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json) içinde tanımlanmıştır. Uygulamanın dört bantlı eşlemesi birlikte çalışabilirlik yardımı olarak kalır ve işlemsel **Tablo 2**'ye birincil bant sütunu eklemez.

Ağırlıklı duyarlı varlıklar, kayıtlı durum kontrol noktaları ve sabit ölümlülük olmaması dahil örnek atamalar ve referans yöntem [LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md) içindedir. Hesaplar **8. bölümdeki** ortak eşik ve orantılı atama kuralının yerini alamaz, canlı kayıt atayamaz veya kimin sayılacağına karar veremez.

Benimsenen uygulama LEQU tahminleri ve anahtarlı gösterim etiketleri yayımlayabilir. Bunlar **8. bölümün** ortak eşik ve orantılı atama kuralını ya da On Dördüncü Bölüm niteleme güvencelerini, **uyumlu belge** değişikliği dışında değiştiremez.

</details>
