<!-- locale: tr -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 53ad4937dc6a45ec942f2378b0661389b58bbd4dbf94503b711d7d68e1340464 -->
<!-- source-title: 8.1 When to Reassess a System's Class -->
<!-- source-anchor: #81-when-to-reassess-a-systems-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="81-when-to-reassess-a-systems-class"></a>
#### 8.1 Bir Sistemin Sınıfı Ne Zaman Yeniden Değerlendirilir

*Basitçe söylemek gerekirse sistemle ilgili önemli bir şey değiştiğinde sınıfını yeniden inceleyin. Sonraki sertifikasyonu beklemeyin.*

**Sistem sınıflandırması**, önemli değişiklikler risk, etki veya bağımlılığı değiştirdiğinde **yeniden değerlendirilmelidir**. Yeniden sınıflandırma, aşağıdakiler dahil güncel koşullarda **uygulanabilir en yüksek** sınıfı yansıtmalıdır:

- **Güncel tutun:**
  - Koşullar artık desteklemiyorsa önceki sınıflandırmayı **korumayın**
- **Yeni risk için yeniden değerlendirin:**
  - **Yeniden değerlendirin**: **hasmane** dinamikler, kötüye kullanım potansiyeli veya tehditlere maruz kalma önemli ölçüde değiştiğinde
  - **Yeniden değerlendirin** şu durumda **dayanıklılık, yedeklilik veya yedek seçenek** zayıflar veya kaldırılır
  - **Yeniden değerlendirin** şu durumda **arıza biçimleri** (gecikmeli veya zincirleme etkiler dahil) yeni belirlenir veya önemli ölçüde değişir
- **Büyüme için yeniden değerlendirin:**
  - **Yeniden değerlendirin** şu durumda **ölçek, erişim veya benimsenme** önemli ölçüde artar
  - **Yeniden değerlendirin** şu durumda **bağımlılık** güçlenir, genişler veya ikamesi zorlaşır
  - **Yeniden değerlendirin** şu durumda **yeni bağlantılar, etkileşimler veya birleşme** beliren veya alanlar arası etkiler doğurur

[CS-8.305 §7.5 Sistem Sınıflandırma Kaydını Güncelleme](corpus_systems/cs_08.305_system_classification_machinery.md#75-update-the-system-classification-record) bu tetikleyicilere göre hareket etme zamanını belirler, bunlara şunlar dahildir:

- **Son tarih:** ilgili kademenin alım hedef süresi içinde yeniden sınıflandırma
- **Kullanıma almadan önce:** mümkünse sistem kullanıma alınmadan yeniden değerlendirme
- **Her aralıkta:** her sertifikasyon aralığında sınıflandırma kontrolü
- **Atlanırsa:** yeniden sınıflandırmamanın ne zaman uyumsuzluk sayıldığı
