<!-- locale: tr -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Sertifikasyon sırası

```mermaid
flowchart TB
  subgraph Sys["Sistem ve işletici"]
    direction TB
    S1["1. Sistemi sınıflandır<br/>ve kanıt sun"]
    S2["2. Riski değerlendir<br/>ve önlemleri planla"]
    S3["3. Bildirimi ve işletime<br/>geçiş önkoşullarını tamamla"]
    S4["4. İşlet, izle<br/>ve olaylara yanıt ver"]
  end
  subgraph Con["Anayasal forumlar ve gözetim"]
    direction TB
    C1["A. Sınıfı ve bağımsız<br/>risk değerlendirmesini doğrula"]
    C2["B. Alanları değerlendir ve<br/>risk açıklamasını doğrula"]
    C3["C. Bağımsız forum incelemesi<br/>ve paydaş itirazları"]
    C4["D. Kararı ve sertifikasyon<br/>koşullarını bildir"]
    C5["E. Önkoşulları doğrula ve<br/>Sertifikasyon Kaydını yayımla"]
    C6["F. İtirazları dinle,<br/>yeniden sertifikalandır veya aç"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Onuncu Bölüm: Durum Kayıtları<br/>(yalnızca doğrulanmış girdiler)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Sertifikalı| S3 --> C5 --> S4 --> C6
  C4 -.->|Sertifikalandırılmadı:<br/>işletime geçişi durdur ve düzelt| S2
  C6 -.->|Yeniden sertifikalandır veya aç| S2
  C5 -.->|Yalnızca doğrulanmış girdiler| ST
```

Karar, geçerli standartlara göre tam, geçici veya sertifikasız olabilir. İşletime geçişten önce gerekli sertifikasyon koşulları tamamlanmalı ve bağımsız olarak doğrulanmalıdır. Forum usulü, sonuçlar ve işletime geçiş kuralları [Alt Çekirdek 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md) içindedir.
