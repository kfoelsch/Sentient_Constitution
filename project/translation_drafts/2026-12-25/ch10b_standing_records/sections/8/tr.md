<!-- locale: tr -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 60c7491a897a97b7bfdc274b8c25e086ab5ccb7522ce3afd34dadf53b21feae5 -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. Statü Kaydının İşlenmesi

<details>
<summary><strong><span style="color: #2563eb;">İzlenebilirlik</span></strong></summary>

- Önceki bağlantılar:
  - **Bu dosya:**
    - [§7](#7-record-custody-and-opening-authority) (*her koltuğu kimin tuttuğu ve kimin dışlandığı*);
    - [§4.2](#42-silence-is-the-default) (*doğrulanmış tetikleyici; özneye bildirim*);
    - [§6.1](#61-minimum-record-contents) (*asgari içerik; inceleme durumu*);
    - [§6.4](#64-versioning) (*sürümlendirme*);
  - **Kanıt:**
    - [Kanıtların Korunması](definitions/transparency_and_audit.md#defo13-evidence-preservation) (*kanıtın muhafaza zinciri*).
- Dörtlü bileşenleri: **hesap verebilirlik** (her girişten adlandırılmış kişi sorumludur); **gözetim** (kimse kendi iddiasını doğrulamaz). Başlıca amaçlar: **Serpilme** ve **Süreklilik**.
- Birlikte okuyun:
  - **Kanıt ve iyi niyet:**
    - [Alt öz 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*doğrulama koltuğunun kayda geçiren ve taraf beyanlarına uyguladığı kanıt standardı*);
    - [İyi niyet](definitions/truth_and_publication.md#defa-i4-good-faith) (*doğruluk değil samimiyet karinesi*);
  - **İtiraz:**
    - [İtiraz Edilebilirlik](definitions/accountability_and_redress.md#defa-s17-contestability) and
    - [Madde XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*Kayıt itirazı başvurudan önce kaydedilip yönlendirilir*);
    - [Bölüm On Altı §5](core_16.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (16.000 §5) (*foruma ulaşan Kayıt itirazları*);
  - **Süre ve kopyalar:**
    - [Bölüm On Yedi §5](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (17.000 §5) (*muhafazanın uzatamayacağı kademe süreleri*) and
    - [Madde XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*Interoperability, Portability, and Exit Integrity*) (*duyarlının kendi Kayıtları kopyasının çıkarabilecekleri*);
    - [Madde XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*Zamanında Çözüm ve Gecikme Karşıtı Taban*); and
    - [Alt öz 17-D §4 Saklama Sınıfları ve Fiziksel Yedek](subcore_17.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*Temel Kayıtlar ve fiziksel yedeklerinin tutulduğu yerler*).
- Sonraki bağlantılar: [Alt öz 10-D §3 Soru 2 yalnız §7 ve bu bölümde girilen Kayıtları ölçer](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Alt öz 10-F Statü Bütünleştirmesi](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Soru 3 etkileri atıflı kayda izlenir*).

</details>

<br>

*Kısaca, muhafaza belirlenince Statü Kaydını beş kural yönetir. Önceki kayda geçirenin sözü tartılan kanıttır, karar değildir ([§8.1 Kayda Geçirenin Beyanları Girdidir](#81-recorder-statements-are-inputs)). Her değişiklik yapanı, yetkiyi ve isteyeni belirtir ([§8.2 Atıflı Giriş](#82-attributed-entry)). İtiraz geldiği gün kaydedilip yönlendirilir ([§8.3 Statü Kaydında Alınan İtiraz](#83-challenge-received-on-the-standing-record)). Muhafaza sorusu bekleme nedeni değildir, muhafaza sahiplik değildir ([§8.4 Muhafaza Gecikme veya Mülkiyet Değildir](#84-custody-is-not-delay-and-custody-is-not-ownership)). En yüksek koltuklardaki kayıtların çeşitli bölgelerde fiziksel yedekleri bulunur ve her duyarlı kendi kayıtlarının onaylı fiziksel kopyasını maliyetine isteyebilir ([§8.5 Fiziksel Yedek ve Onaylı Kopyalar](#85-physical-backup-and-certified-copies)).*

