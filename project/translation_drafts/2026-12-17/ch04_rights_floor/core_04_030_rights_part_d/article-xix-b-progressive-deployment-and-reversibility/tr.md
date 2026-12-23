<!-- locale: tr -->
<!-- source-file-sha256: dfa46f4b26fe27ebe63d0d38e6cc56560a0ed7f7d8c49cdafa02d1c212c4f11b -->
<!-- canonical-section-sha256: 1707defbfaeff64b36dcb78cbb241bc4c38aa52b37083742eab61a898766ebb5 -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Madde XIX-B: Aşamalı Dağıtım ve Geri Alınabilirlik
<details>
<summary><strong><span style="color: #2563eb;">İz</span></strong></summary>

- Üst kaynak: İkinci Bölüm İlkeleri
  - [§4 Güvenlik](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Temel Ödünleşim İlkeleri](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) ve
  - [Alt Çekirdek 8-B §4 Bütün Sistem Sertifikasyon Değerlendirmesi](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) üzerinden
  - [Alt Çekirdek 8-B §6 Hak Tabanı ve Alan Değerlendirmeleri](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Tanımlar (O · M · A · C)</span></strong></summary>

- [Geri Alınabilirlik](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/safety_resilience_emergency.md#reversibility-constitutional-c)
- [Risk](definitions/safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/safety_resilience_emergency.md#risk-a) · [A](definitions/safety_resilience_emergency.md#risk-a) · [C](definitions/safety_resilience_emergency.md#risk-c)
- [Orantılılık](definitions/harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/harm_and_proportionality.md#proportionality-a) · [A](definitions/harm_and_proportionality.md#proportionality-a) · [C](definitions/harm_and_proportionality.md#proportionality-c)

</details>

<br>

*Sade anlatımla: Önemli sistemlerde değişiklikler aşamalar hâlinde yayımlanmalı, her aşama kayda geçirilmeli ve geri alma olanağı korunmalıdır. Küçük yerel sistemler, katılımcılara haber verildiği, kötü değişiklikler hızla geri alınabildiği ve katılımcılar birikimlerini uyarı olmaksızın kaybetmediği sürece sık ve tek seferde değişebilir. Tam geri alma mümkün değilse zararı sınırlama veya kaybı telafi etme planı bulunmalıdır.*

**Class A, Class B ve Class C** sistemlerde, sistemin etkisini genişleten veya daha fazla kişinin sisteme dayanmasına yol açan bir değişiklik, kayıtlı aşamalarla ilerlemelidir. Her adım gerekçelendirilmeli ve yazılı olarak kaydedilmeli, **[CS-4.345 — Sistem yaşam döngüsü](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** hükümlerine uymalı ve uygulanabilir olduğu yerlerde değişikliği geri alma ve sınırlama yolu içermelidir.

- **Sık değişiklikler (Class L):** Class L sistemi sık, hatta her gün değişiklik yayımlayabilir ve aşamalı dağıtım yapmak zorunda değildir; şu koşullarla:
  - katılımcıları maddi olarak etkileyen değişiklikler—yapabilecekleri, sahip oldukları veya oynadıkları ya da çalıştıkları kurallar—değişiklik yürürlüğe girdiği anda veya daha önce bildirilmelidir (genellikle kamuya açık bir değişiklik günlüğü yeterlidir);
  - kötü bir değişiklik hızla geri alınabilmeli veya düzeltilebilmelidir;
  - katılımcıların kazandığı veya biriktirdiği ilerleme, statü, değerli öğeler ya da itibar gibi şeyler, bildirim ve itiraz olanağı olmadan ellerinden alınmamalıdır; ve
  - sistemin etkilerini belirlenmiş sınırların ötesine taşıyacak veya katılımcıları ayrılmayı zorlaştıracak şekilde sisteme bağımlı kılacak değişiklik, sistem sınıfının **CS-8.305** (*Sistem sınıflandırma mekanizması*) ve **Alt Çekirdek 8-A** (*Sistem Sınıflandırması*) uyarınca yeniden değerlendirilmesini gerektirir. Bu inceleme tamamlanana kadar değişiklik, daha yüksek sınıfın kurallarına uyar.
- **Geri alma yolları (tüm sınıflar):** Sistemler, doğurabilecekleri zararın büyüklüğüyle orantılı olarak zararı giderecek yollara sahip olmalıdır. Bunlar şunları içerir:
  - geri alma;
  - sınırlama; ve
  - tam geri alma mümkün olmadığında kaybedilenleri geri kazandırma veya telafi etme.

  Class L sistemi için önceki sürümü saklamak veya geri yüklenebilir yedek tutmak çoğu zaman yeterlidir.
- **Yayımlama onarımı olanaksız kılabilecekse (tüm sınıflar):** Bir sürüm [Geri Döndürülemez Zarara](definitions/harm_and_proportionality.md#defa16-irreversible-harm) yol açabilecekse veya Hak Tabanı ya da başka bir anayasal gerekliliğin geri kazanılmasını kalıcı olarak engelleyebilecekse, artırılmış sürüm öncesi önlemler alınmadan yayımlanamaz. Bu önlemler gerekliliği, neden geri alınabilir bir seçeneğin işe yaramadığını ve riski sınırlayan güvenceleri göstermeli; ayrıca yazılı gerekçeler yayımlanmadan önce etkilenen paydaşlara açıklanmalıdır. Bunlar [İkinci Bölüm §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*Temel Ödünleşim İlkeleri*) ve Üçüncü Bölümdeki [Geri Alınabilirlik](definitions/safety_resilience_emergency.md#defc-s64-reversibility) uyarınca yapılır.
