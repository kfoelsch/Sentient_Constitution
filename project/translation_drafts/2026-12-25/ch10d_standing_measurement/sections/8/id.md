<!-- locale: id -->
<!-- source-file-sha256: b490b6dd860c73c0e127655e13b1c8c8f4dbb6d538b1011ab719b62659459dac -->
<!-- canonical-section-sha256: 9ca49a8038abfb0ecb9ea4ba02bf90e5fb097d599954be66c90e88278cbecbbc -->
<!-- source-title: 8. Unified Proportional LEQU Scale — Contribution and Violation Axes -->
<!-- source-anchor: #8-unified-proportional-lequ-scale--contribution-and-violation-axes -->
<!-- translation-status: AI-assisted, unreviewed -->

### 8. Skala LEQU proporsional terpadu — Sumbu Kontribusi dan Pelanggaran

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (tidak mengikat), cara urutan lima kali lipat bekerja</span></strong></summary>

> Skala memakai urutan lima kali lipat dengan patokan `s` = 7 = satu LEQU. Pada kedua sumbu, besaran minimum slot `s` untuk slot 2 sampai 9 adalah `5^(s−7)` LEQU, slot 1 mulai dari nol. Pelaksanaan yang diadopsi dapat menerbitkan ambang angka dan contoh kalibrasi. Slot 1 mencakup dasar konstitusional terverifikasi pada Sumbu Kontribusi dan kerugian terverifikasi di bawah ambang positif pertama pada Sumbu Pelanggaran. Ketiadaan kontribusi atau pelanggaran sendiri bukan catatan `s` = 1.
>
> **Patokan yang mudah dipahami.** Gunakan umur manusia 80 tahun sebagai contoh kalibrasi. Baca kolom tengah ke atas sebagai manfaat setara hidup penuh, waktu yang dapat dipakai, atau tambahan sumber daya dan kapasitas sesuai hak, dan ke bawah sebagai kerugian, perampasan, pemborosan, atau penghalangan setara. Jumlah sumber daya sendiri tidak dihitung, hasil konstitusional yang dihasilkan atau dicegah yang menentukan.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [§6 Tata Slot dan Penskalaan Bersama](#6-slot-grammar-and-shared-scaling).
- Baca bersama: [§7 Masukan Konstitusional untuk Penetapan Sumbu](#7-constitutional-inputs-to-axis-assignment).

</details>

<br>

*Secara sederhana, **Tabel 2** menempatkan kontribusi dan pelanggaran terverifikasi pada skala dampak proporsional yang sama. Slot lebih tinggi berarti manfaat atau kerugian konstitusional terpadu lebih besar. Catatan Status dan sumbu tetap terpisah, skala bersama membandingkan besaran, bukan nilai moral, dan tidak pernah mengizinkan bantuan membatalkan kerugian.*

Bagan mengikuti satu penetapan slot dari awal hingga akhir. Bagan menunjukkan urutan pengerjaan langkah yang berbeda dari urutan daftar di bawah, daftar menyatakan tiap aturan.

```mermaid
flowchart TB
    subgraph PRE["Gunakan Tabel 2 hanya setelah ketiganya selesai"]
        direction LR
        P1["Pertanyaan 1<br/><br/>Memastikan yang<br/>terjadi"]
        P2["§3–§5, §6.2 Pertanyaan 2<br/><br/>Mengukur manfaat<br/>atau kerugian terverifikasi"]
        P3["§7 Sumber konstitusional<br/><br/>Sumber yang diperlukan<br/>diidentifikasi"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensi penskalaan<br/><br/>Kedalaman, cakupan makhluk,<br/>kerentanan, durasi,<br/>daya tahan atau<br/>ketakterpulihan, jangkauan,<br/>dan kekritisan konstitusional"]
    K["Konsekuensi terverifikasi<br/><br/>Dinilai penuh melalui<br/>dimensi penskalaan<br/>Cedera fisik,<br/>trauma psikologis,<br/>dampak koersif,<br/>perampasan atau bahaya<br/>bagi kebebasan, kerugian<br/>kumulatif, manfaat atau<br/>kerugian sah lainnya"]
    E["Terapkan Proporsionalitas<br/><br/>Taksir dampak LEQU<br/>terpadu<br/>Dimensi membentuk perkiraan,<br/>bukan tambahan slot mandiri"]
    A["Tetapkan satu slot<br/><br/>Dari perkiraan terpadu<br/>dengan Tabel 2<br/>Jelaskan pengaruh tiap dimensi<br/>material dan mengapa dimensi<br/>yang dikesampingkan<br/>tidak menentukan"]
    M["Setiap penetapan harus<br/>memenuhi<br/><br/>Keterlacakan, auditabilitas,<br/>hak menggugat dan<br/>Batas Minimum Hak<br/>Kontribusi juga harus<br/>tidak mengalihkan beban<br/>dan selaras konstitusi"]
    D["Catat sifat perilaku<br/><br/>Sebagai deskriptor<br/>terlacak terpisah<br/>Dapat menentukan atribusi,<br/>intensitas peninjauan,<br/>perlindungan, pemulihan atau penetapan Bab Tiga Belas"]
    G["Jangan naikkan atau turunkan slot<br/><br/>Hanya karena perilaku memiliki<br/>kewajiban, kelalaian, niat,<br/>penyembunyian, pengulangan,<br/>pemberatan, paksaan, kekerasan,<br/>bahaya kebebasan, keterperbaikan<br/>atau hasil yang diutamakan<br/>Jangan simpulkan sifat dari besaran<br/>atau gantikan besaran terverifikasi dengannya"]
    Q{"Apakah konsekuensi terverifikasi<br/>mengubah dampak LEQU<br/>terpadu?"}
    Y(["Slot hanya berubah<br/>sejauh perkiraan<br/>berubah"])
    N(["Sifat perilaku<br/>tidak mengubah slot"])
    PRE --> Dm
    PRE --> K
    Dm --> E
    K --> E
    E --> A --> M
    M --> D
    M --> G
    D --> Q
    G --> Q
    Q -->|Ya| Y
    Q -->|Tidak| N
    style PRE fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style P1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style P3 fill:#1e293b,stroke:#64748b,color:#ffffff
    style Dm fill:#1e293b,stroke:#64748b,color:#ffffff
    style K fill:#1e293b,stroke:#64748b,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style A fill:#1e293b,stroke:#db2777,color:#ffffff
    style M fill:#1e293b,stroke:#ea580c,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style G fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Y fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#64748b,color:#ffffff
```

Terapkan **Proporsionalitas** untuk menaksir dampak LEQU terpadu dari kedalaman, cakupan makhluk, kerentanan, durasi, daya tahan atau ketakterpulihan, jangkauan, dan kekritisan konstitusional. Dimensi ini membentuk perkiraan LEQU, bukan bonus slot mandiri.

- **Urutan dan slot:**
  - Gunakan **Tabel 2** setelah Pertanyaan 1 memastikan kejadian, Pertanyaan 2 mengukur manfaat atau kerugian terverifikasi, **bagian 3–5 dan 6.2** diterapkan, dan sumber konstitusional yang diwajibkan **bagian 7** diidentifikasi.
  - Tetapkan satu slot dari perkiraan LEQU terpadu.
    - Jelaskan pengaruh tiap dimensi penskalaan material pada perkiraan dan mengapa dimensi yang diabaikan tidak menentukan.
    - Setiap penetapan harus memenuhi:
      - keterlacakan;
      - auditabilitas;
      - kemungkinan digugat; dan
      - Batas Minimum Hak yang berlaku.
    - Kontribusi juga harus memenuhi syarat tidak mengalihkan beban dan keselarasan konstitusional.
- **Sifat dan konsekuensi:**
  - Catat fakta sifat perilaku sebagai deskriptor terpisah yang terlacak, jangan sebagai perubahan slot ([§4.2.2 Pencatatan Cara Kerugian Disebabkan](#422-how-the-way-a-harm-was-caused-is-recorded)).
  - Nilai sepenuhnya konsekuensi terverifikasi dari tindakan atau rangkaian perilaku melalui dimensi penskalaan material, termasuk:
    - **Tubuh dan mental:**
      - cedera fisik;
      - trauma psikologis;
    - **Paksaan dan kebebasan:**
      - dampak koersif;
      - perampasan atau bahaya bagi kebebasan;
    - **Kumulatif dan lainnya:**
      - kerugian kumulatif; dan
      - manfaat atau kerugian lain yang diakui secara konstitusional.
  - Jangan menyimpulkan sifat perilaku dari besaran atau menggantikan besaran terverifikasi dengannya.

**Tabel 2** mencantumkan sembilan slot berurutan. Tiap baris memberi nomor slot `s`, banyaknya manfaat tambahan atau kerugian yang dikenakan untuk mencapai slot itu (umur manusia 80 tahun sebagai contoh kalibrasi), dan nama slot pada tiap sumbu. Ambang sama pada kedua sumbu, tetapi namanya terpisah. Slot kontribusi dan pelanggaran adalah catatan berbeda dan tidak pernah saling mengimbangi.

| `s` | Kalibrasi manusia 80 tahun, manfaat ditambah / kerugian dikenakan | Sumbu Kontribusi | Sumbu Pelanggaran |
| ---: | --- | --- | --- |
| 1 | Kurang dari sekitar **9 hari** | **Kontribusi Dasar Minor** — Pemenuhan batas konstitusional terverifikasi untuk cakupan penilaian; peningkatan terukur tetap di bawah `s` = 2. | **Dampak Konstitusional Minor** — Kerugian atau gangguan operasional terverifikasi di bawah `s` = 2, termasuk cacat formal tanpa kerugian substantif terbukti. |
| 2 | Sekitar **9–47 hari** | **Kontribusi Dasar Kecil** — Kinerja andal dan terbatas di atas batas minimum pada tingkat dampak ini. | **Dampak Konstitusional Kecil** — Kerugian terbatas terverifikasi pada tingkat dampak ini. |
| 3 | Sekitar **47 hari–8 bulan** | **Kontribusi Positif Substansial** — Manfaat yang dapat dibuktikan melampaui dasar pada tingkat ini. | **Dampak Konstitusional Substansial** — Kerugian substansial terverifikasi pada tingkat ini. |
| 4 | Sekitar **8 bulan–3,2 tahun** | **Kontribusi Positif Penting** — Manfaat terverifikasi yang lebih dalam, tahan lama, berulang, tanggap kerentanan, atau lebih luas. | **Dampak Konstitusional Penting** — Kerugian konstitusional signifikan terverifikasi. |
| 5 | Sekitar **3,2–16 tahun** | **Kontribusi Positif Penatalayanan Serius** — Penatalayanan, koordinasi, pemeliharaan, perbaikan tahan lama, atau manfaat berkelanjutan sebanding. | **Dampak Konstitusional Serius** — Kerugian konstitusional serius terverifikasi. |
| 6 | Sekitar **16–80 tahun** | **Kontribusi Positif Penatalayanan Utama** — Manfaat besar terverifikasi mendekati satu LEQU. | **Dampak Konstitusional Besar** — Kerugian besar terverifikasi mendekati satu LEQU. |
| 7 | Sekitar **1–5 masa hidup** (**80–400 tahun**) | **Juara Diakui** — Setidaknya satu LEQU manfaat terverifikasi yang selaras konstitusi. | **Dampak Konstitusional Berat** — Setidaknya satu LEQU kerugian konstitusional terverifikasi. |
| 8 | Sekitar **5–25 masa hidup** (**400–2.000 tahun**) | **Juara Terhormat** — Manfaat terverifikasi yang secara material melampaui `s` = 7. | **Dampak Konstitusional Parah** — Kerugian terverifikasi yang secara material melampaui `s` = 7. |
| 9 | Setidaknya **25 masa hidup** (**2.000+ tahun**) | **Juara Teladan** — Manfaat terverifikasi yang secara material melampaui `s` = 8. | **Dampak Konstitusional Katastrofik** — Kerugian terverifikasi yang secara material melampaui `s` = 8. |

<details>
<summary><strong><span style="color: #2563eb;">Catatan interoperabilitas pelaksanaan</span></strong></summary>

> Bagian ini memuat bahan interoperabilitas bagi pelaksana. Ini mendukung kategori operatif berkas ini dan tidak menciptakan sistem kategori paralel.

Kolom yang dapat dibaca mesin untuk tampilan slot (`sub_tier`, `sub_tier_display`, dan kolom tampilan terkait) ditetapkan dalam [CH06_NINE_SLOT_STANDING_SCALE.md](implementation/CH06_NINE_SLOT_STANDING_SCALE.md) dan [ch06_nine_slot_constants.json](implementation/ch06_nine_slot_constants.json). Peta empat pita pelaksanaan tetap alat interoperabilitas dan tidak menambah kolom pita utama pada **Tabel 2** operatif.

Metode rujukan dan contoh penetapan slot, termasuk bagi makhluk berbobot, titik simpan keadaan, dan tanpa mortalitas tetap, ada di [LEQU_CALIBRATION_REFERENCE.md](implementation/LEQU_CALIBRATION_REFERENCE.md). Perhitungan itu tidak dapat menggantikan ambang bersama dan aturan penetapan proporsional dalam **bagian 8**, menetapkan catatan aktif, atau memutuskan siapa yang dihitung.

Pelaksanaan yang diadopsi dapat menerbitkan perkiraan LEQU dan label tampilan berindeks. Alat ini tidak boleh menggantikan ambang bersama dan aturan penetapan proporsional dalam **bagian 8** atau perlindungan penetapan Bab Empat Belas, kecuali melalui perubahan **dokumen yang sesuai**.

</details>
