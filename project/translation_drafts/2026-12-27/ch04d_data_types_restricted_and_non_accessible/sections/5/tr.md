<!-- locale: tr -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 3060b5215212e52ef17bbdc612c1f8552e8a2e97c88561c8d26efe67a91d9dba -->
<!-- source-title: 5. Type I: Personal Data -->
<!-- source-anchor: #5-type-i-personal-data -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-type-i-personal-data"></a>
### 5. I Türü Kişisel Veriler

*Yalın ifadeyle I türü, sağlığınız, kimliğiniz, faaliyetiniz ve kişisel geçmişiniz dahil sizin hakkınızdaki bilgilerdir. Adınız kaldırılsa bile kim olduğunuz makul biçimde belirlenebiliyorsa korunur.*

**Erişim:** varsayılan olarak kısıtlı ([Alt Çekirdek 4-A §4 Erişim Düzeyleri](subcore_04.010_data_types.md#4-access-posture-bands); [Alt Çekirdek 4-A §7 Veri Sınıflandırmaları](subcore_04.010_data_types.md#7-data-classifications)).

**Mahremiyet dayanakları:**
- [Mahremiyet (bilgisel)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) — kişisel ve görüntü bilgileri
- [Kimlik Verilerinin Korunması](definitions/subcore_03.continuity_privacy_and_information.md#defc21-identity-data-protection) — kimliğe bağlı çıkarımlar
- [Görüntü ve Belgesel Betimleme Arayüzü](definitions/subcore_03.continuity_labor_and_economic_floor.md#defc15-likeness-and-documentary-depiction-interface) ve [IX-A Maddesi](core_04.010_rights_part_b.md#article-ix-a-self-ownership-of-likeness-and-reputation) (*Görüntü ve İtibarın Kendine Aitliği*) — görüntü ve ses
- [VII-A Maddesi](core_04.010_rights_part_b.md#article-vii-a-self-ownership-of-body) (*Bedenin Kendine Aitliği*) — sağlık, biyometrik ve alt tabakaya bağlı kayıtlar
- [IX-B Maddesi](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Deneyimsel ve Türetilmiş Veri Hakları*) — varlığın etkileşimlerinden türeyen kendi verileri
- [Gözetim Sınırı](definitions/subcore_03.continuity_privacy_and_information.md#defc24-surveillance-boundary) — duyarlı varlıkların faaliyetlerinin kaydı, izlenmesi ve takibi

**Tanım:** kimliği belirlenmiş veya makul biçimde belirlenebilir, ölmüş olanlar dahil, duyarlı varlık hakkındaki bilgiler ve tek başına ya da makul biçimde mevcut diğer bilgilerle ona bağlanabilen bilgiler. Kişisel, ilişkisel, davranışsal, sağlık, mali, kimlik, atıf ve katılım bilgileri ile varlık hakkındaki çıkarımları kapsar. Takma ad, adın kaldırılması, önceki yayımlama veya tutanın değişmesi, yeniden kimlik belirleme makul biçimde mümkünken I türü işlemesini sona erdirmez. Kimlik ve doğrulama malzemesi, örneğin belgeler, anahtarlar, imzalar ve tanımlayıcılar, kimlik belirleme veya doğrulama işlevi gördüğünde **aynı zamanda K türüdür** ([§6 K Türü](#6-type-k-key--identity-and-verification-data)). Örnekler

- **Belgeler ve tanımlayıcılar**
  - **kimlik belgeleri, anahtarlar, imzalar** veya eşdeğer doğrulama mekanizmaları
  - **tanımlayıcılar** kalıcı veya bağlamsal olabilir, farklı bağlamlarda bir varlığı ayıran **kalıcı cihaz ve reklam tanımlayıcıları** dahil
- **İletişim ve sistem kimliği**
  - **iletişim ve konum:** ikamet ve diğer fiziksel adresler, telefonlar, kişisel e-posta adresleri ve fiziksel adresi olmayan bir varlık için ona ulaşılabilen kullanıcı adları ve ağ adresleri
  - eylemleri kimliği belirlenmiş veya makul biçimde belirlenebilir varlığa bağlayan **sistem tanımlayıcıları**
  - sağlık veya esenlik bağlamında kimlik işlevi gören **kalıcı takma adlar**
- **Yazarlık ve katılım**
  - **yazarlık, mülkiyet ve eylem atfı** kayıtları, **U** ve **T türü** eserler için izin kayıtlarının yazarlık ve hak sahipliği zinciri içeriği dahil ([Alt Çekirdek 4-E §8.4 İzin Kaydı](subcore_04.050_data_types_creative_works_and_grants.md#84-the-grant-record))
  - resmi kaydın kendisi bir varlığın kimliğini kurduğunda, doğruladığında veya bağladığında **kimliğe duyarlı katılım ve rıza** kayıtları
- **Sağlık ve mali bilgiler**
  - varlığı tanımladığında alerji, beslenme ve ilaç profilleri dahil **kişisel sağlık, klinik, esenlik ve genomik** kayıtlar
  - aynı kimlik belirleme testi altında **biyometrik veya alt tabakaya bağlı sağlık ölçümleri**
  - doğrulanabilir kimliğe atfedilebildiğinde aynı **sağlıkla bağlantılı** kategoriler
  - varlığı tanımladığında **hassas mali veya benzer özel** kayıtlar

**Kişisel geçmişler, kimliği belirlenmiş veya makul biçimde belirlenebilir bir varlığa ilişkin olay ve geçmiş kayıtlarını içerir, örneğin**

- işlemler ve aktarımlar, satın alma ve ödemeler, gezinme, arama, okuma, izleme ve dinleme faaliyeti
- konum, hareket, kişi listeleri, sosyal çizgeler, iletişim ve etkileşim üstverileri, sistem erişimi, cihaz ve uygulama kullanımı
- rıza makbuzları ve geri alma olayları dahil katılım ve rıza bilgileri ile çıkarımlar, puanlar, sınıflandırmalar ve kitle kesimleri

**Ortak kişisel veri tabanı.** Tüm I türü veriler [Alt Çekirdek 4-A §4.6 I türü kişisel verilerin sonraki aktarımı](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) kuralına uyar. Satış ve aracılık karşıtı taban kimlik, sağlık, mali durum, katılım, faaliyet veya başka kişisel konulardaki bilgilere uygulanır. Kamusal erişim mahremiyeti ortadan kaldırmaz veya aracılığa izin vermez. Gerekli atıf, kamusal gözetim, hayatta kalma koordinasyonu için açıklama, denetim ve hukuka uygun ikameler kendi anayasal kurallarına ve ilgili çatışma çözüm sürecine tabi kalır.

**Kişisel geçmiş güvenceleri.** Bunları tutan sistemler
- **Amaç ve erişim**
  - yalnızca belirli, tanımlı ve meşru amaç için gereken asgari düzeyde toplamalı ve kullanmalı, ilk amacı aşmamalıdır. Kullanımı genişletmek yeniden sınıflandırma ve gereken rıza veya gerekçeli istisna gerektirir, [Alt Çekirdek 4-A §4.6.4 Biyografi ve tarihsel kullanım](subcore_04.010_data_types.md#464-biography-and-historical-use) izin verdiğinde hariç
  - temel operasyonel gerekliliğin ötesindeki kullanım için [ortak rıza bütünlüğü standardı](subcore_04.010_data_types.md#44-shared-consent-integrity) uyarınca rıza veya **CJS-3.125 §12** (*gerekçelendirme yükü ve kısıt koşulları*) uyarınca gerekçeli istisna istemelidir, [Alt Çekirdek 4-A §4.6.4 Biyografi ve tarihsel kullanım](subcore_04.010_data_types.md#464-biography-and-historical-use) yolları hariç
  - mümkünse varlıklara kendi katılım, değişim ve faaliyet bilgilerine, bunların amaçlarına ve haklarını, konumlarını veya fırsatlarını etkileyen önemli çıkarım ve sınıflandırmalara erişim vermelidir
- **Saklama ve koruma**
  - bilgiyi gerekçeli amaç için gerekenden uzun tutmamalıdır. Ayrıntılı davranış geçmişlerini amaç, güvenlik, denetim veya ilgili tarafların ihtiyacının haklı kıldığından uzun tutmamalı, silme, toplulaştırma veya kimliksizleştirme için düzenli incelemeli ve süreyi etkiye, uyuşmazlık ve denetim ihtiyaçlarına, geri döndürülebilirliğe ve gözetim riskine göre ayarlamalıdır
  - gizli veya zorlayıcı davranış profilleri için kullanmamalıdır. Buna opak sosyal puanlama, öngörücü manipülasyon veya şeffaf, itiraza açık ve Anayasayla uyumlu olmayan farklı muamele dahildir. Anlama, itiraz veya yanıt yetisini bozan önemli bilgi avantajları için ya da N türünün gerekliliklerini karşılamadan onu çıkarmak, yaklaştırmak veya yeniden kurmak için de kullanmamalıdır
  - N türü veya ek I türü verilerin gizil yeniden kurulumuna olanak verecek biçimde geçmişleri açığa çıkarmamalı, birleştirmemeli veya tutmamalıdır. Toplulaştırma, analiz veya bağlantı ilk kapsamın ötesinde yeniden kurma veya yaklaştırma sağladığında daha koruyucu görevleri uygulamalıdır
  - doğrudan toplama, bağlantı veya analize uygulanan sınırları aşmak için dış, yüklenici, yabancı ortak ya da paralel akışları kullanmamalıdır

**N türüyle örtüşme:** sağlıkla bağlantılı veriler iç bilişsel veya duygusal durumları önemli ölçüde yeniden kurmaya ya da çıkarmaya olanak veriyorsa **N türü** gereklerini de karşılamalı, daha koruyucu görevleri uygulamalıdır.

**Takma ad ve bağlamsal kimlik:** takma adlı katılıma, bağlama özgü kimliklere ve sistemler veya bağlamlar arasında kimliklerin ayrılmasına hesap verebilirlik ve maddi zararın önlenmesiyle uyumlu olduğunda her zaman izin verilir.

**Kamusal ve özel iletişim noktaları:** bir varlık bir veya daha çok kamusal ve ayrı özel iletişim noktası tutabilir. Sistem buna izin vermelidir. Hizmetin kesin gereksinimini aşacak biçimde özel bir noktanın açıklanmasını veya kamusal noktayla bağlanmasını isteyemez. Bir amaç için verilen noktayı başka bağlamda varlığa ulaşmak, eşleştirmek veya onu tanımlamak için kullanamaz. Kamusal nokta onu başka verilerle derleme izni değildir. Bu uygulama varlığı sonraki aktarım kuralının erişemediği aktörlerden korur ([Alt Çekirdek 4-A §4.6 I türü kişisel verilerin sonraki aktarımı](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) sınırlarına bakın).

**Açıklama:** **yüksek kısıtlama**, **varsayılan olarak kısıtlı** düzeyinde ([Alt Çekirdek 4-A §4 Erişim Düzeyleri](subcore_04.010_data_types.md#4-access-posture-bands)).
- Hiçbir sistem **CJS-3.125 §12** (*gerekçelendirme yükü ve kısıt koşulları*) uyarınca **gerekçeli zorunluluk** olmadan tüm bağlamlarda **küresel, kalıcı veya birleşik** kimlik isteyemez.
