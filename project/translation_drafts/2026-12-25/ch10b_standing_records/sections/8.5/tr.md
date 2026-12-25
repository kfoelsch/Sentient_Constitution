<!-- locale: tr -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 8eb59e1783774c4b70a8f5a7cdc496dbf2e1fd040774a1563d1d7cc533414d08 -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 Fiziksel Yedek ve Onaylı Kopyalar

Kayıt ilk tutan sistemi aşar ve hakkında olduğu duyarlının onu tutabilmesinde çıkarı vardır.

- **Yüksek koltuklar Temel Kayıttır:** Katkı veya İhlal Ekseninde 5 ve üstü koltuktaki Kayıt ([Alt öz 10-D §6.1 Tablo 1 — Koltuk Görüntüleme Etiketleri](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) bir [Temel Kayıt](definitions/forums_and_routing.md#defa24-essential-record) olur.
  - **Ne zaman:** Muhafız, ilk atayan sürümden başlayarak 5 veya üstü koltuktaki her sürümün fiziksel yedeğini düzenler ([§6.4 Sürümleme](#64-versioning)). Sistem ayrı talep olmadan kural gereği yapar.
  - **Nerede:** Yedekler [Alt öz 17-D §4 Saklama Sınıfları ve Fiziksel Yedek](subcore_17.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) uyarınca Temel Kayıt yedeği olarak farklı bölgelerde en az üç ayrı yerde farklı muhafızlarca tutulur. Kayıt muhafızı veya onun ya da öznenin [Maddi Kontrol Hattı](definitions/governance_architecture.md#defa-s48-material-control-line) tutamaz ([§7.4 Kendi Kaydını Tutmama](#74-no-self-custody)).
  - **Değişmeyen:** Muhafız çalışma Kaydını [§7.3 Kayıt Muhafızı](#73-record-custodian) uyarınca tutmayı sürdürür. Yalnız yedek başka yerde tutulur.
- **Talep üzerine onaylı kopya:** Her duyarlı, herhangi bir koltuktaki kendisi hakkındaki her Kaydın onaylı fiziksel kopyasını muhafızdan isteyebilir.
  - **Kopya ve maliyeti:**
    - **Nedir:** Güncel sürümün kâğıt veya dayanıklı fiziksel ortamda sürüm, tarih ve özetiyle, muhafızca aslına uygunluğu onaylı kopyasıdır.
    - **Maliyet karşılığı:** Muhafız yalnız üretme, onaylama ve teslimin gerçek maliyetini alabilir. Maliyet talebi caydırmak, geciktirmek veya başka şeye bağlamak için kullanılamaz.
    - **Muafiyet:** Ödeyemediğini söyleyen duyarlı için maliyet kaldırılır. Beyan yeterlidir, maddi durum kanıtı, duruşma veya geri ödeme süresi yoktur. Kaydı tutan kuruluş maliyeti üstlenir ve duyarlıdan alamaz.
  - **Hız, içerik ve etki:**
    - **Süre:** Kopya talebi Sistem veya Kurum adımı değildir ve kendi süresini koymaz, varsayılan süre uygulanır ([Bölüm İki §15.6 Varsayılan Süre](core_02.040_stewardship_capacity_principles.md#156-default-window)). Muhafız C Düzeyi giriş hedefinde yanıtlar, muafiyeti kararlaştırır ve kopyayı başlatır, C dış sınırında gönderir ([Bölüm On Yedi §5 Zamanında Çözüm, Önemlilik Kademeleri ve Gecikme Karşıtı Disiplin](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Alt öz 17-B §3 Aşama Hedefleri ve Dış Sınırlar](subcore_17.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds)).
    - **Neyi çıkarabilir:** Diğer duyarlıların verileri ve kısıtlı bilgi [Madde XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*Birlikte İşlerlik, Taşınabilirlik ve Çıkış Bütünlüğü*) ve **CF-16.415 §10** (*Kısıtlı Bilgi Yetkisi*) uyarınca saklanır veya karartılır. Açıklamanın kendisi maddi risk yaratmıyorsa kopya nerede ve hangi temelde saklandığını belirtir.
    - **İtiraz değildir:** Kopya talebi itiraz değildir, hiçbir şeyi durdurmaz ve gerekçe istemez.
- **Ret kötüye kullanımdır:** Onaylı kopyayı reddeden, geciktiren veya fazla ücret alan muhafız [§8.4 Muhafaza Gecikme veya Mülkiyet Değildir](#84-custody-is-not-delay-and-custody-is-not-ownership) uyarınca muhafazayı kötüye kullanır.

**Devam.** Soru 2 ölçümü [Alt öz 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it) içinde, [Alt öz 10-D — bölüm 3 — Soru 2 — Ne kadar iyi veya kötüydü?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) ile sürer.

