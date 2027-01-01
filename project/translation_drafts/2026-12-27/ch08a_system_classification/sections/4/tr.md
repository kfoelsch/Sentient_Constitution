<!-- locale: tr -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. Sistem sınıfını belirleme

<details>
<summary><strong><span style="color: #2563eb;">Kaynaklar</span></strong></summary>

- **Konu yönlendirmesi:**
  - [§3](#3-how-to-classify-a-system) (*Bir sistem nasıl sınıflandırılır* — Üçüncü Bölüm (*Temel Tanımlar*) anlamları içerir; bu Altçekirdek onları uygular).
  - [§6](#6-dependency-types-dep-ap) (*Bağımlılık türleri* — bu katalogla çift eksen).
- **Sonraki bölümler:**
  - **Her sistem sınıfı için kurallar:** [§5 Sistem Sınıfı Sınamaları](#5-the-system-class-tests).
  - **Sistem sınıfının sonuçları:** [§7 Her Sistem Sınıfının Görevleri](#7-duties-for-each-system-class); [§8 Yeniden Sınıflandırma](#8-reclassification).
- **Birlikte okuyun:**
  - **Tanımlar:**
    - [Maddi Etki](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [Maddilik](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [Sınıflandırmaya Göre Yönetişim](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Uygulama terimleri:**
      - [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [Bağımlılık](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Basamaklı Arıza](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Varoluşsal Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Sistemsel](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [Sistemsel Maddilik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [Sistem Sınıflandırma Kaydı](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **İlgili bölümler:**
    - [Bölüm On Altı §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*forum önem düzeyleri A/B/C/L/P — yalnızca alfabetik eşleme*).
    - [Alt Bölüm 9-A §6 Gözetici Olarak Sınıflandırma](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS etki sınıfını ve Dep-A / Dep-B’yi izler; C sınıfı koşulludur).

</details>

<br>

*Basitçe söylemek gerekirse bu, sınıflandırmanın 2. adımıdır. Risk sonucuyla başlayın, sistemi her sınıfla karşılaştırın ve uyan en yüksek sınıfı seçin.*

Bu bölüm, şu bölümde değerlendirilen risk, etki ve bağımlılığı alır [§3 Bir sistem nasıl sınıflandırılır](#3-how-to-classify-a-system) ve sistemin şu özelliğini belirler **etki sınıfı**: etkilerinin ne kadar ağır ve yapısal olduğunu ve hangi ortak orantılı görevleri taşıdığını belirler. Şu sırayla ilerleyin:

1. **Önce riski sınayın:** risk altındaki yıllık LEQU sistemin alabileceği en düşük sınıfı belirler ([§4.1 Risk çizgisi](#41-risk-line)).
2. **Diğer testleri uygulayın:** A sınıfıyla başlayın ([§5.1 Sınıf A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) ve P sınıfına kadar inin ([§5.5 Sınıf P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **Uygun en yüksek sınıfı alın:** birden fazla sınıf uyabiliyorsa **uygun en yüksek** sınıf geçerlidir. İnandırıcı risk bunlardan herhangi birine dokunduğunda uygulayın:
   - **hayatta kalma açısından kritik** sistemler
   - **temel** altyapı
   - **büyük ölçekli** hissedebilir varlıkların esenliği
4. **Belirsizlik durumunda:** çözülene kadar makul en yüksek sistem sınıfını uygulayın ([CS-8.305 §1.2 Sınıflandırma ve Varoluşsal Risk](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
