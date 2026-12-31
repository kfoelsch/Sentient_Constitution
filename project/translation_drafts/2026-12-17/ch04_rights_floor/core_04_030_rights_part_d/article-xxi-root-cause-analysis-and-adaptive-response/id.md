<!-- locale: id -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### Pasal XXI: Analisis Akar Penyebab dan Respon Adaptif

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- **Bukti dan tantangan:** **Pasal XVIII** (*Audit, Transparansi, dan Verifikasi Independen*) dan **Pasal XVII-A** (*Dasar Keandalan dan Kepercayaan*) — catatan akar permasalahan harus tetap terbuka untuk diaudit dan ditentang tanpa mempersempit batasan tersebut.
- **Siklus hidup dan pemulihan:** **Pasal XIX** (*Siklus Hidup Sistem, Lingkungan, dan Reversibilitas*) — pemulihan otomatis tidak boleh menghilangkan bukti yang diperlukan untuk analisis akar penyebab, sesuai dengan preferensi Pasal ini untuk reversibilitas.
- **CS-4.325 / CS-4.345** — CS-4.325 (*Keberlanjutan adaptif dan ketahanan ekosistem*) dan CS-4.345 (*Siklus Hidup Sistem, Lingkungan, dan Reversibilitas*) — menerapkan respons adaptif tanpa menggantikan Batasan Hak yang disebutkan di sini.
</details>

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- [§4 Keamanan](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 Kebenaran](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [Tetrad Konstitusional](core_00.000_preamble.md#constitutional-tetrad) · [Dua Tujuan Konstitusi](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [Reversibilitas](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [Mempertaruhkan](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [Penangkapan Sistem](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definisi · Penilaian · Kepatuhan</span></strong></summary>

- [Materialitas](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Penangkapan Sistem](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [Anti-Penangkapan](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [Kemampuan Audit](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Kontestabilitas](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definisi · Penilaian · Kepatuhan</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*Dalam bahasa sederhana: **Pasal XXI** (*Analisis Akar Penyebab dan Respons Adaptif*) adalah lantai untuk menemukan masalah yang sebenarnya dan memperbaikinya dengan benar. Ketika sesuatu rusak, menurun, atau terus gagal, Anda berhak atas lebih dari siaran pers atau solusi tambal-sulam. Sistem harus mencari tahu penyebab nyata kerugian — termasuk penyebab yang muncul terlambat atau menumpuk dari waktu ke waktu — menangani penyebab itu jika mampu, dan meninggalkan catatan resmi yang dapat diperiksa dan digugat orang lain. Penahanan cepat diperbolehkan; perbaikan permanen tanpa diagnosis jujur tidak.*

Ketika degradasi, ketidakstabilan, atau risiko sistemik terdeteksi, masyarakat dan sistem mempunyai hak untuk melakukannya **ketelitian diagnostik dalam praktiknya** — bukan tanggapan simbolis. Ketelitian tersebut memerlukan identifikasi dan dokumentasi yang tepat waktu mengenai penyebab utama dan penyebab yang berkontribusi (termasuk penyebab langsung, tidak langsung, tertunda, atau kumulatif jika relevan secara material); evaluasi pluralistik atau independen jika sesuai dengan risiko yang ada; dan upaya perbaikan yang ditujukan pada penyebab, bukan gejala saja, dengan pengendalian sementara dan pemantauan jika diperlukan.

Pasal ini menyatakan **landasan konstitusional** untuk analisis akar penyebab dan respons adaptif di bawah [Dua Tujuan Konstitusi](core_00.000_preamble.md#two-constitutional-aims):

- **Maju:** Masyarakat yang terkena dampak kegagalan dapat mempelajari apa yang salah, mengambil bagian dalam diagnosis yang sebanding dengan dampaknya, dan menerima tindakan perbaikan yang ditujukan pada penyebab nyata – bukan respons simbolis, pengalihan kesalahan, atau perbaikan gejala saja yang membiarkan masalah mendasar tetap utuh.
- **Kontinuitas:** sistem beradaptasi terhadap degradasi dan risiko dengan cara yang mencegah terulangnya kembali ketika skala dan ketergantungan semakin mendalam — menjaga ketahanan, bukti, dan reversibilitas sementara koreksi diuji dan disempurnakan.

Pengejaran yang sah dilakukan melalui [Tetrad Konstitusional](core_00.000_preamble.md#constitutional-tetrad), diskalakan menjadi [taruhan materi](core_00.000_preamble.md#material-stake):

- **Partisipasi:** dalam melaporkan kegagalan, memberikan bukti, dan menantang diagnosis yang dangkal, terekam, atau tidak lengkap yang sebanding dengan dampak dan ketergantungan.
- **Pengawasan:** melalui analisis kausal yang terdokumentasi, evaluasi pluralistik atau independen ketika pengambilan risiko atau pertaruhan memerlukannya, dan bukti-bukti yang terpelihara menunjukkan bahwa pemulihan otomatis tidak boleh dihapuskan.
- **Akuntabilitas:** responden harus bertanggung jawab untuk mengatasi gejala saja, menekan penyelidikan akar penyebab, melebih-lebihkan kepercayaan diri, atau gagal menerapkan koreksi proporsional setelah penyebab diketahui.
- **Ketepatan waktu:** dalam diagnosis awal, penahanan sementara, pemantauan, dan upaya perbaikan sebelum penundaan akan menyebabkan kerusakan menyebar, penurunan bukti, atau kegagalan yang sama terulang kembali.

Ketelitian diagnostik harus tetap dapat diaudit dan ditantang. Itu harus konsisten dengan [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*Keberlanjutan adaptif dan ketahanan ekosistem*), dan dengan lingkungan pengujian dan verifikasi di bawah [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*Siklus Hidup Sistem, Lingkungan, dan Reversibilitas*) dan **Pasal XVIII-A** (*Kemampuan Audit dan Bukti yang Dapat Diamati*).
