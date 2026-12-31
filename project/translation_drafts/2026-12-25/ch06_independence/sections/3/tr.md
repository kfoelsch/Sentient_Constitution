<!-- locale: tr -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Dört Koltuklu Anayasal Gereksinim

<details>
<summary><strong><span style="color: #2563eb;">İzleme</span></strong></summary>

- Üst dayanaklar: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- Sonraki bölümler: [§4](#4-independence-conflict-and-control-lines) ila [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*Koltuk kataloğu — süreç-rol arketipleri ve işlevsel sınırlar*).
- Birlikte okuyun: izin verilen tek ortak barındırma yolu için [§7](#7-proportional-scaling-and-merged-hosting).

</details>

<br>

*Sade bir ifadeyle: maddi açıdan bağlayıcı her eylemde dört görev bulunur: talep etmek veya eyleme geçmek, denetlemek, resmî kaydı tutmak ve itirazı dinlemek. Küçük bir kuruluşun izin verilen bir görev çiftini tek bir makamda toplamasına imkân tanınsa bile görevler ayrı kalır.*

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (işlemsel değildir): dört koltuğun haritası</span></strong></summary>

> **Okur haritası (işlemsel değildir).** Bu diyagram dört koltuğu ve tipik bir kayıt yaşam döngüsünü gösterir. Beşinci bir uygulama koltuğu eklemez, her eylemden önce incelemenin tamamlanmasını şart koşmaz ve bu bölüm ile §§3–6’daki işlemsel kuralları değiştirmez.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["Kapsam ve maddi önem"]
        direction LR
        A["Önemli karar<br/><br/>veya resmî kayıt"]
        H["Algılayan ve yapay zekâ emanetçileri için<br/><br/>aynı ayrılık kuralları"]
        M["Olası zarar, bağımlılık<br/><br/>veya erişim arttıkça daha güçlü ayrım gerekir"]
        A --> M
        H --> M
    end
    X["Başlatan koltuk kendi eylemini doğrulayamaz;<br/><br/>doğrulayıcı aynı zamanda kaydı tutamaz<br/>veya itirazı dinleyemez"]
    Map["Şart Rol Haritası<br/><br/>bu işlem için koltukları atar"]
    subgraph Seats["Dört temel koltuk"]
        direction TB
        I["Başlatan koltuk<br/><br/>Talep etmek, önermek, işletmek,<br/>iddia etmek veya eylemi başlatmak"]
        V["Doğrulama veya yetkilendirme koltuğu<br/><br/>Kanıtı ve yetkiyi denetlemek;<br/>yetkilendirmek, koşul koymak veya reddetmek"]
        E["Kayıt koltuğu<br/><br/>Resmî kaydı girmek, sürümlemek,<br/>korumak ve yayımlamak"]
        C["İtiraz koltuğu<br/><br/>İtirazı almak ve incelemek;<br/>düzeltmek, sınırlamak veya yönlendirmek"]
        I -.->|tipik kayıt yaşam döngüsü| V
        V -.->|yetkilendirme| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["Yetkilendirilmiş kararı<br/><br/>uygulamak veya yürürlüğe koymak"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|kayıt altına alınan kapsam| Act
    C -.->|doğrulanmış veya düzeltilmiş sonuç| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

Koltuk kutusundaki noktalı oklar tipik bir kayıt yaşam döngüsünü gösterir. Uygulamaya giden oklar izleme bağlantılarıdır; incelemenin tamamlanmasını beklemeyi zorunlu kılan bir sıra oluşturmaz.

Maddi açıdan bağlayıcı her eylemde işlevsel olarak birbirinden ayrı dört koltuk bulunur. Beşinci Bölüm bunların kanonik anlamlarını verir; bu bölüm süreçler arası yerleşim ve bağdaşmazlık kurallarını belirler:

1. **[Başlatan Koltuk](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — eylemi talep eder, önerir, işletir, ileri sürer veya başka şekilde başlatır.
2. **[Doğrulama veya Yetkilendirme Koltuğu](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — kanıtı ve yetkiyi geçerli standarda göre denetler; eylemi doğrular, yetkilendirir, reddeder veya koşula bağlar.
3. **[Kayıt Koltuğu](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — Doğrulama veya Yetkilendirme Koltuğunun belirlediği hususlara ilişkin [Eylem Kaydını](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) girer, sürümler, tutar, korur ve yayımlar.
4. **[İtiraz Koltuğu](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — itirazı alır ve inceler, yetkisi dâhilinde düzeltme veya sınırlama kararı verir ve yetkisi dışındaki sorunları yönlendirir.

Bu koltuklar insan ve yapay zekâ emanetçileri için eşit şekilde geçerlidir. Bir sistem bir eylemi gerçekleştirir, onaylar ve ardından kendi günlüğünü kanıt olarak kullanırsa; başlatan, doğrulayan ve kayıt koltuklarını aynı anda işgal eder. Sürecin otomatikleştirilmesi denetimi bağımsız kılmaz.

Aynı eylem bakımından aşağıdaki görev birleşimleri yasaktır:

- başlatan koltuk, kendi eylemini doğrulamamalı veya yetkilendirmemelidir;
- doğrulama veya yetkilendirme koltuğu, kayıt koltuğunu üstlenmemelidir;
- doğrulama veya yetkilendirme koltuğu, itiraz koltuğunu üstlenmemelidir; ve
- Bir sistemin işletmecisi o sistemle ilgili bir eylemi doğrulamamalı veya yetkilendirmemeli, bir kurumun yönetim yetkisi de o kurumla ilgili bir eylemi doğrulamamalı veya yetkilendirmemelidir.

Sonraki bölümler veya dâhil edilen uygulama metinleri, belirli bir süreç için başka görev eşleşmelerini de yasaklayabilir. Ancak burada yasaklanan bir eşleşmeye izin veremezler.

İşlevsel dört koltuk tabanı her sınıfta geçerlidir. Sınıfa göre ölçeklenen soru, bu koltukların birleştirilip birleştirilemeyeceği veya aynı kişi ya da kurum tarafından üstlenilip üstlenilemeyeceğidir: C Sınıfı kapsamında çalışan bir kurum veya sistem için dört koltuğun tümüyle ayrılması her zaman tavsiye edilir; B Sınıfı kapsamında neredeyse her zaman zorunlu olmalıdır; A Sınıfı kapsamında ise daima zorunludur. Kapsam karma olduğunda veya sınıflandırma belirsiz kaldığında, kayıt daha düşük bir yaklaşımı destekleyene kadar uygulanabilir en yüksek düzey esas alınır.
