<!-- locale: id -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 0ee63d4902799b08dccd3ef43eebfee275b96f2810ce479dd3c6c5fc53d1c261 -->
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

Bila dimulainya pemulihan atau peninjauan restorasi untuk suatu kelas kunci melampaui batas luar tingkat waktunya dalam [Bab Tujuh Belas §5 Penyelesaian Tepat Waktu, Tingkat Materialitas, dan Disiplin Antipenundaan](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline),

- kunci umum baru dalam kelas itu secara bawaan **terbuka dengan perlindungan** menurut [§3 Dampak Kedudukan Akhir](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect) kecuali catatan integrasi mendokumentasikan risiko spesifik kerugian tak terpulihkan atau keselamatan yang mengharuskan **diblokir**;
- kunci umum yang ada pada kelas itu masuk penilaian ulang wajib menurut [§4 Pemulihan dan Penilaian Ulang](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) dalam jangka tingkat yang sama; dan
- kegagalan kapasitas dicatat sebagai kegagalan ketahanan menurut [§5.2 Ketahanan Sistem Pemulihan](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) dan dirutekan menurut aturan kegagalan kapasitas dalam [Bab Enam Belas §6 Pemindahan, Konsolidasi, dan Larangan Mengadili Diri Sendiri — Kesinambungan dan Anti-Pengambilalihan](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) ke luar keluarga atau sistem yang kapasitasnya dipertanyakan.
