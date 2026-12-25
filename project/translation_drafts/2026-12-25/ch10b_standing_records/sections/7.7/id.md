<!-- locale: id -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 Bila Piagam Sistem atau Institusi Tidak Menamai Posisi

Tujuan catatan ketika jalur bernama biasa tidak tersedia bergantung pada tiga pertanyaan yang dijawab bagan secara berurutan. Bagian ini mencakup piagam yang tidak menamai suatu posisi. [§7.8 Cadangan Bila Tidak Ada Piagam Sistem atau Lembaga yang Menjangkau Catatan](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) mencakup keadaan ketika tidak ada piagam yang menjangkau catatan.

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (tidak mengikat): cara membaca bagan</span></strong></summary>

> Singkatnya, kantor yang disebut piagam sistem atau institusi menangani catatan. Jika posisi tidak disebut, piagam tidak sah sampai diperbaiki dan catatan menuju otoritas serta pengelola cadangan atau forum. Jika tidak ada piagam yang mencakupnya, penempatan posisi terbitan institusi menentukan. Tanpanya, catatan menuju verifikasi independen atau, untuk pekerjaan informal dan lingkup kecil, badan yang mengandalkannya.
>
> Semua jalur berakhir pada kotak yang sama. Satu kantor memverifikasi fakta dan kantor terpisah memasukkan serta memegang catatan. Selanjutnya [§8 Penanganan Catatan Status](#8-handling-a-standing-record) mengatur tindakan pemegang. Panah utuh menunjukkan jalur utama dan panah titik-titik menunjukkan serah terima dengan bagian terkait. Kotak bergaris ganda milik bab lain. Kotak terakhir menunjukkan dampak status yang ditarik dari catatan tanpa menulis ulang. Bagan tidak menambah tugas, posisi, atau kolom.

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 Catatan Status memerlukan<br/>otoritas pembuka catatan<br/>dan pengelola catatan"])
    Q1{"§7.7, §7.8<br/>Apakah Piagam Sistem atau<br/>Piagam Institusi<br/>mencakup catatan?"}
    Q2{"§7.7<br/>Apakah setiap posisi wajib<br/>disebut dan terisi?"}
    Q3{"§7.8<br/>Adakah penempatan posisi terbitan?"}
    G["§7.7 Posisi tidak disebut atau kosong<br/><br/>Piagam tidak sah hingga diperbaiki.<br/>Otoritas Cadangan memverifikasi dan<br/>Pengelola Cadangan memegang, atau forum<br/>menangani menurut §4.7, dan catatan<br/>tetap utuh pada satu pengelola"]
    N["§7.2, §7.3 Pemegang yang disebut bertindak<br/><br/>Peta Peran Piagam menyebut mereka.<br/>Pengecualian §7.4 hingga §7.6 tetap berlaku"]
    L["§7.8 Penempatan terbitan menentukan<br/><br/>Posisi Verifikasi atau Otorisasi memverifikasi<br/>Posisi Catatan memegang<br/>Posisi Pemrakarsa tidak melakukan keduanya"]
    I["§7.8 Tidak ada penempatan terbitan<br/><br/>Verifikasi independen menurut §7.4,<br/>atau badan yang mengandalkan menurut §7.9<br/>untuk catatan informal dan lingkup kecil"]
    X[["Bab Lima §6.7<br/><br/>Di luar berkas ini<br/><br/>Log kesenjangan, jangka respons,<br/>dan pengembalian penguasaan"]]
    E["§8 Catatan Status dimasukkan dan dipegang<br/><br/>Satu kantor memverifikasi, yang lain memasukkan dan memegang.<br/>Setiap entri diatribusikan:<br/>disebut siapa yang membuatnya dan<br/>atas wewenang apa.<br/>§8 mengatur tindakan berikutnya:<br/>entri, keberatan, dan koreksi"]
    T[["Subkor 10-F — Pertanyaan 3<br/><br/>Di luar berkas ini<br/><br/>Dampak status ditarik dari catatan<br/>dan tidak pernah menulis ulang catatan"]]
    S --> Q1
    Q1 -->|"Ya"| Q2
    Q1 -->|"Tidak"| Q3
    Q2 -->|"Tidak"| G
    Q2 -->|"Ya"| N
    Q3 -->|"Ya"| L
    Q3 -->|"Tidak"| I
    G -.->|"§7.7 proses kesenjangan"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 Setiap dampak harus<br/>terlacak ke entri teratribusi"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

Aturan lengkap catatan status di bawah piagam tersebut terdapat dalam [Subkor 10-A §5 Posisi Tanpa Nama dalam Piagam Sistem atau Institusi](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter). Jaminannya meliputi

- **Tidak sah sampai diperbaiki:** Piagam yang tidak menamai posisi catatan wajib atau jalur independen tidak sah dan perubahan demikian dilarang. Proses kesenjangan diatur [Bab Lima §6.7 Kesenjangan Peta Catatan Status Operator](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records).
- **Tidak ada yang mengisi posisi secara sepihak:** Selama posisi wajib kosong tanpa pengganti sah, tidak seorang pun menjalankan fungsinya. Catatan menuju otoritas dan pengelola cadangan atau forum menurut [§4.7 Batas Forum](#47-forum-boundary) dan tetap utuh pada satu pengelola.
- **Catatan di dalam garis dipindahkan keluar:** Setelah forum, registrar, atau otoritas cadangan menerima pemberitahuan kesenjangan, catatan yang dipegang kantor dalam Garis Kendali Material pihak berpiagam berpindah ke pengelola cadangan dengan seluruh jejaknya.
- **Akses bukan wewenang:** Pengelola yang diminta mengisi posisi yang tidak diberikan kepadanya menolak, mencatat permintaan dan kesenjangan, meneruskan catatan, serta tetap menjalankan tugas menghentikan, mencatat, menjaga, memberi tahu, dan meneruskan.

