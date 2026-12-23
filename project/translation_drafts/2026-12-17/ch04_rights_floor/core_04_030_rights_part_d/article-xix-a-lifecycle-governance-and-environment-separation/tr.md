<!-- locale: tr -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: d9586b80d3a99e83e751f58194ac9aad075c63f315060271ec6c5235009115b2 -->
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

- [Sınıflandırma Ölçeğine Göre Yönetişim](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [Hesap Verebilirlik](definitions/apex_accountability_leg.md#accountability) · [O](definitions/apex_accountability_leg.md#accountability) · [M](definitions/apex_accountability_leg.md#accountability-m) · [A](definitions/apex_accountability_leg.md#accountability-a) · [C](definitions/apex_accountability_leg.md#accountability-c)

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
