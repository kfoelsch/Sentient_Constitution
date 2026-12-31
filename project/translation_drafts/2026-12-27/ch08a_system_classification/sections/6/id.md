<!-- locale: id -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: cd5004d6eeced6eb0529e0d9eab0dc032b31411090b71645e3626f161081f0e9 -->
<!-- source-title: 6. Dependency Types (Dep-A–P) -->
<!-- source-anchor: #6-dependency-types-dep-ap -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-dependency-types-dep-ap"></a>
### 6. Jenis Ketergantungan (Dep-A–P)

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [Subcore 8-B Evaluasi Sertifikasi Keselarasan Sistem](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- Baca bersama: [Catatan Klasifikasi Sistem](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).

</details>

<br>

*Secara sederhana: kelas sistem menunjukkan besarnya kepentingan sistem. Jenis ketergantungan menunjukkan seberapa besar pihak lain mengandalkannya dan betapa sulit menggantinya. Catat keduanya.*

Setiap sistem mendapat satu atau lebih jenis ketergantungan ini:

| Jenis ketergantungan | Cara pihak lain bergantung | Dapatkah diganti? |
|-----------------|-----------------------|----------------------|
| <a id="dep-a-absolute-dependency"></a>**Dep-A — Ketergantungan mutlak** | Kehilangannya menghilangkan kondisi kelangsungan hidup segera atau hampir segera | Tidak: tidak ada cadangan, redundansi, atau pengganti yang layak dalam jangka waktu **terkait kelangsungan hidup** |
| <a id="dep-b-operational-dependency"></a>**Dep-B — Ketergantungan operasional** | Mereka memerlukannya untuk berfungsi **normal** | Ya, dalam jangka waktu terkait kelangsungan hidup |
| <a id="dep-c-broad-dependency"></a>**Dep-C — Ketergantungan luas** | Ia secara material membentuk koordinasi, interaksi, atau hasil antarpeserta atau sistem, atau populasi, organisasi, atau sistem yang lebih besar bergantung padanya secara **luas dan tahan lama** | Menggantinya mungkin sulit, tetapi fungsi inti dapat dipertahankan tanpanya |
| <a id="dep-l-limited-dependency"></a>**Dep-L — Ketergantungan terbatas** | Mereka mengandalkannya hanya dalam konteks **terbatas** | Ya, dengan waktu dan upaya wajar tanpa dampak sistemik |
| <a id="dep-p-no-meaningful-external-dependency"></a>**Dep-P — Tanpa ketergantungan eksternal bermakna** | Tidak ada yang bergantung padanya di luar unit privat atau peserta sukarela | Tidak perlu pengganti |

Temukan dan catat jenis ketergantungan demikian:

- **Gunakan ketergantungan terkuat yang ditemukan:** lihat kondisi normal, menurun, dan adversarial. Sertakan ketergantungan melalui rantai, akibat sistem bertindak bersama, atau akumulasi banyak sistem.
- **Catat di samping kelas sistem:** [Catatan Klasifikasi Sistem](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) harus menyatakan keduanya. Huruf sering sama, tetapi satu temuan tidak menggantikan yang lain. Misalnya produsen sangat besar dapat berkelas A karena risikonya saja sementara pembeli hanya bergantung pada Dep-L.
- **Penggunaan:** jenis ketergantungan membantu menentukan siapa Pengelola Sistem Kritis ([Subcore 9-A §6 Klasifikasi sebagai Pengelola](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward)) dan apakah komponen dapat diberi kewajiban lebih ringan ([CS-8.305 §7 Tata Kelola, Pengungkapan, dan Keberatan Klasifikasi](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge)).
