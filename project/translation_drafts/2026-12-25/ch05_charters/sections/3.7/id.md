<!-- locale: id -->
<!-- source-file-sha256: 12b5f535466e3c1c5e2ebf2af9154889d3d47c89cfde218fdb504301e8c1000c -->
<!-- canonical-section-sha256: 437eade4d508ba33838b3a5709c04d491f139b8c40673647d874a98662d6afa0 -->
<!-- source-title: 3.7 The Process at a Glance -->
<!-- source-anchor: #37-the-process-at-a-glance -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 3.7 Proses sekilas

Diagram mengikuti satu Pihak Pengoperasi dari pertanyaan apakah kegiatannya berdampak material pada pihak lain, melalui penerbitan Piagam Sistem atau Piagam Institusi, hingga pemeliharaan ketepatannya. Jika masalah tidak diperbaiki dalam tenggat penyelesaian, proses piagam meneruskannya ke tinjauan yang diatur di luar bab ini. Bagian-bagian berikut menjelaskan tiap langkah dalam urutan yang sama.

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (non-operatif): membaca diagram</span></strong></summary>

> Intinya: tidak ada pihak yang memberikan Piagam Sistem atau Piagam Institusi, dan tidak seorang pun memerlukan izin untuk membentuk organisasi. Pihak Berpiagam yang kegiatannya berdampak material pada orang lain menerbitkan klaim kewenangannya dan pemegang setiap kursi; pemegang jabatan utamanya menjalani pemeriksaan. Pemegang jabatan yang gagal diganti atau penyebab kegagalannya diperbaiki, lalu Pihak Berpiagam melanjutkan kegiatan. Jika kegagalan belum diperbaiki saat tenggat penyelesaian berakhir, forum dapat meninjau Pihak Berpiagam dengan memulai dari langkah paling ringan yang melindungi pihak lain. Menurunkannya ke bawah Kelas L atau membubarkannya hanya dilakukan setelah langkah yang lebih ringan gagal. Pihak Berpiagam yang telah dibubarkan tidak boleh kembali selama kunci atasnya masih berlaku.
>
> Panah utuh menunjukkan jalur utama. Panah titik-titik menunjukkan pengecualian dan serah-terima yang diberi label bagian terkait. Kotak dengan garis ganda di kedua sisinya merupakan milik bab lain atau teks implementasi terinkorporasi. Diagram tidak menambah kewajiban, kursi, atau bidang; tidak satu pun langkah merupakan pemberian izin.

</details>

<br>

```mermaid
flowchart TB
    Q{"§3 Dapatkah kegiatan Anda berdampak material pada orang lain?<br/>(Kelas L atau lebih tinggi)"}
    C["§5, §6 Terbitkan Piagam Sistem atau<br/>Piagam Institusi<br/><br/>Tujuan, batas, pihak yang mengandalkan,<br/>pihak yang mengubah, pemegang setiap kursi"]
    H["§7 Terbitkan pernyataan pemegang jabatan<br/><br/>Pemegang jabatan utama, pengendali,<br/>dan bentuk imbalannya"]
    K["§9 Jaga agar tetap benar<br/><br/>Tinjau sesuai jadwal<br/>Perbaiki ketidakselarasan secara terbuka"]
    X[["Bab Delapan — Sertifikasi keselarasan<br/><br/>Memeriksa lingkup terhadap operasi nyata<br/><br/>Di luar bab ini"]]
    P["Kelas P: Piagam Sistem atau<br/>Piagam Institusi bersifat sukarela<br/><br/>Penerbitan tidak menciptakan kewajiban<br/>menurut bab ini<br/><br/>§4 Tak perlu izin untuk memulai"]
    D{"§7 Lulus pemeriksaan pembentukan?"}
    F["§8 Pemegang jabatan gagal dalam pemeriksaan<br/><br/>Perbaiki kegagalannya, bukan Pihak Berpiagam:<br/>ganti pemegang atau perbaiki penyebabnya<br/>Tenggat singkat untuk menjawab,<br/>tenggat lebih panjang untuk menyelesaikan"]
    W{"§8 Tenggat penyelesaian masih terbuka?"}
    R[["Subcore 12-C — Tinjauan struktural<br/><br/>Hanya forum yang memutuskan<br/>Langkah paling ringan yang melindungi orang lain<br/><br/>Subcore Bab Dua Belas"]]
    E[["Subcore 12-C — Perkecil di bawah Class L atau bubarkan<br/><br/>Pembubaran langkah terakhir<br/>§8.5 Pihak terbubar tidak dapat kembali selama kunci berlaku<br/><br/>Subcore Bab Dua Belas"]]
    Q -->|"Ya"| C
    Q -->|"Tidak"| P
    P -.->|"Menjadi material atau menyatakan patuh — §3"| C
    C --> H
    H --> D
    D -->|"Ya"| K
    D -.->|"Tidak"| F
    F --> W
    W -.->|"Ya: selesai, periksa kembali"| D
    W -.->|"Tidak: belum selesai — §8.7"| R
    R -.->|"Langkah lebih ringan gagal"| E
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
