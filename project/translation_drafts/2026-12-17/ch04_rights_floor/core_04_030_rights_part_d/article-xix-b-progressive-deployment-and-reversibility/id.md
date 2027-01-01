<!-- locale: id -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Pasal XIX-B: Penerapan Bertahap dan Keterbalikan
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: Prinsip: Bab Dua
  - [§4 Keselamatan](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Prinsip Pertukaran Inti](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), dan
  - [Subcore 8-B §4 Evaluasi Sertifikasi Seluruh Sistem](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) melalui
  - [Subcore 8-B §6 Evaluasi Lantai Hak dan Domain](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definisi (O · M · A · C)</span></strong></summary>

- [Keterbalikan](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Risiko](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [Proporsionalitas](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*Secara sederhana: sistem penting harus merilis perubahan secara bertahap, mencatat setiap langkah, dan menyediakan cara untuk membatalkannya. Sistem lokal kecil boleh berubah sering sekaligus selama peserta diberi tahu, perubahan buruk dapat dibalik dengan cepat, dan peserta tidak kehilangan hasil yang telah mereka bangun tanpa peringatan. Jika pembatalan penuh tidak mungkin, harus ada rencana untuk membatasi dampak atau memberi ganti rugi.*

Untuk sistem **Kelas A, Kelas B, dan Kelas C**, perubahan yang memperluas dampak sistem atau membuat lebih banyak pihak bergantung padanya harus dilaksanakan dalam tahapan tercatat. Setiap langkah harus dibenarkan dan dicatat, mengikuti **[CS-4.345 — Siklus hidup sistem](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)**, serta mencakup cara untuk membatalkan dan membatasi perubahan jika memungkinkan.

- **Perubahan sering (Kelas L):** Sistem Kelas L boleh merilis perubahan sering, bahkan setiap hari, tanpa peluncuran bertahap, jika:
  - peserta diberi tahu tentang perubahan yang berdampak material pada kemampuan, kepemilikan, atau aturan mereka selambat-lambatnya saat perubahan berlaku (catatan perubahan publik biasanya cukup);
  - perubahan buruk dapat dibalik atau diperbaiki dengan cepat;
  - perubahan tidak mengambil sesuatu yang telah diperoleh atau dibangun peserta—seperti kemajuan, kedudukan, barang bernilai, atau reputasi—tanpa pemberitahuan dan cara mengajukan sengketa; dan
  - perubahan yang dapat membawa dampak sistem melampaui lingkup terbatasnya, atau membuat peserta bergantung dengan cara yang sulit ditinggalkan, memicu evaluasi ulang kelas berdasarkan **CS-8.305** (*Mekanisme klasifikasi sistem*) dan **Subcore 8-A** (*Klasifikasi Sistem*). Sampai peninjauan selesai, perubahan mengikuti aturan kelas yang lebih tinggi.
- **Cara membatalkan (semua kelas):** Sistem harus menyediakan cara untuk membatalkan dampak buruk, sebanding dengan besarnya dampak yang dapat ditimbulkan. Cara ini mencakup:
  - mengembalikan versi sebelumnya;
  - membatasi dampak; dan
  - memulihkan atau mengganti kerugian, jika pembatalan penuh tidak memungkinkan.

  Untuk sistem Kelas L, menyimpan versi sebelumnya atau cadangan yang dapat dipulihkan sering kali cukup.
- **Jika rilis dapat membuat perbaikan mustahil (semua kelas):** Jika suatu rilis dapat menimbulkan [Kerugian yang Tidak Dapat Dipulihkan](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) atau secara permanen menghalangi pemulihan Lantai Hak atau persyaratan konstitusional lain, rilis tidak boleh dilakukan tanpa pencegahan prarilis yang lebih ketat—menunjukkan kebutuhan, alasan tidak ada pilihan yang dapat dibalik, dan perlindungan untuk membatasi risiko—serta mengungkapkan alasan tertulis kepada pemangku kepentingan terdampak sebelum rilis, berdasarkan [Bab Dua §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*Prinsip Pertukaran Inti*) dan [Keterbalikan](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) dalam Bab Tiga.
