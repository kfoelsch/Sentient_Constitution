<!-- locale: tr -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. Eylem Kayıtları ve Atfedilebilir Devirler

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">İzleme</span></strong></summary>

- Önceki dayanaklar:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [Maddi Açıdan Bağlayıcı Eylem Kaydı](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [Atfedilebilir Eylem](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [Atıf Bütünlüğü](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [Kayıt Bütünlüğü](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- Sonraki uygulamalar: [CS-19.305 §10 incelenebilir atfedilebilir eylem](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — ortak koltuk kuralları](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*makineyle denetlenebilir temel biçim, sürece destek, ikinci tanım değil*).
- Birlikte okuyun: [§5 Yanlış Koltuğa Yönlendirme](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*Sade bir ifadeyle: maddi açıdan bağlayıcı her eylemin; ne olduğunu, her koltuğu kimin tuttuğunu, hangi karara varıldığını ve itirazın nereye iletileceğini gösteren bir Eylem Kaydı vardır.*

Maddi açıdan bağlayıcı her eylemin tanımlanabilir bir [Maddi Açıdan Bağlayıcı Eylem Kaydı](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) (**Eylem Kaydı**) olmalıdır. Eylem Kaydı, uygulanabilir sürece özgü tek bir resmî kayıtta veya atfedilebilir, bütünlüğü koruyan bağlantılı resmî kayıtlar dizisinde yer alabilir. Mevcut resmî kayıt ya da bağlantılı kayıtlar dizisi gerekli tüm unsurları açıkça belirtiyor, bağlantıları ve sürüm geçmişini koruyor ve yetkilendirilmiş resmî kayıt yolu üzerinden erişilebilir kalıyorsa ayrı bir kopya belge gerekmez.

Eylem Kaydı en azından şunları belirtmelidir:

- kalıcı bir kayıt kimliği, güncel sürüm ve önemli oluşturma ve değişiklik zaman damgaları;
- eylem, maddi kapsamı, durumu ve dayandığı yetki;
- başlatan koltuk, görevli ve yetkisi;
- doğrulama veya yetkilendirme koltuğu, görevli, geçerli standart, tespit, önemli koşullar veya gerekçeler ve tespit zamanı;
- kayıt koltuğu, görevli, muhafaza yetkisi ve girilen sürüm;
- itiraz koltuğu veya yayımlanmış itiraz yolu ve güncel itiraz ya da düzeltme durumu;
- her yetki devri, çekilme, yedekleme, izin verilen birleştirme veya acil durum istisnası; ve
- eylemi yeniden kurmak için gerekli önemli kanıtlar ve kayıt bağlantıları, devirler, retler, koşullar, çözümlenmemiş itirazlar, süreler, yürürlükten kaldırılmış sürümler ve düzeltmeler.

Bir süreç, kendi iş türüne uygun ek veya daha katı alanlar gibi bu asgari düzeyin üzerinde gereklilikler koyabilir. Yukarıdaki maddelerden hiçbirini atlayamaz veya onlarla çelişemez; kaydı, eylemin artık yeniden oluşturulamayacağı bir biçimde tutamaz.

Hukuka uygun gizlilik, mahremiyet ve güvenlik kuralları, korunan materyali kimin görebileceğini ve bunun nasıl paylaşılacağını belirler. Yetkili bir inceleyenin eylemi denetlemek, ona itiraz etmek, düzeltmek veya giderim istemek için resmî kayda ihtiyaç duyduğu durumlarda bu kurallar resmî izi silmeyi ya da kullanılamaz hâle getirmeyi asla haklı çıkarmaz.

Kayıtlar kimin ne yaptığını gösterir; ancak eylemin geçerli olduğunu tek başına kanıtlamaz. Eylemi gerçekleştiren algılayan veya sistem tarafından oluşturulan günlük, imza, model izi, kontrol listesi ya da tasdik sınırlı bir işleve sahiptir:

- Bu malzemeler kanıt sağlayabilir veya Eylem Kaydına bağlanabilir.
- Bu malzemeler bağımsız inceleme ve kararın ya da resmî Eylem Kaydının yerini tutamaz.
