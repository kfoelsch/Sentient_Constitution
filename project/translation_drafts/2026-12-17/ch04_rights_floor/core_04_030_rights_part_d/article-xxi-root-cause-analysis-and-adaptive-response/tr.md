<!-- locale: tr -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### XXI. Madde: kök neden analizi ve uyarlanabilir yanıt

<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- **Kanıt ve itiraz:** **XVIII. Madde** (*Denetim, Şeffaflık ve Bağımsız Doğrulama*) ile **XVII-A. Madde** (*Güvenilirlik ve Güven Tabanı*) — kök neden kayıtları bu tabanları daraltmadan denetim ve itiraza açık kalmalıdır.
- **Yaşam döngüsü ve kurtarma:** **XIX. Madde** (*Sistem Yaşam Döngüsü, Ortamlar ve Geri Döndürülebilirlik*) — otomatik kurtarma, bu Maddenin geri döndürülebilirlik tercihiyle uyumlu olarak kök neden analizi için gerekli kanıtı bastırmamalıdır.
- **CS-4.325 / CS-4.345** — CS-4.325 (*Uyarlanabilir sürdürülebilirlik ve ekosistem dayanıklılığı*) ve CS-4.345 (*Sistem Yaşam Döngüsü, Ortamlar ve Tersine Çevrilebilirlik*) — burada belirtilen Hak Tabanlarının yerine geçmeden uyarlanabilir yanıtı uygular.
</details>

<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- [§4 Güvenlik](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 Doğruluk](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [Anayasal Dörtlü](core_00.000_preamble.md#constitutional-tetrad) · [İki Anayasal Amaç](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [Geri Döndürülebilirlik](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [Sistem Ele Geçirilmesi](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar · Değerlendirme · Uyum</span></strong></summary>

- [Maddilik](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Sistem Ele Geçirilmesi](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [Ele Geçirilme Karşıtlığı](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [Denetlenebilirlik](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [İtiraz Edilebilirlik](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar · Değerlendirme · Uyum</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*Basitçe: **XXI. Madde** (*Kök Neden Analizi ve Uyarlanabilir Yanıt*), gerçek sorunu bulup doğru biçimde düzeltme tabanıdır. Bir şey bozulduğunda, kötüleştiğinde veya sürekli arızalandığında, basın açıklaması ya da geçici yama yeterli değildir. Sistemler zarara gerçekten neyin yol açtığını — geç ortaya çıkan veya zaman içinde biriken nedenler dâhil — bulmalı, mümkün olduğunda bu nedenleri ele almalı ve başkalarının denetleyip itiraz edebileceği bir kayıt bırakmalıdır. Hızlı alıkoymaya izin vardır; dürüst tanı olmadan kalıcı düzeltmeye yoktur.*

Bozulma, istikrarsızlık veya sistemik risk tespit edildiğinde sentientler ve sistemler simgesel yanıt değil, uygulamada **tanısal titizlik** hakkına sahiptir. Bu titizlik; temel ve katkıda bulunan nedenlerin (maddi bakımdan ilgiliyse doğrudan, dolaylı, gecikmeli veya birikimli nedenler dâhil) zamanında belirlenip belgelenmesini; menfaatlere ve ele geçirilme riskine uygun çoğulcu veya bağımsız değerlendirmeyi; ve gerektiğinde geçici alıkoyma ile izlemeyi de kapsayan, yalnızca belirtilere değil nedenlere yönelmiş düzeltici çabayı gerektirir.

Bu Madde, [İki Anayasal Amaç](core_00.000_preamble.md#two-constitutional-aims) kapsamında kök neden analizi ve uyarlanabilir yanıta ilişkin **anayasal tabanları** belirler:

- **Gelişim:** arızadan etkilenen sentientler neyin yanlış gittiğini öğrenebilir, etkiyle orantılı tanıya katılabilir ve gerçek nedenlere yöneltilmiş düzeltici işlem alabilir — altta yatan sorunu olduğu gibi bırakan simgesel yanıt, suçu başkasına atma veya yalnızca belirtilere yama yapılması değil.
- **Süreklilik:** sistemler, ölçek ve bağımlılık derinleştikçe tekrarları önleyen biçimde bozulma ve riske uyum sağlar — düzeltmeler sınanıp geliştirilirken dayanıklılık, kanıt ve geri döndürülebilirlik korunur.

Meşru amaçlara [Anayasal Dörtlü](core_00.000_preamble.md#constitutional-tetrad) aracılığıyla ve [maddi menfaat](core_00.000_preamble.md#material-stake) ölçüsünde ulaşılır:

- **Katılım:** etki ve bağımlılıkla orantılı olarak arızaları bildirmede, kanıt sunmada ve yüzeysel, ele geçirilmiş veya eksik tanılara itiraz etmede.
- **Gözetim:** belgelenmiş nedensel analiz, ele geçirilme riski veya menfaatler gerektirdiğinde çoğulcu ya da bağımsız değerlendirme ve otomatik kurtarmanın silemeyeceği korunmuş kanıt izleri yoluyla.
- **Hesap Verebilirlik:** müdahale edenler yalnızca belirtileri ele almak, kök neden araştırmasını bastırmak, kesinliği abartmak veya nedenler bilindikten sonra orantılı düzeltmeyi uygulamamak için hesap vermelidir.
- **Zamanındalık:** gecikme zararın yayılmasına, kanıtın bozulmasına veya aynı arızanın tekrarlanmasına yol açmadan önce tanıyı başlatmada, geçici alıkoymada, izlemede ve düzeltici çalışmada.

Tanısal titizlik denetlenebilir ve itiraza açık kalmalıdır. [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*Uyarlanabilir sürdürülebilirlik ve ekosistem dayanıklılığı*) ile ve [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*Sistem Yaşam Döngüsü, Ortamlar ve Tersine Çevrilebilirlik*) kapsamındaki test ve doğrulama ortamları ile **XVIII-A. Madde** (*Denetlenebilirlik ve Gözlemlenebilir Kanıt*) uyarınca tutarlı olmalıdır.
