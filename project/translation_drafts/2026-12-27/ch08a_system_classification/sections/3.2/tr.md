<!-- locale: tr -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 609319ae70a6f1a55135abe4414ba55fb047a91d2a26e9229849a5eeb34d82d0 -->
<!-- source-title: 3.2 Classification Dimensions -->
<!-- source-anchor: #32-classification-dimensions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="32-classification-dimensions"></a>
#### 3.2 Sınıflandırma boyutları

*Basitçe söylemek gerekirse, bağımlılık zincirleri, etkileşimler ve ölçek etkileri dahil, sistemin gerçek işleyişindeki risk, etki ve bağımlılığı birlikte değerlendirin, her göstergeyi ayrı ayrı ölçmeyin.*

Her maddi etkili sistemi bu etkenleri birlikte dikkate alarak gerçek ve öngörülebilir çalışma koşullarında sınıflandırın, en iyi laboratuvar senaryosuyla sınırlamayın:

- **Risk** — arıza, kötüye kullanım veya bozulmadan doğan zarar, dahil:
  - **Nasıl ortaya çıkar:**
    - ne kadar olası olduğu
    - ne kadar hızlı ortaya çıktığı
  - **Ne kadar ağır olduğu:**
    - şiddeti
    - geri döndürülebilir olup olmadığı
  - **Etkilerin ne zaman ortaya çıktığı:**
    - **anlık, gecikmiş, birikimli ve geri döndürülemez etkiler**
- **Etki** — hissedebilir varlıklar, çevreler ve diğer sistemler üzerindeki etkilerin genişliği, büyüklüğü ve ağırlığı
  - **yeni sonuçlar doğuran etkileşim etkileri**
- **Bağımlılık** — başkalarının sisteme ne ölçüde dayandığı ve uygulanabilir alternatiflerin bulunup bulunmadığı
  - **öncesindeki ve sonrasındaki bağımlılık zincirleri**
- **Toplu etkiler** ölçekteki gerçek ve öngörülebilir etkiler, çok sayıda benzer sistemin koşulları maddi olarak değiştiren birikimli etkiler üretmesi dahil

Bu etiketler [Üçüncü Bölüm Temel Tanımlar](core_03.000_definitions_home.md#chapter-three-foundational-definitions) Bağımsız Tanımlarını (*Risk*, *Maddi Etki*, *Bağımlılık*, uygulanabildiğinde geri döndürülemezlik dahil) **bu Alt Bölüm** içinde uygular.

Sonuca şu şekilde ulaşın:

- **Her maddi değişikliği yansıtın** görünümde, kaynağı ne olursa olsun:
  - yukarıdaki etkenlerden herhangi biri
  - [§3.5 Zamansal ve Sistemsel Etkiler](#35-temporal-and-systemic-effects), örneğin bir eşik etkisi
  - [§3.6 Hasmane ve Stratejik Dinamikler](#36-adversarial-and-strategic-dynamics)
- **Yeniden sınıflandırın** [§8 Yeniden Sınıflandırma](#8-reclassification) koşullar sonradan değiştiğinde
