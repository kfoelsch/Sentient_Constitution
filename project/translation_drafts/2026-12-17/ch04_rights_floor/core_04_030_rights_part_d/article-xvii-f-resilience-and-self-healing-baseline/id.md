<!-- locale: id -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Pasal XVII-F: Dasar Ketangguhan dan Pemulihan Mandiri

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Definisi (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">Implementasi nonoperatif</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*Dalam istilah sederhana: ketika terjadi masalah, sistem harus mengetahuinya, menghentikan penyebaran kerusakan, dan pulih. Namun, “memperbaiki diri” tidak boleh dipakai untuk menyembunyikan penyebab masalah, diam-diam mencabut hak siapa pun, atau melewatkan penyelidikan tentang penyebab kerusakan. Jika sistem tidak yakin perbaikan akan berhasil, sistem harus berhenti dengan aman alih-alih menebak.*

Pasal ini menetapkan dasar pemulihan, mulai dari deteksi hingga penutupan analisis akar penyebab:

- **Persyaratan:** Setiap sistem yang dicakup Pasal ini harus mampu pulih dari kegagalan. Semakin besar dampak sistem, semakin banyak pihak yang bergantung padanya, dan semakin tinggi risikonya, semakin kuat pemulihan yang diwajibkan. Ketentuan ini mengikuti [**§10 Desain Ketangguhan dan Pemulihan Mandiri**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) dalam **II** dan [**Pemulihan Mandiri**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) dalam **III**.
- **Kenali masalah tepat waktu:** Sistem wajib mendeteksi kesalahan, perlambatan, kerusakan parsial, dan pelanggaran batas konstitusional dengan cukup cepat dan terlihat untuk memenuhi standar pencatatan dalam **Pasal XVIII-A** (*Auditabilitas dan Bukti yang Dapat Diamati*) ([Auditabilitas](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). Ketentuan ini berlaku pada proses pemulihan itu sendiri, bukan hanya operasi normal.
- **Batasi kerusakan:** Pemulihan wajib membatasi penyebaran kegagalan. Selama pemulihan, sistem tidak boleh:
  - meneruskan kegagalan ke bagian lain atau ke sistem lain (lihat [Kegagalan Berantai](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - mengubah data tersimpan, kredensial, kewajiban, atau pengaturan milik sentien, operator, atau sistem lain **di luar** area yang dinyatakan rusak dan sedang diperbaiki;
    - Satu-satunya pengecualian adalah perubahan yang dicatat dan dapat ditelusuri kepada pelakunya berdasarkan **Pasal XVIII-A** (*Auditabilitas dan Bukti yang Dapat Diamati*) dan yang, apabila berdampak material terhadap pihak lain, disertai pemberitahuan, izin, atau serah terima yang sebanding dan dapat mereka gugat, selaras dengan **IV**; [XVIII-A](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)
  - memperluas kewenangannya sendiri — izin, akses, atau rentang tindakan yang dapat dilakukannya — melebihi kewenangan sebelum kegagalan.
- **Berhenti dengan aman jika ragu:** Apabila belum jelas bahwa perbaikan otomatis akan berhasil, sistem wajib berhenti dengan aman, mengisolasi masalah (karantina), atau menyerahkan kendali secara tertib, alih-alih mencoba perbaikan berdasarkan tebakan. Jika pilihan lainnya setara, pilih yang paling mudah dibatalkan, sesuai preferensi [Reversibilitas](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) dalam **Pasal XXI-B** (*Preferensi Auditabilitas, Gugatan, dan Reversibilitas*).
- **Jangan menutupi masalah:** Pemulihan otomatis tidak boleh menyembunyikan, menghapus, atau menunda bukti yang diperlukan untuk mengetahui penyebab kegagalan berdasarkan **Pasal XXI** (*Analisis Akar Penyebab dan Respons Adaptif*).
  - Setiap tindakan pemulihan, setiap upaya pemulihan, dan setiap upaya pemulihan yang ditahan atau dihalangi harus dicatat berdasarkan **Pasal XVIII-A** (*Auditabilitas dan Bukti yang Dapat Diamati*), dan semuanya dapat digugat (lihat [Kemungkinan untuk Digugat](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **Hak tetap terlindungi dalam mode terbatas:** Ketika sistem berjalan dalam mode terbatas atau cadangan, sistem tetap wajib melindungi Lantai Hak **IV**. Jika tidak mampu, sistem wajib mengeskalasi masalah secara terbuka, bukan diam-diam mengurangi perlindungan tersebut.
  - Pelemahan diam-diam terhadap perlindungan Lantai Hak atas nama “pemulihan mandiri” melanggar Konstitusi ini. Kasus tersebut tunduk pada **Pasal XVII-C** (*Larangan Kepercayaan Palsu dan Pengandalan yang Menyesatkan*) (larangan kepercayaan palsu) dan **Pasal XXXIII** (*Tata Kelola Transisi, Keberlanjutan, dan Penetapan Ulang Dasar*) (tata kelola transisi).
- **Batas bagi sistem yang bertindak sendiri:** Apabila sistem berotonomi tinggi memperbaiki dirinya, berlaku **Pasal XVII-E** (*Sistem Berotonomi Tinggi dan Integritas Proses yang Dimediasi Perangkat*).
  - Kuasa untuk pulih tidak boleh digunakan untuk menghindari hak siapa pun untuk menggugat (lihat [Kemungkinan untuk Digugat](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)), gugatan berdasarkan **Pasal XVII-A** (*Dasar Keandalan dan Keterpercayaan*), atau pemeriksaan independen berdasarkan **Pasal XVIII** (*Audit, Transparansi, dan Verifikasi Independen*).
- **Solusi sementara bukan perbaikan:** Jika pemulihan otomatis membuat sistem berjalan kembali tetapi cacat yang diketahui masih ada, status sistem bersifat sementara, bukan final. Sistem wajib memuat:
  - kewajiban terbuka untuk menemukan akar penyebab berdasarkan **Pasal XXI** (*Analisis Akar Penyebab dan Respons Adaptif*);
  - jadwal yang diungkapkan untuk perbaikan cacat tersebut, berdasarkan **Pasal XVIII-A** (*Auditabilitas dan Bukti yang Dapat Diamati*).
- **Tidak boleh menunda tanpa akhir:** Pengurangan beban kerja operator (lihat [Beban yang Dapat Dihindari](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) dan [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) tidak boleh dijadikan alasan untuk menunda tanpa batas perbaikan cacat yang berdampak material pada keselamatan atau Lantai Hak.
