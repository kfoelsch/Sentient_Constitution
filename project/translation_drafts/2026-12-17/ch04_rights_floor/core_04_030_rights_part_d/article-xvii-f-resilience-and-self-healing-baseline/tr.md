<!-- locale: tr -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### XVII-F. Madde: Dayanıklılık ve Kendi Kendini İyileştirme Tabanı

<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Uygulama (bağlayıcı olmayan)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*Basitçe: Bir şeyler ters gittiğinde sistem bunu fark etmeli, zararın yayılmasını durdurmalı ve toparlanmalıdır. Ancak "kendi kendini düzeltme", neyin yanlış gittiğini gizlemek, kimsenin haklarını sessizce ortadan kaldırmak veya arızanın nedenini araştırmaktan kaçınmak için kullanılamaz. Sistem onarımın işe yarayacağından emin değilse tahminde bulunmak yerine güvenli biçimde durmalıdır.*

Bu Madde, tespitten kök nedenin giderilmesine kadar iyileşme tabanını düzenler:

- **Gereklilik:** Bu Madde kapsamındaki her sistem arızalardan kurtulabilmelidir. Bir sistemin etkisi, başkalarının ona bağımlılığı ve riski arttıkça iyileşme kabiliyeti de güçlenmelidir. Bu, **II**deki [**§10 Dayanıklılık ve Kendi Kendini İyileştirme Tasarımı**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) ve **III**deki [**Kendi Kendini İyileştirme**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) ilkesini izler.
- **Sorunları zamanında fark etme:** Sistem; arızaları, yavaşlamaları, kısmi bozulmaları ve anayasal sınır ihlallerini **XVIII-A. Madde**deki (*Denetlenebilirlik ve Gözlemlenebilir Kanıt*) kayıt standardını karşılayacak kadar hızlı ve görünür biçimde fark etmelidir ([Denetlenebilirlik](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Bu yükümlülük yalnızca normal işleyişe değil, iyileşme sürecinin kendisine de uygulanır.
- **Zararı sınırlandırma:** İyileşme, arızanın ne kadar yayılabileceğini sınırlamalıdır. İyileşme sırasında sistem:
  - arızayı başka parçalara veya sistemlere aktaramaz ([Zincirleme Başarısızlık](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) bölümüne bakın);
  - arızalı ve onarım altında ilan ettiği alanın **dışında** bulunan sentientlere, işletmecilere veya diğer sistemlere ait kayıtlı verileri, kimlik bilgilerini, yükümlülükleri ya da ayarları değiştiremez;
    - Tek istisna; **XVIII-A. Madde** (*Denetlenebilirlik ve Gözlemlenebilir Kanıt*) uyarınca kayda geçirilmiş ve değişikliği kimin yaptığı izlenebilir olan; başkalarını maddi ölçüde etkilediği yerde ise **IV**le uyumlu, orantılı bildirim, izin veya itiraz edilebilir devir içeren değişikliktir; [XVIII-A](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)
  - izinlerini, erişimini ya da yapabileceği eylem aralığını—yani kendi yetkisini—arıza öncesindeki düzeyin ötesine genişletemez.
- **Emin değilsen güvenli biçimde dur:** Otomatik onarımın işe yarayıp yaramayacağı açık değilse sistem, tahmine dayalı bir onarımı denemek yerine güvenli biçimde durmalı, sorunu yalıtmalı (karantinaya almalı) veya kontrolü düzenli biçimde devretmelidir. Seçenekler eşitse **XXI-B. Madde**deki (*Denetlenebilirlik, İtiraz ve Tersine Çevrilebilirlik Tercihi*) [Tersine Çevrilebilirlik](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) terciği uyarınca en kolay geri alınabilir olan seçilir.
- **Örtbas etmeme:** Otomatik iyileşme, **XXI. Madde** (*Kök Neden Analizi ve Uyarlanabilir Müdahale*) uyarınca arızanın nedenini anlamak için gereken kanıtları gizleyemez, silemez veya geciktiremez.
  - Her iyileşme eylemi, her iyileşme girişimi ve alıkonmuş ya da engellenmiş her iyileşme girişimi **XVIII-A. Madde** uyarınca kaydedilmeli ve her birine itiraz edilebilmelidir ([İtiraz Edilebilirlik](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) bölümüne bakın).
- **Kısıtlı kipte hakların korunması:** Sistem kısıtlı veya yedek kipte çalışırken de **IV** Hak Tabanını korumalıdır. Bunu yapamıyorsa korumaları sessizce azaltmak yerine sorunu açıkça üst mercie taşımalıdır.
  - "Kendi kendini iyileştirme" adına Hak Tabanı korumalarını sessizce zayıflatmak bu Anayasayı ihlal eder. Bu tür durumlar **XVII-C. Madde** (*Sahte Güven ve Yanıltıcı Dayanma Yasağı*) ile **XXXIII. Madde** (*Geçiş Yönetişimi, Süreklilik ve Tabanın Yeniden Belirlenmesi*) kapsamına girer.
- **Kendi başına hareket eden sistemlerin sınırları:** Yüksek otonomili bir sistem kendini onardığında **XVII-E. Madde** (*Yüksek Otonomili Sistemler ve Araç Aracılı Süreç Bütünlüğü*) uygulanır.
  - İyileşme yetkisi, kimsenin itiraz hakkını ([İtiraz Edilebilirlik](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) bölümüne bakın), **XVII-A. Madde** kapsamındaki itirazları veya **XVIII. Madde** (*Denetim, Şeffaflık ve Bağımsız Doğrulama*) uyarınca bağımsız kontrolü aşmak için kullanılamaz.
- **Geçici çözüm, düzeltme değildir:** Otomatik iyileşme sistemi yeniden çalıştırsa bile bilinen bir kusur sürüyorsa sistemin durumu nihai değil geçicidir. Şunları taşımalıdır:
  - **XXI. Madde** (*Kök Neden Analizi ve Uyarlanabilir Müdahale*) uyarınca kök nedeni bulmaya yönelik açık yükümlülük;
  - kusurun ne zaman giderilmesinin beklendiğine ilişkin, **XVIII-A. Madde** (*Denetlenebilirlik ve Gözlemlenebilir Kanıt*) uyarınca açıklanmış takvim.
- **Sonsuz gecikme olmaz:** İşletmecilerin iş yükünü azaltmak ([Kaçınılabilir Yük](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) ve [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden) bölümlerine bakın), güvenliği veya Hak Tabanını maddi ölçüde etkileyen kusurların giderimini süresiz erteleme gerekçesi yapılamaz.
