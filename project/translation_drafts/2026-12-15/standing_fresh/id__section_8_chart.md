<!-- Unreviewed §8 chart. Source subcore_10.040_standing_measurement.md; SHA-256 45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8. Source topology and styles retained. -->

```mermaid
flowchart TB
    subgraph PRE["Gunakan Tabel 2 hanya setelah ketiganya selesai"]
        direction LR
        P1["Pertanyaan 1: pastikan apa yang terjadi"]
        P2["§3–§5, §6.2 Pertanyaan 2: ukur manfaat atau kerugian<br/>terverifikasi"]
        P3["§7 Sumber konstitusional: identifikasi sumber wajib"]
        P1 ~~~ P2 ~~~ P3
    end
    Dm["Dimensi skala: kedalaman, cakupan sentien, kerentanan,<br/>durasi, daya tahan atau ketakterbalikan, jangkauan dan<br/>kekritisan konstitusional"]
    K["Nilai penuh akibat terverifikasi melalui dimensi skala:<br/>cedera fisik, trauma psikologis, pemaksaan, perampasan<br/>atau bahaya kebebasan, kerugian kumulatif dan manfaat atau<br/>kerugian lain yang diakui"]
    E["Terapkan proporsionalitas untuk estimasi dampak LEQU<br/>terpadu. Dimensi membentuk estimasi, bukan bonus slot<br/>independen"]
    A["Tetapkan satu slot dari estimasi terpadu memakai Tabel 2.<br/>Jelaskan pengaruh setiap dimensi material dan mengapa yang<br/>diabaikan tidak menentukan"]
    M["Setiap penetapan harus dapat ditelusuri, diaudit, digugat<br/>dan memenuhi Lantai Hak. Kontribusi juga tidak boleh<br/>membebankan ke luar dan harus selaras konstitusi"]
    D["Catat sifat perilaku secara terpisah dan dapat ditelusuri.<br/>Sifat dapat mengendalikan atribusi, intensitas tinjauan,<br/>pengamanan, pemulihan atau penetapan Bab Tiga Belas"]
    G["Jangan ubah slot hanya karena kewajiban, kelalaian, niat,<br/>penyembunyian, pengulangan, pemberatan, pemaksaan,<br/>kekerasan, bahaya kebebasan, korektabilitas atau akibat<br/>pilihan. Jangan simpulkan sifat dari besaran atau<br/>mengganti besaran terverifikasi dengannya"]
    Q{"Apakah akibat terverifikasi mengubah dampak LEQU terpadu?"}
    Y(["Slot berubah hanya sejauh estimasi berubah"])
    N(["Sifat perilaku tidak mengubah slot"])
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
