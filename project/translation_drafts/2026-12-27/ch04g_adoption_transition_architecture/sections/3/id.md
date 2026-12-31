<!-- locale: id -->
<!-- source-file-sha256: 973c9455109ccbe6530c066ba40b2f33546b8447a9d468422828af3fd30c0a7e -->
<!-- canonical-section-sha256: a38727b4d3a430737a251801e72cfb370ed01c71598150acb1dd50143a26e38e -->
<!-- source-title: 3. Overview: The Five Pushes and the Phase-Gate Loop -->
<!-- source-anchor: #3-overview-the-five-pushes-and-the-phase-gate-loop -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-overview-the-five-pushes-and-the-phase-gate-loop"></a>
### 3. Gambaran Umum: Lima Upaya dan Siklus Gerbang Tahap

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [Pasal XXXIII](core_04.060_rights_part_g.md#article-xxxiii-adoption-transition-governance-continuity-and-re-baselining) (*Tata Kelola Transisi Adopsi, Kesinambungan, dan Penetapan Ulang Acuan*) dan [Pasal XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Makhluk Berindra yang Diakui dan Partisipasi Nonteritorial*).
- Baca bersama: [Gerbang Transisi Adopsi](definitions/subcore_03.continuity_adoption_and_transition.md#defo-i1-adoption-transition-gate).

</details>

<br>

*Secara sederhana, setiap Transisi Adopsi dimulai pada hari pertama dengan kewajiban menahan diri dan pengukuran awal, menjalankan lima upaya paralel sesuai keadaan nyata pengadopsi, memeriksa kemajuan melalui gerbang tahap terverifikasi, memakai jalur keluar yang sah bila gerbang tersendat, dan berakhir ketika Piagam Adopsi mengambil alih.*

Panah menunjukkan ketergantungan tiap upaya. Kelimanya berjalan paralel tanpa harus menunggu upaya sebelumnya selesai. Lingkaran A menandai tempat jalur keluar kembali ke **Upaya 1** (*Petakan Lanskap Lama*).

```mermaid
flowchart TB
    A2((A))
    Start(["Hari 1: dokumen pengadopsian berlaku<br/><br/>Kewajiban menahan diri mengikat, Catatan Transisi Adopsi dibuka, dan ukuran awal diambil."])

    P1["§4 Upaya 1: Petakan Lanskap Lama<br/><br/>Inventarisasi lembaga, sistem, pusat kekuasaan, kesenjangan, dan antarmuka eksternal yang ada"]
    P2["§5 Upaya 2: Petakan dan Jembatani Kualifikasi ke Peran Konstitusional<br/><br/>Petakan kredensial lama ke peran konstitusional dengan izin sementara, penghubung, dan jalur nonlama"]
    P3["§6 Upaya 3: Bangun Lembaga Publik Konstitusional<br/><br/>Dirikan kantor pendukung Bab Tujuh, forum, pengawasan, audit, dan pemulihan"]
    P5["§8 Upaya 5: Selaraskan Lembaga dan Sistem Baru sejak Hari Pertama<br/><br/>Selaraskan semua lembaga, sistem, dan perluasan material baru sejak Hari 1"]
    P4["§7 Upaya 4: Transisikan Lembaga dan Sistem Lama<br/><br/>Tetapkan piagam ulang dan pindahkan menurut prioritas tanpa jeda setahun, dengan Remediasi Aset bagi aset tak terperbaiki"]

    Culture["§9 Kemampuan, Tenaga Kerja, dan Kesiapan Warga<br/><br/>Pelatihan pengelola, literasi publik, serta kebiasaan menggugat dan melapor"]
    Gate{"§10 Gerbang terverifikasi dan pemeriksaan kesiapan penegakan"}
    Offramp["Pasal XXXIII-F: Jalur Keluar atau Penetapan Ulang Acuan<br/><br/>Perbaiki verifikasi yang rusak, sesuaikan tanggal atau penanggung jawab (jangan turunkan standar minimum atau ubah ukuran awal)"]
    End(["Operasi tetap: terbitkan Piagam Adopsi<br/><br/>Kewenangan sementara berakhir dan Catatan Transisi Adopsi diarsipkan"])
    A1((A))

    M["&nbsp;"]
    A2 ~~~~~ P4
    A2 --> P1
    Start --> P1
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start ~~~ M
    Start --> P2
    Start --> P5
    P1 --> P4
    P1 --> P3
    M ~~~ P3
    P2 --> P3
    P3 --> P4
    P3 --> Culture
    P3 --> P5
    P4 --> Gate
    P4 --> Culture
    P5 --> Culture
    P5 --> Gate
    Culture --> Gate
    Gate -- "Tersendat atau gagal" --> Offramp
    Gate -- "Kriteria terpenuhi" --> End
    Offramp --> A1

    style Start fill:#1e293b,stroke:#2563eb,color:#ffffff
    style P1 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P2 fill:#1e293b,stroke:#0f766e,color:#ffffff
    style P3 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P4 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style P5 fill:#1e293b,stroke:#16a34a,color:#ffffff
    style Culture fill:#1e293b,stroke:#0f766e,color:#ffffff
    style Gate fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Offramp fill:#1e293b,stroke:#9333ea,color:#ffffff
    style End fill:#1e293b,stroke:#2563eb,color:#ffffff
    style A1 fill:#1e293b,stroke:#64748b,color:#ffffff
    style A2 fill:#1e293b,stroke:#64748b,color:#ffffff
    style M fill:none,stroke:none,color:#111111
```

**Penyesuaian menurut jenis pengadopsi:** Kelima upaya tidak memiliki urutan seragam; bobotnya menyesuaikan keadaan awal pengadopsi:

- **Pengadopsi berorientasi virtual dan nonteritorial** ([Pasal XXV-E](core_04.040_rights_part_e.md#article-xxv-e-recognized-sentients-and-non-territorial-participation) (*Makhluk Berindra yang Diakui dan Partisipasi Nonteritorial*)): sering kali hanya sedikit lembaga publik lama yang perlu dipindah, sehingga:
- **Upaya 2** (*Petakan dan Jembatani Kualifikasi ke Peran Konstitusional*), **Upaya 3** (*Bangun Lembaga Publik Konstitusional*), dan **Upaya 5** (*Selaraskan Lembaga dan Sistem Baru sejak Hari Pertama*) menanggung beban utama; dan
- **Upaya 1** (*Petakan Lanskap Lama*) berfokus memetakan antarmuka dan titik gesekan dengan yurisdiksi luar yang belum mengadopsi.
- **Pengadopsi teritorial:** Badan adjudikasi, lembaga, utilitas, dan infrastruktur lama harus bermigrasi tanpa mengganggu kebutuhan pokok hidup, sehingga:
- **Upaya 1** (*Petakan Lanskap Lama*) dan **Upaya 4** (*Transisikan Lembaga dan Sistem Lama*) memikul beban kerja berat; dan
- **Upaya 2** (*Petakan dan Jembatani Kualifikasi ke Peran Konstitusional*), **Upaya 3** (*Bangun Lembaga Publik Konstitusional*), dan **Upaya 5** (*Selaraskan Lembaga dan Sistem Baru sejak Hari Pertama*) berjalan berdampingan.
- **Pengadopsi federasi dan parsial:** rezim anggota berbagi sebagian pekerjaan dan menjalankan sisanya sendiri:
- **dikoordinasikan antarrežim anggota:** standar kualifikasi bersama **Upaya 2** (*Petakan dan Jembatani Kualifikasi ke Peran Konstitusional*) dan lembaga publik bersama **Upaya 3** (*Bangun Lembaga Publik Konstitusional*); dan
- **dijalankan tiap anggota:** migrasinya sendiri menurut **Upaya 1** (*Petakan Lanskap Lama*) dan **Upaya 4** (*Transisikan Lembaga dan Sistem Lama*).
