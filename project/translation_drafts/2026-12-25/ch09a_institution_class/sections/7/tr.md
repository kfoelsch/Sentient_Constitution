<!-- locale: tr -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 40a08abc7c6f90329c7ad134a33f6651e4ffdc1edaaac0f14178ff4b97a813d0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. Gözetim kritiklik düzeyleri

<details>
<summary><strong><span style="color: #2563eb;">İzleme</span></strong></summary>

- Üst bağlantılar: [§6 Gözetici Olarak Sınıflandırma](#6-classification-as-steward).
- Birlikte okuyun: [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*Kritik sistem gözetimi*).

</details>

<br>

*Basitçe: CSS-A ile CSS-C arasındaki üç düzey, gözeticiye ne kadar bağımlı olunduğu ve arızasının ne kadar ağır olacağıyla belirlenir. Düzey, CS-19.305 (*Kritik sistem gözetimi*) görevlerinin ne kadar kapsamlı olduğunu belirler.*

Gözetim riski, sistem etkisini ve bağımlılığı yansıtmalıdır. Gözetim düzeyi [CS-19.305 — Kritik sistem gözetimi](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) içindeki yükümlülüklerin ölçeğini ve yoğunluğunu belirler.

- **CSS-A (Sistem açısından kritik):** Gözetici şu koşullardan birini karşılar:
  - A Sınıfı işletme, kurtarma veya yönetişim için ikame edilemez ya da neredeyse edilemez bir bağımlılıktır.
  - Arızası gereken sürede hayatta kalmayı etkileyen veya sistemin çökmesine yol açan koşullar yaratır.
- **CSS-B (Yüksek kritiklik):** Gözetici şu koşullardan birini karşılar:
  - B Sınıfı işletme, kurtarma veya yönetişim için maddi, yüksek bağımlılıklı bir bileşendir.
  - Arızası hayatta kalma koşullarının hemen kaybı olmadan yaygın, sistemik veya alanlar arası aksama yaratır.
- **CSS-C (Orta kritiklik):** Gözetici [§6 Gözetici Olarak Sınıflandırma](#6-classification-as-steward) uyarınca dahil edilen C Sınıfı sistem veya bağımlılığı işletir ve önemli koordinasyon ya da bağımlılık etkileri vardır.
  - **Kurtarma süresi:** bu düzeyde ikame veya kurtarma **14 gün** içinde mümkündür. Bu, [Bölüm On Yedinci §5 Zamanında Çözüm, Maddilik Düzeyleri ve Gecikme Karşıtı Disiplin](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Aciliyet sınıflandırması ve zaman ölçeği*) içindeki B düzeyinin dış sınırıdır.

Aynı kuruluş A veya B Sınıfını da etkiliyorsa [CS-19.305 §13 Yükümlülükleri Ölçekleme](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-4-scaling-obligations) uyarınca etkilenen en yüksek sistem sınıfı geçerlidir. Daha yüksek düzeyden kaçınmak için kuruluş CSS-C düzeyinde tutulamaz.
