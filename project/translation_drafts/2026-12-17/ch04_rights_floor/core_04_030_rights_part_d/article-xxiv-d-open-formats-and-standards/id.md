<!-- locale: id -->
<!-- source-file-sha256: 30aaee79b095b24cbd057860d84040a195bccddc41fef8d7cb3a85d30ee36501 -->
<!-- canonical-section-sha256: 1214656add031928ceb02b4a24561889a28a36feaf97d0ef1d5a22353ed3e632 -->
<!-- source-title: Article XXIV-D: Open Formats and Standards -->
<!-- source-anchor: #article-xxiv-d-open-formats-and-standards -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Pasal XXIV-D: Format dan Standar Terbuka

*Secara sederhana: sistem sebaiknya memakai format, antarmuka, dan protokol terbuka yang dapat dibaca dan diterapkan siapa saja tanpa izin atau biaya, kecuali tidak ada pilihan terbuka yang memenuhi kebutuhan. Jalur keluar harus selalu mencakup format terbuka bila dapat digunakan. Aturan ini mengikat sistem, bukan individu yang memilih format untuk karyanya sendiri; format terbuka tidak berarti kontennya terbuka.*

Pasal ini menetapkan batas dasar format terbuka bagi sistem:

- **Mengutamakan keterbukaan:** Sistem sebaiknya menggunakan format, antarmuka, dan protokol terbuka. Kewajiban ini makin kuat seiring dampak material dan ketergantungan.
- **Makna terbuka:** Format, antarmuka, atau protokol bersifat terbuka apabila:
  - spesifikasi lengkapnya tersedia untuk umum;
  - siapa pun boleh menerapkannya tanpa izin, biaya, atau royalti; dan
  - tidak ada satu pihak pun yang dapat mengubahnya secara sepihak, atau pihak lain dapat dengan bebas membuat cabang dan memeliharanya jika pihak tersebut menghentikan dukungan.

  Format terdokumentasi yang gagal memenuhi salah satu uji ini dianggap tertutup untuk subpasal ini, meskipun tetap lebih baik daripada format tanpa dokumentasi.
- **Kewajiban menurut lapisan:**
  - **Keluar:** Jalur ekspor dan migrasi berdasarkan **Pasal XXIV-A** (*Hak Portabilitas*) harus menawarkan setidaknya satu format terbuka jika format itu dapat membawa data tanpa kehilangan material dalam struktur, metadata, hubungan, atau fidelitas.
  - **Interoperabilitas:** Batas integrasi menurut **Pasal XXIV-B** (*Batas Interoperabilitas Timbal Balik*) harus menggunakan standar dan protokol terbuka sebagai pilihan baku; pilihan tertutup hanya boleh digunakan jika dibenarkan menurut subpasal ini.
  - **Format internal dan asli:** Sistem sebaiknya mengutamakan format terbuka untuk penyimpanan dan format kerja asli. Format tertutup memerlukan alasan yang makin kuat seiring dampak material dan ketergantungan.
  - **Data untuk umum:** Data yang diterbitkan untuk akses publik—termasuk jenis O, E, dan W menurut **[Subcore 4-A — Jenis Data](subcore_04.010_data_types.md#subcore-4-a-data-types) dan [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling) (*Jenis dan penanganan informasi*)**—harus diterbitkan dalam format terbuka sebagai pilihan baku.
- **Format tertutup yang dibenarkan:** Format, antarmuka, atau protokol tertutup hanya dapat dibenarkan jika tidak ada alternatif terbuka yang memenuhi persyaratan material, seperti fidelitas, kinerja, keselamatan, keamanan, aksesibilitas, atau fungsi khusus. Jika digunakan, sistem harus:
  - mencatat alasan dalam bentuk yang dapat diaudit;
  - tetap menawarkan ekspor terbuka terbaik yang tersedia dan mengungkapkan hal yang hilang dalam ekspor itu;
  - mendokumentasikan format tertutup secukupnya agar migrasi dapat dilakukan, atau menitipkan dokumentasi tersebut kepada penyimpan independen; dan
  - meninjau pilihan secara berkala serta pada setiap sertifikasi atau validasi ulang yang berdampak material, seiring berkembangnya alternatif terbuka.

  Kemudahan, penghematan biaya operator, atau kedudukan pihak lama tidak dengan sendirinya membenarkan format tertutup. Format tertutup yang dampak utamanya menghalangi keluar atau beralih bertentangan dengan **Pasal XXIV-C** (*Aturan Anti-Penguncian*).
- **Transisi Adopsi:** Sistem yang sudah beroperasi saat subpasal ini pertama kali berlaku harus mengungkapkan rencana migrasi dan memenuhi kewajiban interoperabilitas, format internal, serta data publik dalam **satu tahun** sebagai ketentuan baku.
  - Para pengadopsi dapat menetapkan masa Transisi Adopsi yang berbeda untuk kelas sistem tertentu, dengan alasan yang dipublikasikan, melalui penggabungan [Bab Dua puluh tiga](core_22.000_incorporation.md).
  - Perpanjangan dalam keadaan yang meringankan hanya dapat diberikan melalui alasan terdokumentasi, dapat ditinjau, dan berbatas waktu berdasarkan persyaratan pembenaran yang berlaku.
  - Kewajiban keluar tidak tunduk pada Transisi Adopsi.
- **Cakupan dan batas:**
  - Subpasal ini mengikat sistem. Subpasal ini tidak mengarahkan individu untuk memilih format tertentu bagi karya mereka sendiri, meskipun mereka dianjurkan mengutamakan format terbuka. Sistem tidak boleh mewajibkan individu memakai format tertutup jika format terbuka memenuhi kebutuhan mereka.
  - Format terbuka tidak berarti konten terbuka. Kerahasiaan, enkripsi, dan perlindungan penanganan untuk setiap jenis data Subcore 4-A (*Jenis Data*) tetap berlaku.
  - Keterbukaan tidak mengesampingkan **Keselamatan**, **Kebenaran**, kerahasiaan yang dibenarkan, atau batasan keamanan, sesuai **Bab Dua §15.3** (*Aspirasi Keterbukaan*).

<details><summary><strong>Jejak</strong></summary>

- Hulu: [Bab Dua §15.3 Aspirasi Keterbukaan](core_02.040_stewardship_capacity_principles.md#153-openness-aspiration), [Bab Dua §7 Kebebasan](core_02.000_values_principles.md#7-freedom-bounded-agency), dan [§11 Struktur Pasar](core_02.010_values_principles_continuity_aim.md#11-market-structure).
- Baca bersama: [Pasal XX](#article-xx-comprehensibility-and-complexity-stewardship); [Pasal XXIV-A](#article-xxiv-a-portability-rights); [Pasal XXIV-B](#article-xxiv-b-reciprocal-interoperability-boundaries); [Pasal XXIV-C](#article-xxiv-c-anti-lock-in-rule); [Subcore 4-A](subcore_04.010_data_types.md#subcore-4-a-data-types); [CS-4.305](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-information-types-and-handling); CJS-3.130 §17.
</details>

<details><summary><strong>Definisi (O · M · A · C)</strong></summary>

- [Systemic Lock-In](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s912-systemic-lock-in) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#systemic-lock-in-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Proportionality](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)
</details>

**Berkas sebelumnya:** [core_04.020_rights_part_c.md](core_04.020_rights_part_c.md)

**Berkas berikutnya:** [core_04.040_rights_part_e.md](core_04.040_rights_part_e.md)
