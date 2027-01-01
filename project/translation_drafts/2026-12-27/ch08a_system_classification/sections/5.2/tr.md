<!-- locale: tr -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 B Sınıfı: Kritik, Yüksek Bağımlılıklı, Sistemik Açıdan Önemli Sistemler

*Basitçe söylemek gerekirse bağımlılar bu sistem olmadan temel işlevlerini sürdüremez, ancak arızası hayatta kalma koşullarını hemen ortadan kaldırmaz ve önemli süre içinde ikame mümkündür. Görevler yine sıkıdır ve sürekli doğrulanır. Felaket başka, ayrı bir arıza gerektiriyor ve bağımsız bir güvence onu zamanında durdurabiliyorsa varoluşsal tehlikeye katkıda bulunan sistem de buraya girer.*

B Sınıfı sistemler genellikle bir toplum, ülke veya birkaç alan boyunca başkalarının dayandığı altyapı, denetim veya yönlendirme katmanları ya da erişim geçitleridir. Kritik altyapıya veya temel hizmetlere erişimi denetleyebilirler, ancak hayati kaynakların kullanılabilirliğini tek başlarına belirlemezler. Arızaları zincirleme yayılabilir ve yine de önemli sürelerde sınırlandırılabilir veya giderilebilir. Azaltılmayan ya da birleşen arızalar hayati etkilere dönüşebilir. Kimse ona dayanmasa bile bir sistem yalnızca riskiyle B Sınıfı olabilir.

**B Sınıfı — eşik** (tek yol en az B Sınıfı için yeterlidir)
- **Risk yolu:** yıllık risk altındaki LEQU, [§4.1 Risk çizgisi](#41-risk-line) içindeki B Sınıfı bandına ulaşır
- **Varoluşsal risk yolu:** sonuç ne kadar olasılık dışı olursa olsun sistem **inandırıcı** [Varoluşsal risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) önemli katkıda bulunur (çevresel stres için [§4.1 Risk çizgisi](#41-risk-line)). Her nedensel yol için şu koşulların tümü geçerliyken B Sınıfında ve A dışında kalır:
  - **Başka bir arıza gerekir:** sonuç, sistemden bağımsız ve sistemin kendi arızasından doğmayacak en az bir arıza daha gerektirir
  - **Bağımsız bir güvence durdurabilir:** İşleten Tarafın denetimi dışındaki bir güvencenin sonucu zarar geri döndürülemez olmadan durdurabildiği gösterilmiştir. Güvence kaybolursa veya çalıştığı artık gösterilemezse sistem A Sınıfıdır
  - **Birlikte değerlendirme:** ortak denetimdeki veya aynı nedenle arızalanabilecek sistemler tek olarak değerlendirildiğinde iki koşul da geçerliliğini korur
  - **İşleten Taraf gösterir:** bunların tümünü gösterme yükü ona aittir ve kuşku varsa sistem A Sınıfıdır
- **Bağımlılık yolu** (tümü sağlanmalı):
  - Bağımlıların **normal** işleyişi için operasyonel olarak gereklidir
  - Arıza tek başına hayatta kalma koşullarının **hemen** kaybına yol aç**maz**
  - Beklenmedik durumda hayatta kalma açısından önemli sürelerde azaltılabilir, atlanabilir, onarılabilir veya ikame edilebilir, önemli aksama, bozulma veya maliyet olsa bile
  - Bağımlılar onsuz **temel işlevi** (bozulmuş biçimde bile) **sürdüremez**

B Sınıfı sistemlerin tipik örüntüleri:

- **Rolü:**
  - tek başına hissedebilir yaşamın hemen kaybına yol açan zamansal açıdan kritik bir yol oluşturmadan hayati veya diğer altyapı sistemlerini mümkün kılar, aracılık eder ya da destekler
  - normal koşullarda kritik sistemlerin etkili işletimi, eşgüdümü veya erişilebilirliği için **operasyonel olarak gereklidir**
- **Arızası:**
  - arızalar bağımlılık zincirleri boyunca **dolaylı olarak yayılır**
  - bağımlılar bozulmuş veya daha az verimli biçimlerde bile temel işlevlerini **sürdüremez**; buna birden fazla sistem veya alanda eşgüdümü, işlevselliği veya güvenilirliği bozan sistem çapındaki operasyonel bozulma dahildir

**Şu durumlarda B Sınıfı değildir:**

- risk sonucu B Sınıfının altındadır, bağımlılar bozulmuş veya alternatif düzenlerde çalışabilir ve sistem inandırıcı [Varoluşsal risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) önemli katkıda bulunmaz → **C**
- ikamesi olmayan hayati yol veya inandırıcı [Varoluşsal risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) olup [§5.1 A Sınıfı](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) içindeki varoluşsal risk yolunu karşılayan durum → **A**
