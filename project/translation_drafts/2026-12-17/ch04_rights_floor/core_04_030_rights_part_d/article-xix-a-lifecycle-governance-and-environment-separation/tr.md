<!-- locale: tr -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Madde XIX-A: Yaşam Döngüsü Yönetişimi ve Ortamların Ayrılması
<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- Üst kaynak: İkinci Bölüm
  - [§4 Güvenlik](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Tüm Sistem Sertifikasyon Değerlendirmesi](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) üzerinden
  - [Subcore 8-B §6 Hak Tabanı ve Alan Değerlendirmeleri](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), ve
  - [İkinci Bölüm §20 Bütünleşik Uygulama](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar (O · M · A · C)</span></strong></summary>

- [Sınıflandırma Ölçeğine Göre Yönetişim](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Risk](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Hesap Verebilirlik](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*Basitçe: Bir sistem ne kadar önemliyse, geliştirilen, test edilen ve gerçek kullanımda olan sürümlerin birbirinden ayrı tutulması o kadar sıkı olmalıdır. En önemli sistemlerde bu, baştan sona ayrı ortamlardan oluşan eksiksiz bir zincir demektir. Küçük yerel sistemlerde ise hatalı bir değişikliğin katılımcıların sistemdeki varlıklarına zarar veremeyeceği kadar ayrım gerekir. Her durumda, canlı sürüm dışında çalışan hiçbir şey onun güvencelerini aşmak için kullanılamaz.*

Bu Madde, ortam bütünlüğü için asgari gereklilikleri belirler:

- **Class A, Class B ve Class C sistemleri — tam ayrım:** **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Sistem sınıflandırma mekanizması*) ve [Subcore 8-A — Sistem Sınıflandırması](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** uyarınca sınıflandırılan bu sistemler ayrı ortamlarda çalışmalıdır; örneğin:
  - geliştirme;
  - test;
  - hazırlık;
  - canlı kullanım (“production”); ve
  - uygun olduğu durumlarda pilot uygulamalar.

  Bu ortamlar şunları içermelidir:
  - değişikliğin bir ortamdan diğerine nasıl taşınacağını belirleyen yazılı kurallar;
  - ortamlar arasında gerçek yalıtım; ve
  - canlı ortam dışında çalışan hiçbir şeyin canlı ortam güvencelerini aşamamasını sağlayan kontroller.
- **Class L sistemleri — orantılı ayrım:** Class L sistemi, ayrı ortamlardan oluşan eksiksiz bir zincire ihtiyaç duymaz. İşleticileri sistemi bulunduğu yerde geliştirebilir, test edebilir ve değiştirebilir; kurallarda, içerikte, ayarlarda ve kodda sık değişiklikler de yapabilir. Ancak:
  - her değişikliği canlıya almadan önce veya canlıya alınırken, katılımcılara yönelik makul biçimde öngörülebilir zararları yakalayacak ölçüde kontrol etmeli;
  - katılımcıların verilerini, kimliklerini ve sistemde tuttukları değerli şeyleri hatalı veya deneysel bir değişikliğin zararından korumalı; örneğin geri yüklenebilir yedekler tutmalı; ve
  - test veya deneysel sürümü canlı sisteme uygulanan güvenceleri aşmak için kullanmamalıdır.
- **Class P sistemleri:** Geçerli biçimde Class P olarak sınıflandırılan sistemler, kapsamları içinde kaldıkları sürece **Article XXIII** (*İnovasyon, Deney ve Yaratıcı Özgürlük*) hükümlerine tabidir.
