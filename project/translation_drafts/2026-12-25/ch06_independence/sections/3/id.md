<!-- locale: id -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: 5c5bdf482880c3642b97f0cb7c99fb45a906f093f4f52214fec573c182b82634 -->
<!-- source-title: 3. Four-Seat Constitutional Requirement -->
<!-- source-anchor: #3-four-seat-constitutional-requirement -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Persyaratan Konstitusional Empat Kursi

<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu: [§1](#1-purpose-role-and-scope); [2.050 §17.3](core_02.050_governance_incentive_application.md#173-separation-of-duties); [2.040 §16.1](core_02.040_stewardship_capacity_principles.md#161-shared-stewardship-standard).
- Hilir: [§4](#4-independence-conflict-and-control-lines) sampai [§10](#10-relationship-to-later-processes); [S6-A §6](subcore_06.010_constitutional_lanes.md#6-seat-catalog--process-role-archetypes-and-operational-boundaries) (*Katalog kursi — arketipe peran proses dan batas operasional*).
- Baca bersama: [§7](#7-proportional-scaling-and-merged-hosting) untuk satu-satunya jalur penampungan gabungan yang diizinkan.

</details>

<br>

*Dengan kata sederhana: setiap tindakan yang mengikat secara material memiliki empat tugas—meminta atau bertindak, memeriksa, menyimpan catatan resmi, dan mendengar tantangan. Tugas-tugas tetap terpisah meskipun organisasi kecil diizinkan menempatkan pasangan yang diizinkan dalam satu jabatan.*

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (nonoperasional): peta empat kursi</span></strong></summary>

> **Peta pembaca (nonoperasional).** Diagram ini menunjukkan empat kursi dan siklus catatan yang umum. Diagram ini tidak menambahkan kursi implementasi kelima, tidak mewajibkan tinjauan selesai sebelum setiap tindakan, dan tidak mengubah aturan operatif dalam bagian ini dan §§3–6.

</details>

<br>

```mermaid
flowchart TB
    subgraph Scope["Cakupan dan materialitas"]
        direction LR
        A["Keputusan penting<br/><br/>atau catatan resmi"]
        H["Aturan pemisahan yang sama<br/><br/>bagi pengampu sadar dan AI"]
        M["Potensi bahaya, ketergantungan,<br/><br/>atau jangkauan yang lebih besar menuntut pemisahan lebih kuat"]
        A --> M
        H --> M
    end
    X["Kursi pemrakarsa tidak dapat memverifikasi tindakannya sendiri;<br/><br/>verifikator juga tidak boleh menyimpan catatan<br/>atau mendengar tantangan"]
    Map["Peta Peran Piagam<br/><br/>menetapkan kursi untuk tindakan ini"]
    subgraph Seats["Empat kursi inti"]
        direction TB
        I["Kursi pemrakarsa<br/><br/>Meminta, mengusulkan, menjalankan,<br/>mengklaim, atau memulai tindakan"]
        V["Kursi verifikasi atau otorisasi<br/><br/>Memeriksa bukti dan kewenangan;<br/>mengotorisasi, memberi syarat, atau menolak"]
        E["Kursi pencatatan<br/><br/>Memasukkan, memberi versi, menjaga,<br/>dan menerbitkan catatan resmi"]
        C["Kursi kontestasi<br/><br/>Menerima dan meninjau tantangan;<br/>memperbaiki, membatasi, atau meneruskan"]
        I -.->|siklus catatan yang umum| V
        V -.->|otorisasi| E
        E -.-> C
        Z["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    end
    Act["Melaksanakan atau menerapkan<br/><br/>keputusan yang diotorisasi"]
    M --> X
    X --> Map
    Map --> I
    Map --> V
    Map --> E
    Map --> C
    E -.->|cakupan yang dicatat| Act
    C -.->|hasil yang dikonfirmasi atau diperbaiki| Act
    style A fill:#1e293b,stroke:#64748b,color:#ffffff
    style H fill:#1e293b,stroke:#0f766e,color:#ffffff
    style M fill:#1e293b,stroke:#64748b,color:#ffffff
    style X fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Map fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style E fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Act fill:#1e293b,stroke:#9333ea,color:#ffffff
    style Z fill:none,stroke:none
```

Panah bertitik di dalam kotak kursi menunjukkan siklus catatan yang umum. Panah menuju pelaksanaan adalah tautan pelacakan, bukan urutan wajib yang mengharuskan tindakan menunggu tinjauan selesai.

Setiap tindakan yang mengikat secara material memiliki empat kursi yang berbeda secara fungsional. Bab Tiga menetapkan makna kanonisnya; bagian ini menetapkan aturan penempatan dan ketidakcocokan lintas proses:

1. **[Kursi Pemrakarsa](definitions/subcore_03.accountability_governance_architecture.md#defa-s32-initiating-seat)** — meminta, mengusulkan, menjalankan, mengklaim, atau dengan cara lain memulai tindakan.
2. **[Kursi Verifikasi atau Otorisasi](definitions/subcore_03.accountability_governance_architecture.md#defa-s39-verify-or-authorize-seat)** — memeriksa bukti dan kewenangan berdasarkan standar yang berlaku serta memverifikasi, mengotorisasi, menolak, atau memberi syarat pada tindakan.
3. **[Kursi Pencatatan](definitions/subcore_03.accountability_governance_architecture.md#defa-s37-record-seat)** — memasukkan, memberi versi, memegang, menjaga, dan menerbitkan [Catatan Tindakan](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) tentang penetapan Kursi Verifikasi atau Otorisasi.
4. **[Kursi Kontestasi](definitions/subcore_03.accountability_governance_architecture.md#defa-s31-contest-seat)** — menerima dan meninjau tantangan, memerintahkan perbaikan atau pembatasan jika diotorisasi, serta meneruskan masalah di luar kewenangannya.

Kursi-kursi ini berlaku sama bagi pengampu manusia dan AI. Jika sistem melaksanakan tindakan, menyetujuinya, lalu menggunakan lognya sendiri sebagai bukti, sistem itu sekaligus menduduki kursi pemrakarsa, verifikasi, dan pencatatan. Otomatisasi proses tidak membuat pemeriksaan menjadi independen.

Kombinasi berikut dilarang untuk tindakan yang sama:

- kursi pemrakarsa tidak boleh memverifikasi atau mengotorisasi tindakannya sendiri;
- kursi verifikasi atau otorisasi tidak boleh memegang kursi pencatatan;
- kursi verifikasi atau otorisasi tidak boleh memegang kursi kontestasi; dan
- Operator suatu sistem tidak boleh memverifikasi atau mengotorisasi tindakan mengenai sistem itu, dan otoritas pengelola lembaga tidak boleh memverifikasi atau mengotorisasi tindakan mengenai lembaga itu.

Bab berikutnya atau teks implementasi yang digabungkan boleh melarang pasangan tambahan untuk proses tertentu. Teks tersebut tidak boleh mengizinkan pasangan yang dilarang di sini.

Persyaratan pemisahan tugas berlaku pada setiap kelas dan dipenuhi melalui empat kursi tersebut. Pertanyaan yang disesuaikan dengan kelas adalah apakah kursi-kursi itu boleh digabung atau dipegang oleh pemegang yang sama. Untuk institusi atau sistem yang beroperasi dalam cakupan:
