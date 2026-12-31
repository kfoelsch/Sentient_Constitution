<!-- locale: id -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. Menentukan Kelas Sistem

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- **Pengarahan topik:**
  - [§3](#3-how-to-classify-a-system) (*Cara mengklasifikasikan sistem* — Bab Tiga (*Definisi Dasar*) memiliki makna; Subcore ini menerapkannya).
  - [§6](#6-dependency-types-dep-ap) (*Jenis ketergantungan* — sumbu ganda dengan katalog ini).
- **Hilir:**
  - **Aturan tiap kelas sistem:** [§5 Uji Kelas Sistem](#5-the-system-class-tests).
  - **Konsekuensi kelas sistem:** [§7 Kewajiban Tiap Kelas Sistem](#7-duties-for-each-system-class); [§8 Klasifikasi Ulang](#8-reclassification).
- **Baca bersama:**
  - **Definisi:**
    - [Dampak Material](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [Materialitas](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [Tata Kelola Sesuai Klasifikasi](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **Istilah pelaksanaan:**
      - [Risiko](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [Ketergantungan](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [Kegagalan Berantai](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [Sistemik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [Materialitas Sistemik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [Catatan Klasifikasi Sistem](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **Bagian terkait:**
    - [Bab Enam Belas §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*tingkat materialitas forum A/B/C/L/P — hanya kesamaan alfabet*).
    - [Subcore 9-A §6 Klasifikasi sebagai Pengelola](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS mengikuti kelas dampak dan Dep-A / Dep-B; Kelas C bersyarat).

</details>

<br>

*Secara sederhana: ini langkah 2 klasifikasi sistem. Mulai dari hasil risiko, bandingkan sistem dengan tiap kelas, lalu ambil kelas tertinggi yang sesuai.*

Bagian ini mengambil risiko, dampak, dan ketergantungan yang dinilai menurut [§3 Cara Mengklasifikasikan Sistem](#3-how-to-classify-a-system) dan menentukan **kelas dampak** sistem: seberapa parah dan struktural dampaknya serta kewajiban bersama yang berskala yang dipikulnya. Lakukan menurut urutan ini:

1. **Uji risiko dahulu:** LEQU tahunan yang berisiko menetapkan kelas terendah sistem ([§4.1 Garis Risiko](#41-risk-line)).
2. **Terapkan uji lain:** mulai dari Kelas A ([§5.1 Kelas A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) dan lanjutkan hingga Kelas P ([§5.5 Kelas P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **Ambil yang tertinggi:** jika beberapa kelas dapat sesuai, klasifikasi **tertinggi yang berlaku** mengatur. Gunakan bila risiko yang dapat dipercaya menyentuh:
   - **kritis bagi kelangsungan hidup** sistem
   - **mendasar** infrastruktur
   - **berskala besar** kesejahteraan sentien
4. **Jika tidak pasti:** kelola pada kelas tertinggi yang masuk akal sampai terselesaikan ([CS-8.305 §1.2 Klasifikasi dan Risiko Eksistensial](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
