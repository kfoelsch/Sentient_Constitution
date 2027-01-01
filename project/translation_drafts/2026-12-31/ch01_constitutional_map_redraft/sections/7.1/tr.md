<!-- locale: tr -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 Dört Makam Ayrılığı Haritası

Her **Esaslı Biçimde Bağlayıcı Eylem**, aynı eyleme ilişkin şu güvencelere uymak zorundadır:

- Başlatan makam kendi eylemini doğrulayamaz veya yetkilendiremez.
- Doğrulama veya yetkilendirme makamı, eylemin resmî kayıt muhafazasını üstlenemez.
- Doğrulama veya yetkilendirme makamı, eyleme yönelik bir itirazı inceleyemez.
- Doğrulama veya yetkilendirme makamı ile itiraz inceleme makamı, başlatan makamın [Esaslı Kontrol Hattı](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) dışında olmak zorundadır.

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (bağlayıcı değildir): dört makam ayrılığı haritası</span></strong></summary>

> Bu harita, dört işlevi ve bir eylem ile onun Eylem Kaydının tipik izini gösterir. Beşinci bir makam eklemez, evrensel bir sıra dayatmaz ve Bölüm 6'nın bağımsızlık, makamların orantılı biçimde birleştirilmesi, acil durum eylemi veya itiraz yönlendirmesine ilişkin kurallarını değiştirmez.

</details>

<br>

```mermaid
flowchart TB
    I["Başlatan makam<br/><br/>Eylemi talep eder, önerir, yürütür,<br/>ileri sürer veya başlatır"]
    V["Doğrulama veya yetkilendirme makamı<br/><br/>Kanıtı ve yetkiyi denetler;<br/>doğrular, yetkilendirir, reddeder veya koşula bağlar"]
    R["Resmî kayıt muhafaza makamı<br/><br/>Eylem Kaydını girer, değiştirir, korur<br/>ve yayımlar"]
    C["İtiraz inceleme makamı<br/><br/>İtirazları alır ve inceler;<br/>düzeltir, sınırlar veya yönlendirir"]
    I -->|eylem veya talep| V
    V -->|karar| R
    R -->|resmî kayıt dayanak olur| C
    C -->|inceleme sonucu| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
