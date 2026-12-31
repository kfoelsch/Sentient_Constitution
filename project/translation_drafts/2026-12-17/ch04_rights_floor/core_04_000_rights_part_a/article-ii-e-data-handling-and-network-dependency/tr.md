<!-- locale: tr -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Madde II-E: Veri İşleme ve Ağ Bağımlılığı

<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- Yukarı akış: İlkeler: İkinci Bölüm
  - [§4 Güvenlik](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Temel Ödünleşim İlkeleri](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [Alt Çekirdek 8-B §4 Tüm Sistem Sertifikasyon Değerlendirmesi](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) aracılığıyla
  - [Alt Çekirdek 8-B §6 Hak Tabanı ve Alan Değerlendirmeleri](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Birlikte okuyun: [Madde XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Taşınabilirlik Hakları*).
- Birlikte okuyun: **[Alt Çekirdek 4-A — Veri Türleri](subcore_04.010_data_types.md#subcore-4-a-data-types)**, özellikle [Alt Çekirdek 4-B §7.2 Süreklilik Açısından Kritik Toplama ve Dışa Aktarılabilirlik](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); Sistem Veri Türleri Kaydı şu hükme göre tutulur [CS-4.305 §8 Sistem Veri Türleri Kaydı Yönetişimi](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Birlikte okuyun: **CJS-3.130 §17** (*Birlikte işlerlik, taşınabilirlik ve çıkış bütünlüğü koşulları*) · **CJS-3.130 §18** (*Veri saklama ve yaşam döngüsü bütünlüğü koşulları*).
- Birlikte okuyun: [Madde IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Deneyimsel ve Türetilmiş Veri Hakları*) — Veri sahipliği ve aynı veride diğer duyarlı varlıkların payları.
- Birlikte okuyun: **Madde XVIII** (*Denetim, Şeffaflık ve Bağımsız Doğrulama*) · [Kanıtların Korunması](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — Silmeyle boşa çıkarılmaması gereken kayıtlar.
- Birlikte okuyun: **Madde XXXIII-A** (*Aşamalı Benimseme ve Hak Tabanının Sürekliliği*) ([Olası duyarlı varlıklar için silme yerine koruma](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar (O · M · A · C)</span></strong></summary>

- [Bağımlılık](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Önemlilik](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Gereklilik](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Mahremiyet (Bilgisel)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Rıza](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*Hakkınızda veri toplayan her ürün neyi, neden topladığını ve nasıl sileceğinizi söylemelidir. Başkalarını korumak veya hesap verebilirliği sağlamak için kayıt tutulması gerekmedikçe talebiniz üzerine silmelidir. Ürün işletmecinin sunucularına ihtiyaç duyuyorsa bu önceden açıklanmalı ve verileriniz hapsedilmemelidir.*

Bu madde ürün verilerinin işlenmesi, toplama bildirimi, silme ve ağ bağımlılığı için asgari standartları belirler.

- **Veri işleme:** İşletmeciler, bu madde uyarınca [Alt Çekirdek 4-A — Veri Türleri](subcore_04.010_data_types.md#subcore-4-a-data-types) gereğince verileri sınıflandırmalı ve işlemelidir. Buna şunlar dahildir:
  - [Alt Çekirdek 4-B §7.3 toplama bildirimi ve silme](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) kuralları ve
  - [Alt Çekirdek 4-B §7.2 süreklilik açısından kritik toplama ve dışa aktarılabilirlik](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) kapsamındaki kritik dışa aktarma kuralları.

- **Veri toplama bildirimi:** Sentientler hakkında veri toplayan, çıkarım yapan veya ileten her ürün, cihaz ya da hizmetin üreticileri ve işletmecileri, toplamadan önce kolay bulunur ve anlaşılır biçimde şunları bildirmelidir: hangi verilerin toplandığı/çıkarıldığı; her türün amacı; alıcılar; saklama süresi; veriyi görme ve silinmesini isteme yöntemi. Bildirimin ayrıntısı önemlilik ve veri hassasiyetiyle orantılıdır; veri toplayan hiçbir ürün muaf değildir. Veri açıklanmamış amaçla kullanılamaz. Yeni amaç önceden yeni bildirim, Rıza gerekiyorsa yeni rıza gerektirir.

- **Silme hakkı:** Duyarlı varlıklar, kendileri hakkındaki verilerin, bu verilerden türetilen veya çıkarılanlar dâhil, silinmesini isteyebilir. İstek üzerine işletmeci:
  - verileri bildirilen süre içinde silmek:
    - **Üst sınır:** İşletmecinin veya sistemin sınıfı ne olursa olsun, [On altıncı Bölüm §5 Zamanında Çözüm, Önem Düzeyleri ve Gecikme Karşıtı Disiplin](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Aciliyet sınıflandırması ve zaman ölçeği*) içindeki B Düzeyinin dış sınırı olan **14 günü** aşmadan. Bu süre üst sınırdır, hedef değildir;
    - **Zarar sürüyorsa daha hızlı:** A veya B Düzeyindeki bir konuda verinin varlığını sürdürmesi bizzat zarara yol açıyorsa ilgili düzeyin kabul hedefi uygulanır;
    - **Muhafaza:** Hukuka uygun bir muhafaza veriyi kapsıyorsa veya veri hâlâ açık bir konuyla ilgiliyse silme süresi durur ve muhafaza sona erdiğinde ya da konu kapandığında kaldığı yerden devam eder. İşletmeci ilgili düzeyin kabul hedefi içinde başvurana duraklamayı ve nedenini bildirmelidir.
- isteği verileri paylaştığı herkese iletmelidir; ve
- neyin silindiğini doğrulamalıdır.

Silme gerçek olmalıdır: veriyi gizlemek, işaretlemek veya askıya almak, kullanılabilir kalmasını sağlıyorsa silme değildir. Tam silme teknik olarak mümkün değilse, veriler geri döndürülemez biçimde kimliksizleştirilmelidir.

İşletmeci verileri yalnızca **Gereklilik** aşağıdaki nedenlerden biri için bunu zorunlu kılıyorsa saklayabilir:
- **Madde XVIII** (*Denetim, Şeffaflık ve Bağımsız Doğrulama*) ve [Kanıtların Korunması](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) kapsamında kanıtların korunması, denetim veya hukuka uygun muhafaza;
- **Madde IX-B** (*Deneyimsel ve Türetilmiş Veri Hakları*) uyarınca başka bir duyarlı varlığın aynı veriler üzerindeki kendi hakları;
- bu Anayasa'nın saklanmasını gerektirdiği resmî kayıtlar; örneğin [Eylem Kayıtları](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [Sürekli Kayıtlar](definitions/subcore_03.accountability_standing.md#defa312-standing-record) ve [Atıf Bütünlüğü](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) için gerekli kayıtlar;
- kayıtlarda güvenilir bir duyarlılık göstergesi varsa **Madde XXXIII-A** (*Aşamalı Kabul ve Haklar Tabanının Sürekliliği*) kapsamındaki koruma yükümlülükleri; veya
- duyarlı varlığın hâlâ istediği ürün işlevi; veriler yalnızca devam eden **Rızası** ile saklanabilir. Silme isteği, kapsadığı veriler için bu rızayı geri çeker.

Saklanan veriler, ilgili nedenin gerektirdiğiyle sınırlı olmalı ve başka hiçbir amaçla kullanılmamalıdır. Duyarlı varlığa neyin, neden ve ne kadar süreyle saklandığı bildirilmelidir; varlık karara **Madde XVII-A** (*Güvenilirlik ve İtimat Tabanı*) uyarınca itiraz edebilir.

- **Ağ bağımlılığı:** Hukuka uygun temel kullanımı işletmeci denetimindeki ağ hizmetlerine bağlı ürünlerde, maddi ölçüde bağlayıcı bir taahhütten önce önemlilik ve bağımlılıkla orantılı biçimde şunlar açıklanmalıdır: hangi işlevler işletmecinin sürekli erişimini gerektirir; hizmet biterse neler bozulur veya durur; veriler nerede bulunur; hangi taşınabilirlik olanağı vardır; hangi süreklilik önlemleri bulunur. Süreklilik açısından kritik sentient verileri, açıklanan yollarla dışa aktarılamayan, taşınamayan veya aktarılamayan biçimlerde toplanamaz ya da saklanamaz. Gereklilik gizlilik, güvenlik veya hukuka uygun gizli tutmayı zorunlu kılıyorsa istisna vardır; bu durumda taahhütten önce kısıtlama, kapsamı ve hukuka uygun alternatif dışa aktarma yolu açıklanmalıdır.
