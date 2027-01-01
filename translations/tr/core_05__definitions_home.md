<a id="chapter-five-foundational-definitions"></a>
# BEŞİNCİ BÖLÜM: TEMEL TANIMLAR

<details>
<summary><strong><span style="color: #2563eb;">Corpus konumu (işlemsel değil): dosya yapısı ve okuma kuralları</span></strong></summary>


>
> Bu dosya, [İngilizce Beşinci Bölüm, A Kısmı](../../core_05.000_definitions_home.md)nın bir **okur-dili pilotudur**. Algılayanlar Anayasasının bağlayıcı bir parçası **değildir**. İkinci bir anayasa **değildir**. Bir gönderim baskısı **değildir**. `SC-Corpus-2026.08.09`a **sabitlenmiştir**. Bu çeviri ile İngilizce asıl görünür biçimde ayrışırsa, numaralı [`core_05__definitions_home.md`](../../core_05.000_definitions_home.md) kazanır. Okuma sırası ve baskı üstverisi [README.md](../../README.md)de tutulur. Yöntem ve sözlük: [translations/tr/README.md](README.md).
>
> **Önceki (bu dil):** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)
>
> **Sonraki (bu dilde):** [core_05_apex_accountability_leg.md](definitions/subcore_03.apex_accountability_leg.md)
> **Okuma yayı:** kanonik ev → §1 bağımsız tanımlar → §2 bağımlı küme meta kuralları → A-Z dizini → pusula → ölçüm çapraz yürüyüşü.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (işlemsel değil): okuma sırası ve yalın dil notu</span></strong></summary>


>
> Yalın dil okuma notu: yüksek düzey değerler ve yön için **Birinci Bölümü**; tanım yapısı, bütünlük ve doğrulama mekaniği için **İkinci Bölümden Dördüncü Bölüme**; ve temel **haklar** tabanı için **Altıncı Bölümü** okuyun, sonra yorum, denetim ve hükme bağlamada terim kesinliği için bu bölüme dönün. (Diğer bölümler, **Onuncu Bölüm** *Kötü davranış* ve **Sekizinci Bölüm** *Güzergâh* dahil, kendi okuma yollarında uygulanır; Altıncı Bölüm Hak Tabanının ya da İkinci Bölümden Dördüncü Bölüme tanım mekaniğinin yerine geçmezler.)

</details>

<br>

*Yalın dille: bu bölüm sözlüktür. Her tanımlanmış terimin bir resmi evi vardır; sonraki bölümler o terimleri uygular, onları sessizce yeniden tanımlamaz.*

<a id="canonical-home-and-non-duplication-rule"></a>
### Kanonik ev ve çiftlememe kuralı
*Yalın dille: her tanımlanmış terimin bir resmi evi vardır. O ev, terimin ne anlama geldiğini kararlaştırır. Diğer dosyalar terimi uygulayabilir, ama onu sessizce yeniden tanımlayamaz.*

- Her anayasal tanım, tanım betimi ve kümelenmiş izlenebilirlik kavramının bu corpusta bir **kanonik evi** olmalıdır — terimin ne anlama geldiğini, ne kadar uzağa ulaştığını ve onu karşılamanın ne sayıldığını denetleyen resmi bir yer.
  - Hiçbir dahil edilmiş ya da uygulama metni, kanonik evi bu Anayasa ya da onun altında benimsenmiş corpus mimari haritası tarafından zaten atanmış bir terimin ikinci bir tanımını, rakip bir açıklamasını ya da daha dar bir yeniden ifadesini yaratamaz.
- Dahil edilmiş uygulama metni, bir kanonik terimi ancak o eve geri işaret ederek ve sonra atanmış kapsamı içinde katman-özgü ölçütler, usuller, sınıflamalar, denetimler ya da koşullar belirterek işe koyabilir.
  - Böyle bir metin yerel bir etiket ya da kısaltma kullanıyorsa, bunu açıkça söylemeli. O yerel ifade terimin yeni bir tanımı değildir. Terimin kanonik evi onu sonradan benimserse resmi tanım dili olur.
- Kanonik evin dışındaki bir ifade kanonik tanımı genişletiyor, daraltıyor, yerini alıyor ya da onunla rekabet ediyor gibi görünürse, kanonik tanım yönetir. O dış ifadeyi mümkünse uygulama ayrıntısı olarak okuyun. Okuyamazsanız, rakip ifade çatışma ölçüsünde uygulanmaz.

---

<a id="1-interdependent-definitions"></a>
<a id="1-independent-definitions"></a>

### 1. Bağımsız tanımlar

*Yalın dille: bağımsız tanımlar yeniden kullanılabilir yapı taşlarıdır. Bir küme onları birlikte karşılamayı istemedikçe kendi başlarına dururlar.*

Bağımsız tanımlar, birden çok tanım boyunca çağrılabilen yeniden kullanılabilir semantik yapı taşlarıdır. Paylaşılan ontolojik, ölçüm, değerlendirme ve uyum kurulumlarını tanımlarlar. Sistem davranışına, sonuçlara, değerlendirme kapsamına ya da uyum belirlemesine maddi olarak ilgili oldukları her yerde onları uygulayın.

Bağımsız ve Yarı-bağımsız tanımlar, bir bağımlı küme tanımı bunu açıkça istemedikçe diğer tanımlarla ortak karşılanma istemez ([kesit 2 — Bağımlı küme meta kuralları](#2-bağımlı-küme-meta-kuralları)). [§1.1 Çağrı, karşılama ve uyum](#11-çağrı-karşılama-ve-uyum), bir Bağımsız tanım çağrıldığında uygulanır.

<a id="11-invocation-satisfaction-and-compliance"></a>

#### 1.1 Çağrı, karşılama ve uyum
*Yalın dille: bir bağımsız tanım uygulandığında, tam olarak karşılanmalıdır — elverişli parçaları seçmek yoktur.*

Maddi olarak gereken herhangi bir Bağımsız tanımı çağırmamak ya da doğru uygulamamak, bağlı uyum belirlemesini geçersiz kılar. Sistem değerlendirmesinde çağrılan tüm Bağımsız tanımlar, Tanım izlenebilirliği haritalarında açıkça görünmelidir (Dördüncü Bölüm, kesit 2 — Tanım izlenebilirliği gereği). O haritalar Ontolojik (O), Ölçüm (M), Değerlendirme (A) ve Uyum (C) bileşenlerini içermelidir. İzlenebilirlik, çağrılan her Bağımsız tanımın tam işlevsel sistem koşulları altında gözlemlenebilir sistem davranışına ve uyum sonuçlarına nasıl katkıda bulunduğunu göstermelidir.

Bir Bağımsız tanım çağrıldığında, O, M, A ve C bileşenleri boyunca tam olarak karşılanmalıdır. O karşılama, Tanım yapısı gerekleriyle (İkinci Bölüm, §1 — Amaç ve rol) tutarlı olmalıdır. Kısmi karşılama ya da seçici uygulama uyumsuzluktur.

Bağımsız tanımlar yine de paylaşılan işlevsel sistem kapsamı, değerlendirme koşulları ve zamansal bağlam altında tüm uygulanabilir tanımlarla tutarlı biçimde uygulanmalıdır. Üçüncü Bölüm, kesitler 1 ve 2 — Tanım bütünlüğü ve kaçınma karşıtı kısıtlar; Gözlemlenebilir sistem davranışından uyumsuzluk — o tutarlılığı ister.

Seçici çağrı, maddi olarak ilgili tanımların atlanması ve uyum belirlemesini değiştiren, zayıflatan ya da atlatan uygulama kaçınmadır. Üçüncü Bölüm, kesitler 1 ve 2 — Tanım bütünlüğü ve kaçınma karşıtı kısıtlar; Gözlemlenebilir sistem davranışından uyumsuzluk — o davranışı yönetir.

Bağımsız tanımlar, gereken değerlendirme koşulları altında bütün-sistem değerlendirmesini engelleyecek biçimde uyumu parçalamamalı, yalıtamamalı ya da yeniden dağıtmamalıdır.

---


<a id="2-dependent-cluster-meta-rules"></a>
### 2. Bağımlı küme meta kuralları

*Yalın dille: küme üyeleri birlikte okunmalı ve karşılanmalıdır — hiçbir üye ortak gereklerin etrafından özerk bir kestirme değildir.*

Bir **bağımlı küme**, her kümenin belirttiği kapsam içinde birlikte karşılanması gereken bir tanım grubudur. [§2.1 Ortak çağrı ve karşılama](#21-ortak-çağrı-ve-karşılama) ve [§2.2 Özerk tanımların etkileşimi ve tam bağlam](#22-özerk-tanımların-etkileşimi-ve-tam-bağlam) her kümeye uygulanır. Bağımlı kümeler **Def.O1–Def.I1** anayasal bant dosyalarında yaşar — bkz. [Kümeler A-Z](#kümeler-a-z) ve [pusula](#beşinci-bölüm-pusulası-ve-tanım-haritası).

<a id="21-joint-invocation-and-satisfaction"></a>

#### 2.1 Ortak çağrı ve karşılama
Bir tanım — ya da bir tanımın herhangi bir parçası — bir bağımlı kümeye aitse, kendi başına uygulanamaz, karşılanamaz ya da yargılanamaz. Küme üyeleri tek bir gereğin parçaları olduğunda, hepsi karşılanmalıdır. Yalnızca bazılarını karşılamak uyum değildir.

Bu kuralın küme-yerel uygulamaları **Atlatma karşıtı** altında görünür (ikinci bir «ortak çağrı» başlığı değil). O maddeler küme-özgü bölünme karşıtı kuralı belirtir ve `See this section` ile bitebilir. `Under Joint invocation and satisfaction, …` ile yeniden açmamalıdırlar.

<a id="22-standalone-definitions-interaction-and-full-context"></a>

#### 2.2 Özerk tanımların etkileşimi ve tam bağlam
Bir tanıma Bağımsız ya da Yarı-bağımsız demek, küme üyeliğini atlamasına izin vermez. Bağımlı kümeler yine de gerçek-dünya sisteminin tam bağlamında birlikte karşılanmalıdır. Hiçbir parça, uyum sonucunu değiştirecek biçimde koparılamaz, yeniden sınıflanamaz ya da tek başına uygulanamaz.

---

<a id="chapter-five-alphabetical-directory"></a>
<a id="chapter-five-alphabetical-directory-non-operative"></a>

### Beşinci Bölüm alfabetik dizini (işlemsel değil)

*Yalın dille: bu, tanım adlarının aranabilir bir listesidir. İşaret eder; o adların ne anlama geldiğini değiştirmez.*

<details>
<summary><strong><span style="color: #2563eb;">Alfabetik dizin: tanımlar ve kümeler</span></strong></summary>


Bu dizin **Tanımlar A-Z** ve **Kümeler A-Z**yi ayrı listeler. Her görünür Beşinci Bölüm tanım etiketi bir kez, her numaralı küme başlığı bir kez görünür. Bağlantılar yalnızca gezinme için kararlı çıpalar kullanır; yönlendirme kuralları, işaretçi girdileri, alternatif evler ya da taslak tanımlar yaratmaz. Bağımlı kümeler için ortak-karşılama kuralları yukarıda [kesit 2 — Bağımlı küme meta kuralları](#2-bağımlı-küme-meta-kuralları) altında belirtilir.

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

#### Tanımlar A-Z
- [Soyut Katılık](../../z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#abstract-strictness)
- [Erişilebilirlik](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#accessibility)
- [Hesap verebilirlik](definitions/subcore_03.apex_accountability_leg.md#accountability)
- [Hükme bağlama ve uyuşmazlık çözümü](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#adjudication-and-dispute-resolution)
- [Karşıt, ölçeklenmiş ve sömürülen koşullar](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#adversarial-scaled-and-exploited-conditions)
- [Hayvanlara eziyet](../../core_05.035_band_accountability.md#animal-cruelty)
- [Hayvan yaşamı](../../core_05.055_band_participation.md#animal-life)
- [Ele geçirme karşıtı](../../core_05.040_band_continuity.md#anti-capture)
- [Anayasa karşıtı kötü davranış incelemesi](../../core_05.035_band_accountability.md#anti-constitutional-misconduct-review)
- [Yerinden edilme karşıtı taban](../../core_05.040_band_continuity.md#anti-displacement-floor)
- [Toplanma](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#assembly)
- [Atfedilebilir eylem](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#attributable-action)
- [Atıf bütünlüğü](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#attribution-integrity)
- [Denetlenebilirlik](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#auditability)
- [Yetki Yığını ve İç Hiyerarşi](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#authority-stack-and-internal-hierarchy)
- [Özerk zorlama aracı](../../core_05.035_band_accountability.md#autonomous-coercion-tool)
- [Özerk ölümcül sistem](../../core_05.035_band_accountability.md#autonomous-lethal-system)
- [Önlenebilir yük](../../core_05.040_band_continuity.md#avoidable-burden)
- [En iyi çıkar standardı](../../core_05.055_band_participation.md#best-interest-standard)
- [Bağlayıcı Paydaş Seçimi – Karar-Çözüm Gereksinimleri](../../core_05.055_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [Hayatta kalma tabanına erişim](../../core_05.040_band_continuity.md#bodily-maintenance-access)
- [Yük azaltma ödevi](../../core_05.040_band_continuity.md#burden-reduction-duty)
- [İşletme oluşturma](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#business-creation)
- [Yetenek gereği](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#capability-requirement)
- [Çözüm yollarının ele geçirilmesi](../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#capture-of-resolution-pathways)
- [Zincirleme arıza](../../core_05.040_band_continuity.md#cascading-failure)
- [Kapsam belgesi](../../core_03.000_definitions_home.md#continuity-band)
- [Sınıflamaya ölçeklenmiş yönetişim](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance)
- [Zorlama ve manipülasyon](../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#coercion-and-manipulation)
- [Kolektif hesap verebilirlik başarısızlığı](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#collective-accountability-failure)
- [Kolektif zarar sınırı](../../core_05.035_band_accountability.md#collective-harm-boundary)
- [Kolektif örgütlenme](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#collective-organization)
- [Savaşçı / Savaşçı Olmayan Ayrımı](../../core_05.035_band_accountability.md#combatant--non-combatant-distinction)
- [Yetkinlik eşiği](../../core_05.035_band_accountability.md#competency-bar)
- [Yetkinlik izni](../../core_05.035_band_accountability.md#competency-clearance)
- [Rıza](../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#consent)
- [Rıza, cinsel](../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#consent-sexual)
- [Anayasal Çarpışma](../../z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#constitutional-collision)
- [Anayasal Çarpışma Kaydı](../../z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#constitutional-collision-record)
- [Anayasal topluluk](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#constitutional-community)
- [Anayasal kısıt](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#constitutional-constraint)
- [Anayasal Sözleşme Katmanı](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#constitutional-contract-layer)
- [Anayasal verimlilik](../../core_05.040_band_continuity.md#constitutional-efficiency)
- [Anayasal acil durum ve olumsallık](../../core_05.040_band_continuity.md#constitutional-emergency-and-contingency)
- [Yarışma Koltuğu](../../core_05.035_band_accountability.md#contest-seat)
- [İtiraz edilebilirlik](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#contestability)
- [İhtilaflı algılayan yaşamı](../../core_05.055_band_participation.md#contested-sentient-life)
- [Koşullu talep](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#contingent-claim)
- [Süreklilik (Anayasal Amaç)](../../core_05.010_apex_continuity_aim.md#chapter-five-definitions-continuity-constitutional-aim)
- [Katkı niteliği](../../core_05.035_band_accountability.md#contribution-nature)
- [Corpus](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#corpus)
- [Yaratıcı eser atfı](../../core_05.040_band_continuity.md#creative-work-attribution)
- [Sistemler Arası Çıkarma](../../core_05.040_band_continuity.md#cross-system-extraction)
- [Zulüm](../../core_05.035_band_accountability.md#cruelty)
- [Merkezsizleşme](../../core_05.035_band_accountability.md#decentralization)
- [Bağımlılık](../../core_05.040_band_continuity.md#dependency)
- [Türetilmiş Bilgiler](../../z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#derived-information)
- [Türetilmiş algılayan](../../z_subcore_definitions/subcore_03.participation_development_family_care.md#derived-sentient)
- [Gelişen algılayan](../../core_05.055_band_participation.md#developing-sentient)
- [Onur ve eşit ahlaki konum](../../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#dignity-and-equal-moral-standing)
- [Dağıtılmış anlayış](../../core_05.040_band_continuity.md#distributed-understanding)
- [Belgelenmiş Meşruiyet Mekanizması](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#documented-legitimacy-mechanism)
- [Usul güvencesi](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#due-process)
- [Direnme Görevi](../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#duty-to-resist)
- [Ekolojik ayak izi](../../core_05.040_band_continuity.md#ecological-footprint)
- [Ekolojik bütünlük](../../core_05.040_band_continuity.md#ecological-integrity)
- [Ekolojik toparlanma kapasitesi](../../core_05.040_band_continuity.md#ecological-recovery-capacity)
- [Eğitimsel eylem yetisi](../../core_05.055_band_participation.md#educational-agency)
- [Yükseltilmiş iletişimsel yaşam](../../core_05.055_band_participation.md#elevated-communicative-life)
- [Acil durum ve olumsallık](../../core_05.040_band_continuity.md#emergency-and-contingency-constitutional)
- [Acil durum ön-müzakere eylemi (bağlayıcı kolektif seçim)](../../core_05.040_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Çevresel önkoşullar](../../core_05.040_band_continuity.md#environmental-preconditions)
- [Epistemik bütünlük](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#epistemic-integrity)
- [Temel çevrenin metalaştırılmaması](../../z_subcore_definitions/subcore_03.continuity_living_conditions_and_belonging.md#essential-environment-non-commodification)
- [Değerlendirme tamamlama kısıtı](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#evaluation-completeness-constraint)
- [Olay-sözleşme piyasası](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#event-contract-market)
- [Kanıt koruma](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#evidence-preservation)
- [Varoluşsal risk](../../core_05.040_band_continuity.md#existential-risk)
- [İfade](../../core_05.055_band_participation.md#expression)
- [Adil tazminat](../../core_05.040_band_continuity.md#fair-compensation)
- [Aile ve bakım ilişkileri](../../z_subcore_definitions/subcore_03.participation_development_family_care.md#family-and-care-relationships)
- [Uygulanabilirlik](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#feasibility)
- [Gelişim](definitions/subcore_03.apex_flourishing_aim.md#flourishing-constitutional)
- [Mücbir sebep](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#force-majeure)
- [Öngörülebilirlik](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#foreseeability)
- [Forum dava kaydı](../../core_05.035_band_accountability.md#forum-case-record)
- [Forum ailesi, anayasal](../../core_05.035_band_accountability.md#forum-family-constitutional)
- [Forum ailesi, çevre](../../core_05.035_band_accountability.md#forum-family-environment)
- [Forum ailesi, kurumsal](../../core_05.035_band_accountability.md#forum-family-institutional)
- [Forum ailesi, bütünlük](../../core_05.035_band_accountability.md#forum-family-integrity)
- [Forum ailesi, algılayan](../../core_05.035_band_accountability.md#forum-family-sentient)
- [Forum ailesi, teknik](../../core_05.035_band_accountability.md#forum-family-technical)
- [Temel anayasal seçim](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#foundational-constitutional-choice)
- [Özgürlük (Sınırlı eylem yetisi)](../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#freedom-bounded-agency)
- [Tam Koruyucu Etki](../../z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#fullest-protective-effect)
- [Şans oyunu](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#game-of-chance)
- [Geçit](../../core_05.050_band_oversight.md#gate)
- [Kapı Kriterleri](../../core_05.050_band_oversight.md#gate-criteria)
- [Canlıya Geçiş](../../z_subcore_definitions/subcore_03.continuity_system_certification.md#go-live)
- [İyi niyet](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#good-faith)
- [Yönetişim](../../core_05.035_band_accountability.md#governance)
- [Kademeli yetkinlik](../../core_05.055_band_participation.md#graduated-capability)
- [Taciz ve zorbalık](../../core_05.035_band_accountability.md#harassment-and-bullying)
- [Sert İçerik](../../core_05.055_band_participation.md#hard-content)
- [Zarar](../../core_05.035_band_accountability.md#harm)
- [Zararın en aza indirilmesi (Ödün seçimi)](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#harm-minimization-tradeoff-selection)
- [Artırılmış İnceleme](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#heightened-scrutiny)
- [Yüksek-etki ve sistemik zarar yayımlama kısıtı](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#high-impact-and-systemic-harm-publication-constraint)
- [Kimlik verisi koruması](../../core_05.040_band_continuity.md#identity-data-protection)
- [Teşvik hizalaması](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#incentive-alignment)
- [Teşvik Uyumlaması – temel anayasal uyum](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#incentive-alignment--baseline-constitutional-alignment)
- [Teşvik Uyumlaması - koşullu talepler, şans oyunları ve etkinlik sözleşmesi pazarları](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [Teşvik Uyumlaması — stratejik, ölçekli ve çekişmeli değerlendirme](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [Teşvik hizalaması, vekil bütünlüğü ve koşullu tasfiye](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Yerli süreklilik](../../core_05.040_band_continuity.md#indigenous-continuity)
- [Bilgi-küresi](../../z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#info-sphere)
- [Koltuk Başlatılıyor](../../core_05.035_band_accountability.md#initiating-seat)
- [Yenilik ödülü ve kapatma karşıtı](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#innovation-reward-and-anti-enclosure)
- [İçeriden avantaj](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#insider-advantage)
- [Örnekleme rızası](../../z_subcore_definitions/subcore_03.participation_development_family_care.md#instantiation-consent)
- [Kurum](../../core_05.040_band_continuity.md#institution)
- [Kurumsal Gelişim](../../core_05.040_band_continuity.md#institutional-development)
- [İlgili Taraf](../../core_05.035_band_accountability.md#interested-party)
- [Kuşaklar arası sorumluluk](../../core_05.040_band_continuity.md#intergenerational-responsibility)
- [Geri döndürülemez yoksunluk ölçüsü](../../core_05.035_band_accountability.md#irreversible-deprivation-measure)
- [Geri döndürülemez zarar](../../core_05.035_band_accountability.md#irreversible-harm)
- [Yargı yetkisi](../../core_05.035_band_accountability.md#jurisdiction)
- [Dil, kültür ve miras](../../core_05.040_band_continuity.md#language-culture-and-heritage)
- [Boş zaman ve dinlenme](../../core_05.040_band_continuity.md#leisure-and-rest)
- [Yaşam süresi eşdeğer birimi (LEQU)](../../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#lifespan-equivalent-unit-lequ)
- [Suret ve belgesel tasvir arayüzü](../../core_05.040_band_continuity.md#likeness-and-documentary-depiction-interface)
- [Piyasa yoğunlaşma eşiği](../../core_05.035_band_accountability.md#market-concentration-threshold)
- [Piyasa yapısı](../../core_05.035_band_accountability.md#market-structure)
- [Maddi](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material)
- [Malzeme Kontrol Hattı](../../core_05.035_band_accountability.md#material-control-line)
- [Maddi bozulma](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-degradation)
- [Maddi etki](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact)
- [Maddi risk](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-risk)
- [Önemlilik](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality)
- [Maddilik bütünlüğü kısıtı](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-integrity-constraint)
- [Belirsizlik altında maddilik](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-under-uncertainty)
- [Maddi Bağlayıcı Kanun](../../core_05.035_band_accountability.md#materially-binding-act)
- [Maddi Bağlayıcı Kanun Kaydı](../../core_05.035_band_accountability.md#materially-binding-act-record)
- [Anlamlı eylem yetisi](../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#meaningful-agency)
- [Esas belirleme](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#merits-determination)
- [Yanlış Hizalanmış Ödül Düzeltmesi](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#misaligned-reward-correction)
- [Yanlış Hizalama Tespiti](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#misalignment-detection)
- [Hareket ve yer değiştirme](../../z_subcore_definitions/subcore_03.continuity_living_conditions_and_belonging.md#movement-and-relocation)
- [Doğal sistemler güzergâhı](../../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#natural-systems-standing)
- [Gereklilik](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#necessity)
- [İhmal](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#negligence)
- [Baypas Yok](../../z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#no-bypass)
- [Uyumsuzluk](../../z_subcore_definitions/subcore_03.integrative_interpretation_and_compliance.md#non-compliance)
- [Uyumsuzluk bulgu profili](../../core_05.035_band_accountability.md#non-compliance-finding-profile)
- [Dayatma yokluğu (işbirlikçi etkileşim)](../../z_subcore_definitions/subcore_03.participation_agency_consent_expression.md#non-imposition-cooperative-interaction)
- [Ayrılmama](../../z_subcore_definitions/subcore_03.participation_development_family_care.md#non-separation)
- [Vatansız olmama](../../z_subcore_definitions/subcore_03.continuity_living_conditions_and_belonging.md#non-statelessness)
- [Barınma sürekliliği](../../core_05.040_band_continuity.md#occupancy-continuity)
- [Açık Sistemler, Veriler ve Denetim](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#open-systems-data-and-auditing)
- [Açıklık Arzusu](../../core_05.040_band_continuity.md#openness-aspiration)
- [Sonuç-Çözüm Kaynağı](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#outcome-resolution-source)
- [Gözetim](definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional)
- [Üst-sistem ilişkisi](../../z_subcore_definitions/subcore_03.participation_development_family_care.md#parent-system-relationship)
- [Katılımcı güzergâhı](../../core_05.035_band_accountability.md#participant-standing)
- [Katılım](definitions/subcore_03.apex_participation_leg.md#participation-constitutional)
- [Kişilik](../../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#personhood)
- [Pilot Projesi](../../z_subcore_definitions/subcore_03.continuity_system_certification.md#pilot)
- [Basın ve gazetecilik etkinliği](../../z_subcore_definitions/subcore_03.continuity_privacy_and_information.md#press-and-journalistic-activity)
- [Birincil pay yönlendirme](../../core_05.035_band_accountability.md#primary-stakes-routing)
- [Mahremiyet (Bilgisel)](../../core_05.040_band_continuity.md#privacy-informational)
- [Usul adilliği](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#procedural-fairness)
- [Süreç](../../core_05.040_band_continuity.md#process)
- [Üretken kapasite](../../core_05.040_band_continuity.md#productive-capacity)
- [Orantılılık](../../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality)
- [Orantılı sistemler arası katkı](../../core_05.040_band_continuity.md#proportionate-cross-system-support)
- [Korunan özellik vekillemesi ve orantısız etki](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#protected-characteristic-proxying-and-disparate-impact)
- [Korunan özellikler](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#protected-characteristics)
- [Korunan veri ve iç-durum yayımlama kısıtı](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#protected-data-and-internal-state-publication-constraint)
- [Korunan iç-durum sınırı](../../core_05.040_band_continuity.md#protected-internal-state-boundary)
- [Korumalı Yakın Sinyal Geçitleme ve**Article VII-E** (*Yetişkinlerin rızasına dayalı ticari cinsel hizmetler ve cinsel sömürü*)Durum Atlatma](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [Korumalı bildirim (İhbar)](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#protected-reporting-whistleblowing)
- [Korumalı bildirime misilleme ve erişim müdahalesi](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#protected-reporting-retaliation-and-access-interference)
- [Vekil sapması](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#proxy-divergence)
- [Psikolojik zarar](../../core_05.035_band_accountability.md#psychological-harm)
- [Kamusal gözetim taban açıklaması](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#public-oversight-baseline-disclosure)
- [Yayımlama doğruluğu ve pervasızlık tabanı](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#publication-truthfulness-and-recklessness-floor)
- [Makul öngörülebilir](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#reasonably-foreseeable)
- [Kayıt Koltuğu](../../core_05.035_band_accountability.md#record-seat)
- [Onarım ve giderme](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#redress-and-remediation)
- [Uyumsuzluktan sığınak](../../z_subcore_definitions/subcore_03.continuity_living_conditions_and_belonging.md#refuge-from-non-compliance)
- [Çare sistemi](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#remedy-system)
- [Üreme özerkliği](../../z_subcore_definitions/subcore_03.participation_development_family_care.md#reproductive-autonomy)
- [Artık risk / yanlış hizalanma](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#residual-risk--misalignment)
- [Onarıcı adalet](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#restorative-justice)
- [Geri döndürülebilirlik](../../core_05.040_band_continuity.md#reversibility)
- [İnceleme ve düzeltme ödevi](../../core_05.040_band_continuity.md#review-and-correction-duty)
- [Risk](../../core_05.040_band_continuity.md#risk)
- [Risk açıklaması](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#risk-disclosure)
- [Risk değerlendirmesi](../../core_05.040_band_continuity.md#risk-evaluation)
- [Güvenli koşullar](../../core_05.040_band_continuity.md#safe-conditions)
- [Güvenlik (Anayasal Kısıtlama)](../../core_05.040_band_continuity.md#safety-constitutional-constraint)
- [Güvenlik-duyarlı açıklama dengesi](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#security-sensitive-disclosure-balance)
- [Kendi kaderini tayin](../../core_05.055_band_participation.md#self-determination)
- [Kendini onarma](../../core_05.040_band_continuity.md#self-healing)
- [Algılama dışlamama](../../core_05.055_band_participation.md#sentience-non-exclusion)
- [Algılama statüsü hükme bağlama](../../core_05.055_band_participation.md#sentience-status-adjudication)
- [Algılama-statüsü hükme bağlama kaydı](../../core_05.055_band_participation.md#sentience-status-adjudication-record)
- [Algılayan](../../core_05.055_band_participation.md#sentient)
- [Paylaşılan-sistem kapasitesi](../../core_05.040_band_continuity.md#shared-system-capacity)
- [Kısa-ufuklu yönetişim kusuru](../../core_05.040_band_continuity.md#short-horizon-governance-defect)
- [Tek felaket olayı](../../core_05.035_band_accountability.md#single-catastrophic-incident)
- [Etkilenen taraf](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#stakeholder)
- [Etkilenen taraf acil durumu ve olumsallığı](../../core_05.040_band_continuity.md#stakeholder-emergency-and-contingency)
- [Etkilenen taraf temsili ve ağırlık sınırları (bağlayıcı etkilenen taraf seçimi)](../../core_05.055_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [Etkilenen taraf hak-çarpışması kaydı (bağlayıcı etkilenen taraf seçimi)](../../core_05.055_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [Etkilenen taraf ağırlığı](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#stakeholder-weight)
- [Standardizasyon](../../core_05.035_band_accountability.md#standardization)
- [Ayakta Etki](../../core_05.035_band_accountability.md#standing-effect)
- [Güzergâh kilidi](../../core_05.035_band_accountability.md#standing-lock)
- [Daimi Kayıt](../../core_05.035_band_accountability.md#standing-record)
- [Durdurma](../../core_05.035_band_accountability.md#stay)
- [Sorumlu yönetim](../../core_05.040_band_continuity.md#stewardship)
- [Sorumlu yönetim kusuru](../../core_05.040_band_continuity.md#stewardship-defect)
- [Stratejik sorumlu yönetim yükümlülüğü](../../core_05.040_band_continuity.md#strategic-stewardship-obligation)
- [Maddi adillik](../../z_subcore_definitions/subcore_03.participation_community_and_fairness.md#substantive-fairness)
- [Yüzey Sınıfı](../../core_05.055_band_participation.md#substrate-class)
- [Yıkım](../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#subversion)
- [Gözetleme sınırı](../../core_05.040_band_continuity.md#surveillance-boundary)
- [Sürdürülebilirlik](../../core_05.040_band_continuity.md#sustainability)
- [Sürdürülen yüksek-ağırlık örüntüsü](../../core_05.035_band_accountability.md#sustained-high-gravity-pattern)
- [Sistem](../../core_05.040_band_continuity.md#system)
- [Sistem hizalama belgelendirmesi](../../core_05.040_band_continuity.md#system-alignment-certification)
- [Sistem sınırları](../../core_05.040_band_continuity.md#system-boundaries)
- [Sistem sınırı bütünlüğü](../../core_05.040_band_continuity.md#system-boundary-integrity)
- [Sistem ele geçirmesi](../../core_05.040_band_continuity.md#system-capture)
- [Sistem belgelendirme kaydı](../../core_05.040_band_continuity.md#system-certification-record)
- [Sistem sınıflama kaydı](../../core_05.040_band_continuity.md#system-classification-record)
- [Sistem oluşturma](../../z_subcore_definitions/subcore_03.participation_collective_choice_and_association.md#system-creation)
- [Sistem veri türleri kaydı](../../core_05.040_band_continuity.md#system-data-types-record)
- [Sistemik](../../core_05.040_band_continuity.md#systemic)
- [Sistemik kilitlenme](../../core_05.040_band_continuity.md#systemic-lock-in)
- [Sistemik maddilik](../../core_05.040_band_continuity.md#systemic-materiality)
- [Zamanındalık](definitions/subcore_03.apex_timeliness_leg.md#timeliness-constitutional)
- [Zamanında çözüm](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#timely-resolution)
- [Eğitim-verisi kullanımı](../../core_05.040_band_continuity.md#training-data-use)
- [Şeffaflık](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#transparency)
- [Güven](../../core_05.040_band_continuity.md#trust)
- [Güven bozulması ve yanıltıcı bel bağlama](../../core_05.040_band_continuity.md#trust-degradation-and-misleading-reliance)
- [Güvenilirlik](../../core_05.040_band_continuity.md#trustworthiness)
- [Doğruluk (Anayasal kısıt)](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#truth-constitutional-constraint)
- [Birleşik olay](../../core_05.035_band_accountability.md#unified-incident)
- [Birleşik olay kaydı](../../core_05.035_band_accountability.md#unified-incident-record)
- [Kuvvet kullanımı](../../core_05.035_band_accountability.md#use-of-force)
- [Doğrulanabilirlik](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#verifiability)
- [Güzergâh için doğrulanmış girdiler](../../core_05.035_band_accountability.md#verified-inputs-for-standing)
- [Koltuğu Doğrula veya Yetkilendir](../../core_05.035_band_accountability.md#verify-or-authorize-seat)
- [İhlal Doğası](../../core_05.035_band_accountability.md#violation-nature)
- [İradi bütünlük](../../core_05.055_band_participation.md#volitional-integrity)
- [Gönüllü sonlandırma](../../z_subcore_definitions/subcore_03.continuity_system_certification.md#voluntary-discontinuation)
- [Kitlesel zarar silahları](../../core_05.035_band_accountability.md#weapons-of-mass-harm)
- [Esenlik](../../core_05.040_band_continuity.md#wellbeing)
<a id="clusters-a-z"></a>

#### Kümeler A-Z

- [Def.P1 Hayvan yaşamı, algılayan yaşamı ve algılama statüsü](../../core_05.055_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 Bağlayıcı etkilenen taraf seçimi](../../core_05.055_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 Kolektif zarar sınırı, zarar, ve taciz ve zorbalık](../../core_05.035_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 Corpus ve yetki yığını](../../z_subcore_definitions/subcore_03.integrative_corpus_and_authority.md#defi1-corpus-and-authority-stack)
- [Def.P3 Gelişen algılayan, en iyi çıkar standardı ve kademeli yetkinlik](../../core_05.055_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 Forum aileleri ve uyuşmazlık yönlendirme](../../core_05.035_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 Emek ve ekonomik taban: tazminat, örgütlenme, güvenli koşullar, boş zaman ve yaratıcı eser](../../core_05.040_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C2 Mahremiyet (Bilgisel) — akran-düzeyi küme başı](../../core_05.040_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P4 Kendi kaderini tayin, anlamlı eylem yetisi, ifade, eğitimsel eylem yetisi ve iradi bütünlük](../../core_05.055_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 Güzergâh durumu, katkı ve ihlal](../../core_05.035_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C3 Sorumlu yönetim, yönetişim disiplini ve paylaşılan-sistem kapasitesi](../../core_05.040_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 Şeffaflık, denetlenebilirlik ve doğrulama](../../z_subcore_definitions/subcore_03.oversight_transparency_and_audit.md#defo1-transparency-auditability-and-verification)
- [Def.C4 Güven ve güvenilirlik](../../core_05.040_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 Doğruluk ve epistemik bütünlük](../../z_subcore_definitions/subcore_03.oversight_truth_and_publication.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 Kuvvet kullanımı, özerk zorlama, özerk ölümcül sistemler ve kitlesel zarar silahları](../../core_05.035_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<br>

---

<a id="chapter-five-compass-and-definition-map"></a>
### Beşinci Bölüm pusulası ve tanım haritası

<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- Yukarı: [Anayasal Dörtlü](core_00_preamble.md#constitutional-tetrad); [İki Anayasal Amaç](core_00_preamble.md#two-constitutional-aims); [maddi pay](core_00_preamble.md#material-stake); [Önsöz §2 Ölçümler genel bakışı](core_00_preamble.md#2-measurements-overview).
- Aşağı: tüm Beşinci Bölüm bant tanımları ve **Def.** bağımlı kümeleri için anayasal yönelim
- Birlikte oku: herhangi bir bağımlı kümeyi uygulamadan önce [Bağımsız tanımlar](core_05__definitions_home.md#1-bağımsız-tanımlar), [§1.1 Çağrı, karşılama ve uyum](core_05__definitions_home.md#11-çağrı-karşılama-ve-uyum), [§2.1 Ortak çağrı ve karşılama](core_05__definitions_home.md#21-ortak-çağrı-ve-karşılama) ve [§2.2 Özerk tanımların etkileşimi ve tam bağlam](core_05__definitions_home.md#22-özerk-tanımların-etkileşimi-ve-tam-bağlam) meta kuralları.

</details>

<br>

*Yalın dille: Beşinci Bölüm iki amaca ve Dörtlünün dört bacağına göre sıralanır; bu tablo hangi dosyanın hangi küme aralığını tuttuğunu söyler.*

Beşinci Bölüm tanımları [İki Anayasal Amaç](core_00_preamble.md#two-constitutional-aims) ve [Anayasal Dörtlü](core_00_preamble.md#constitutional-tetrad)ye göre sıralanır:

**Anayasal bantlar**

| Bant | Dosya | **Def.** küme aralığı |
|---|---|---|
| **Gelişim amacı** | [core_05_apex_flourishing_aim.md](definitions/subcore_03.apex_flourishing_aim.md) | yalnızca amaç hiyerarşi haritası — yaprak tanımlar bant dosyalarında |
| **Süreklilik amacı** | [core_05_apex_continuity_aim.md](definitions/subcore_03.apex_continuity_aim.md) | yalnızca amaç hiyerarşi haritası — yaprak tanımlar bant dosyalarında |
| **Gözetim bacağı** | [core_05_band_oversight.md](../../core_03.000_definitions_home.md#oversight-band) | **Def.O1–Def.O2** |
| **Katılım bacağı** | [core_05_band_participation.md](../../core_03.000_definitions_home.md#participation-band) | **Def.P1–Def.P3** |
| **Hesap verebilirlik bacağı** | [core_05_band_accountability.md](../../core_03.000_definitions_home.md#accountability-band) | **Def.A1–Def.A4** |
| **Süreklilik bantı** | [core_05_band_continuity.md](../../core_03.000_definitions_home.md#continuity-band) | **Def.C1–Def.C4** |
| **Bütünleştirici bacaklar arası** | [core_05_band_integrative.md](../../core_03.000_definitions_home.md#integrative-band) | **Def.I1** |

---

<a id="measurement-crosswalk-reader-guidance"></a>
### Ölçüm çapraz yürüyüşü (okur rehberi)

*Yalın dille: Önsöz §2 yedi kategori sorusu sorar; bu tablo her soruyu onu yanıtlayan Beşinci Bölüm evlerine haritalar.*

<a id="chapter-five-measurement-crosswalk"></a>

<details>
<summary><strong><span style="color: #2563eb;">Okur rehberi (işlemsel değil): Önsöz ölçüm çapraz yürüyüşü</span></strong></summary>


>
> [Önsöz §2](core_00_preamble.md#2-measurements-overview) yedi anayasal **ölçüm kategorisi** listeler — işletenlerin sistemleri değerlendirirken sorduğu sorular. Beşinci Bölüm **kanonik tanımları** Dörtlü bacağı, **Süreklilik** amacı ve **Bütünleştirici** bacaklar arası sahiplik ile düzenler. Aşağıdaki tablo her ölçüm kategorisini Beşinci Bölüm evlerine haritalar. Bir kategori birden çok bant dosyasını kapsayabilir; ölçüm kategorileri örtüştüğünde kanonik evler yer değiştirmez.
>
> **Maddilik** ([Maddilik belirlemesi](../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality)) Bütünleştiricidir — [maddi pay](core_00_preamble.md#material-stake) altında tüm ölçüm ailelerini ölçekleyen kesişen bir eşik kapısı; aşağıdaki tabloda ayrı bir kategori değildir.

| Ch00 kategorisi | Yalın soru | Beşinci Bölüm bant evleri | Bölünmüş-yerleşim notları |
|---|---|---|---|
| [Gelişim ölçüm ailesi](definitions/subcore_03.apex_flourishing_aim.md#flourishing-measurement-family) | Algılayanlar yaşam, güvenlik ve temel ihtiyaçlara erişimde gerçekten destekleniyor mu? | [Gelişim amacı](definitions/subcore_03.apex_flourishing_aim.md), [Katılım](../../core_03.000_definitions_home.md#participation-band), [Süreklilik](../../core_03.000_definitions_home.md#continuity-band), [Hesap verebilirlik](../../core_03.000_definitions_home.md#accountability-band) | **Gelişim** bir anayasal **amaçtır**, Dörtlü bacağı değil — [Anayasal amaç ayrıştırma haritası](definitions/subcore_03.apex_flourishing_aim.md#flourishing-aim-decomposition); somut ölçüler yaprak birincillerde: [Esenlik](../../core_05.040_band_continuity.md#wellbeing) (birincil sonuç), [Güvenlik (Kısıt)](../../core_05.040_band_continuity.md#safety-constitutional-constraint), hayatta kalma-tabanı terimleri, [Zarar](../../core_05.035_band_accountability.md#harm) |
| [Süreklilik ölçüm ailesi](definitions/subcore_03.apex_continuity_aim.md#continuity-measurement-family) | Algılayanlar ve sistemler — ekolojik, güvenilir ve arıza boyunca — dayanabilir mi? | [Süreklilik amacı](definitions/subcore_03.apex_continuity_aim.md), [Süreklilik](../../core_03.000_definitions_home.md#continuity-band) | **Süreklilik** bir anayasal **amaçtır**, Dörtlü bacağı değil — [Anayasal amaç ayrıştırma haritası](definitions/subcore_03.apex_continuity_aim.md#continuity-aim-decomposition); somut ölçüler **Süreklilik** bantındaki yaprak birincillerde: [Ekolojik ayak izi](../../core_05.040_band_continuity.md#ecological-footprint), [Bağımlılık](../../core_05.040_band_continuity.md#dependency), [Geri döndürülebilirlik](../../core_05.040_band_continuity.md#reversibility), [Sürdürülebilirlik](../../core_05.040_band_continuity.md#sustainability), [Orantılı sistemler arası katkı](../../core_05.040_band_continuity.md#proportionate-cross-system-support) |
| [Katılım ölçüm ailesi](definitions/subcore_03.apex_participation_leg.md#participation-measurement-family) | Etkilenen algılayanlar adil biçimde katılabilir mi — ses, erişim, öğrenme ve mahremiyet? | [Katılım](../../core_03.000_definitions_home.md#participation-band), [Süreklilik](../../core_03.000_definitions_home.md#continuity-band) | Adillik, erişim ve eylem yetisi terimleri **Katılım** bantında; [Mahremiyet (Bilgisel)](../../core_05.040_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head) kümesi **Süreklilik** bantında çünkü mahremiyet hak maddeleri boyunca dağıtılır |
| [Gözetim ölçüm ailesi](definitions/subcore_03.apex_oversight_leg.md#oversight-measurement-family) | Algılayanlar sistemlerin temsil ettiğini görebilir, doğrulayabilir ve ona bel bağlayabilir mi? | [Gözetim](../../core_03.000_definitions_home.md#oversight-band), [Süreklilik](../../core_03.000_definitions_home.md#continuity-band) | Doğruluk ve epistemik bütünlük birincilleri **Gözetim** bantında (yalnızca-bağlantı bacak-başı özeti [Gözetim](definitions/subcore_03.apex_oversight_leg.md#oversight-constitutional)); [Güvenilirlik](../../core_05.040_band_continuity.md#trustworthiness) ve [Güven bozulması ve yanıltıcı bel bağlama](../../core_05.040_band_continuity.md#trust-degradation-and-misleading-reliance) **Süreklilik** bantında (**Def.C4**) |
| [Hesap verebilirlik ölçüm ailesi](definitions/subcore_03.apex_accountability_leg.md#accountability-measurement-family) | Ödül yapıları, piyasa gücü ve yanıt verebilirlik ödevleri gerçek tutuyor mu? | [Hesap verebilirlik](../../core_03.000_definitions_home.md#accountability-band), [Bütünleştirici](../../core_03.000_definitions_home.md#integrative-band) | Piyasa yapısı ve itiraz edilebilirlik birincilleri **Hesap verebilirlik** bantında (yalnızca-bağlantı bacak-başı özeti [Hesap verebilirlik](definitions/subcore_03.apex_accountability_leg.md#accountability)); [Teşvik hizalaması, vekil bütünlüğü ve koşullu tasfiye](../../z_subcore_definitions/subcore_03.integrative_markets_incentives_innovation.md#incentive-alignment-semi-independent) birincil kademesi **Bütünleştirici** bantında çünkü teşvikler Dörtlü bacaklarını keser |
| [Zamanındalık ölçüm ailesi](definitions/subcore_03.apex_timeliness_leg.md#timeliness-measurement-family) | Uyuşmazlıklar, düzeltmeler ve onarımlar çare hâlâ önemliyken çözülüyor mu? | [Hesap verebilirlik](../../core_03.000_definitions_home.md#accountability-band) | Yalnızca-bağlantı bacak-başı özeti [Zamanındalık](definitions/subcore_03.apex_timeliness_leg.md#timeliness-constitutional); somut ölçüler [Zamanında çözüm](../../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#timely-resolution) ve [Çözüm yollarının ele geçirilmesi](../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#capture-of-resolution-pathways) üzerinde — Zamanındalık, uygulama yaprakları bugün Hesap verebilirlik bantında yaşayan bir Dörtlü bacağıdır |
| [Anayasal performans ölçüm ailesi](../../core_05.060_band_performance.md#measuring-constitutional-performance-preamble-measurement-family) | Anayasal sonuçlar anlamsız israf olmadan verimli teslim ediliyor mu? | [Süreklilik](../../core_03.000_definitions_home.md#continuity-band) | Aile evi [`core_05_band_performance.md`](../../core_05.060_band_performance.md)de; tüm yaprak gövdeler bugün **Süreklilik**tedir çünkü Süreklilik-bantı küme üyeleridir (sorumlu yönetim / paylaşılan-sistem kapasitesi / orantılılık–yük–verimlilik) — her iki amaca araçsal; bir Dörtlü bacağı değildir. Zamanındalığa paralel: aile evi ≠ yaprak evi |

</details>

<br>

<!-- migrated directory -->

<a id="integrative-band"></a>
### Bütünleştirici anayasal tanımlar

- [Corpus And Authority](definitions/subcore_03.integrative_corpus_and_authority.md)
- [Interpretation And Compliance](definitions/subcore_03.integrative_interpretation_and_compliance.md)
- [Markets Incentives Innovation](definitions/subcore_03.integrative_markets_incentives_innovation.md)

<a id="oversight-band"></a>
### Gözetim anayasal tanımları

- [Materiality And Scrutiny](definitions/subcore_03.oversight_materiality_and_scrutiny.md)
- [Privacy And Information](definitions/subcore_03.continuity_privacy_and_information.md)
- [Transparency And Audit](definitions/subcore_03.oversight_transparency_and_audit.md)
- [Truth And Publication](definitions/subcore_03.oversight_truth_and_publication.md)

<a id="oversight-dependent-clusters"></a>
#### Gözetim: bağımlı kümeler

- [Transparency And Audit](definitions/subcore_03.oversight_transparency_and_audit.md)
- [Truth And Publication](definitions/subcore_03.oversight_truth_and_publication.md)

<!-- end migrated directory -->

---

**Önceki dosya (bu dil):** [core_04_burden_traceability_verification.md](core_04_burden_traceability_verification.md)

**Sonraki dosya (bu dilde):** [core_05_apex_accountability_leg.md](definitions/subcore_03.apex_accountability_leg.md)

**Bağlayıcı asıl:** [core_05__definitions_home.md](../../core_05.000_definitions_home.md)
