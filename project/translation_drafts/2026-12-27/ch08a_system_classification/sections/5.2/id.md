<!-- locale: id -->
<!-- source-file-sha256: 793dfaff056a615cfa29887cc99f091b61a61d9cceb31a209616769c519a5359 -->
<!-- canonical-section-sha256: 6a4328fcc3cf4480f6006d74a796281ddd7c9678a7fb0d3cd8a72152541692af -->
<!-- source-title: 5.2 Class B: Critical, High-Dependency, Systemically Significant Systems -->
<!-- source-anchor: #52-class-b-critical-high-dependency-systemically-significant-systems -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="52-class-b-critical-high-dependency-systemically-significant-systems"></a>
#### 5.2 Kelas B: Sistem Kritis, Berketergantungan Tinggi, dan Signifikan secara Sistemik

*Secara sederhana: pihak yang bergantung tidak dapat mempertahankan fungsi inti tanpa sistem ini, tetapi kegagalannya tidak langsung menghilangkan kondisi kelangsungan hidup dan penggantian masih mungkin dalam waktu yang relevan bagi kelangsungan hidup — kewajiban tetap ketat dan terus divalidasi. Sistem yang menambah bahaya eksistensial juga termasuk di sini jika bencana memerlukan kegagalan lain yang terpisah dan pengaman independen dapat menghentikannya tepat waktu.*

Sistem Kelas B biasanya berupa infrastruktur, lapisan kendali atau perutean, atau gerbang akses yang diandalkan pihak lain di seluruh masyarakat, negara, atau beberapa ranah. Sistem tersebut dapat mengatur akses ke infrastruktur kritis atau layanan esensial, tetapi tidak secara mandiri menentukan ketersediaan sumber daya kritis bagi kelangsungan hidup. Kegagalannya dapat berantai dan masih dapat dibatasi atau dipulihkan dalam waktu yang relevan bagi kelangsungan hidup, meski kegagalan tanpa mitigasi atau gabungan dapat meningkat hingga berdampak kritis pada kelangsungan hidup. Sistem juga dapat masuk Kelas B semata-mata karena risikonya, meski tidak ada yang bergantung padanya.

**Kelas B — ambang** (setidaknya Kelas B melalui salah satu jalur)
- **Jalur risiko:** LEQU tahunan yang berisiko mencapai rentang Kelas B pada [§4.1 Garis Risiko](#41-risk-line)
- **Jalur risiko eksistensial:** sistem berkontribusi secara material pada [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) yang **tepercaya**, betapapun kecil kemungkinan hasilnya (untuk tekanan lingkungan, lihat [§4.1 Garis Risiko](#41-risk-line)). Sistem tetap di Kelas B dan di luar Kelas A hanya selama semua hal berikut berlaku bagi setiap jalur sebab akibat tersebut.
  - **Diperlukan kegagalan lain:** hasil itu juga memerlukan setidaknya satu kegagalan yang independen dari sistem dan tidak akan timbul dari kegagalan sistem itu sendiri
  - **Pengaman independen dapat menghentikannya:** pengaman di luar kendali Pihak Pengoperasi sistem terbukti mampu menghentikan hasil sebelum dampaknya tidak dapat dipulihkan. Jika pengaman itu hilang atau tak lagi terbukti bekerja, sistem masuk Kelas A
  - **Dinilai bersama:** kedua poin tetap berlaku ketika sistem di bawah kendali bersama, atau sistem yang dapat gagal karena sebab yang sama, dinilai sebagai satu
  - **Dibuktikan Pihak Pengoperasi:** Pihak Pengoperasi memikul beban pembuktian semua ini, dan bila diragukan sistem masuk Kelas A
- **Jalur ketergantungan** (semuanya harus berlaku):
  - Diperlukan secara operasional bagi fungsi **normal** pihak yang bergantung
  - Kegagalan secara mandiri **tidak** menyebabkan hilangnya kondisi kelangsungan hidup secara **langsung**
  - Dapat dimitigasi, dilewati, dipulihkan, atau diganti dalam jangka waktu yang relevan bagi kelangsungan hidup saat darurat, meski menimbulkan gangguan, penurunan, atau biaya besar
  - Pihak yang bergantung **tidak dapat** mempertahankan **fungsi inti** (bahkan dalam bentuk menurun) tanpanya

Pola umum sistem Kelas B:

- **Perannya:**
  - memungkinkan, memediasi, atau mendukung sistem kritis bagi kelangsungan hidup atau sistem tingkat infrastruktur lain tanpa menjadi jalur berpacu waktu yang kegagalannya sendiri langsung menghilangkan kehidupan makhluk berindra
  - **diperlukan secara operasional** dalam kondisi normal untuk operasi, koordinasi, atau aksesibilitas sistem kritis yang efektif
- **Kegagalannya:**
  - kegagalan **menyebar secara tidak langsung** melalui rantai ketergantungan
  - pihak yang bergantung **tidak dapat** mempertahankan fungsi inti, bahkan dalam mode menurun atau kurang efisien; ini mencakup penurunan operasional seluruh sistem pada pihak yang bergantung yang mengganggu koordinasi, fungsi, atau keandalan lintas sistem atau ranah

**Bukan Kelas B jika:**

- hasil risiko di bawah Kelas B, pihak yang bergantung dapat terus berjalan dalam konfigurasi menurun/alternatif, dan sistem tidak berkontribusi secara material pada risiko tepercaya [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) → **C**
- jalur kritis bagi kelangsungan hidup tanpa pengganti, atau [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) yang tepercaya dan memenuhi jalur risiko eksistensial dari [§5.1 Kelas A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems) → **A**
