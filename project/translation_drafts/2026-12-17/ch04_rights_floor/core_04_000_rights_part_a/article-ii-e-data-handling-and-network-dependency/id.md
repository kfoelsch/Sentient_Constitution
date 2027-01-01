<!-- locale: id -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Pasal II-E: Penanganan Data dan Ketergantungan Jaringan

<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu: Prinsip: Bab Dua
  - [§4 Keselamatan](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 Prinsip Pertimbangan Inti](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [Subinti 8-B §4 Evaluasi Sertifikasi Seluruh Sistem](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) melalui
  - [Subinti 8-B §6 Evaluasi Batas Hak dan Ranah](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- Baca bersama: [Pasal XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*Hak Portabilitas*).
- Baca bersama: **[Subinti 4-A — Jenis Data](subcore_04.010_data_types.md#subcore-4-a-data-types)**, khususnya [Subinti 4-B §7.2 Pengumpulan Kritis bagi Kontinuitas dan Kemampuan Ekspor](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); Catatan Jenis Data Sistem disimpan menurut [CS-4.305 §8 Tata Kelola Catatan Jenis Data Sistem](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- Baca bersama: **CJS-3.130 §17** (*Ketentuan interoperabilitas, portabilitas, dan integritas keluar*) · **CJS-3.130 §18** (*Ketentuan retensi data dan integritas siklus hidup*).
- Baca bersama: [Pasal IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*Hak atas Data Pengalaman dan Turunan*) — Kepemilikan data dan bagian sentien lain dalam data yang sama.
- Baca bersama: **Pasal XVIII** (*Audit, Transparansi, dan Verifikasi Independen*) · [Pelestarian Bukti](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — Catatan yang tidak boleh digagalkan oleh penghapusan.
- Baca bersama: **Pasal XXXIII-A** (*Adopsi Bertahap dan Kontinuitas Batas Hak*) ([Pelestarian di atas penghapusan bagi kemungkinan sentien](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definisi (O · M · A · C)</span></strong></summary>

- [Ketergantungan](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Materialitas](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [Keniscayaan](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [Privasi (Informasional)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [Persetujuan](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*Setiap produk yang mengumpulkan data tentang Anda harus memberi tahu apa yang dikumpulkan, mengapa, dan cara menghapusnya. Produk harus menghapusnya ketika diminta, kecuali jika catatan harus disimpan untuk melindungi orang lain atau meminta pertanggungjawaban. Jika produk membutuhkan server operator untuk bekerja, operator harus menyatakannya sejak awal dan tidak menjebak data Anda.*

Pasal ini menetapkan batas minimum penanganan data produk, pemberitahuan pengumpulan, penghapusan, dan ketergantungan jaringan.

- **Penanganan data:** Operator harus mengklasifikasikan dan menangani data menurut Pasal ini sebagaimana diwajibkan [Subinti 4-A — Jenis Data](subcore_04.010_data_types.md#subcore-4-a-data-types), termasuk:
  - aturan pemberitahuan dan penghapusan dalam [Subinti 4-B §7.3 pemberitahuan pengumpulan dan penghapusan](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion); dan
  - aturan ekspor kritis bagi kontinuitas dalam [Subinti 4-B §7.2 pengumpulan kritis bagi kontinuitas dan kemampuan ekspor](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability).

- **Pemberitahuan pengumpulan data:** Produsen dan operator produk, perangkat, atau layanan apa pun yang mengumpulkan, menyimpulkan, atau mengirim data tentang sentien harus memberi tahu sebelum pengumpulan dimulai dalam bentuk yang mudah ditemukan dan dipahami: data yang dikumpulkan/disimpulkan; tujuan tiap jenis; penerimanya; lama penyimpanan; serta cara melihat dan meminta penghapusan. Kedalaman pemberitahuan sebanding dengan materialitas dan sensitivitas data, tetapi tidak ada produk pengumpul data yang dikecualikan. Data tidak boleh dipakai untuk tujuan yang tidak diungkapkan. Tujuan baru memerlukan pemberitahuan baru terlebih dahulu dan, bila Persetujuan diwajibkan, persetujuan baru.

- **Hak penghapusan:** Sentien dapat meminta penghapusan data tentang dirinya, termasuk data yang diturunkan atau disimpulkan darinya. Setelah permintaan diajukan, operator wajib:
  - hapus data dalam jangka waktu yang diumumkan:
    - **Batas maksimum:** selambat-lambatnya **14 hari**, batas luar Tingkat B dalam [Bab Enam belas §5 Penyelesaian Tepat Waktu, Tingkat Materialitas, dan Disiplin Antipenundaan](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Klasifikasi urgensi dan skala waktu*), apa pun kelas operator atau sistemnya. Jangka ini batas maksimum, bukan sasaran;
    - **Lebih cepat bila dampak buruk berlanjut:** jika keberadaan data itu sendiri menimbulkan dampak buruk dalam perkara Tingkat A atau B, sasaran penerimaan tingkat yang sesuai berlaku;
    - **Penahanan:** jika penahanan yang sah mencakup data, atau data terkait perkara yang masih terbuka, waktu penghapusan berhenti dan dilanjutkan dari titik sebelumnya saat penahanan berakhir atau perkara ditutup. Operator harus memberi tahu pemohon tentang penghentian dan alasannya dalam sasaran penerimaan tingkat yang sesuai.
- meneruskan permintaan kepada semua pihak yang menerima data; dan
- mengonfirmasi data apa yang telah dihapus.

Penghapusan harus nyata: menyembunyikan, menandai, atau menangguhkan data tetapi tetap membuatnya dapat digunakan bukanlah penghapusan. Jika penghapusan penuh secara teknis tidak mungkin, data harus dianonimkan secara permanen dan tidak dapat dipulihkan.

Operator hanya boleh menyimpan data jika **Kebutuhan** mengharuskannya untuk salah satu alasan berikut:
- pelestarian bukti, audit, atau penahanan yang sah berdasarkan **Pasal XVIII** (*Audit, Transparansi, dan Verifikasi Independen*) dan [Pelestarian Bukti](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation);
- hak milik sentien lain atas data yang sama berdasarkan **Pasal IX-B** (*Hak atas Data Pengalaman dan Turunannya*);
- catatan resmi yang wajib disimpan menurut Konstitusi ini, seperti [Catatan Tindakan](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [Catatan Tetap](definitions/subcore_03.accountability_standing.md#defa312-standing-record), dan catatan yang diperlukan untuk [Integritas Atribusi](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
- kewajiban pelestarian berdasarkan **Pasal XXXIII-A** (*Adopsi Bertahap dan Keberlanjutan Lantai Hak*) jika indikator sentiens yang kredibel tercatat; atau
- fungsi produk yang masih diinginkan sentien, dengan data disimpan hanya atas **Persetujuan** berkelanjutan sentien. Permintaan penghapusan menarik persetujuan itu untuk data yang dicakup.

Data yang disimpan harus dibatasi pada apa yang diperlukan oleh alasan tersebut dan tidak digunakan untuk hal lain. Sentien harus diberi tahu data apa yang disimpan, alasannya, dan lamanya; ia dapat menggugat keputusan itu berdasarkan **Pasal XVII-A** (*Landasan Keandalan dan Kepercayaan*).

- **Ketergantungan jaringan:** Untuk produk yang penggunaan inti sahnya bergantung pada layanan jaringan yang dikendalikan operator, sebelum komitmen yang mengikat secara material, operator harus mengungkapkan sesuai materialitas dan ketergantungan: apa yang memerlukan akses operator berkelanjutan; apa yang menurun atau gagal jika layanan berakhir; lokasi data; portabilitas yang tersedia; dan langkah kesinambungan. Data sentien yang penting bagi kesinambungan tidak boleh dikumpulkan atau disimpan dalam bentuk yang tak dapat diekspor, dimigrasikan, atau dipindahkan lewat jalur yang diungkapkan. Pengecualian berlaku jika Keniscayaan mensyaratkan kerahasiaan, keamanan, atau nonpengungkapan yang sah; keterbatasan, cakupannya, dan jalur ekspor pengganti yang sah harus diungkapkan sebelum komitmen.
