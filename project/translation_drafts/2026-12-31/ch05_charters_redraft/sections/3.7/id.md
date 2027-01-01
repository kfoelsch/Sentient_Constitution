<!-- locale: id -->
<!-- source-file-sha256: 47e37bcba9b846239888f7457311d86ae850169f089ab54968e71675b0a4c4dd -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2026-12-31; checked against the English by a separate Claude Sonnet pass -->

#### 3.7 Sekilas tentang Prosesnya

Bagan ini mengikuti satu Pihak Pengoperasi mulai dari pertanyaan apakah ia berdampak substansial bagi pihak lain, melalui publikasi Piagam Sistem atau Piagam Institusinya, hingga menjaganya tetap akurat. Jika suatu masalah tidak diperbaiki dalam tenggat penyelesaian, proses pembuatan piagam meneruskannya ke tinjauan yang diatur di luar bab ini. Bagian-bagian setelah ini menjelaskan setiap langkah dalam urutan yang sama.

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (tidak mengikat): cara membaca bagan</span></strong></summary>

> Dengan bahasa sederhana: tidak ada yang menganugerahkan Piagam Sistem atau Piagam Institusi, dan tidak seorang pun memerlukan izin untuk membentuk. Pihak Berpiagam yang kegiatannya berdampak substansial bagi pihak lain memublikasikan apa yang diklaimnya berwenang dilakukan dan siapa yang memegang setiap kursi, dan para pemegang jabatan kuncinya diperiksa. Pemegang jabatan yang tidak lolos diganti, atau penyebabnya diperbaiki, dan Pihak Berpiagam berjalan terus. Jika kegagalan itu masih belum diperbaiki ketika tenggat penyelesaian berakhir, forum boleh meninjau Pihak Berpiagam, dimulai dengan langkah paling ringan yang melindungi pihak lain. Memaksa Pihak Berpiagam menyusut hingga di bawah Kelas L, atau membubarkannya, hanya dilakukan jika langkah-langkah yang lebih ringan gagal. Pihak Berpiagam yang telah dibubarkan tidak boleh kembali selama kunci atasnya masih berlaku.
>
> Panah utuh adalah jalur utama. Panah putus-putus adalah pengecualian dan penyerahan, yang diberi label dengan bagian yang mengaturnya. Kotak dengan garis ganda di sisinya termasuk bab lain atau teks implementasi yang digabungkan. Bagan ini tidak menambah kewajiban, kursi, atau bidang isian apa pun, dan tidak ada langkah di dalamnya yang merupakan pemberian izin.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Dapatkah apa yang Anda lakukan berdampak substansial bagi orang lain?<br/>(Kelas L atau lebih tinggi)"}
    C["§5, §6 Publikasikan Piagam Sistem atau<br/>Piagam Institusinya<br/><br/>Tujuan, batas, siapa yang mengandalkannya,<br/>siapa yang mengubahnya, siapa yang memegang setiap kursi"]
    H["§7 Publikasikan pernyataan pemegang jabatan<br/><br/>Siapa yang memegang jabatan kunci, siapa yang mengendalikan<br/>mereka, bagaimana mereka diberi imbalan"]
    K["§9 Jaga agar tetap benar<br/><br/>Tinjau sesuai jadwal<br/>Perbaiki setiap ketidakcocokan secara terbuka"]
    X[["Bab 8 — Sertifikasi keselarasan<br/><br/>Memeriksa ruang lingkup terhadap pengoperasian nyata<br/><br/>Di luar bab ini"]]
    P["Kelas P: Piagam Sistem atau<br/>Piagam Institusi bersifat sukarela<br/><br/>Memublikasikannya tidak menimbulkan kewajiban<br/>menurut bab ini<br/><br/>§4 Anda tidak memerlukan izin siapa pun untuk memulai"]
    D{"§7 Apakah lolos pemeriksaan pembentukan?"}
    F["§8 Seorang pemegang jabatan tidak lolos pemeriksaan pembentukan<br/><br/>Perbaiki kegagalannya, bukan Pihak Berpiagamnya:<br/>ganti pemegang jabatan, atau perbaiki penyebabnya<br/>Tenggat pendek untuk menjawab,<br/>tenggat lebih panjang untuk menyelesaikannya"]
    W{"§8 Apakah tenggat penyelesaian masih terbuka?"}
    R[["Subbab 12-C — Tinjauan struktural<br/><br/>Hanya forum yang memutuskan<br/>Langkah paling ringan yang melindungi pihak lain<br/><br/>Subbab dari Bab 12"]]
    E[["Subbab 12-C — Menyusut di bawah Kelas L, atau membubarkan<br/><br/>Pembubaran hanya sebagai langkah terakhir<br/>§7.5 Pihak Berpiagam yang dibubarkan tidak boleh<br/>kembali selama kunci masih berlaku<br/><br/>Subbab dari Bab 12"]]
    Q -->|"Ya"| C
    Q -->|"Tidak"| P
    P -.->|"Menjadi berdampak substansial, atau mengklaim kepatuhan — §3"| C
    C --> H
    H --> D
    D -->|"Ya"| K
    D -.->|"Tidak"| F
    F --> W
    W -.->|"Ya: terselesaikan, periksa lagi"| D
    W -.->|"Tidak: masih belum terselesaikan — §8.7"| R
    R -.->|"Langkah yang lebih ringan gagal"| E
    K -.->|"§9"| X
    style Q fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#2563eb,color:#ffffff
    style H fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#1e293b,stroke:#2563eb,color:#ffffff
    style X fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#db2777,color:#ffffff
    style F fill:#1e293b,stroke:#db2777,color:#ffffff
    style W fill:#1e293b,stroke:#db2777,color:#ffffff
    style R fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#16a34a,color:#ffffff
```
