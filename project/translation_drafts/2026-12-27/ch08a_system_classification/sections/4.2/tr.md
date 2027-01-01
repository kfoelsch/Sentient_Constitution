<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 Sistem Sınıflarının Karşılaştırılması

*Basitçe söylemek gerekirse A Sınıfından başlayıp aşağı doğru okuyun ve herhangi bir testi karşılayan ilk sistem sınıfında durun. Hiçbiri karşılanmazsa sistem P Sınıfıdır. Ardından tam testini okuyun.*

Bu tablo testleri boyutlara göre özetler. [§5 Sistem Sınıfı Testleri](#5-the-system-class-tests) içindeki tam testler geçerlidir:

| Sistem sınıfı | Risk | Etki | Bağımlılık |
|--------------|------|--------|------------|
| **A Sınıfı** | Yılda en az 25 LEQU veya sistemin tek başına yol açabileceği ya da sistemden bağımsız hiçbir şeyin zamanında durduramayacağı inandırıcı [Varoluşsal Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) | Arıza hayatta kalma koşullarını doğrudan ortadan kaldırır (yalnızca bağımlılık testiyle birlikte sayılır) | Hayatta kalma açısından önemli sürelerde uygulanabilir ikame yoktur (yalnızca etki testiyle birlikte sayılır) |
| **B Sınıfı** | Yılda en az 5 LEQU veya başka bağımsız bir arıza da gerektiren ve bağımsız bir güvencenin zamanında durdurabileceği inandırıcı [Varoluşsal Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) önemli katkı | Arıza bağımlıların temel işlevini durdurur, ancak tek başına hayatta kalma koşullarının hemen kaybına yol açmaz (yalnızca bağımlılık testiyle birlikte sayılır) | Bağımlıların normal işleyişi için gereklidir, ancak hayatta kalma açısından önemli sürelerde ikame mümkündür (yalnızca etki testiyle birlikte sayılır) |
| **C Sınıfı** | Yılda en az 1 LEQU veya alanlar arası [Zincirleme Arıza](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) kapasitesi | Topluluklar veya kurumlar arasındaki eşgüdümü önemli ölçüde şekillendirir ya da birçok topluluğa ulaşan önemli etkiler yaratır | Daha büyük nüfuslar, kuruluşlar veya sistemler genelinde geniş, kalıcı ve ikamesi zor bağımlılık |
| **L Sınıfı** | Yılda en az 1/5 LEQU | Özel birimin ötesinde önemli ancak yerel ve sınırlandırılabilir etkiler | Anlamlı ancak sınırlı ve ikame edilebilir dış bağımlılık |
| **P Sınıfı** (üçü de geçerli olmalı) | Yılda 1/5 LEQU altında | Etkiler özel kalır veya [Alana Özgü Önemlilik](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) çizgilerinin tümünün altındadır | Anlamlı dış bağımlılık yok |

<a id="cs-local-systemic-classification-language"></a>
**Yerel “sistemik” (sınıflandırma yaklaşımı):** Bu etki sınıfı kataloğunda **“sistemik”**, bağımlılar arasında alanlar arası [Zincirleme Arıza](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) kapasitesini belirtir ve yalnızca büyük ölçekli veya yaygın etkiyi ifade etmez. Bu yaklaşımın dili iki başka şeyden **ayrıdır**:

- Süreklilik [Sistemik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) ve [Sistemik Önemlilik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), etkileşim ve güçlendirme anlamlarını taşır;
- [On Altıncı Bölüm §5 Zamanında Çözüm, Önemlilik Kademeleri ve Gecikme Karşıtı Disiplin](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) içindeki **A/B/C/L/P Kademesi** itiraz süreleri yalnızca harfleri yansıtır.
