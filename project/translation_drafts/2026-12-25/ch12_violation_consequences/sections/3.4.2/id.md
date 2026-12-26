<!-- locale: id -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 3f36ade372c3a775f22b368984c28038c7ecc3d52816cd80ffa34ead8ee67ef5 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 Ambang Kesetaraan Pemulihan

Secara sederhana, bila pemulihan atau restorasi terlambat untuk suatu kelas kunci, kunci baru pada kelas itu secara bawaan mengambil bentuk paling ringan dan yang sudah ada ditinjau.

Pengadopsi harus menerbitkan, untuk setiap periode dan kelas kunci yang dikelolanya, jumlah berikut.

- kunci umum yang diterbitkan;
- pemulihan yang dimulai;
- pemulihan yang selesai;
- restorasi yang diputuskan; dan
- penilaian ulang yang tertunda.

Bila dimulainya pemulihan atau peninjauan restorasi untuk suatu kelas kunci melampaui batas luar tingkat waktunya dalam [Bab Enam belas §5 Penyelesaian Tepat Waktu, Tingkat Materialitas, dan Disiplin Antipenundaan](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline),

- kunci umum baru dalam kelas itu secara bawaan **terbuka dengan perlindungan** menurut [§3 Dampak Kedudukan Akhir](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect) kecuali catatan integrasi mendokumentasikan risiko spesifik kerugian tak terpulihkan atau keselamatan yang mengharuskan **diblokir**;
- kunci umum yang ada pada kelas itu masuk penilaian ulang wajib menurut [§4 Pemulihan dan Penilaian Ulang](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) dalam jangka tingkat yang sama; dan
- kegagalan kapasitas dicatat sebagai kegagalan ketahanan menurut [§5.2 Ketahanan Sistem Pemulihan](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) dan dirutekan menurut aturan kegagalan kapasitas dalam [Bab Lima belas §6 Pemindahan, Konsolidasi, dan Larangan Mengadili Diri Sendiri — Kesinambungan dan Anti-Pengambilalihan](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) ke luar keluarga atau sistem yang kapasitasnya dipertanyakan.
