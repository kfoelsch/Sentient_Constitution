<!-- locale: tr -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. Kayıt Muhafazası ve Açma Yetkisi

<details>
<summary><strong><span style="color: #2563eb;">İzlenebilirlik</span></strong></summary>

- Önceki kaynaklar:
  - **İlkeler:**
    - [Bölüm Altı §3 Dört Koltuk Anayasal Gereği](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*Kayda uygulanan ilke gereği burada daraltılamaz*);
    - [Bölüm İki §19.3 Çoğul Tespit ve İnceleme](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **Bu dosya:**
    - [§4.2](#42-silence-is-the-default) (*doğrulanmış tetikleyici; özneye bildirim*);
    - [§6.1](#61-minimum-record-contents) (*asgari içerik*);
    - [§6.4](#64-versioning) (*sürümleme*);
    - [§4.7](#47-forum-boundary) (*forumlar açabilir, güncelleyebilir, düzeltebilir veya bir yana koyabilir*);
  - **Tanımlar ve kanıt:**
    - [Alt öz 3-A ila 3-C](subcore_03.010_definition_structure.md) (*kayıt, doğrulama ve izlenebilirlik*);
    - [Kanıtların Korunması](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*kanıt muhafaza zinciri*).
- Dörtlü bileşenleri: **hesap verebilirlik** (her girdiden belirlenmiş aktör sorumludur); **gözetim** (kimse kendi iddiasını doğrulamaz). Amaçlar: **Gelişme** ve **Süreklilik**.
- Birlikte okuyun:
  - **Sistem ve Kurum Şartları:**
    - [*Sistem Şartı*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) ve
    - [*Kurum Şartı*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*Rol Haritası açma yetkilisini ve muhafızı belirten yayımlanmış kapsam belgeleri*);
    - [Bölüm Beş §6 Şart Rol Haritası ve Statü Kaydı Muhafazası](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*Şart İçeriği, İnceleme ve Oluşturma Şablonu*) — Kayıt muhafaza alanı.
  - **Koltuklar ve rol haritaları:**
    - [Alt öz 6-A — **Alt öz 6-A §3** *Koltuk Yerleşimi ve İşlevsel Ayrım*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*Rol Haritasında gerekli yerleşim; görev ayrımı*);
    - **CI-6.205 §2** (*İşlevsel Ayrım ve Kurumsal Koltuk Yerleşimi*);
    - **CI-6.205 §3** (*yetki zinciri ve yetki devri kontrolleri*);
    - [Alt öz 6-A §7 Koltuk Kataloğu — Süreç-Rol Türleri ve İşlemsel Sınırlar](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — dört kayıt koltuğu tür 1–4, yanlış koltuk kuralıyla.
  - **Soruşturma ve yedek:**
    - [Alt öz 6-A §9 Kendi Kendini Soruşturma Yok](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) ve
    - **CF-15.435 §9** (*Kayıtlar, Yönlendirmeler ve Yedek Yollar*) doğrulanmış bulgu aktarımı için;
    - [Alt öz 15-A — §6 Varsayılan İlk Yetki Sınırları](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*kendi kendini yargılamaya karşı yedek*);
  - **Koruyuculuk:**
    - [CS-19.305 §10 İncelenebilir Atfedilebilir Eylem](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*kimin yetkilendirdiği; günlük Statü Kaydı değildir*);
    - [Bölüm İki §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*durdur, reddet, belgele, yükselt*).
- Sonraki bağlantılar: [§8](#8-handling-a-standing-record) (*muhafaza belirlendikten sonra sahiplerin işi*); [Alt öz 10-D §3 Soru 2 yalnız bu bölüm ve §8 uyarınca girilen Kayıtları ölçer](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Alt öz 10-F Statü Bütünleştirmesi](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Soru 3 etkileri atfedilmiş kayda izlenir*).

</details>

<br>

*Basitçe bu bölüm [Bölüm Altı §3 Dört Koltuk Anayasal Gereği](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) içindeki dört koltuk kuralını Kayıtlara uygular. Değişiklik isteme, olguları doğrulama, Kaydı yazıp tutma ve itirazı dinleme ayrı işlerdir. Doğrulayan makam kaydı girmez veya itirazı dinlemez ([§7.1 Görevlerin Ayrılması](#71-separation-of-duties)). Sistem veya Kurum Şartı her koltuğu [Bölüm Beş §6 Şart Rol Haritası ve Statü Kaydı Muhafazası](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) içindeki Rol Haritasıyla adlandırır. Bölüm öznenin dışlanmasını ([§7.4 Kendi Kaydını Tutmama](#74-no-self-custody)), işletici ve paydaş ayrımını ([§7.5 Özneye Göre İki Statü Kaydı Türü](#75-two-kinds-of-standing-record-by-subject)), tek Kayıtta çatışan muhafızı ([§7.6 Tek Kayıtta Çatışan Muhafız](#76-conflicted-custodian-on-a-single-standing-record)), adlandırılmamış koltuğu ([§7.7 Sistem veya Kurum Şartı Bir Koltuğu Adlandırmadığında](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) veya uygulanabilir Şart yokluğunu ([§7.8 Sistem veya Kurum Şartı Kayda Ulaşmadığında Yedek](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)), küçük ve gayriresmî işi ([§7.9 Gayriresmî ve Küçük Kapsamlı Kayıtlar](#79-informal-and-small-scope-records)) ve koltuk sahiplerinin testlerini ([§7.10 Statü Kaydı Koltuğunu Kim Tutabilir](#710-who-may-hold-a-standing-record-seat)) açıklar. [§8 Statü Kaydının İşlenmesi](#8-handling-a-standing-record) muhafaza belirlendikten sonraki işi anlatır.*

