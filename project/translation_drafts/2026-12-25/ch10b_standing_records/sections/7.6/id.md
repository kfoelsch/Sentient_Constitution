<!-- locale: id -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 9a08ce2804ef5224fba373c8cf29ee50fe2c1b473e84e8c0516ba74878744cad -->
<!-- source-title: 7.6 Conflicted Custodian on a Single Standing Record -->
<!-- source-anchor: #76-conflicted-custodian-on-a-single-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="76-conflicted-custodian-on-a-single-standing-record"></a>

#### 7.6 Kustodian berkonflik pada satu Catatan Status

Kadang kustodian bernama dikecualikan berdasarkan *Tidak ada kustodi sendiri* dari satu Catatan Status, tetapi tetap menjadi kustodian Catatan Status lain dalam lingkup berpiagam yang sama. Penyebab umumnya ialah pihak pengklaim, subjek, atau pihak yang menggugat melapor kepada kustodian. Pengecualian hanya mencakup Catatan Status tersebut dan berlaku hanya selama konflik berlangsung. Solusinya adalah kustodian pengganti untuk Catatan Status itu. Kustodian tidak boleh sekadar mengundurkan diri lalu membiarkan Catatan Status terbengkalai, dan Catatan Status lain yang dipegang kustodian tidak dipindahkan.

- **Pengelola yang dikecualikan dan pengelolaan:**
  - **Kustodian yang dikecualikan:** Kustodian yang dikecualikan:
    - **Mencatat:** permintaan dan konflik pada Catatan Status berdasarkan *Entri teratribusi* di bawah.
    - **Menjaga:** Catatan Status dan buktinya tanpa perubahan berdasarkan [Preservasi Bukti](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation).
    - **Mempertahankan:** jalur gugatan yang diterbitkan tetap terbuka.
    - **Tidak memasukkan:** versi baru Catatan Status selama konflik berlangsung.
  - **Ke mana kustodi dialihkan:** Kustodi Catatan Status tersebut, beserta seluruh jejak auditnya, dialihkan kepada:
    - **Pengganti yang disebut:** pemegang posisi Catatan pengganti yang disebut Piagam Sistem, Piagam Institusi, atau Peta Peran Piagam untuk sistem terkait (bidang 10 **CI-6.205 §6** (*Isi Piagam Sistem dan Institusi, Peninjauan, dan Templat Pembentukan*); pengganti di luar garis kendali menurut **CI-6.205 §2** (*Pemisahan Fungsional dan Penempatan Posisi*)).
    - **Tidak disebut:** Pengelola Catatan Cadangan ([§9.4 Pengelola Catatan Cadangan](#94-backup-record-custodian)).
    - **Pengelola Catatan Cadangan tidak dapat bertindak:** forum pengawas menurut **bagian 4.7**. Forum memegang sendiri catatan atau menunjuk pemegang yang lulus pengujian dalam [§7.10 Siapa yang Boleh Memegang Posisi Catatan Status](#710-who-may-hold-a-standing-record-seat).
  - **Penyebutan:** Siapa pun yang mengambil alih kustodi, baik pengganti bernama, Kustodian Catatan Cadangan, maupun forum, disebut pada Catatan Status sebagai kustodian pengganti.
- **Pengakhiran dan penyalahgunaan:**
  - **Saat konflik berakhir:** Pihak berkepentingan keluar dari garis kendali, atau Catatan Status ditutup untuk konteks keputusannya. Kustodi kemudian dapat dikembalikan melalui transfer tercatat berdasarkan *Kustodian catatan* di atas.
  - **Tetap memasukkan:** Kustodian yang terus memasukkan versi karena menganggap konflik itu hanya formalitas melakukan kegagalan *Tidak ada kustodi sendiri*. Kustodian tidak berwenang memutuskan bahwa suatu konflik terlalu kecil untuk dipedulikan.
  - **Cacat peta peran:** Jika Peta Peran Piagam institusi menempatkan semua pengelola suatu sistem dalam jalur pelaporan kantor pengoperasinya, peta itu cacat menurut **CI-6.205 §2** (*Pemisahan Fungsional dan Penempatan Posisi*) dan institusi harus memperbaikinya. Sampai diperbaiki, Catatan Kedudukan institusi untuk sistem itu menuju forum.

