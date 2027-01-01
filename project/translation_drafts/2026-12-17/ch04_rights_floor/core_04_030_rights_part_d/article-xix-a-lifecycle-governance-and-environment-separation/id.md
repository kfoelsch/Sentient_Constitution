<!-- locale: id -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Pasal XIX-A: Tata Kelola Siklus Hidup dan Pemisahan Lingkungan
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>
- Hulu: Prinsip: Bab Dua [§4 Keselamatan](core_02.000_values_principles.md#4-safety-harm-constraint), [Subcore 8-B §4 Evaluasi Sertifikasi Seluruh Sistem](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) melalui [Subcore 8-B §6 Evaluasi Lantai Hak dan Ranah](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), dan [Bab Dua §20 Penerapan Terpadu](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>
<details>
<summary><strong><span style="color: #2563eb;">Definisi (O · M · A · C)</span></strong></summary>
- [Tata Kelola Berskala Klasifikasi](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [Risiko](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Akuntabilitas](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)
</details>
<br>
*Secara sederhana: makin penting suatu sistem, makin ketat versi yang sedang dibangun, diuji, dan digunakan untuk operasi nyata harus dipisahkan. Untuk sistem terpenting, diperlukan rangkaian lingkungan yang sepenuhnya terpisah. Untuk sistem lokal kecil, diperlukan pemisahan yang cukup agar perubahan buruk tidak merusak apa yang dimiliki peserta dalam sistem. Dalam semua keadaan, sesuatu yang berjalan di luar versi aktif tidak boleh digunakan untuk mengakali perlindungannya.*

Pasal ini menetapkan standar minimum integritas lingkungan:
- **Sistem Kelas A, Kelas B, dan Kelas C — pemisahan penuh:** Sistem ini, sebagaimana diklasifikasikan menurut **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*Mesin klasifikasi sistem*) dan [Subcore 8-A — Klasifikasi Sistem](subcore_08.010_system_classification.md#subcore-8-a-system-classification)**, harus dijalankan dalam lingkungan terpisah, misalnya:
  - pengembangan;
  - pengujian;
  - staging;
  - penggunaan aktif ("produksi"); dan
  - uji coba, jika sesuai.

  Lingkungan tersebut harus memiliki aturan tertulis untuk perpindahan perubahan dari satu lingkungan ke lingkungan berikutnya, isolasi nyata antarl ingkungan, dan kendali agar apa pun yang berjalan di luar lingkungan aktif tidak dapat mengakali perlindungan lingkungan aktif.
- **Sistem Kelas L — pemisahan proporsional:** Sistem Kelas L tidak memerlukan rangkaian lingkungan terpisah secara penuh. Operator dapat membangun, menguji, dan mengubahnya di tempat, termasuk sering mengubah aturan, konten, pengaturan, dan kode. Namun, mereka harus memeriksa setiap perubahan secukupnya sebelum atau saat mulai berlaku untuk menemukan bahaya yang dapat diperkirakan secara wajar bagi peserta; melindungi data, identitas, dan barang bernilai milik peserta dari kerusakan akibat perubahan buruk atau eksperimental, misalnya dengan cadangan yang dapat dipulihkan; serta tidak menggunakan versi uji atau eksperimental untuk menghindari perlindungan sistem aktif.
- **Sistem Kelas P:** Sistem Kelas P yang valid mengikuti **Article XXIII** (*Inovasi, Eksperimen, dan Kebebasan Kreatif*) selama tetap terkendali.
