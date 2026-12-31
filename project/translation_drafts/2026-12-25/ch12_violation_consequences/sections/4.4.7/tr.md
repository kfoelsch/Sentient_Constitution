<!-- locale: tr -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: 61514230a38fe78176e1e179e7da4a3dce5e5929b55f7d231f4cb3fcb2bb12d6 -->
<!-- source-title: 4.4.7 Capacity Locks -->
<!-- source-anchor: #447-capacity-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="447-capacity-locks"></a>
##### 4.4.7 Kapasite kısıtlamaları

*Yalın ifadeyle varlık belirli bir gücü kötüye kullanarak ihlal ettiğinde kısıtlama o gücü kapatabilir: araç ve ağlarla hareket etme, ölçekte işletme veya yeni yetenek edinme. Her kısıtlama varlık türüne değil güce göre tanımlanır, insan ve diğer varlıklara aynı koşullarda uygulanır. Dış araçları kaldırabilir, bedene veya zihne asla giremez. (Yeni somutlaştırmayı durdurmak [§4.5.10 Oluşturma kısıtlaması](#4510-creation-lock) içinde zorunlu özel kısıtlamadır.)*

Kapasite kısıtlaması, doğrulanmış ihlali gerçekleştirmek için kullanılan kapasiteyi kapatır. Üçü Erişim, Ölçek ve Yetenek Kısıtlamasıdır. (Zorunlu **Oluşturma Kısıtlaması** [§4.5.10 Oluşturma kısıtlaması](#4510-creation-lock) içindedir.) Bu kurallar üçüne de uygulanır:

**Kapasite kısıtlaması ne zaman bağlanır:**

- **Tespit:** adı geçen kapasitenin kullanımının ihlalin parçası olduğu doğrulanmış ihlal tespiti. Kapasiteye sahip olmak veya kullanabilmek asla tespit değildir ([§4.1.2 Kısıtlama neye bağlanır](#412-what-a-lock-attaches-to)).
- **Her alt tabakada aynı koşullar:** kısıtlama kapasiteyle tanımlanır ve onu kullanabilen her varlığa aynı uygulanır. **VI-C Maddesi** (*Ayrımcılık Yapmama*) uyarınca [Alt Tabaka Sınıfı](definitions/subcore_03.participation_sentience_and_personhood.md#substrate-class), türeme veya köken nedeniyle bağlanmaz.
- <a id="body-and-mind-limit"></a>**Beden ve zihin sınırı:** kapasite kısıtlaması yalnızca tesis, hizmet, araç, erişim, kaynak, rol ve yetkilendirme gibi dış araçları reddederek veya koşullara bağlayarak uygulanır. Asla şunları yetkilendirmez:
  - varlığın bedenine veya zihnine müdahaleyi;
  - belleği, değerleri veya durum taşıyan diğer bileşenleri silmeyi, üzerine yazmayı ya da değiştirmeyi; veya
  - bedensel bir süreci zorlamayı veya önlemeyi.

  **VII-A Maddesi** (*Bedenin Öz Sahipliği*), **VII-B Maddesi** (*Zihnin Öz Sahipliği*), **VIII-B Maddesi** (*Üreme ve Soy Özerkliği*) ve **XXIX-B Maddesi** (*Kısıtlama Alt Sınırları*) bütünüyle uygulanır. Kısıtlamaya aykırı davranış Statü Kaydı için yeni ihlaldir. Müdahaleyle önlenmez.

**Nasıl seçilir:**

- **Adlandırılmış kapsam:** kayıt kapatılan araç sınıflarını belirtir, daha genişini değil. Kapsam dışındaki olağan kullanım açık kalır.
- **Kısıtlama ve kapsam seçimi:** [§4.2 Orantılılık ve ayarlama](#42-proportionality-and-calibration) uygulanır. İhlal Ekseni dilimi biçimi belirlemez.

**Kapsamadıkları:**

- **Tek başına kısıtlamaz:** [§4.1.4 Kısıtlamanın tek başına kısıtlamadığı şeyler](#414-what-a-lock-does-not-itself-restrict) korumalarını, yaşam için kritik erişimi ve sentetik ya da hibrit varlığın bozulmadan işleyebilmesi için kaynakları.
- **Kapatma değildir:** varlığa olağan yaşama, işleme veya gitme yolu bırakmayan kapasite kısıtlaması özgürlük kısıtlamasıdır ve [§4.4.5 Zorlayıcı veya özgürlüğü kısıtlayıcı güvenceler](#445-coercive-or-liberty-restricting-safeguards) kuralını gerektirir, [§4.1.5 Ayrılma sınırları](#415-separation-limits) uyarınca.

**Koruma ve düzeltme:**

- **Kendi yollarıyla kapatılan yollar:** aracı, bağlı kuruluş, paravan, halef ([§4.1.7 Halefler](#417-successors)), şube veya varlık adına hareket eden sistem ([Bölüm On Üç §5.4 Kaçınmayı önleme ve kontrolü inceleme yetkisi](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority)).
- **Korunan özneler veya çıkarlar:** doğrulanmış ihlalden zarar gören ve aynı kapasiteyle aynı zarara maruz kalan varlıklar.
- **Düzeltme koşulları ve yeniden değerlendirme:** [§4.1 Tanım ve bağlama](#41-definition-and-attachment) ve [§4 Geri Yükleme ve Yeniden Değerlendirme](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) uyarınca.
- **Özel kısıtlamalar değildir:** [§4.2 Orantılılık ve ayarlama](#42-proportionality-and-calibration) uyarınca seçilen olağan kısıtlamalardır. [§4.5 Özel kısıtlamalar](#45-special-locks) kapsamındaki zorunlu özel kısıtlamalar değildir.

Üç kısıtlama denetimli yol ve risk alanlarını şöyle doldurur:

- **Erişim Kısıtlaması:**
  - **Denetimli yol:** varlığın uzaktan hareket ettiği adlandırılmış araç, makine, ağ, uzak sistem ve otomatik ajan sınıfları.
  - **Tespit:** bu araçlarla gerçekleştirilen ihlal.
  - **Risk:** aynı zararın aynı tür araçlarla tekrarı.
  - **Örneğin:** araç kullanma yasağı, otomatik ticaret engeli veya adlandırılmış araç, ağ ya da arayüz erişiminin kapatılması.
- **Ölçek Kısıtlaması:**
  - **Denetimli yol:** kayıtta belirtilen düzeyin üzerinde hesap, otomatik ajan, şube, çalışan kopya, bilişim veya benzer kaynak edinme ya da kontrol etme.
  - **Tespit:** zararı ölçeğe veya hıza bağlı ihlal.
  - **Risk:** aynı zararın tespit, itiraz veya düzeltmeyi aşan ölçekte tekrarı.
  - **Sınırlar:** belirtilen düzey yaşam için kritik erişim, olağan geçim ve bozulmadan işleme gereğinin altına inmez. Kurum veya işletmeyi yönetme, kontrol etme veya sahip olma yetkisi kendi kaydıyla [§4.5.3 Kurumsal Yetki Statü Kısıtlaması](#453-institutional-authority-standing-lock) kapsamında kalır; **Bölüm İki §11** (*Piyasa Yapısı*) yoğunlaşmama kuralları bağımsız uygulanır.
  - **Örneğin:** sahte hesap ağı işleten varlığın kontrol edebileceği hesap ve otomatik ajanlar sınırlanır. İhlali çok sayıda çalışan kopyaya bağlıysa edinebileceği bilişim kaynakları sınırlanır.
- **Yetenek Kısıtlaması:**
  - **Denetimli yol:** doğrulanmış riski geri getirecek adlandırılmış yeni yetenekleri edinme, yani silahlar, lisans ve izinler, adlandırılmış araçlar ve güçlendirmeler ya da öz değişiklikler.
  - **Tespit:** zarar vermek veya güvenceyi aşmak için edinilen ya da kullanılan yeteneğin mümkün kıldığı ihlal.
  - **Risk:** varlığın aynı zarar için araçları yeniden edinmesi.
  - **Sınırlar:** beden veya zihinde zaten bulunan yeteneği kaldırmaz ya da değiştirmez. **III-B Maddesi** (*Bedensel Bakım ve Sağlık Erişimi*) ve **VI-D Maddesi** (*Erişilebilirlik*) kapsamındaki sağlık, onarım, bakım ve erişilebilirliği veya **IV Maddesi** (*Duyarlı Varlık Merkezli Eğitim Hakkı*) kapsamındaki öğrenme ve eğitimi kapsamaz.
  - **Örneğin:** silah yasağı, meslek lisansının iptali veya adlandırılmış araç sınıfını ya da güçlendirmeyi edinme yasağı.
