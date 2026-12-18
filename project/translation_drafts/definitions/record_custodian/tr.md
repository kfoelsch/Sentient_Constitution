# Def.A-S3.6 · Kayıt Emanetçisi

Yapay zekâ destekli çeviri, incelenmemiştir. İngilizce kaynak: `definitions/governance_architecture.md`, SHA-256 `78f73d7ee05bc71cacdc70b544bc29c433ddf04c353ee06225b3dff6ac5d7ad1`. Fark olması hâlinde İngilizce metin geçerlidir.

<details>
<summary><strong>İz</strong></summary>

- Bağlantılı hükümler:
  - [Alt Çekirdek 10-B §7 Kayıt Emaneti ve Açma Yetkisi](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority) (S10-B §7);
  - [Beşinci Bölüm §6 Şart Rol Haritası ve Daimi Kayıt Emaneti](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
  - **CI-6.205 §6** (*Sistem ve Kurum Şartı İçerikleri, İncelemesi ve Kuruluş Şablonu*); ve
  - [Alt Çekirdek 10-B §9.4 Yedek Kayıt Emanetçisi](../subcore_10.020_standing_assessment.md#94-backup-record-custodian).
- Küme bileşeni: [Yönetişim Mimarisi, Ademimerkezileşme ve Yoğunlaşma](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- Şunlarla birlikte okuyun:
  - [Kayıt Koltuğu](governance_architecture.md#defa-s37-record-seat),
  - [Kayıt Açma Yetkisi](governance_architecture.md#defa-s38-record-opening-authority),
  - [Daimi Kayıt](standing.md#defa312-standing-record),
  - [İtiraz Koltuğu](governance_architecture.md#defa-s31-contest-seat),
  - [Maddi Kontrol Hattı](governance_architecture.md#defa-s48-material-control-line),
  - [Şart Rol Haritası](systems_institutions_charters.md#defc-s92-charter-role-map) ve
  - [Delillerin Korunması](transparency_and_audit.md#defo13-evidence-preservation).
- Katman: [Önsöz §3.2](../core_00.000_preamble.md#32-governance-layers) uyarınca hem **Anayasal Sözleşme Katmanı (CCL)** hem de **Paydaş Sistemi Katılımı (SSP)** içinde uygulanır.
</details>

*Basitçe: Kayıt Emanetçisi, bir yetkili izin verdikten sonra Daimi Kaydı kayda geçiren, saklayan ve değiştiren organdır. Doğrulanmış olanı korur; doğrulamayı kendisi yapmaz ve itirazı dinlemez. Resmî kaydın konusu, bir talep sahibi, itiraz eden veya bunları kontrol eden ya da bunların kontrolündeki biri emanetçi olamaz.*

- **Nedir**
  - **Kapsam içinde:**
    - **Kapsar:** Bir [Daimi Kayıt](standing.md#defa312-standing-record) için [Kayıt Koltuğunu](governance_architecture.md#defa-s37-record-seat) tutan organ: izin verilen her sürümü kayda geçirir ve saklar, sürümlemeyi denetler, itiraz yolunu yayımlar ve resmî kaydın sürekliliğinden hesap verir. Bir [Şart Rol Haritası](systems_institutions_charters.md#defc-s92-charter-role-map) ile atanabilir, tek bir resmî kayıt için yedek tutucu olabilir veya Yedek Kayıt Emanetçisi ([Alt Çekirdek 10-B §9.4](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)) olabilir.
    - **Kural:** Daimi Kayıt için Kayıt Koltuğundan sorumlu organı atayın.
    - **Savunma değildir:** Bir kopyayı tutmak veya sicil görevlisi olmak tek başına Kayıt Koltuğunu sağlamaz.
  - **Kapsam dışında:** Doğrulayan ve izin veren [Kayıt Açma Yetkilisi](governance_architecture.md#defa-s38-record-opening-authority); İtiraz Koltuğu; dosyalama ve alındı belgesi verme işi yapan sicil görevlisi; resmî kayıt üzerinde yetkisi olmadan tesadüfen depolama veya kopya tutma.
<a id="record-custodian-a"></a>
- **Ölçme ve değerlendirme**
  - **Birincil ölçüt:** Her Daimi Kaydın, adı belirlenmiş ve kaydın konusu, talep sahipleri ve itiraz edenlerden bağımsız bir organ tarafından tutulup tutulmadığını ve tam denetim izinin bulunup bulunmadığını sınamak için [Hesap Verebilirlik Ölçüm Ailesi](apex_accountability_leg.md#measuring-accountability) ile [Gözetim Ölçüm Ailesi](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) birlikte kullanılır.

    **Birincil değerlendirme:** Her resmî kaydı ve sürümünü kimin tuttuğunu belirleyin. Emanetçinin görevine başlamadan önce adının belirlenip belirlenmediğini; kaydın konusu, talep sahibi ve itiraz edenin [Maddi Kontrol Hattı](governance_architecture.md#defa-s48-material-control-line) dışında olup olmadığını; aynı resmî kayıt için yetkili makam olup olmadığını; sürüm geçmişini ve yayımlanmış itiraz yolunu tutup tutmadığını denetleyin.
  - **İkincil ölçüt:** [Delillerin Korunması](transparency_and_audit.md#defo13-evidence-preservation), [Atıf Bütünlüğü](accountability_and_redress.md#defa-s13-attribution-integrity), [Denetlenebilirlik](transparency_and_audit.md#defo11-auditability) ve [İtiraz Edilebilirlik](accountability_and_redress.md#defa-s16-contestability) — bütünlük, yeniden kurma ve düzeltme için eş ölçütlerdir.

    **İkincil değerlendirme:** Bir itirazın alınır alınmaz kaydedilip kaydedilmediğini; çıkar çatışması veya boşluk doğduğunda emanetin tüm iziyle devredilip devredilmediğini; emanetçinin hiçbir etki uygulamadığını ve hiçbir yolu saklamadığını sınayın.
<a id="record-custodian-c"></a>
- **Sağlanması gerekenler**
  - **Birincil başarısızlık:** Aşağıdakilerden herhangi biri gerçekleşir:
    - Emanetçi kaydın konusu, talep sahibi, itiraz eden veya bunların Maddi Kontrol Hattı içindedir.
    - Aynı resmî kaydı doğrular veya itirazını dinler.
    - Herhangi bir yetkilinin izin vermediği bir sürümü kayda geçirir.
  - **İkincil başarısızlık:** Emanette kesinti olur; itiraz alınır alınmaz kaydedilmez; devir sırasında denetim izi kaybolur; emanetçi kayda geçirmeyi kaydın konusunun işbirliğine bağlar; ya da Şartlı Taraf, kendi denetlediği bir kanal üzerinden yedek emanetçiyi seçer, atar veya finanse eder.
