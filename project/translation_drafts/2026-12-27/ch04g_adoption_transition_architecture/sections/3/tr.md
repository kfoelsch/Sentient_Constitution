<!-- locale: tr -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. Genel bakış: beş çaba ve aşama kontrol döngüsü

<details>
<summary><strong><span style="color: #2563eb;">İzlenebilirlik</span></strong></summary>

- Kaynak: [Madde XXXIII](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining) (*Benimseme geçişinin yönetişimi, sürekliliği ve temelinin yeniden belirlenmesi*) ve [Madde XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Tanınan hissedebilir varlıklar ve bölge dışı katılım*).
- Birlikte okuyun: [Benimseme geçişi aşaması](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*Yalın ifadeyle: her benimseme geçişi ilk gün kısıtlama görevleri ve başlangıç ölçümüyle başlar, benimseyenin gerçek durumuna göre ölçeklenen beş paralel çabayı yürütür, doğrulanmış aşamalarda ilerlemeyi kontrol eder, bir aşama duraklarsa yasal çıkış yollarını kullanır ve Benimseme Şartı devralınca sona erer.*

Oklar her çabanın neye bağlı olduğunu gösterir. Birinin bitmeden sonrakinin başlamayacağı anlamına gelmez, beşi de paralel yürür. A çemberi çıkış yolunun **Çaba 1** (*Devralınan yapıyı haritalandırma*) çabasına döndüğü yeri gösterir.

```mermaid
flowchart TB
    A2((A))
    Start(["Gün 1: benimseme belgesi yürürlüğe girer<br/><br/>Kısıtlama görevleri bağlayıcı olur, Benimseme Geçiş Kaydı açılır ve başlangıç ölçümleri alınır"])

    P1["§4 Çaba 1: Devralınan yapıyı haritalandırma<br/><br/>Mevcut kurumları, sistemleri, güç merkezlerini, boşlukları ve dış bağlantıları kaydetme"]
    P2["§5 Çaba 2: Yeterlilikleri anayasal rollerle eşleştirme ve uyarlama<br/><br/>Eski belgeleri geçici onaylar, uyarlama ve eski sisteme dayanmayan yollarla anayasal rollerle eşleştirme"]
    P3["§6 Çaba 3: Anayasal kamu kurumları kurma<br/><br/>Yedinci bölümün olanak sağlayan ofislerini, forumları, gözetimi, denetimi ve giderimi kurma"]
    P5["§8 Çaba 5: Yeni kurumları ve sistemleri ilk günden uyumlu kılma<br/><br/>Tüm yeni kurumları, sistemleri ve maddi genişlemeleri gün 1'den itibaren uyumlu kılma"]
    P4["§7 Çaba 4: Devralınan kurumları ve sistemleri geçirme<br/><br/>Bir yıllık boşluk olmadan yeniden yetkilendirip öncelik sırasıyla geçirme, düzeltilemeyen varlıkları iyileştirme"]

    Culture["§9 Yetkinlik, iş gücü ve yurttaş hazırlığı<br/><br/>Sorumlu eğitimi, kamusal okuryazarlık ve işleyen itiraz ve bildirim alışkanlıkları"]
    Gate{"§10 Doğrulanmış aşama ve uygulama hazırlığı kontrolü"}
    Offramp["Madde XXXIII-F: Çıkış yolu veya temeli yeniden belirleme<br/><br/>Bozuk doğrulamayı onarma, tarihleri veya sorumluları ayarlama, tabanı asla düşürmeme veya başlangıç ölçümünü değiştirmeme"]
    End(["Kararlı durum: Benimseme Şartını yayımlama<br/><br/>Geçici yetkiler sona erer ve Benimseme Geçiş Kaydı arşivlenir"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "Durakladı veya başarısız" --> Offramp
    Gate -- "Ölçütler karşılandı" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**Benimseyen türüne göre ölçek:** beş çaba herkes için tek bir sıra oluşturmaz, ağırlıkları benimseyenin başlangıç durumuna göre değişir:

- **Öncelikle sanal ve bölgesel olmayan benimseyenler** ([Madde XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Tanınan hissedebilir varlıklar ve bölge dışı katılım*)): çoğu zaman geçirilecek eski kamu kurumları azdır, bu nedenle:
  - **Çaba 2** (*Yeterlilikleri anayasal rollerle eşleştirme ve uyarlama*), **Çaba 3** (*Anayasal kamu kurumları kurma*) ve **Çaba 5** (*Yeni kurumları ve sistemleri ilk günden uyumlu kılma*) ana yükü taşır; ve
  - **Çaba 1** (*Devralınan yapıyı haritalandırma*) Anayasayı benimsememiş dış yargı alanlarıyla bağlantıları ve sürtüşme noktalarını haritalandırmaya odaklanır.
- **Bölgesel benimseyenler:** mevcut yargılama organları, ajanslar, kamu hizmetleri ve eski altyapı yaşamsal temel hizmetler kesilmeden geçirilmelidir, bu nedenle:
  - **Çaba 1** (*Devralınan yapıyı haritalandırma*) ve **Çaba 4** (*Devralınan kurumları ve sistemleri geçirme*) ağır iş yükü taşır; ve
  - **Çaba 2** (*Yeterlilikleri anayasal rollerle eşleştirme ve uyarlama*), **Çaba 3** (*Anayasal kamu kurumları kurma*) ve **Çaba 5** (*Yeni kurumları ve sistemleri ilk günden uyumlu kılma*) bunlarla birlikte yürür.
- **Federatif ve kısmi benimseyenler:** üye rejimler işin bir kısmını paylaşır, kalanını kendileri yürütür:
  - **üyeler arasında eşgüdümlü:** **Çaba 2** (*Yeterlilikleri anayasal rollerle eşleştirme ve uyarlama*) kapsamındaki ortak yeterlilik standartları ve **Çaba 3** (*Anayasal kamu kurumları kurma*) kapsamındaki ortak kamu kurumları; ve
  - **her üyenin yürüttüğü:** **Çaba 1** (*Devralınan yapıyı haritalandırma*) ve **Çaba 4** (*Devralınan kurumları ve sistemleri geçirme*) kapsamındaki kendi geçişi.
