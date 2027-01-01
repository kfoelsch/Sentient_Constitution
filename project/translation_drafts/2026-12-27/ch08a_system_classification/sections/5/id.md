<!-- locale: id -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. Uji Kelas Sistem

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- **Pengarahan topik:**
  - [§3](#3-how-to-classify-a-system) (*Cara Mengklasifikasikan Sistem*).
  - [§6](#6-dependency-types-dep-ap) (*Jenis ketergantungan* — sering bertepatan dengan kelas sistem).
  - [§3.3 Jangka Waktu Kelangsungan Hidup](#33-survival-timeframes), [Subcore 8-G §9.1 Kegagalan dan Ketahanan](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), dan [Subcore 8-G §9.2 Kesinambungan](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, dan Challenge*).
- **Baca bersama:**
  - **Istilah pelaksanaan:**
    - **Keterpahaman dan pengungkapan:**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Penatalayanan Keterpahaman dan Kompleksitas*); **Article XX** (*Penatalayanan Keterpahaman dan Kompleksitas*);
      - **CJS-3.120 §8** (*Partisipasi: Istilah Keterpahaman dan Aksesibilitas Kognitif*)–
      - **CJS-3.120 §10** (*Partisipasi: Istilah Kecukupan Pengungkapan dan Keteramatan*),
    - **Verifikasi (Kelas C):** **CJS-3.110 §5** (*Pengawasan: Istilah Verifikasi Independen dan Integritas Klaim*);
    - **Kesinambungan:**
      - **CJS-3.130 §16** (*Kesinambungan: Istilah Integritas Ketergantungan dan Pengungkapan*),
      - **CJS-3.130 §19** (*Kesinambungan: Istilah Degradasi Bertahap dan Integritas Mode Kegagalan*),
      - **CJS-3.130 §21** (*Kesinambungan: Istilah Ketangguhan Adversarial dan Ketahanan Penyalahgunaan*).
  - [CS-19.305 §11 Tata Kelola Risiko Terpadu (Kelas A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*kejujuran catatan klasifikasi material*).
  - [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [Kegagalan Berantai](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 “sistemik” setempat](#cs-local-systemic-classification-language).

</details>

<br>

*Secara sederhana: ini uji lengkap tiap kelas dari Kelas A hingga P. Tabel perbandingan bagian sebelumnya adalah versi ringkas.*

Bagian ini hanya menentukan kelas yang sesuai. Tabel berikut menjelaskan kelanjutan bagi tiap kelas dari A hingga P:

- [§6 Jenis Ketergantungan (Dep-A–P)](#6-dependency-types-dep-ap): temuan kedua yang dicatat bersama kelas sistem
- [Subcore 8-G Kewajiban menurut Kelas Sistem](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): kewajiban yang harus dipenuhi Pihak Pengoperasi untuk sistem tiap kelas dan tingkat keketatannya
- [§8 Klasifikasi Ulang](#8-reclassification): kapan sistem harus diuji ulang dan bagaimana naik ke kelas lebih tinggi
