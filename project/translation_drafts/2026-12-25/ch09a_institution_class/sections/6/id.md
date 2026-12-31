<!-- locale: id -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. Klasifikasi sebagai Pengampu

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu:
  - **Penyusunan dan peran:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*Kontrak Definisi Dua Lapis (Abstraksi Mengikat + Rincian Pemilik)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*pengantar definisi peran*);
    - [Pengampu sistem kritis](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Peran pengampuan](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **Kelas:**
    - [Subinti 8-A §6 Jenis Ketergantungan (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subinti 8-A §4 Menentukan Kelas Sistem](subcore_08.010_system_classification.md#4-finding-the-system-class).
- Hilir: [§7 Tingkat Kekritisan Pengampuan](#7-stewardship-criticality-levels); [CS-19.305 §13 Hubungan dengan Kelas Sistem](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- Baca bersama:
  - [Subinti 8-A §3.3 Jangka Waktu Kelangsungan Hidup](subcore_08.010_system_classification.md#33-survival-timeframes), [Subinti 8-G §9.1 Kegagalan dan Ketahanan](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), dan [Subinti 8-G §9.2 Kesinambungan](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*istilah integritas dan pengungkapan ketergantungan*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*Tingkat pengampuan sistem kritis*).

</details>

<br>

*Secara sederhana: status pengampu mengikuti kelas sistem dari hal yang benar-benar dijalankan, dipulihkan, atau dibatasi aksesnya. Kelas A atau B, atau ketergantungan Dep-A / Dep-B dari salah satunya, menjadikan organisasi Pengampu Sistem Kritis. Kelas C hanya jika menjadi titik hambatan. Empat pengujian di bawah membuktikan hubungan itu dan tidak membentuk skema klasifikasi kedua.*

Siapa yang tergolong pengampu ditetapkan oleh peran [Pengampu sistem kritis](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward). Bagian ini menambahkan pengujian tingkat sistem yang mengkhususkan peran tersebut. Beratnya kewajiban ditetapkan dalam [§7 Tingkat Kekritisan Pengampuan](#7-stewardship-criticality-levels).

Pengujian menggunakan [Catatan Klasifikasi Sistem](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) dari sistem terdampak, yaitu **kelas dampaknya** ([Subinti 8-A §4 Menentukan Kelas Sistem](subcore_08.010_system_classification.md#4-finding-the-system-class)) dan **jenis ketergantungannya** ([Subinti 8-A §6 Jenis Ketergantungan (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)). Keduanya tidak menciptakan skala kelas sistem terpisah. Aturan kepemilikan dan rantai terdapat dalam [CS-19.305 §13 Hubungan dengan Kelas Sistem](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).

Organisasi adalah **Pengampu Sistem Kritis** jika salah satu hal ini benar.

- **Mengampu sistem Kelas A atau Kelas B:** mengampu sistem berarti mengoperasikan, mengatur, memulihkan, atau memegang kewenangan material atasnya.
- **Mengampu ketergantungan Dep-A atau Dep-B dari sistem Kelas A atau Kelas B:** ini mencakup komponen terkonsentrasi, lapisan infrastruktur, atau jalur pemulihan yang diperlukan sistem tersebut untuk beroperasi, pulih, atau diatur. Lihat [Subinti 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) dan [Subinti 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency).
- **Mengampu sistem atau ketergantungan Kelas C dan memenuhi setidaknya satu indikator hubungan di bawah:** ini adalah kasus “Kelas C bersyarat”.
  - **Titik hambatan:** organisasi biasanya merupakan titik hambatan bagi pihak yang bergantung dari Kelas A atau B, atau bagi koordinasi Kelas C yang secara praktis tidak dapat digantikan makhluk sentien dalam waktu yang diwajibkan.
  - **Bahaya sebanding:** ini juga berlaku jika kegagalan atau penarikan organisasi akan merugikan pihak yang bergantung sebesar kegagalan Kelas B, sehingga mereka tidak dapat mempertahankan fungsi inti bahkan dalam mode terbatas.

Aturan lain yang mengikutinya.

- Pengoperasi Kelas C yang tidak memenuhi indikator hubungan tetap tunduk pada kewajiban biasa kelas sistemnya dalam [Subinti 8-G Kewajiban menurut Kelas Sistem](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class), tanpa tambahan **CS-19.305** (*Pengampuan sistem kritis*).
- Jika lapisan Kelas C telah menjadi sesuatu yang tidak dapat ditinggalkan fungsi Kelas A atau B, klasifikasikan ulang sistem menurut [Subinti 8-A §5.2 Kelas B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) dan terapkan praduga Kelas A atau B.
- Kelas L dan P sendiri tidak menjadikan organisasi pengampu.

**Indikator hubungan.** Salah satu indikator ini cukup untuk menunjukkan hubungan Kelas A/B atau Kelas C bersyarat. Tidak satu pun menggantikan penetapan kelas sistem.

- Organisasi memiliki kendali eksklusif atau sangat terkonsentrasi atas operasi, pemeliharaan, atau komponen kritis.
- Organisasi memegang keahlian, akses, atau kewenangan yang tidak dapat disediakan pihak lain untuk kesinambungan atau pemulihan.
- Organisasi menjadi titik hambatan dalam jalur intervensi, pengesampingan, atau pemulihan yang tidak dapat dilewati dalam waktu yang diwajibkan.
- Kegagalannya akan menimbulkan risiko tingkat sistem yang sebanding dengan kegagalan sebagian kelas sistem terdampak.

**Tidak setiap pemasok.** Pemasok [Subinti 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) atau [Subinti 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency), atau kontributor lain yang terbatas dan dapat diganti, tidak menjadi pengampu hanya karena muncul dalam rantai ketergantungan A/B.
