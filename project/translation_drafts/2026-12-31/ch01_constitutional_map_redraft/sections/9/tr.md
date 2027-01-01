<!-- locale: tr -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: b77a1e95e2b9d51f294d7f0855a4b223dcd374b3239702db73eee9f868fcbbb2 -->
<!-- source-title: 9. Process Ownership and Outputs -->
<!-- source-anchor: #9-process-ownership-and-outputs -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

### 9. Süreç Sorumlulukları ve Çıktıları

*Yalın dille: süreç haritası ve [zincirin tamamının nasıl bir araya geldiği](#82-how-the-full-chain-fits-together) zinciri gösterir; bu kısım her aşamanın sorumlusunu ve çıktısını adlandırır, böylece hiçbir aşama bir başkasının işini sessizce devralamaz.*

Aşağıdaki her adım, bölümün sorumlu olduğu konuları ve ürettiklerini belirtir ve [§8.2 Zincirin Tamamı Nasıl Bir Araya Gelir](#82-how-the-full-chain-fits-together) kısmında adı geçen sorumlulara ilişkin ayrıntıları tamamlar.

**[Alt bölüm 8-B — Sistem uyum sertifikasyonu](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation)**

- **Sorumlu olduğu konular:** Esaslı etkisi olan sistemlerin anayasal uyumunu korumasını sağlar.
  - Duyarlı varlıkları esaslı biçimde etkileyen bir sistem sertifikalandırılmadan veya geniş ölçekte ona dayanılmadan önce, forum denetimi altında kanıt toplanmak ve incelenmek zorundadır.
  - İnceleme şunları kapsamak zorundadır:
    - sistemin yaşamı sürdürmenin temel gereklerine saygı gösterip göstermediği;
    - **Madde V** (*Kaynak Tahsisi, Bağımlılıklar ve Ekosistem Finansmanı*) uyarınca kaynak tahsisi ve bağımlılıkların sorumlu yönetimi — ortak altyapıya dayanmanın esaslı biçimde söz konusu olduğu durumlarda [Orantılı Sistemler Arası Destek](z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s33-proportionate-cross-system-support) dahil;
    - güvenlik;
    - katılım; ve
    - diğer anayasal tabanlar.
  - İtiraz etmeye yetkili duyarlı varlıklar sonuca itiraz edebilmek zorundadır.
  - Yüksek riskli sistemler düzenli bir takvime göre yeniden sertifikalandırılmak zorundadır. Sertifikasyon hiçbir zaman kalıcı değildir.
- **Ürettikleri:** Her sistem değerlendirme turu için bir **Sistem Sertifikasyon Kaydı** — sistemin belirtilen kapsamı ve kayıt dönemi içindeki uyumuna ilişkin, sınırları belli ve itiraz edilebilir bir bulgu.

**[Alt bölüm 9-B — Kurumsal uyum sertifikasyonu](subcore_09.020_institutional_alignment_certification_evaluation.md#subcore-9-b-institutional-alignment-certification--evaluation)**

- **Sorumlu olduğu konular:** Esaslı etkisi olan kurumların, Bölüm 8'deki (*Sistem Uyum Sertifikasyonu*) altı aşamanın aynısı yoluyla ve aynı kısım numaraları altında anayasal uyumunu korumasını sağlar.
  - Bölüm 9 değerlendirmeden sorumludur (Aşama I ve II).
  - [Alt bölüm 9-D Kurumsal Uyum Sertifikasyonu — Forum Süreci ve Sonuçları](subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#subcore-9-d-institutional-alignment-certification--forum-process-and-outcomes), forum süreci ve sonuçlarından sorumludur (Aşama III ve IV).
  - [Alt bölüm 9-F Kurumsal Uyum Sertifikasyonu — Kayıtlar, Yeniden Sertifikasyon, İtiraz ve Statü](subcore_09.060_institutional_alignment_certification_records_recertification.md#subcore-9-f-institutional-alignment-certification--records-recertification-challenge-and-standing), Kurumsal Sertifikasyon Kaydından ve işleyişten sorumludur (Aşama V ve VI).
  - Bir kurum yalnızca kendisinin denetiminde olan konularda denetlenir: Kurum Tüzüğüne bağlı kalıp kalmadığı, yetkisinin hesabını kimin verdiği, neyi ödüllendirdiği ve üzerindeki bağımsız denetimlerin kullanılabilir olup olmadığı.
  - Her sistemin sertifikasyonuna dayanır ve onu yeniden yapmaz.
- **Ürettikleri:** Her kurum değerlendirme turu için bir **Kurumsal Sertifikasyon Kaydı** — kurumun belirtilen kapsamı ve kayıt dönemi içindeki uyumuna ilişkin, sınırları belli ve itiraz edilebilir bir bulgu. Bölüm 9 (*Kurumsal Uyum Sertifikasyonu*), sistem değerlendirmesini yeniden yürütmeden forum sürecini yeniden kullanır; kurumsal sertifikasyon bir kurumu oluşturmak veya işletmek için bir lisans ya da engelleyici koşul değildir.

**[Alt bölüm 10-B — Statü Kayıtları](subcore_10.020_standing_assessment.md#subcore-10-b-standing-records--question-1-what-happened)**

- **Sorumlu olduğu konular:** Davranış anayasal açıdan önem taşıdığında söylentiler ve itibar yeterli değildir — doğrulanmış olgular **Statü Kayıtlarına** girer. **Katkı** (Gelişime yönelik yardım) ve **ihlal** (hesap verebilirlik eksiklikleri ve zarar) **ayrı Statü Kayıtlarında** kaydedilir: doğrulanmış yardım doğrulanmış zararı silmez ve ikisi hiçbir zaman tek bir net puanda birleştirilmez.
- **Ürettikleri:** Yalnızca **doğrulanmış girdilere** ve forum denetiminden geçmiş bulgulara dayanan, Katkı ve İhlal hatlarında sınırları belli **Statü Kayıtları**; gayriresmî puanlama ve uyuşmazlık anlatıları doğrulanmış bir Statü Kaydının yerini tutamaz.

**[Alt bölüm 10-D — Statü ölçümü](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it)**

- **Sorumlu olduğu konular:** Doğrulanmış olguların ne kadar iyi veya ne kadar kötü olduğunu ölçer. Katkı ve ihlal, her biri aynı birleşik ölçekle, **ayrı eksenlerde** ölçülür ve hiçbir zaman tek bir net puanda birleştirilmez.
- **Ürettikleri:** Her Statü Kaydı için Katkı Ekseni veya İhlal Ekseni üzerinde sınıflandırılmış bir ölçüm — bir nitelik, bir büyüklük ve ölçekte bir konum.

**[Alt bölüm 10-F — Statü entegrasyonu ve etkileri](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows)**

- **Sorumlu olduğu konular:** Doğrulanmış sınıflandırmaları, [**esaslı menfaate**](core_00.000_preamble.md#material-stake) göre ölçeklenmiş olarak, ayrı hatlarda gerçek dünyadaki **statü etkilerine** dönüştürür. Katkı ve ihlali hiçbir zaman tek bir net puanda birleştirmez ve katılımın, gözetimin, hesap verebilirliğin veya zamanındalığın içini hiçbir zaman boşaltmaz.
  - **Katkı hattı:** Doğrulanmış olumlu bir sınıflandırma, şunlar dahil uygulamada karşılığı olan kazanımlar üretmek zorundadır:
    - yetkinlik yayımlanmış yetkinlik eşiğine göre kanıtlandığında ve uygulanacak hiçbir [statü kilidi](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) engelleyici koşula bağlı yolu kapatmadığında, güven bakımından hassas rolleri, devredilmiş yetkiyi, gözetim görevlerine uygunluğu ve sonuçları giderek ağırlaşan sorumlu yönetim görevlerini açabilecek [**yetkinlik izinleri**](core_11.000_contribution_consequences.md#32-competency-bars-and-clearances)
    - [Bölüm 2 Değerler ve İlkeler](core_02.000_values_principles.md#32-recognition-reinforcement-and-aspiration) kısmının gerektirdiği gibi, hukuka uygun sorumlu yönetim ve iş birliği için orantılı takdir ve **maddi ödüller**; ve
    - boş övgü değil, gerçek, kanıta dayalı ve itiraza açık faydalar.
  - **İhlal hattı:** Doğrulanmış bir ihlal bulgusu, şunlar dahil uygulamada sonuçlar doğurmak zorundadır:
    - **statü kilitleri**, rol sınırlamaları, iyileştirme kararları, [zarar görenler için telafi](core_12.000_violation_consequences.md#31-remedy-and-correction), ek tanımlayıcılar ve yaptırım bağlantı noktaları
    - doğrulananın ağırlığıyla orantılı kısıtlamalar;
    - çözülmemiş ihlallerin güncel mesele olarak ele alınması;
    - gerçek bir onarım ortaya koyanlar için statüyü eski hâline getirmeye yönelik orantılı yollar; ve
    - ihlal tarafındaki bir statü kilidinin, katkı tarafındaki bir yetkinlik izniyle kaldırılmaması.
- **Ürettikleri:** Katkı ve İhlal hatlarında ayrı, ölçeklenmiş statü etkileri — bir yanda yetkinlik izinleri ve maddi ödüller; diğer yanda statü kilitleri, düzeltme ve telafi — hiçbiri tek bir puanda birleştirilmez.

**[Bölüm 14 — Anayasa Karşıtı Görevi Kötüye Kullanma Tespiti](core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation)**

- **Sorumlu olduğu konular:** Yalnızca en ciddi doğrulanmış ihlalleri — anayasal yükümlülükleri geniş ölçekte ele geçirmiş veya içini boşaltmış olabilecek davranışları — ele alır. Bölüm 10 (*Statü Değerlendirmesi*) en yüksek etkili bir ihlal bulgusunu zaten ölçmüşse ve anayasa karşıtı görevi kötüye kullanma esaslı biçimde ileri sürülüyorsa, bu bölüm tespit incelemesini, olağan Bölüm 10 (*Statü Değerlendirmesi*) statü etkilerine paralel bir geçiş hattı olarak yürütür.
- **Ürettikleri:** Mevcut en yüksek etkili bulgu için nihai bir ACMD — veya ret — ancak yalnızca gerekli ölçütler ve adil usul güvenceleri karşılandıktan sonra. Zararın ne kadar ciddi olduğunu yine Bölüm 10 (*Statü Değerlendirmesi*) ölçer. Nihai bir ACMD, **Anayasa Karşıtı Güven Kilidini** tetikler. Diğer tek tetikleyici, kamuya açık bir kura çekimine bilerek müdahale edildiğine ilişkin doğrulanmış bir ihlal bulgusudur.

**[Bölüm 15 — Standartlar, Yönlendirme ve Forum Davaları](core_15.000_forum.md#chapter-fifteen-standards-routing-and-forum-cases)**

- **Sorumlu olduğu konular:** Uyuşmazlıkların ve sertifikasyon meselelerinin fiilen nasıl ilerlediğini denetler.
  - yayımlanmış Paydaşların Sisteme Katılımı itiraz yolundan forum yönlendirmesine uzanan [Uyuşmazlık sıralaması](core_15.000_forum.md#dispute-sequencing);
  - her meseleyi hangi forum ailesinin ele aldığı ve bir davanın olağan olarak nerede başladığı;
  - forum davalarının nasıl açıldığı ve tutulduğu;
  - meselelerin nasıl aktarıldığı veya birleştirildiği; ve
  - kendi kendini yargılamayı önleyen kuralların, ele geçirilmiş forumların tek nihai merci olmasını nasıl engellediği.
- **Ürettikleri:** Statü Kayıtlarını açabilen veya güncelleyebilen **statü bulguları** ile telafiye ve [zamanında çözüme](z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s123-timely-resolution) hukuka uygun yönlendirme. Forumlar süreç zincirini denetler; Bölüm 10'un (*Statü Değerlendirmesi*) statü ölçümünün yerini almazlar.

**[Bölüm 16 — Forum aileleri, üst mercie taşıma, zamanında çözüm ve destek](core_16.000_forum_families_escalation_timeliness_support.md#chapter-sixteen-forum-families-escalation-timely-resolution-and-support)**

- **Sorumlu olduğu konular:** Forumların kimler olduğu ve bir mesele bir foruma ulaştıktan sonra nasıl ilerlemeye devam ettiği.
  - forum aileleri ve ortak standartları;
  - üst mercie taşıma ve karara bağlanmak üzere sorulan sorular;
  - adı belirtilen bir duyarlı varlığın yoluna ilişkin dar kapsamlı bir [Geçici Durdurma](z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s113-interim-hold) dahil, geçici korumanın nasıl yönlendirildiği, incelendiği ve bulgulardan ve statü kilitlerinden nasıl ayrı tutulduğu;
  - **Madde XXX-C** (*Zamanında Çözüm ve Gecikmeye Karşı Taban*) kapsamındaki sürelerin, meselelerin telafinin artık bir anlamı kalmayana kadar çözümsüz kalmasını nasıl önlediği; ve
  - inceleme öncesinde, sırasında ve sonrasında kanıtın ve sürece katılan duyarlı varlıkların nasıl desteklendiği.
- **Ürettikleri:** Her mesele sınıfını dinleyebilecek forum aileleri ve telafiyi anlamlı kılan süre içinde çözüm.

**[Bölüm 18 — Yaptırım](core_18.000_enforcement.md#chapter-eighteen-enforcement)**

- **Sorumlu olduğu konular:** Statü süreç zincirinden, bir forumdan veya bir sertifikasyon sürecinden çıkan bir [bağlayıcı karar](z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s14-binding-order) kim tarafından, ne kadar süre içinde yerine getirilir ve ondan kaçılmasını, onun geciktirilmesini veya sessizce rafa kaldırılmasını ne engeller.
- **Ürettikleri:** Uygulamada yerine getirilen bağlayıcı kararlar. Yeni bir sonuç türü eklemez; [Bölüm 10 — Statü Değerlendirmesi](core_10.000_standing_assessment.md#chapter-ten-standing-assessment) ile [Bölüm 16 — Forum Aileleri, Üst Mercie Taşıma, Zamanında Çözüm ve Destek](core_16.000_forum_families_escalation_timeliness_support.md#chapter-sixteen-forum-families-escalation-timely-resolution-and-support) arasında belirlenen sonuçların nasıl yerine getirileceğini düzenler.

**[Alt bölüm 18-A — Özel Yaptırım](subcore_18.010_special_enforcement.md#subcore-18-a-special-enforcement)**

- **Sorumlu olduğu konular:** Bağlayıcı bir kararın yerine getirilmesi paranın veya mal varlığının dondurulması ya da bunlara el konulması anlamına geldiğinde, güç kullanıldığında veya kullanılabileceğinde ve yaptırım aynı biçimde başarısız olmayı sürdürdüğünde uygulanan ek güvenceler.
- **Ürettikleri:** Bağlayıcı kararı mümkün olan en az kalıcı zararla yerine getiren bir yaptırım ve yaptırım başarısızlığının tekrarlanmak yerine bulunup giderilen kök nedenleri.
