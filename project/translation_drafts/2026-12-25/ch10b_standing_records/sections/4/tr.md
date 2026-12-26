<!-- locale: tr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Soru 1 — Ne oldu?

<details>
<summary><strong><span style="color: #2563eb;">İzlenebilirlik</span></strong></summary>

- Önceki bağlantılar: [§3](#3-the-three-questions) (*üç soru çerçevesi*); [Alt öz 3-A ila 3-C](subcore_03.010_definition_structure.md) (*kayıt, doğrulama ve tanımların sonuçlara izlenmesi*).
- Dörtlü bileşenleri: **katılım**; **gözetim** (itiraz edilebilirlik ve itiraz yolları). Başlıca amaçlar: **Gelişme** ve **Süreklilik** (sonraki ölçüm için ayrı katkı ve ihlal bulgularını koruyan izlenebilir kayıtlar).
- Sonraki bağlantılar:
  - [§4.2](#42-silence-is-the-default) ile [§4.7](#47-forum-boundary) (*the Soru 1 rules*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) ile [§8](#8-handling-a-standing-record) (*olay türleri, kayıt gereklilikleri, muhafaza ve işleme*);
  - [Alt öz 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) ile [Alt öz 10-D §8 Soru 2 ölçümü](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); ve
  - [Alt öz 10-F Statü Bütünleştirmesi](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Soru 3*).

</details>

<br>

*Basitçe Soru 1 olanın sınırlı, itiraz edilebilir anlatımını kurar. Derece veya sonuçtan önce özne, olay ya da örüntü, dönem, doğrulanmış olgular ve kayıt durumunu belirler. Doğrulanmış yardım ve ihlaller ayrı Kayıtlar kullanır, biri diğerini silemez. Bunlar popülerlik puanı veya belirsiz etiket değildir.*

**Statü Kaydı**, belirli özne, işlevsel kapsam, kayıt süresi, inceleme durumu ve karar bağlamı için kullanılan sınırlı kayıttır. Ölçümden önce şunları belirlemelidir:

- **Özne ve zaman:**
  - Kaydın kimi veya neyi ilgilendirdiğini;
  - sınırlı olay mı tanımlı örüntü mü olduğunu;
  - ilgili davranış ve etkilerin ne zaman ve nerede olduğunu;
- **Olgular ve durum:**
  - hangi olguların doğrulandığını ve hangilerinin tartışmalı kaldığını;
  - bulguları hangi kanıt, atıf ve itiraz yolunun desteklediğini; ve
  - Kaydın güncel inceleme, düzeltme ve değiştirme durumunu.

Şema bir olayın Kaydı tetikleyip tetiklemediğini ve Kaydın ne tuttuğunu izler; alt bölümler kuralları belirtir. «Hayır» dalı ana yoldan sağa ayrılır.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Olay<br/><br/>Sınırlı olay veya tekrarlanan davranışın<br/>tanımlı örüntüsü"])
    D{"§4.3, §4.5, §6<br/>Tetikleyici doğrulandı mı?"}
    O["§7 Kaydı aç<br/><br/>Belirlenmiş yetkili onaylar.<br/>Ayrı muhafız girdiyi yapar.<br/>§4.2 Özneye bildirilir"]
    C["§4 Her kaydın belirttikleri<br/><br/>Özne, kapsam ve süre<br/>Sınırlı olay veya tanımlı örüntü<br/>Doğrulanmış ve tartışmalı olgular<br/>Kanıt, atıf ve itiraz yolu<br/>İnceleme, düzeltme ve değiştirme durumu"]
    subgraph K["§4.1 İki kayıt türü, net puanda birleşmez"]
        Con["§4.1 Katkı Kaydı<br/><br/>Doğrulanmış yardım<br/>Alt öz 10-D §4.2 Katkı Ekseninde ölçülür"]
        Vio["§4.1 İhlal Kaydı<br/><br/>Hesap verebilirlik başarısızlıkları dahil doğrulanmış zarar<br/>Alt öz 10-D §4.2 İhlal Ekseninde ölçülür"]
        Con ~~~ Vio
    end
    L["§4.4 Bağlı kayıtlar<br/><br/>Öznenin zamanla birkaç kaydı olabilir.<br/>Kayıtlar birbirine atıf verir, birbirini dengelemez"]
    X[["Alt öz 10-F — Soru 3<br/><br/>Dosya dışında<br/><br/>Sonuçlar kayıtlardan çıkarılır<br/>ve onları yeniden yazmaz"]]
    N["§4.3 Tetiklemez<br/><br/>İddia, popülerlik<br/>veya korunan muhalefet"]
    S(["§4.2 Varsayılan sessizliktir<br/><br/>Kayıt yok. Olağan durum budur<br/>ve kimse hakkında bir şey söylemez"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Evet| O
    D -->|Hayır| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — her sonuç<br/>kayda izlenmeli"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

