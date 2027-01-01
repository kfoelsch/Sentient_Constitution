<!-- locale: id -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 95cd0cf785e74fbfefe99ddcef9fe66a284980ed9810d707c23c44f03c43ee84 -->
<!-- source-title: 8.1 Process Map -->
<!-- source-anchor: #81-process-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 8.1 Peta Proses

```mermaid
flowchart TB
    D["Bab 6<br/><br/>Independensi fungsional<br/>dan pemisahan tugas"]
    H["Bab 5<br/><br/>Piagam Sistem dan<br/>Piagam Institusi"]
    S["Bab 8<br/><br/>Sertifikasi keselarasan sistem"]
    I["Bab 9<br/><br/>Sertifikasi keselarasan institusi"]
    subgraph Q["Bab 10 · Catatan Status dan pengukuran"]
        direction LR
        E["Bukti tentang perilaku atau hasil<br/><br/>Diverifikasi menurut Subbab 3-A sampai 3-C"]
        C["Catatan kontribusi<br/><br/>dan pengukuran"]
        V["Catatan pelanggaran<br/><br/>dan pengukuran"]
    end
    subgraph N["Bab 10 sampai 13 · efek status"]
        direction LR
        U["Pengakuan, imbalan,<br/><br/>persetujuan kompetensi"]
        R["Kunci status,<br/><br/>koreksi dan pemulihan"]
    end
    M["Bab 14<br/><br/>Tinjauan pelanggaran anti-konstitusi"]
    L["Bab 12<br/><br/>Kunci Kepercayaan Anti-Konstitusi"]
    F["Forum Bab 15 dan 16<br/><br/>Supervisi, keberatan, dan tinjauan tepat waktu"]
    X["Bab 18 dan 19<br/><br/>Penegakan: melaksanakan perintah yang mengikat,<br/>penegakan khusus dalam batas"]
    D -.->|memisahkan kewenangan dalam peta kursi yang dipublikasikan| H
    H -->|memublikasikan ruang lingkup dan kursi institusi| I
    H -->|memublikasikan ruang lingkup dan kursi untuk sertifikasi| S
    D -.->|memisahkan kewenangan di setiap tahap| I
    D -.->|memisahkan kewenangan di setiap tahap| E
    D -.->|memisahkan kewenangan di setiap tahap| F
    C --> U
    V --> R
    M -->|hanya penetapan final| L
    V -->|temuan yang memenuhi syarat<br/>dan tuduhan| M
    S -->|bukti sertifikasi yang substansial| E
    I -->|bukti sertifikasi yang substansial| E
    E -->|kontribusi terverifikasi| C
    E -->|pelanggaran terverifikasi| V
    F -.->|menyupervisi semua tahap| E
    F -.->|menyupervisi sertifikasi institusi| I
    R -->|efek final dilaksanakan| X
    L -->|kunci dilaksanakan| X
    F -->|perintah dan hasil| X
    F -.->|meninjau penegakan| X
    style H fill:#1e293b,stroke:#2563eb,color:#ffffff
    style D fill:#1e293b,stroke:#2563eb,color:#ffffff
    style S fill:#1e293b,stroke:#16a34a,color:#ffffff
    style I fill:#1e293b,stroke:#16a34a,color:#ffffff
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style V fill:#1e293b,stroke:#db2777,color:#ffffff
    style U fill:#1e293b,stroke:#9333ea,color:#ffffff
    style R fill:#1e293b,stroke:#9333ea,color:#ffffff
    style M fill:#1e293b,stroke:#db2777,color:#ffffff
    style L fill:#1e293b,stroke:#9333ea,color:#ffffff
    style F fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
```

Alur ini tetap merupakan satu proses konstitusional karena setiap tahap meneruskan hasil yang terdefinisi dan dapat ditinjau. Alur ini tetap dibatasi secara konstitusional karena:

- [**Tetrad Konstitusional**](core_00.000_preamble.md#constitutional-tetrad) mewajibkan setiap tahap tetap partisipatif, diawasi, akuntabel, dan tepat waktu;
- [**Dua Tujuan Konstitusional**](core_00.000_preamble.md#two-constitutional-aims) mewajibkan proses ini melayani **Berkembang** dan **Kesinambungan** secara bersama-sama; dan
- Landasan Hak melarang setiap tahap mempersempit, mengelakkan, atau mengosongkan isi perlindungan yang tidak dapat ditawar.

Secara bersama-sama, aturan-aturan ini mengubah kewajiban konstitusional menjadi catatan dan keputusan yang dapat diperiksa, diajukan keberatan, diperbaiki, dan diandalkan oleh makhluk sadar dalam praktik, bukan hanya di atas kertas.
