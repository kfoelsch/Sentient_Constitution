<!-- locale: tr -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. Kısıtlama tasarımı ve uygulaması

*Yalın ifadeyle [§3.2 Önleme — Genel Statü Kilitleri](#32-prevention--general-standing-locks) uyarınca kısıtlama gerektiğinde bu bölüm onun nasıl tasarlanıp uygulanacağını açıklar. Kısıtlamanın nasıl belirtileceğini, ayarlanacağını, görünür ve incelenebilir tutulacağını, hangi özel kısıtlamaların zorunlu olduğunu ve hangi özel ihlal kurallarının kapsamı veya süreci değiştirdiğini belirtir. Onuncu Bölüm (Statü Değerlendirmesi) ölçümünü yeniden açmaz ve katkının bir kısıtlamayı mahsup etmesine izin vermez.*

Kısıtlamayı şu sırayla tasarlayın:

- **Kısıtlamayı belirtin:**
  - Neye bağlandığını belirtin ([§4.1 Tanım ve bağlama](#41-definition-and-attachment)).
  - Riski karşılamak için gerekenden geniş tutmayın ([§4.2 Orantılılık ve ayarlama](#42-proportionality-and-calibration)).
  - Koşulları görünür kılın ve inceleme yolu bırakın ([§4.3 Kayıt görünürlüğü ve üst makama iletme](#43-record-visibility-and-escalation)).
- **Özel kuralları uygulayın:**
  - Bu bağlamayı şekillendiren özel ihlal kurallarını uygulayın ([§4.4 Özel ihlal kuralları](#44-special-violation-rules)).
  - Zorunlu özel kısıtlamaları aynı bağlama alanlarıyla uygulayın ([§4.5 Özel kısıtlamalar](#45-special-locks)).
- **Geçici tedbiri ayrı tutun:**
  - Geçici tedbir bir kısıtlama değildir ve bunların tümünden ayrı tutulur ([§4.6 Geçici tedbirler ve kısıtlamalar](#46-interim-holds-and-locks)).

**Katkı kısıtlamayı mahsup etmez:**

- **Geçmiş yardım:**
  - Geçmiş yardım doğrulanmış zararı iptal etmez, onarımı atlamaz veya kilitli denetimli yolu açmaz.
  - Mahsup etmeme kuralı [Alt Çekirdek 10-B §4.4 Bağlı statü kayıtları ve mahsupsuz bağlantı](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) içinde yer alır ve burada geçerlidir.
  - İhlal sonrası yardım [§3.1.2 Giderim](#312-remedy) uyarınca ve yalnız orada iade sayılabilir.
- **Katkının ele alındığı yer:**
  - [§3 İhlal, Düzeltme ve Önleme](#3-violation-correction-and-prevention) katkının kısıtlamaları belirlemediğini zaten söyler.
  - Katkının yapabilecekleri [§3 Katkı sonuçları](core_11.000_contribution_consequences.md#3-contribution-consequences) ve [§4 Geri Yükleme ve Yeniden Değerlendirme](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) içinde ele alınır.
