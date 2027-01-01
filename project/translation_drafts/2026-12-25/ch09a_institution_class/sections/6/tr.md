<!-- locale: tr -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Gözetici olarak sınıflandırma

<details>
<summary><strong><span style="color: #2563eb;">İzleme</span></strong></summary>

- Üst bağlantılar:
  - **Taslak hazırlama ve roller:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*İki Katmanlı Tanım Sözleşmesi (Bağlayıcı Soyutlama ve Sahip Ayrıntısı)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*Rol tanımı önsözü*);
    - [Kritik Sistem Gözeticisi](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Gözetim rolü](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Sınıflar:**
    - [Alt çekirdek 8-A §6 Bağımlılık Türleri](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Alt çekirdek 8-A §4 Sistem Sınıfını Belirleme](subcore_08.010_system_classification.md#4-finding-the-system-class).
- Alt bağlantılar: [§7 Gözetim kritiklik düzeyleri](#7-stewardship-criticality-levels); [CS-19.305 §13 Sistem Sınıflarıyla İlişki](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- Birlikte okuyun:
  - [Alt çekirdek 8-A §3.3 Hayatta kalma süreleri](subcore_08.010_system_classification.md#33-survival-timeframes), [Alt çekirdek 8-G §9.1 Arıza ve dayanıklılık](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), ve [Süreklilik](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*bağımlılık bütünlüğü ve açıklama*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Kritik sistem gözetimi düzeyleri*).

</details>

<br>

*Basitçe: Gözetici statüsü, fiilen işlettiğiniz, kurtardığınız veya erişimini sınırladığınız sistemin sınıfını izler. A ya da B Sınıfı veya bunların Dep-A ya da Dep-B bağımlılığı sizi Kritik Sistem Gözeticisi yapar. C Sınıfı yalnızca bir darboğaz haline geldiğinizde sayılır. Aşağıdaki dört test bu ilişkiyi kanıtlar ve ikinci bir sınıflandırma oluşturmaz.*

Kimin gözetici sayıldığını [Kritik Sistem Gözeticisi](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) rolü belirler. Bu bölüm rolü özelleştiren sistem düzeyindeki testleri ekler. Görevlerin ne kadar kapsamlı olduğunu [§7 Gözetim kritiklik düzeyleri](#7-stewardship-criticality-levels) belirler.

Testler etkilenen sistemin [Sistem Sınıflandırma Kaydı](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) belgesini, **etki sınıfını** ([Alt çekirdek 8-A §4 Sistem Sınıfını Belirleme](subcore_08.010_system_classification.md#4-finding-the-system-class)) ve **bağımlılık türlerini** ([Alt çekirdek 8-A §6 Bağımlılık Türleri](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)) kullanır. Ayrı bir sistem sınıfı ölçeği oluşturmazlar. Mülkiyet ve zincir kuralları [CS-19.305 §13 Sistem Sınıflarıyla İlişki](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes) içindedir.

Şunlardan biri doğruysa kuruluş **Kritik Sistem Gözeticisidir**:

- **A veya B Sınıfı bir sistemi gözetir:** bir sistemi gözetmek onu işletmek, yönetmek, kurtarmak veya üzerinde maddi yetki tutmak demektir.
- **A veya B Sınıfı sistemin Dep-A ya da Dep-B bağımlılığını gözetir:** sistemlerin onsuz çalışamayacağı, kurtarılamayacağı veya yönetilemeyeceği yoğunlaşmış bir bileşen, altyapı katmanı ya da geri yükleme yolu buna dahildir. Bkz. [Alt çekirdek 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) ve [Alt çekirdek 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **C Sınıfı bir sistemi veya bağımlılığı gözetir ve en az bir ilişki göstergesini karşılar:** bu, «koşullu C Sınıfı» durumudur.
  - **Darboğazlar:** kuruluş genellikle A veya B Sınıfı bağımlıları ya da duyarlı varlıkların gereken sürede ikame edemediği C Sınıfı koordinasyonu için darboğazdır.
  - **Karşılaştırılabilir zarar:** kuruluşun arızası veya çekilmesi bağımlılara bir B Sınıfı arızası kadar zarar verip bozulmuş kiplerde bile çekirdek işlevi sürdürememelerine yol açacaksa da uygulanır.

Bunlardan doğan diğer kurallar:

- İlişki göstergesini karşılamayan C Sınıfı işletmeci, [Alt çekirdek 8-G Duties Sistem Sınıfına Göre Görevler](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) içindeki olağan sınıf görevlerine tabidir ve **CS-19.305** (*Kritik sistem gözetimi*) ek hükümleri uygulanmaz.
- C Sınıfı katman A veya B Sınıfı bir işlev için vazgeçilmez hale gelmişse sistemi [Alt çekirdek 8-A §5.2 B Sınıfı](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) uyarınca yeniden sınıflandırın ve A veya B Sınıfı karinesini uygulayın.
- L ve P Sınıfları tek başına bir kuruluşu gözetici yapmaz.

**İlişki göstergeleri.** Bunlardan herhangi biri A/B Sınıfı veya koşullu C Sınıfı ilişkisini göstermek için yeterlidir. Hiçbiri sistem sınıfı tespitinin yerini almaz:

- İşletme, bakım veya kritik bileşenler üzerinde münhasır ya da yüksek derecede yoğunlaşmış kontrolü vardır.
- Süreklilik veya kurtarma için başka kimsenin sağlayamayacağı uzmanlık, erişim ya da yetkiyi elinde tutar.
- Gereken sürede çevresinden dolaşılamayan müdahale, geçersiz kılma veya geri yükleme yollarında darboğazdır.
- Arızası, etkilenen sistem sınıfının kısmi arızasına benzer sistem düzeyinde risk yaratır.

**Her tedarikçi değil.** Bir [Alt çekirdek 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) veya [Alt çekirdek 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) tedarikçisi ya da başka sınırlı, ikame edilebilir bir katkı sağlayıcı, yalnızca A/B bağımlılık zincirinde yer aldığı için gözetici olmaz.
