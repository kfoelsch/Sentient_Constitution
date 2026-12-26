<!-- locale: id -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. Pertanyaan 1 — Apa yang Terjadi?

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [§3](#3-the-three-questions) (*kerangka tiga pertanyaan*); [Subkor 3-A sampai 3-C](subcore_03.010_definition_structure.md) (*catatan, verifikasi, dan keterlacakan definisi ke hasil*).
- Unsur tetrad **partisipasi** dan **pengawasan** (kemampuan menggugat dan jalurnya). Tujuan utama **Perkembangan** dan **Kesinambungan** (catatan terlacak yang menjaga temuan kontribusi dan pelanggaran terpisah untuk pengukuran berikutnya).
- Hilir:
  - [§4.2](#42-silence-is-the-default) sampai [§4.7](#47-forum-boundary) (*aturan Pertanyaan 1*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) sampai [§8](#8-handling-a-standing-record) (*jenis peristiwa, persyaratan catatan, penguasaan, dan penanganan*);
  - [Subkor 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) sampai [Subkor 10-D §8 Pengukuran Pertanyaan 2](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); dan
  - [Subkor 10-F Integrasi Status](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*Pertanyaan 3*).

</details>

<br>

*Sederhananya: Pertanyaan 1 menetapkan uraian terbatas yang dapat digugat tentang apa yang terjadi. Subjek, peristiwa atau pola, periode, fakta terverifikasi, dan keadaan catatan diidentifikasi sebelum peringkat atau konsekuensi dipertimbangkan. Bantuan dan pelanggaran terverifikasi memakai Catatan Status terpisah agar tidak saling menghapus. Catatan ini bukan skor popularitas atau label samar.*

**Catatan Status** adalah catatan terbatas yang digunakan berkas ini bagi subjek, lingkup fungsional, rentang catatan, keadaan peninjauan, dan konteks keputusan tertentu. Sebelum pengukuran dimulai, catatan harus menetapkan:

- **Subjek dan waktu:**
  - siapa atau apa yang dicakup Catatan Status;
  - apakah menyangkut peristiwa terbatas atau pola tertentu;
  - kapan dan di mana perilaku serta dampak terkait terjadi;
- **Fakta dan keadaan:**
  - fakta mana yang terverifikasi dan mana yang masih disengketakan;
  - bukti, atribusi, dan jalur gugatan yang mendukung temuan itu; dan
  - keadaan peninjauan, koreksi, dan penggantian Catatan Status saat ini.

Bagan mengikuti peristiwa untuk melihat apakah memicu Catatan Status dan apa yang kemudian dicatat. Subbagian berikut menyatakan setiap aturan. Cabang “tidak” keluar ke kanan dari jalur utama.

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["Peristiwa<br/><br/>Peristiwa terbatas atau pola terdefinisi<br/>perilaku berulang"])
    D{"§4.3, §4.5, §6<br/>Pemicu terverifikasi?"}
    O["§7 Buka catatan<br/><br/>Otoritas pembuka menyetujui.<br/>Kustodian terpisah mencatatnya.<br/>§4.2 Subjek diberi tahu"]
    C["§4 Yang dinyatakan setiap catatan<br/><br/>Subjek, cakupan, dan rentang waktu<br/>Satu peristiwa terbatas atau pola tertentu<br/>Fakta terverifikasi dan disengketakan<br/>Bukti, atribusi, dan jalur gugatan<br/>Keadaan peninjauan, koreksi, penggantian"]
    subgraph K["§4.1 Dua jenis catatan, tidak pernah digabung menjadi skor bersih"]
        Con["§4.1 Catatan Status Kontribusi<br/><br/>Bantuan terverifikasi<br/>Subkor 10-D §4.2 Diukur pada Sumbu Kontribusi"]
        Vio["§4.1 Catatan Status Pelanggaran<br/><br/>Kerugian terverifikasi, termasuk kegagalan akuntabilitas<br/>Subkor 10-D §4.2 Diukur pada Sumbu Pelanggaran"]
        Con ~~~ Vio
    end
    L["§4.4 Catatan terkait<br/><br/>Satu subjek dapat memiliki beberapa catatan seiring waktu.<br/>Catatan terkait saling merujuk tetapi tidak saling mengimbangi"]
    X[["Subkor 10-F — Pertanyaan 3<br/><br/>Di luar berkas ini<br/><br/>Konsekuensi ditarik dari catatan<br/>dan tidak pernah menulis ulang catatan"]]
    N["§4.3 Bukan pemicu<br/><br/>Tuduhan, popularitas,<br/>atau perbedaan pendapat terlindungi"]
    S(["§4.2 Diam adalah keadaan bawaan<br/><br/>Tanpa catatan. Tidak memiliki catatan adalah keadaan biasa<br/>dan tidak menyatakan apa pun tentang siapa pun"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|Ya| O
    D -->|Tidak| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — setiap konsekuensi<br/>harus terlacak ke suatu catatan"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

