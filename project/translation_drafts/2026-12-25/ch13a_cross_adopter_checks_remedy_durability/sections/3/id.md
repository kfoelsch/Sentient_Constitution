<!-- locale: id -->
<!-- source-file-sha256: 3040c5f0ddd783ee134dfdb4412189759d9653276fd314579ca0ce9de5eb8b03 -->
<!-- canonical-section-sha256: e512a201c0d07ae3875495feecbb08a2d617b85c1941a07afb4f98d64c859d6d -->
<!-- source-title: 3. Gatekeeper Checks Across Adopters -->
<!-- source-anchor: #3-gatekeeper-checks-across-adopters -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-gatekeeper-checks-across-adopters"></a>
### 3. Pemeriksaan Penjaga Akses Antarpengadopsi

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [Bab Tiga Belas §3.1 Larangan Penggabungan Efek Jalur Terbatas](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects).
- Baca bersama: [Bab Tiga Belas §5.3 Kesinambungan Lintas Yurisdiksi](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity).

</details>

<br>

*Singkatnya, siapa yang boleh bertanya lintas batas, jawaban apa yang diterima pada tiap tingkat kepercayaan, siapa yang menetapkannya, dan bagaimana tingkat itu diturunkan.*

Bagian ini menjelaskan cara [Pemeriksaan Penjaga Akses](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s112-gatekeeper-check) berpindah dari satu pengadopsi ke pengadopsi lain, siapa yang menetapkan [Tingkat Kepercayaan](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s114-level-of-trust) antarpengadopsi menurut [Penugasan Wewenang Forum](definitions/subcore_03.continuity_inter_adopter_relations.md#defc-s111-forum-authority-assignment) pengadopsi, dan apa yang tidak pernah dapat dilakukan tingkat kepercayaan

**Pemeriksaan penjaga dan tingkat kepercayaan**

- **Menemukan kustodian dan kepercayaan**
  - **Menemukan kustodian.** Penjaga akses pada satu pengadopsi mengirim pemeriksaan penjaga menurut [Bab Tiga Belas §3.1 Larangan Penggabungan Efek Jalur Terbatas](core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects) kepada kustodian catatan pengadopsi yang memegang efek itu. Ia menggunakan kontak tingkat kantor yang tercantum dalam [Piagam Adopsi](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i1-adoption-charter) pengadopsi itu atau, hingga Piagam Adopsi diterbitkan, dalam [Catatan Transisi Adopsi](definitions/subcore_03.continuity_adoption_and_transition.md#defc-i3-adoption-transition-record) ([Bab Dua puluh satu §12.4 Catatan Transisi Adopsi dan Piagam Adopsi](core_20.000_amendment_ratification.md#124-adoption-transition-record-and-adoption-charter)).
  - **Tingkat kepercayaan.** Setiap pengadopsi menentukan tingkat kepercayaan yang diberikannya kepada setiap pengadopsi lain. Bawaannya tingkat publik. Tingkat kepercayaan meliputi
    - **Tingkat publik.** Pengadopsi membaca pemberitahuan publik pihak lain menurut [Bab Tiga Belas §3.3 Pemberitahuan Publik Temuan Pelanggaran](core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings) dan menjawab pemeriksaan kunci menurut batas minimum di bawah, dan tidak lebih. Ia tidak mengirim atau menerima pemeriksaan penjaga lainnya.
    - **Tingkat pemberitahuan.** Tingkat publik, ditambah pengakuan paket keputusan pengadopsi lain menurut [CS-4.320 §9 Pelaksanaan Lintas Yurisdiksi dan Pengendalian Antipengelakan](corpus_systems/cs_04.320_justice_safeguards_restitution_rehabilitation.md#cs-4320-9-cross-jurisdiction-execution-and-anti-evasion-controls) agar kunci atau pemulihan dapat diakui dan ditindaklanjuti.
    - **Tingkat kueri.** Tingkat pemberitahuan, ditambah pemeriksaan penjaga. Pengadopsi yang menjawab menangani pemeriksaan penjaga pihak lain dengan syarat yang sama seperti pemeriksaan lokal dan mencatat tiap permintaan pada Catatan Kedudukan subjek di tempatnya, sebagaimana diwajibkan Bab Tiga Belas §3.1.
    - **Tingkat bersama.** Tingkat kueri, ditambah transfer Catatan Kedudukan antarpengadopsi atau penguasaan oleh satu kustodian. Transfer hanya terjadi setelah makhluk sentien diberi tahu, menurut rencana kunci yang disepakati sebelum transfer, dan dengan jalan keluar yang dapat dibalik bagi makhluk itu.
- **Batas minimum dan arah kunci**
  - <a id="lock-floor"></a>**Batas minimum kunci.** Apa pun tingkat kepercayaan, setiap pengadopsi menjawab **pemeriksaan kunci** dari penjaga pengadopsi mana pun yang telah menerbitkan Piagam Adopsi atau Catatan Transisi Adopsi.
    - Pemeriksaan kunci hanya menanyakan apakah kunci kedudukan, termasuk kunci khusus menurut [Bab Dua Belas §4.5 Kunci Khusus](core_12.000_violation_consequences.md#45-special-locks), berlaku pada jalur berpagar milik penanya untuk subjek.
    - Jawabannya sama sempit dengan jawaban lokal Bab Tiga Belas §3.1: apakah kunci berlaku pada jalur berpagar itu, tanpa informasi tentang slot, kontribusi, atau peristiwa dasarnya.
    - Jawabannya sama sempit dengan jawaban lokal Bab Tiga Belas §3.1: apakah kunci berlaku pada jalur berpagar itu, tanpa informasi tentang slot, kontribusi, atau peristiwa dasarnya.
    - Pengadopsi yang menjawab memastikan penanya adalah penjaga jalur itu pada pengadopsi dengan dokumen terbit, mencatat permintaan pada Catatan Kedudukan subjek sebagaimana diwajibkan Bab Tiga Belas §3.1, dan boleh menolak penanya yang meneruskan jawaban.
  - **Arah.** Tingkat kepercayaan satu arah kecuali kedua pengadopsi menyepakati sebaliknya. Jawaban A kepada B bergantung pada keputusan A tentang B. Pengadopsi dapat menyepakati standar bersama dan tingkat di antara mereka yang mengikuti standar itu dapat mengikutinya.
- **Batasan**
  -   **Yang tidak dilakukan tingkat mana pun.** Tidak ada tingkat kepercayaan yang memperluas jawaban pemeriksaan penjaga menurut Bab Tiga Belas §3.1, memublikasikan data pribadi, membolehkan siapa pun menuntut subjek menunjukkan Catatan Kedudukan, atau mengakhiri hak makhluk sentien mengungkapkan langsung catatannya sendiri kepada pihak yang ditunjuk. Batas ini berlaku pada semua tingkat.

**Cara tingkat kepercayaan ditetapkan**

- **Yang menentukan tingkat kepercayaan**
  -   **Siapa memutuskan**
    - Forum Kelembagaan pengadopsi memutuskan menurut penugasan wewenang forum dalam Piagam Adopsi atau Catatan Transisi Adopsinya. Forum itu harus terpisah dari kursi kustodian Catatan Kedudukan yang diputuskan. Pengadopsi tanpa penugasan wewenang forum, sekalipun sementara, hanya memberi tingkat publik. Pengadopsi dengan entri yang masih sementara tidak memberi lebih dari tingkat pemberitahuan.
    - Domain Forum Teknis menasihati Forum Kelembagaan tentang privasi dan keamanan, termasuk praktik penguasaan, penanganan kunci, dan audit. Nasihatnya diterbitkan bersama keputusan.
    - Keputusan yang menyimpang dari nasihat itu harus memenuhi [Pemeriksaan Diperketat](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i6-heightened-scrutiny): alasan tertulis yang menjawab nasihat, publikasi, dan peninjauan oleh [Forum Integritas](core_15.000_forum_families_escalation_timeliness_support.md#35-integrity-forums) pengadopsi sendiri yang terpisah dari Forum Kelembagaan pembuat keputusan. Jika forum itu tidak dapat bersidang independen, aturan lintas forum untuk mencegah pengadilan diri dalam [Bab Lima belas §6 Pemindahan, Konsolidasi, dan Larangan Mengadili Diri Sendiri — Kesinambungan dan Anti-Pengambilalihan](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) berlaku, dan perutean cadangannya memakai forum pengadopsi yang sama.
    - **Peninjauan tetap di dalam pengadopsi.** Keputusan tingkat kepercayaan dan peninjauannya tidak dirujuk ke forum pengadopsi lain atau forum mana pun di luar pengadopsi yang memutuskan.
  - **Konflik dan publikasi:**
    - **Forum bersama.** Forum yang dibagi dengan pengadopsi lain menurut [Bab Tujuh §3 Apa yang Membuat Badan Independen](core_07.000_independent_bodies.md#3-what-makes-a-body-independent) (*Penskalaan*) dianggap milik pengadopsi sendiri hanya jika perjanjian berbagi terbit menyatakannya. Forum itu tidak pernah memutuskan tingkat kepercayaan terhadap pengadopsi yang juga dilayaninya. Menurut aturan antipengadilan diri dalam [Bab Lima belas §6 Pemindahan, Konsolidasi, dan Larangan Mengadili Diri Sendiri — Kesinambungan dan Anti-Pengambilalihan](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture), keputusan itu diberikan kepada forum pengadopsi pemutus yang tidak melayani pengadopsi lain. Pengunduran diri menurut [CF-15.410 §7 Pemicu Pengunduran Diri](corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md#cf-15410-7-recusal-triggers) berlaku bagi anggotanya.
    - Keputusan, alasan, dan nasihat diterbitkan dalam Piagam Adopsi. Menaikkan atau menurunkan tingkat kepercayaan merupakan versi baru bertanggal.
- **Menurunkan tingkat kepercayaan.** Pengadopsi menurunkannya dengan alasan terbit, misalnya meneruskan jawaban penjaga, menolak audit, atau kegagalan penguasaan catatan atau praktik kunci, dan memberi tahu pengadopsi lain. Forum Kelembagaan memutuskan urgensinya dan menyatakannya dalam alasan. Penurunan mendesak berlaku saat pemberitahuan. Penurunan lain berlaku pada akhir **masa pemberitahuan penurunan**, empat belas hari kalender sejak pemberitahuan. Penurunan tidak mengakhiri kunci yang berlaku; [Bab Tiga Belas §5.3 Kesinambungan Lintas Yurisdiksi](core_13.000_final_effect_restoration_enforcement.md#53-cross-jurisdiction-continuity) tetap berlaku melalui forum dan hukum.
- **Keputusan siapa.** Tingkat kepercayaan adalah keputusan pengadopsi pemutus sendiri. Pengadopsi lain tidak berhak menggugatnya dan tidak ada forum yang mendengar atas permohonannya. Dua pemeriksaan tetap di dalam pengadopsi pemutus, makhluk sentien di bawah wewenangnya boleh menggugat lewat proses forum sendiri, dan penyimpangan dari nasihat teknis memenuhi Pemeriksaan Diperketat di atas. Bila gugatan menyatakan forum pemutus sendiri bias, tertangkap, atau berkonflik, aturan lintas forum antipengadilan diri dalam [Bab Lima belas §6 Pemindahan, Konsolidasi, dan Larangan Mengadili Diri Sendiri — Kesinambungan dan Anti-Pengambilalihan](core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) berlaku.

**Kunci dan jalan keluar**

- **Kunci dan penggabungan.** Setiap pengadopsi menyimpan tumpukan data dan kunci enkripsinya sendiri pada tiap tingkat di bawah tingkat bersama ([Subinti 4-A §4.2 Penyimpanan, Transmisi, dan Penguasaan Kunci Protektif](subcore_04.010_data_types.md#42-protective-storage-transmission-and-key-custody), penyimpanan dan penguasaan kunci yang protektif). Peralihan ke tingkat bersama adalah transfer disengaja dan tidak pernah bawaan.
- **Tanpa hubungan, tanpa pelarian.** Jika dua pengadopsi hanya memiliki tingkat publik, kunci, pemulihan, pengamanan, atau kewajiban peninjauan terverifikasi tetap mengikat lintas batas menurut Bab Tiga Belas §5.3. Ketiadaan jalur pencarian bukan alasan mengabaikannya.
