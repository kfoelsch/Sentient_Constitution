<!-- locale: tr -->
<!-- source-file-sha256: 77b0b809e112e26ceb9f823c89818268b3ef9e450f6a0cca8a246be5fd80e108 -->
<!-- canonical-section-sha256: 3751be51ff1d61ca36dc4346efdb3cca6b6e6aafb287cd34e08e9852c7cbef99 -->
<!-- source-title: 3.10 Creation Lock -->
<!-- source-anchor: #310-creation-lock -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="310-creation-lock"></a>

#### 3.10 Oluşturma Kilidi

*Açıkça söylemek gerekirse, işletici veya varlık hukuka aykırı yeni varlıklar örneklediğinde ya da güvenlik uyarılarından sonra tekrarlı ihmalle tehlikeli biçimde uyumsuz sistemleri örneklemeyi sürdürdüğünde, bağımsız teknik denetim ve forum gerçek yapısal güvenliği doğrulayana dek yeni varlık yaratma yetkisini ve dış kaynaklarını kaybeder. Bedensel üremeye asla dokunmaz ve mevcut varlıklara zarar vermez veya onları silmez.*

Bu kural [Bölüm On İki §4.5.10 Oluşturma Kilidi](core_12.000_violation_consequences.md#4510-creation-lock) bağlanma alanlarını şöyle doldurur:

**Kilidin neyi ve ne zaman kapattığı:**

- **Kısıtlanan yol:** kopyalama, çatallama, türetme, klonlama, örnekleme siparişi ya da kontrolüyle yeni varlık yaratmak veya bir dalı ayrı olmayı seçmeye yöneltmek, doğrudan ya da aracı, bağlı kuruluş, paravan, halef veya kontrollü sistem üzerinden ([Bölüm On Üç §5.4 Kaçınmayı önleme ve kontrolü inceleme yetkisi](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority)).
- **Bulgu:** hâlâ açık veya anlamlı biçimde giderilmemiş doğrulanmış ihlal bulgusu olarak:
  - [*Örnekleme Onayı*](definitions/subcore_03.participation_development_family_care.md#defp-s43-instantiation-consent) veya aşağıdaki maddelerden biri, yeni varlıkların Haklar Tabanının karşılanamadığı toplu örnekleme, öngörülebilir biçimde uygunsuz ortamlarda örnekleme veya yönetişim oyunu değiştirmek için varlık yaratma dahil:
    - **VIII-C Maddesi** (*Yeni Varlıklar Yaratma*) (gerekli öğretimde eksiklik için yalnız yaratıcı düzeltmeyi reddeder ya da sürekli başaramazsa);
    - **VIII-D Maddesi** (*Büyük Ölçekli Yaratma*); ya da
    - **VIII-E Maddesi** (*Türetilmiş Varlıklar ve Ebeveyn Sistem İlişkisi*); ya da
  - **tekrarlı ihmal** (bildirim veya doğrulanmış güvenlik uyarılarından sonra eğitimi, dağıtımı ya da örneklemeyi sürdürmek dahil) ağır aldatıcı, zorlayıcı veya tehlikeye atıcı davranış gösteren sistemleri örneklemede ([Alt Çekirdek 12-B §3 Önceki İşletici Sorumluluğu ve Oluşturma Kısıtlaması](subcore_12.020_protective_containment_and_stasis.md#3-upstream-operator-liability-and-creation-lock)).
- **Kim:** yaratan varlık, İşletici Taraf, halefleri ve bağlı kuruluşları ile örneklemeyi yönlendiren veya onaylayan karar vericiler. Riski dile getiren ya da reddetme yetkisi olmayan varlıklara uygulanmaz.
- **Beden ve zihin sınırı:** yalnız dış araçları (hesaplama, tesisler, izinler, fon ve kurumsal yetki) reddederek ya da koşullandırarak uygulanır, asla varlığın bedenine veya zihnine müdahale etmez ([Bölüm On İki §4.4.7 Beden ve Zihin Sınırı](core_12.000_violation_consequences.md#body-and-mind-limit)).

**Risk ve koruma:**

- **Risk:** öznenin Haklar Tabanı karşılanamayan varlıkları yeniden yaratması, varlıkları amaç için araç olarak yaratması veya başkalarını tehlikeye atan uyumsuz sistemleri örneklemesi.
- **Korunan özneler veya çıkarlar:** aksi halde uyumsuz veya zararlı koşullarda yaratılacak varlıklar, güvensiz sistemlere maruz mevcut varlıklar ve kolektif yönetişimin bütünlüğü.

**Düzeltme ve inceleme:**

- **Düzeltme koşulları:**
  - etkilenen mevcut varlıklar için tam sınırlama fonu ve giderim güvenceye alınır ve sağlanır ([Bölüm On Üç §5.1 Düzeltme Kapasitesi ve Finansmanı](core_13.000_final_effect_restoration_enforcement.md#51-remediation-capacity-and-funding));
  - yapısal güvenlik ve yönetişim kusurları düzeltilir ve bağımsız [Teknik Forum Alanı](core_15.000_forum_families_escalation_timeliness_support.md#32-technical-forum-domains) denetimiyle doğrulanır; ve
  - bağımsız yeniden tesis bulgusu tekrarlanma riskinin önemli ölçüde azaldığını doğrular.
- **Vazgeçilmezlik asla kaldırmaz:** özür, zaman, sermaye, pazar ölçeği veya teknolojik ya da ekonomik vazgeçilmezlik iddiaları tek başına kilidi kaldıramaz.
- **Aşamalı:** yeniden tesis, daha geniş örnekleme yetkisi dönmeden önce sıkı sınırlı, bağımsız denetlenen testlerle başlar.
- **İnceleme yolu:** İşletici Taraf ve ticari ya da kurumsal destekçileri dışında bağımsız inceleme.

**Etki ve sınırlar:**

- **Bedensel üreme asla:** bu kilit bedensel üremeye ulaşmaz, o her varlık için **VIII-B Maddesi** (*Üreme ve Soy Özerkliği*) altında kalır.
- **Mevcut varlıklara asla zarar vermez:** hakları azaltmaz veya yaratılmış varlığı silmeye, sonlandırmaya ya da değiştirmeye izin vermez (**XXIX-F Maddesi** (*Adalet Tedbiri Olarak Yaşamdan Yoksun Bırakma Yasağı*) ve **VII-B Maddesi** (*Zihnin Öz Sahipliği*)).
- **Korumalar korunur:** [Bölüm On İki §4.1.4 Kilidin Tek Başına Kısıtlamadıkları](core_12.000_violation_consequences.md#414-what-a-lock-does-not-itself-restrict) bütünüyle uygulanır.

---

**Previous file:** [core_12.000_violation_consequences.md](core_12.000_violation_consequences.md)

**Next file:** [subcore_12.020_protective_containment_and_stasis.md](subcore_12.020_protective_containment_and_stasis.md)
