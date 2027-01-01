<!-- locale: tr -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### XXIV-D Maddesi: Açık Biçimler ve Standartlar

<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- Üst kaynaklar: İlkeler: [İkinci Bölüm §15.3 Açıklık Hedefi](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration) (2.040 §15.3), [İkinci Bölüm §7 Özgürlük](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7) ve [§11 Piyasa Yapısı](core_02.010_values_principles_continuity_aim.md#11-market-structure).
- Birlikte okuyun:
  - [XX. Madde](#article-xx-comprehensibility-and-complexity-stewardship) (*Anlaşılabilirlik ve Karmaşıklık Yönetimi*);
  - [XXIV-A Maddesi](#article-xxiv-a-portability-rights) (*Taşınabilirlik Hakları*);
  - [XXIV-B Maddesi](#article-xxiv-b-reciprocal-interoperability-boundaries) (*Karşılıklı Birlikte Çalışabilirlik Sınırları*);
  - [XXIV-C Maddesi](#article-xxiv-c-anti-lock-in-rule) (*Kilitlenmeyi Önleme Kuralı*);
  - **[Alt Çekirdek 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types) (*Veri Türleri*) ve [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Bilgi türleri ve işlenmesi*) — bilgi türleri ve işlenmesi**;
  - **CJS-3.130 §17** (*birlikte çalışabilirlik, taşınabilirlik ve çıkış bütünlüğü terimleri*).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar (O · M · A · C)</span></strong></summary>

- [Sistemik Kilitlenme](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [Bağımlılık](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Orantılılık](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

<br>

*Basitçe: Sistemler, izin veya ücret gerektirmeden herkesin okuyup geliştirebileceği açık biçimleri ve standartları kullanmalıdır; ancak hiçbir açık seçenek ihtiyacı karşılamıyorsa bu tercih uygulanmaz. Uygun bir açık biçim varsa çıkış yolu her zaman bunu içermelidir. Bu kural, kişilerin kendi işleri için biçim seçimini değil sistemleri bağlar; açık biçimler içeriğin de açık olması anlamına gelmez.*

Bu Madde, sistemler için açık biçimlere ilişkin taban kuralları belirler:

- **Açık biçim tercihi:** Sistemler açık biçimleri, arayüzleri ve protokolleri kullanmalıdır. Önemli etki ve bağımlılık arttıkça bu yükümlülük güçlenir.
- **Açık sayılma ölçütü:** Bir biçim, arayüz veya protokol şu koşullarda açıktır:
  - tam belirtimi kamuya açıktır;
  - herkes izin, ücret veya telif bedeli olmadan uygulayabilir; ve
  - hiçbir taraf tek başına değiştiremez ya da o taraf desteğini çekerse başkaları serbestçe çatallayıp sürdürabilir.

  Bu ölçütlerden herhangi birini karşılamayan belgelenmiş biçimler bu alt madde bakımından kapalı sayılır; yine de belgesiz biçimlere tercih edilir.
- **Katmanlara göre yükümlülükler:**
  - **Çıkış:** **XXIV-A Maddesi** (*Taşınabilirlik Hakları*) kapsamındaki dışa aktarma ve geçiş yolları, açık biçimin veriyi yapı, üst veri, ilişkiler veya doğruluk bakımından önemli kayıp olmadan taşıyabildiği her durumda en az bir açık biçim sunmalıdır.
  - **Birlikte çalışabilirlik:** **XXIV-B Maddesi** (*Karşılıklı Birlikte Çalışabilirlik Sınırları*) kapsamındaki entegrasyon sınırları varsayılan olarak açık standart ve protokoller kullanmalı; kapalı olanları yalnızca bu alt madde uyarınca gerekçelendirildiklerinde kullanmalıdır.
  - **Dahili ve yerel biçimler:** Sistemler depolama ve yerel çalışma biçimleri için açık biçimleri tercih etmelidir. Kapalı biçim, önemli etki ve bağımlılık arttıkça daha güçlü gerekçe gerektirir.
  - **Kamuya sunulan veriler:** Kamu erişimine açılan veriler — **[Alt Çekirdek 4-A — Veri Türleri](subcore_04.010_data_types.md#subcore-4-a-data-types) ve [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Bilgi türleri ve işlenmesi*)** kapsamındaki O, E ve W türleri dahil — varsayılan olarak açık biçimlerde yayımlanmalıdır.
- **Gerekçelendirilmiş kapalı biçimler:** Kapalı biçim, arayüz veya protokol ancak hiçbir açık seçenek doğruluk, performans, güvenlik, emniyet, erişilebilirlik veya özel işlev gibi önemli bir gereksinimi karşılamıyorsa gerekçelendirilebilir. Böyle bir seçenek kullanıldığında sistem:
  - gerekçeyi denetlenebilir biçimde kaydetmeli;
  - mevcut en iyi açık dışa aktarma seçeneğini sunmaya ve bunun kayıplarını açıklamaya devam etmeli;
  - geçişi mümkün kılacak kadar belgelemeli veya belgeleri bağımsız bir emanete bırakmalı; ve
  - açık seçenekler geliştikçe seçimi düzenli aralıklarla ve önemli etkili her sertifikasyon veya yeniden doğrulamada gözden geçirmelidir.

  Kolaylık, işletme maliyetini azaltma veya mevcut kullanım tek başına kapalı biçimi haklı çıkarmaz. Temel etkisi çıkışı ya da geçişi engellemek olan kapalı biçim **XXIV-C Maddesini** (*Kilitlenmeyi Önleme Kuralı*) ihlal eder.
- **Uyum geçişi:** Bu alt madde ilk kez uygulanmaya başladığında zaten faaliyette olan sistem, varsayılan olarak bir geçiş planını açıklamalı ve birlikte çalışabilirlik, dahili biçimler ve kamuya açık verilerle ilgili yükümlülükleri **bir yıl** içinde yerine getirmelidir.
  - Benimseyenler, yayımlanmış gerekçeyle sistem sınıfları için farklı bir Uyum Geçişi dönemi belirleyebilir; bunun için [Yirmi üçüncü Bölüm](core_22.000_incorporation.md) kapsamında dahil etme yolunu kullanırlar.
  - Olağanüstü koşullarda uzatma, yalnızca geçerli gerekçe yükümlülüklerine uygun belgelenmiş, denetlenebilir ve süreyle sınırlı bir gerekçeyle verilebilir.
  - Çıkış yükümlülüğü Uyum Geçişine tabi değildir.
- **Kapsam ve sınırlar:**
  - Bu alt madde sistemleri bağlar. Bireysel sentientlere kendi işleri için hangi biçimleri kullanacaklarını söylemez; ancak açık biçimleri tercih etmeleri teşvik edilir. Açık biçim ihtiyaçlarını karşılıyorsa sistemler kişilerden kapalı biçim kullanmalarını istememelidir.
  - Açık biçimler, içeriğin açık olması demek değildir. Gizlilik, şifreleme ve Alt Çekirdek 4-A (*Veri Türleri*) kapsamındaki her veri türünün işleme korumaları etkilenmez.
  - Açıklık; **Güvenlik**, **Gerçek**, gerekçelendirilmiş gizlilik veya koruma kısıtlarının önüne geçmez; bu, **İkinci Bölüm §15.3** (*Açıklık Hedefi*) ile uyumludur.

**Önceki dosya:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**Sonraki dosya:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
