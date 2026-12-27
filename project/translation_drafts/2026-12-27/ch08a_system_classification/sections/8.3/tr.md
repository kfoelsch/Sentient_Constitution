<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: b70dc8cb33d775b5a369c5cf30452413c8a1d89b112630d4efeffa1c90996c45 -->
<!-- source-title: 8.3 Moving to a Higher System Class -->
<!-- source-anchor: #83-moving-to-a-higher-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="83-moving-to-a-higher-system-class"></a>
#### 8.3 Daha Yüksek Sistem Sınıfına Geçiş

*Basitçe söylemek gerekirse sistem her seferinde aynı şekilde sınanır. Olguları değiştiğinde aynı testleri yineleyin.*

Sistem daha yüksek sınıfın testini karşıladığında yükselir. Yükselişe ayrı bir test uygulanmaz:

- **Önce risk:** yıllık risk altındaki LEQU değeri şunun daha yüksek bir bandına ulaşan sistem [§4.1 Risk Çizgisi](#41-risk-line) en az o sınıftadır.
- **Ardından diğer tüm testler:** [§5 Sistem Sınıfı Testleri](#5-the-system-class-tests) sistem sınıfının yeniden incelenmesini gerektiren işaretleri de listeler. Sistem bir kerede birden fazla sınıf yükselebilir.
- **Düşmanca kullanım hesaba katılır:**
  - **Kapsamı:** hasmane kullanım, stratejik sömürü ve eşgüdümlü kötüye kullanım
  - **Ne zaman hesaba katılır:** risk, etki veya bağımlılığı önemli ölçüde artırdığında
  - **Nasıl değerlendirilir:** uyarınca [§3.6 Hasmane ve Stratejik Dinamikler](#36-adversarial-and-strategic-dynamics)
