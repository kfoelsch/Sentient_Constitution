<!-- locale: id -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 Perbandingan Kelas Sistem

*Secara sederhana: baca dari Kelas A ke bawah dan berhenti pada kelas pertama yang memenuhi salah satu uji. Jika tidak ada, sistem berkelas P. Lalu baca uji lengkapnya.*

Tabel ini merangkum uji menurut dimensi. Uji lengkap dalam [§5 Uji Kelas Sistem](#5-the-system-class-tests) berlaku:

| Kelas sistem | Risiko | Dampak | Ketergantungan |
|--------------|------|--------|------------|
| **Kelas A** | Setidaknya 25 LEQU per tahun, atau risiko tepercaya [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) yang dapat diwujudkan sistem sendiri atau tak dapat dihentikan tepat waktu oleh sesuatu yang independen darinya | Kegagalan langsung menghilangkan kondisi kelangsungan hidup (dihitung hanya bersama uji ketergantungan) | Tidak ada pengganti layak dalam jangka waktu terkait kelangsungan hidup (dihitung hanya bersama uji dampak) |
| **Kelas B** | Setidaknya 5 LEQU per tahun, atau kontribusi material pada risiko tepercaya [Risiko Eksistensial](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) yang juga memerlukan kegagalan independen lain dan dapat dihentikan tepat waktu oleh perlindungan independen | Kegagalan menghentikan fungsi inti pihak bergantung, tetapi sendiri tidak langsung menghilangkan kondisi kelangsungan hidup (dihitung hanya bersama uji ketergantungan) | Diperlukan agar pihak bergantung berfungsi normal, meski penggantian masih mungkin dalam jangka waktu kelangsungan hidup (dihitung hanya bersama uji dampak) |
| **Kelas C** | Setidaknya 1 LEQU per tahun, atau kapasitas untuk lintas ranah [Kegagalan Berantai](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) | Secara material membentuk koordinasi antarpopulasi atau institusi, atau berdampak material pada banyak komunitas | Ketergantungan luas, tahan lama, dan sulit diganti di kalangan populasi, organisasi, atau sistem lebih besar |
| **Kelas L** | Setidaknya 1/5 LEQU per tahun | Dampak material di luar unit privat, tetapi lokal dan dapat dibatasi | Ketergantungan luar yang bermakna, tetapi terbatas dan dapat diganti |
| **Kelas P** (ketiganya harus terpenuhi) | Di bawah 1/5 LEQU per tahun | Dampak tetap privat, atau di bawah setiap batas [Materialitas Spesifik Ranah](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | Tanpa ketergantungan luar yang bermakna |

<a id="cs-local-systemic-classification-language"></a>
**“Sistemik” setempat (posisi klasifikasi):** Dalam katalog kelas dampak ini, **“sistemik”** berarti kapasitas lintas ranah [Kegagalan Berantai](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) di antara pihak yang bergantung — bukan sekadar dampak besar atau luas. Istilah ini **berbeda dari** dua hal lain:

- Kesinambungan [Sistemik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) dan [Materialitas Sistemik](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), yang bermakna interaksi dan penguatan;
- jangka waktu sengketa **Tingkat A/B/C/L/P** dalam [Bab Enam Belas §5 Penyelesaian Tepat Waktu, Tingkat Materialitas, dan Disiplin Antipenundaan](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), yang hanya mencerminkan alfabet.
