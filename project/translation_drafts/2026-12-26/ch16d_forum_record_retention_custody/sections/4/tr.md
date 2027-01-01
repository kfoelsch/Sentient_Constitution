<!-- locale: tr -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. Saklama Sınıfları ve Fiziksel Yedek


*Basitçe söylemek gerekirse her giriş oluşturulurken olağan veya olağandışı işaretlenir. Konu kapanınca her olağandışı giriş çevrimdışı ve merci sistemlerinden ayrı fiziksel yedek alır, en kritikler birden çok bölgede tutulur.*

Sistem her Merci Dava Kaydı girişini oluşturulurken **CF-15.465 §4** (*Zorunlu Alanlar*) içindeki **saklama sınıfı** alanı uyarınca işaretler. Sınıf [Bölüm İki §15.5 Otomasyon](core_02.040_stewardship_capacity_principles.md#155-automation) uyarınca görevli seçimiyle değil kuralla belirlenir. Yükseltilebilir, asla düşürülemez ve her değişiklik kaydedilir.

**Olağan.** Bir giriş ancak kaybı kimsenin haklarını, giderimini, itiraz veya denetim yetisini değiştirmiyorsa ve merci diğer korunmuş girişlerden onu tam oluşturabiliyorsa olağandır. Onaylar, takvim ve hatırlatma bildirimleri, durum uyarıları ve yinelenen yönlendirme günlükleri örnektir.

**Olağandışı.** Diğer her giriş olağandışıdır ve kuşku bu yönde çözülür. Düzey ne olursa olsun şunlar olağandışıdır:

- konunun esasını bitiren veya şekillendiren karar, emir ya da gerekçeli kayıt;
- [Güzergâh kaydı](definitions/subcore_03.accountability_standing.md#defa312-standing-record) açan veya düzelten ya da Sistem veya Kurum Sertifikasyon Kaydını onaylayan, düzelten veya geri çeken konu;
- tarafların ötesinde bağlayıcı veya emsal etkili giriş, örneğin karar sorusu, anayasal hüküm, uyum kararı ya da sınıf çapında veya yapısal giderim;
- acil, geçici, kısıtlama veya sınırlama emri ve özgürlük, güvenlik veya geri döndürülemez kaybı içeren her konu, Varoluşsal Risk ve Ekolojik Toparlanma Kapasitesi dahil;
- kısıtlı kanıt konuları ve korunan duyarlı varlıklara ilişkin girişler;
- bütünlük konuları: ele geçirme, çekilme başarısızlığı, yedek yönlendirme, aile ele geçirme, süreklilik etkinleştirmesi ve kapasite arızası;
- duyarlılık statüsü yargılama kayıtları;
- zayıflamış işleyişte **CF-15.465 §7** (*Yayım, Saklama ve Uzlaştırma*) uyarınca kâğıtta veya çevrimdışı oluşturulan kayıtlar; ve
- itiraz, temyiz veya ikincil inceleme beklerken önceki karar veya kapanışı kaydeden giriş; fiziksel yedek için konu ancak inceleme beklemeden nihai kararda kapanır.

**Fiziksel yedek.** Merci sistemlerinden ayrı çevrimdışı kalıcı kopyadır, kâğıtta veya tek yazımlık çevrimdışı ortamda tutulur, ele geçirme, kesinti veya fidye yazılımı ona ulaşamaz.
- **Ne zaman:** bekleyen inceleme olmadan nihai kapanışta sistem her olağandışı girişin fiziksel yedeğini yapar. Ayrı talep gerekmez. Konu yeniden açılırsa yeni girişler sonraki kapanışta yedeklenir.
- **Erken kopya:** kapanıştan önce dijital sistemler aksarsa veya **CF-15.450** (*Merci sürekliliği*) uyarınca süreklilik açılırsa mevcut olağandışı girişler hemen yedeklenir.
- **Dijital bağ:** her fiziksel yedek dijital girişe bağlayan bir karma taşır ve geri yükleme **CF-15.450 §10** (*Tatbikatlar ve Testler*) kapsamındaki tatbikatlarda sınanır.
- **Muhafaza:** açık kısım [Anayasal Kütüphane](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library), kısıtlı kısım [Anayasal Arşiv](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive) içine gider, [§5 Anayasa Kütüphanesi ve Anayasa Arşivi](#5-constitutional-library-and-constitutional-archive) uyarınca.
- **Geçişte:** saklama sınıfı **CF-15.415 §12** (*Devir Usulü*) uyarınca devirde Merci Dava Kaydıyla gider ve konu son öncü mercide bir kez kapanır.

**Temel Kayıtlar.** Şunlar [Temel kayıtlar](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record) niteliğindedir, çünkü anayasal düzen bunlar olmadan yeniden kurulamaz:

- öğreti belirleyen uyum kararları ve **Anayasal** mercilerin karara bağladığı sorular dahil anayasal hükümler ve genel öğreti;
- Sistem veya Kurum Sertifikasyon Kaydını onaylayan, düzelten veya geri çeken merci kararları;
- duyarlılık statüsü yargılama kayıtları ve Varoluşsal Risk kararları;
- ele geçirme, süreklilik etkinleştirmesi, yeniden tesis ve uzlaştırma kayıtları;
- Anayasal Kütüphane ve Arşiv sicil ve dizinleri, her fiziksel yedeği dijital girişe bağlayan karmalar dahil;
- uygulanabilir erişim sınırları korunarak zorunlu öğe ve bağlantılarıyla her [Anayasal çatışma kaydı](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record);
- [Bölüm Yirmi üç §3.2 Muhafaza zinciri](core_22.000_incorporation.md#32-custody-chain) uyarınca gereken benimseme zinciri ve muhafaza kayıtları;
- Katkı veya İhlal Ekseninde 5 veya üstündeki her [Güzergâh kaydı](definitions/subcore_03.accountability_standing.md#defa312-standing-record), fiziksel yedeği [Alt Çekirdek 10-B §8.5 Fiziksel Yedek ve Onaylı Kopyalar](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies) uyarınca; ve
- [Alt çekirdek 7-I §7.2 Büyük etkisi olan kişi kaydı](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record) uyarınca Kamuya Açıklama Ofisinin tuttuğu her büyük etkileyici kaydı; ve
- [Madde XXVI-D](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers) uyarınca gereken her istisnai yetki Eylem Kaydı (*İstisnai Yetkiler için Eylem Kayıtları*), gizlilik ve erişim sınırları korunarak.

Temel Kaydın fiziksel yedeği en az üç ayrı yerde, farklı bölgelerde ve farklı muhafızlarla tutulur, böylece hiçbir afet, el koyma, yasal emir veya ele geçirme tüm kopyalara ulaşamaz. Birden çok benimseyen varsa özgün erişim sınırlarını koruyarak mühürlü kopyaları değişmeleri teşvik edilir.
