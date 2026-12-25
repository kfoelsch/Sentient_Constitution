<!-- locale: tr -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Sertifikasyon sırası

```mermaid
flowchart TB
  subgraph Inst["Kurum (sertifikasyon olmadan kurulabilir ve çalışabilir)"]
    direction TB
    I1["1. Kurumu sınıflandır<br/>ve sistemlerini listele"]
    I2["2. Riski değerlendir ve<br/>güvenceleri planla"]
    I3["3. Sertifikalı sınırlar içinde çalış<br/>ve önemli değişiklikleri bildir"]
  end
  subgraph Con["Anayasal forumlar ve gözetim"]
    direction TB
    C1["A. Sınıfı ve bağımsız<br/>risk değerlendirmesini doğrula"]
    C2["B. Gereklilikleri değerlendir ve<br/>risk açıklamasını doğrula"]
    C3["C. Bağımsız forum incelemesi<br/>ve paydaş itirazları"]
    C4["D. Sonucu kaydet ve Kurumsal<br/>Sertifikasyon Kaydını yayımla"]
    C5["E. Yeni yetkiyi veya<br/>önemli değişiklikleri incele"]
    C6["F. Gerektiğinde etkilenen sistemin<br/>sertifikasyonunu yeniden aç"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Sertifikalı kapsam| I3 --> C5 --> C6
  C4 -.->|Sertifikalandırılmadı:<br/>düzelt ve yeniden sun| I2
  C6 -.->|İncelemeyi yeniden aç| I2
```

Kurumun durumu, sertifikalandırılan herhangi bir yetkinin kapsamı ve sistem sertifikasyonuyla etkileşim, sonuçlara ilişkin özel kuralları izler. Bu bölüm kurumsal sertifikasyonu kuruluşun veya faaliyetin sürmesinin ön koşulu yapmaz.
