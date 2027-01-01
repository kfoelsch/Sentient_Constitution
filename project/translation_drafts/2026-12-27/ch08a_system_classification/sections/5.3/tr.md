<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 2ad433535906111067a006578018cf317e8c9f8a0e26f66d108c7139cfcacd7f -->
<!-- source-title: 5.3 Class C: Wide-Impact, Non-Critical Systems -->
<!-- source-anchor: #53-class-c-wide-impact-non-critical-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-class-c-wide-impact-non-critical-systems"></a>
#### 5.3 C Sınıfı: Geniş Etkili, Kritik Olmayan Sistemler

*Basitçe söylemek gerekirse sistem ürettikleri, yaptıkları veya başkalarını eşgüdümleme biçimiyle birçok topluluğa ulaşır, ancak A ve B Sınıfı sistemler onsuz çalışabilir. Görevleri risk, etki ve bağımlılıkla orantılı biçimde tam olarak uygulanabilir durumdadır.*

C Sınıfı sistemlerin etkileri geniştir, ancak kritik işlevler onlar olmadan sürebilir. İki tipik örüntü vardır ve bir sistem ikisine de uyabilir:

- **Üreticiler, inşaatçılar ve satıcılar:** ürettikleri, inşa ettikleri veya sattıkları şeylerle ve iş sahaları, malzemeleri ve atıklarıyla birçok topluluğu etkilerler. Ulusal bir mobilya üreticisi ve bir bölgede zorunlu olmayan projeler inşa eden bir şirket örnektir. Alıcılar genellikle başka yere gidebilir.
- **Eşgüdüm sistemleri:** bilgi akışı, ekonomik etkileşim veya ortak davranış yoluyla işlerler. Büyük bir pazar yeri ve birçok kurumun kullandığı bir zamanlama platformu örnektir. Ayrılmak zor olabilir, ancak bunlara dayananlar zaman ve çabayla yerlerini doldurabilir.

Her iki örüntüde de toplum kritik işlevi geri döndürülemez biçimde kaybetmeden arızadan toparlanır ve arıza genellikle yerel olarak sınırlanabilir veya tek sektörle kalır.

**C Sınıfı — eşik** (tek yol en az C Sınıfı için yeterlidir)
- **Risk yolları** (biri yeterlidir):
  - **Yıllık risk:** yıllık risk altındaki LEQU, [§4.1 Risk çizgisi](#41-risk-line) içindeki C Sınıfı bandına ulaşır
  - **Sistemik risk:** dağıtık veya eşgüdümlü kullanımı sistemik [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) doğurur; [§4 yerel “sistemik”](#cs-local-systemic-classification-language) yaklaşımı geçerlidir
- **Eşgüdüm yolu:** topluluklar veya kurumlar arasında **eşgüdüm sonuçlarını önemli ölçüde şekillendirir** (her coğrafyada)
- **Bağımlılık yolu:** daha büyük nüfuslar, kuruluşlar veya sistemler ona **geniş, kalıcı ve ikamesi zor** biçimde dayanır
- **Geniş etkiler yolu** (ikisi de sağlanmalı):
  - **Önemli:** dış etkileri [§5.4 L Sınıfı](#54-class-l-local-limited-impact-and-non-critical-systems) içindeki dış etkiler yolunun tanımladığı anlamda önemlidir
  - **Yaygın:** bu önemli etkiler birçok topluluğa ulaşır ve yerel veya sınırlı değildir. Birkaç şeyi uzağa satmak ya da göndermek yeterli değildir

Her yol nasıl uygulanır:

- **Risk yolları:**
  - **Yıllık risk:** sistemin ne ürettiğine veya yaptığına bakılmaksızın sayı tek başına belirler
  - **Sistemik risk:** dağıtık veya eşgüdümlü kullanımı ona alanlar arası [Zincirleme arıza](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) kapasitesi veren sistem, arızaları sınırlı kalmasa bile **en az C Sınıfıdır**. C Sınıfına karar vermeden önce [§5.2 B Sınıfı](#52-class-b-critical-high-dependency-systemically-significant-systems) testini uygulayın
- **Eşgüdüm yolu:** sistem başkalarının nasıl eşgüdüm kurduğunu, alışveriş yaptığını veya bilgi gördüğünü **sınırlı ve ikame edilebilir** bağlamın ötesinde düzenler, aracılık eder veya şekillendirir. Şunlardan herhangi biri sayılır:
  - karar vermeyi, görünürlüğü veya etkileşim örüntülerini **ölçekte** etkilemek
  - sınırlı yerel bağlamın **ötesinde** ortak eşgüdüm normları, beklentileri veya bağımlılıkları yaratmak
  - çok taraflı etkileşim veya alışveriş için **kalıcı aracılık katmanı** olarak işlemek
- **Bağımlılık yolu:** katılımcıların ve kuruluşların sisteme nasıl dayandığını ve onu değiştirmenin ne kadar zor olacağını değerlendirin. İşletim için ön koşul olması gerekmez. Onsuz temel işlevi sürdüremiyorlarsa [§5.2 B Sınıfı](#52-class-b-critical-high-dependency-systemically-significant-systems) testini uygulayın
- **Geniş etkiler yolu:** İşleten Tarafın bulunduğu yeri değil, etkilerin ulaştığı yerleri değerlendirin:
  - **Neye bakılmalı:** kullanılan ürünler, binalar veya hizmetler ile bunların ardındaki iş sahaları, malzemeler ve atıklar
  - **Yaygın sayılan:** ortak denetimdeki tek büyük sahadan veya birçok küçük sahadan birçok topluluğa ulaşan önemli etkiler
  - **Neyin önemi yok:** sistemin kimseyi eşgüdümlemesi gerekmez ve alıcılar başka yere gitmekte özgür olabilir

**Şu durumda C Sınıfı değildir:**

- sistem A/B Sınıfı işlev için operasyonel ön koşuldur → **B** (veya **A**)
- risk C Sınıfının altındadır ve etkiler, mahalle mobilya atölyesi veya yerel inşaatçı örneğinde olduğu gibi önemli eşgüdüm etkisi ya da geniş, kalıcı, ikamesi zor bağımlılık olmadan sınırlı veya yerel kalır → **L** veya altı
