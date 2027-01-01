<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Sistem Sınıfı Testleri

<details>
<summary><strong><span style="color: #2563eb;">Kaynaklar</span></strong></summary>

- **Konu yönlendirmesi:**
  - [§3](#3-how-to-classify-a-system) (*Bir Sistem Nasıl Sınıflandırılır*).
  - [§6](#6-dependency-types-dep-ap) (*Bağımlılık türleri* — sıklıkla sistem sınıfıyla örtüşür).
  - [§3.3 Hayatta Kalma Süreleri](#33-survival-timeframes), [Altçekirdek 8-G §9.1 Arıza ve Dayanıklılık](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), ve [Altçekirdek 8-G §9.2 Süreklilik](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Sınıflandırma Yönetişimi, Açıklama ve İtiraz*).
- **Birlikte okuyun:**
  - **Uygulama terimleri:**
    - **Anlaşılabilirlik ve açıklama:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Anlaşılabilirlik ve Karmaşıklık Yönetimi*); **Madde XX** (*Anlaşılabilirlik ve Karmaşıklık Yönetimi*);
      - **CJS-3.120 §8** (*Katılım: Anlaşılabilirlik ve Bilişsel Erişilebilirlik Terimleri*)–
      - **CJS-3.120 §10** (*Katılım: Açıklamanın Yeterliliği ve Gözlemlenebilirlik Terimleri*),
    - **Doğrulama (C Sınıfı):** **CJS-3.110 §5** (*Gözetim: Bağımsız Doğrulama ve İddia Bütünlüğü Terimleri*);
    - **Süreklilik:**
      - **CJS-3.130 §16** (*Süreklilik: Bağımlılık Bütünlüğü ve Açıklama Terimleri*),
      - **CJS-3.130 §19** (*Süreklilik: Kademeli Bozulma ve Arıza Biçimi Bütünlüğü Terimleri*),
      - **CJS-3.130 §21** (*Süreklilik: Hasmane Koşullara Dayanıklılık ve Kötüye Kullanıma Direnç Terimleri*).
  - [CS-19.305 §11 Bütünleşik Risk Yönetişimi (A/B Sınıfı)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*önemli sınıflandırma kaydı dürüstlüğü*).
  - [Varoluşsal Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Zincirleme Arıza](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 yerel “sistemik”](#cs-local-systemic-classification-language).

</details>

<br>

*Basitçe söylemek gerekirse bu, A Sınıfından P Sınıfına kadar her sistem sınıfının tam testidir. Önceki bölümdeki karşılaştırma tablosu kısa sürümdür.*

Bu bölüm yalnızca uygun sistem sınıfını belirler. Sonraki tablolar A Sınıfından P Sınıfına kadar her sınıf için ne geldiğini söyler:

- [§6 Bağımlılık Türleri (Dep-A–P)](#6-dependency-types-dep-ap): sistem sınıfının yanına kaydedilecek ikinci bulgu
- [Altçekirdek 8-G Sistem Sınıfına Göre Görevler](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): İşleten Tarafın her sınıftaki sistem için yerine getirmesi gereken görevler ve bunların katılığı
- [§8 Yeniden Sınıflandırma](#8-reclassification): sistemin ne zaman yeniden sınanacağı ve daha yüksek sınıfa nasıl geçtiği
