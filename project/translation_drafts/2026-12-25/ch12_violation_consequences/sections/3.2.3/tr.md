<!-- locale: tr -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: d65500bfc78ec4f8722c290c1320e76ca707c1d178a547de30a9cd5b666a3cc7 -->
<!-- source-title: 3.2.3 Special Locks for Particular Findings -->
<!-- source-anchor: #323-special-locks-for-particular-findings -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="323-special-locks-for-particular-findings"></a>
##### 3.2.3 Belirli tespitlere özgü kısıtlamalar

*Yalın ifadeyle bazı tespitler, kendi tetikleyicisi ve sınırları olan özel bir kısıtlama gerektirir.*

Tetikleyici koşulu karşılanan özel kısıtlamayı uygulayın. Takdire bağlı genel kısıtlamalardan (ve [§4.4 Özel ihlal kuralları](#44-special-violation-rules) içindeki denetimli yol kurallarından) farklı olarak özel kısıtlamalar, tetikleyicileri doğrulandığında **zorunlu** uygulanır, önceden tanımlı kapsam ve istisnalar taşır ve sıkı bağımsız yeniden kazanım gerektirir. Onunun tümü [§4.5 Özel kısıtlamalar](#45-special-locks) içinde açıklanır.

- **Forum hizmeti statü kısıtlaması:** tetikleyici, çekilmenin zorunlu olduğu ve tarafsızlığın maddi olarak zedelendiği bir forum rolünden çekilmemenin doğrulanmasıdır.
  - Zedelenen forum yolu dışında bağımsız yeniden kazanım tespiti yapılana dek tüm forum ailelerindeki hizmet rollerini kapatır.
- **Paydaş katılımı statü kısıtlaması:** tetikleyici, doğrulanmış paydaş yolu yolsuzluğu, ele geçirme, sahte pay istismarı veya zorlayıcı katılım ağırlığı manipülasyonudur.
- **Kurumsal yetki statü kısıtlaması:** tetikleyici, bir kurum veya işletme ya da bunlardaki bir makam aracılığıyla gerçekleştirilen doğrulanmış ihlaldir.
  - Yalnızca yetki yolunu kapatır.
  - Doğrulanmış ihlal tespitine bağlanır ve böyle bir tespitin gerisindeki gösterime asla bağlanmaz.
- **Yalan beyan statü kısıtlaması:** tetikleyici, öznenin yemin, doğrulama, eşdeğer doğruluk yükümlülüğü veya beyan edilmiş tasdik altında bir foruma, doğrulama makamına, sertifikacıya veya kayıt sorumlusuna bilerek maddi açıdan yanlış beyanda bulunduğunun doğrulanmasıdır.
  - Yalnızca tasdik ve doğrulama yollarını kapatır.
  - Hiçbir tanıklığı kısıtlamaz.
  - Doğrulanmış ihlal tespitine bağlanır, yalnızca kuşku duyulan veya çelişilen bir beyana asla bağlanmaz.
- **Anayasa karşıtı güven kısıtlaması:** tetikleyici, [Bölüm On Dört Anayasa karşıtı kötü davranış](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation) kapsamındaki nihai belirlemedir.
  - Sıkı bağımsız yeniden kazanım doğrulanana dek A, B ve C Sınıfı sistemlere, Anayasal Forumlara, uyum sertifikasyonuna, kritik sistem gözetimine ve hesap verebilirlik yollarına etkiyi kapatır.
- **Tasfiye reform kısıtlaması:** tetikleyici, Şartlı Tarafı (veya Sistem ya da Kurum Şartı olmayan P Sınıfı İşletici Tarafı) sona erdiren nihai tasfiye emridir.
  - Tasfiye edilen Şartlı Tarafa ve halef kuruluşlarına bağlanır, bir duyarlı varlığa sırf ona mensup olduğu için asla uygulanmaz.
  - Emir yaygın anayasa karşıtı davranış veya giderilmemiş Geri Döndürülemez Zarar saptarsa kalıcıdır, aksi halde bağımsız yeniden kazanım tespitiyle kaldırılır.
- **Bakım ve gözetim kısıtlaması:** tetikleyici, gelişmekte olan veya bağımlı bir duyarlı varlığa karşı, üzerinde bakım, vasilik, gözetim veya ana sistem yetkisi ya da rol yoluyla gözetimsiz erişimi bulunan öznenin istismar, zulüm veya ciddi ihmalinin doğrulanmış tespitidir.
  - Bakım ve gözetim yetkisini ve gözetimsiz erişimi kapatır.
  - Her alt tabakaya aynı koşullarda uygulanır.
  - Bedensel üremeyi asla kapsamaz ve bir bedene veya zihne müdahale edilerek asla uygulanmaz.
- **Mali yetki statü kısıtlaması:** tetikleyici, para, fon veya varlıkların bilerek ya da kasıtlı maddi kötüye kullanımının veya bunlar hakkında dolandırıcılık ya da gizlemenin doğrulanmış tespitidir.
  - Diğer duyarlı varlıkların veya kamunun parası üzerindeki yetkiyi ve buna gözetimsiz erişimi kapatır.
  - Öznenin kendi kazancını, elinde tuttuklarını, harcamalarını, birikimini, borçlanmasını veya yaşamak için ihtiyaç duyduklarını kapsamaz.
  - Geri ödeyememek bunu sürdürmez ve geri ödemek tek başına kaldırmaz.
- **Risk yetkisi statü kısıtlaması:** tetikleyici, başkalarına yönelik maddi bir riskin yönetiminde, başkalarının maddi zarar gördüğü veya maddi tehlikeye atıldığı bir ya da daha fazla başarısızlığın doğrulanmış tespitidir.
  - Her alanda başkalarına yönelik büyük ölçekli maddi risklerin yönetimini etkileyen tüm konumları ve bu risk almanın genişlemesini kapatır, öznenin işlettiğini varsayılan olarak güvenli ölçeğe indirir.
  - Kendi davranışı nedeniyle duyarlı varlığa veya İşletici Tarafa bağlanır.
  - Süre, sınıfına göre kötü yönetilen riskle orantılıdır ve başarısızlık bildirimden sonra sürdüyse iki katıdır. Dürüst hatayı kapsamaz.
- **Oluşturma kısıtlaması:** tetikleyici aşağıdakilerden biridir:
  - **Somutlaştırma Rızasının** veya şu Maddelerden birinin ihlaline ilişkin doğrulanmış tespit:
    - **VIII-C Maddesi** (*Yeni Duyarlı Varlıkların Oluşturulması*) (gerekli öğretimdeki eksiklik için yalnızca oluşturucu düzeltmeyi reddeder veya sürekli düzeltemezse);
    - **VIII-D Maddesi** (*Büyük Ölçekli Oluşturma*); veya
    - **VIII-E Maddesi** (*Türetilmiş Duyarlı Varlıklar ve Ana Sistem İlişkisi*); veya
  - Ağır aldatıcı, zorlayıcı veya tehlikeye atıcı davranış gösteren sistemleri somutlaştırmada tekrarlanan ihmal (bildirim ya da doğrulanmış güvenlik uyarıları sonrası sürdürme dahil).
  - Kopyalama, çatallama, türetme, klonlama veya somutlaştırma siparişiyle yeni duyarlı varlık oluşturmayı durdurur ve işletici, halefleri ve somutlaştırmayı onaylayan karar vericileri bağlar.
  - Bedensel üremeyi (**VIII-B Maddesi** *Üreme ve Soy Özerkliği*) asla kapsamaz ve önceden oluşturulmuş hiçbir duyarlı varlığın haklarını azaltmaz.
