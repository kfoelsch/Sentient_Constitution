<!-- locale: id -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 2ad433535906111067a006578018cf317e8c9f8a0e26f66d108c7139cfcacd7f -->
<!-- source-title: 5.3 Class C: Wide-Impact, Non-Critical Systems -->
<!-- source-anchor: #53-class-c-wide-impact-non-critical-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-class-c-wide-impact-non-critical-systems"></a>
#### 5.3 Kelas C: Sistem Berdampak Luas dan Tidak Kritis

*Secara sederhana: sistem menjangkau banyak komunitas melalui apa yang dibuat atau dilakukan atau cara mengoordinasikan pihak lain, tetapi sistem Kelas A dan B dapat bekerja tanpanya. Kewajibannya tetap sepenuhnya dapat ditegakkan sebanding dengan risiko, dampak, dan ketergantungannya.*

Sistem Kelas C berdampak luas, tetapi fungsi kritis dapat terus berjalan tanpanya. Ada dua pola umum dan satu sistem dapat sesuai dengan keduanya:

- **Produsen, pembangun, dan penjual:** mereka memengaruhi banyak komunitas melalui produksi, pembangunan, atau penjualan, serta lokasi kerja, bahan, dan limbah. Contohnya produsen mebel nasional dan perusahaan yang membangun proyek nonesensial di suatu wilayah. Pembeli biasanya dapat beralih.
- **Sistem koordinasi:** mereka bekerja melalui arus informasi, interaksi ekonomi, atau perilaku kolektif. Contohnya pasar besar dan platform penjadwalan yang digunakan banyak lembaga. Meninggalkannya mungkin sulit, tetapi pihak yang bergantung dapat menggantinya dengan waktu dan usaha.

Dalam kedua pola, masyarakat pulih dari kegagalan tanpa kehilangan fungsi kritis secara permanen, dan kegagalan biasanya dapat dibatasi secara lokal atau pada satu sektor.

**Kelas C — ambang** (setidaknya Kelas C melalui salah satu jalur)
- **Jalur risiko** (salah satu cukup):
  - **Risiko tahunan:** LEQU tahunan yang berisiko mencapai rentang Kelas C pada [§4.1 Garis Risiko](#41-risk-line)
  - **Risiko sistemik:** penggunaan tersebar/terkoordinasi menghasilkan [Risiko](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) sistemik menurut sikap [§4 “sistemik” setempat](#cs-local-systemic-classification-language)
- **Jalur koordinasi:** sistem **secara material membentuk hasil koordinasi** lintas populasi atau lembaga (wilayah mana pun)
- **Jalur pengandalan:** populasi, organisasi, atau sistem yang lebih besar bergantung padanya secara **luas, tahan lama, dan sulit diganti**
- **Jalur dampak luas** (keduanya harus berlaku):
  - **Material:** dampak eksternalnya bersifat material menurut definisi jalur dampak eksternal [§5.4 Kelas L](#54-class-l-local-limited-impact-and-non-critical-systems)
  - **Meluas:** dampak material itu menjangkau banyak komunitas dan tidak lokal atau terbatas. Menjual atau mengirim beberapa barang jauh tidak cukup

Cara menerapkan setiap jalur:

- **Jalur risiko:**
  - **Risiko tahunan:** angka itu sendiri menentukan, apa pun yang dibuat atau dilakukan sistem
  - **Risiko sistemik:** sistem yang penggunaan tersebar atau terkoordinasinya memberi kapasitas [Kegagalan Berantai](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) lintas ranah termasuk **setidaknya Kelas C**, sekalipun kegagalannya tidak dapat dibatasi. Terapkan uji [§5.2 Kelas B](#52-class-b-critical-high-dependency-systemically-significant-systems) sebelum menetapkan Kelas C
- **Jalur koordinasi:** sistem mengatur, memediasi, atau membentuk cara pihak lain berkoordinasi, bertukar, atau melihat informasi, melampaui konteks **terbatas dan dapat diganti**. Salah satu berikut diperhitungkan:
  - memengaruhi pengambilan keputusan, visibilitas, atau pola interaksi **dalam skala besar**
  - menciptakan norma koordinasi, harapan, atau ketergantungan bersama **melampaui** konteks lokal terbatas
  - berfungsi sebagai **lapisan mediasi berkelanjutan** bagi interaksi atau pertukaran multipihak
- **Jalur pengandalan:** nilai bagaimana peserta dan organisasi mengandalkan sistem dan seberapa sulit menggantinya. Sistem tidak harus menjadi prasyarat operasional bagi mereka. Jika fungsi inti tak dapat dipertahankan tanpanya, terapkan uji [§5.2 Kelas B](#52-class-b-critical-high-dependency-systemically-significant-systems)
- **Jalur dampak luas:** nilai di mana dampak terjadi, bukan lokasi Pihak Pengoperasi:
  - **Yang perlu diperhatikan:** produk, bangunan, atau layanan yang digunakan, serta lokasi kerja, bahan, dan limbah di baliknya
  - **Yang tergolong meluas:** dampak material di banyak komunitas, baik dari satu lokasi besar maupun banyak lokasi kecil di bawah kendali bersama
  - **Yang tidak menentukan:** sistem tidak perlu mengoordinasikan siapa pun, dan pembeli mungkin bebas beralih

**Bukan Kelas C jika:**

- sistem merupakan prasyarat operasional bagi fungsi Kelas A/B → **B** (atau **A**)
- hasil risiko di bawah Kelas C dan dampak tetap terbatas/lokal tanpa pembentukan koordinasi yang material atau pengandalan luas, tahan lama, dan sulit diganti, seperti bengkel mebel lingkungan atau pembangun lokal → **L** atau di bawah
