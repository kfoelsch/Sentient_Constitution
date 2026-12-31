<!-- locale: id -->
<!-- source-file-sha256: 4a8b781052139268744320ec52e14c581b1bd7b5beac53d49d53df1ebf83d2c9 -->
<!-- canonical-section-sha256: 2c9668b1b0b91a53ea557eb4dcea39ca0160a2fc8aba59178b764c9d71e1b108 -->
<!-- source-title: 4. Retention Classes and Physical Backup -->
<!-- source-anchor: #4-retention-classes-and-physical-backup -->
<!-- translation-status: AI-assisted, unreviewed -->

### 4. Kelas Retensi dan Cadangan Fisik


*Singkatnya, setiap entri Catatan Perkara Forum ditandai rutin atau nonrutin saat dibuat. Ketika perkara ditutup, setiap entri nonrutin mendapat cadangan fisik luring yang terpisah dari sistem forum, dan entri terpenting disimpan di lebih dari satu wilayah.*

Sistem menandai setiap entri Catatan Perkara Forum dengan kelas retensi saat dibuat, sebagaimana diwajibkan kolom **kelas retensi** dalam **CF-15.465 §4** (*Kolom Wajib*). Kelas ditentukan oleh aturan, bukan pilihan pejabat, menurut [Bab Dua §15.5 Otomasi](core_02.040_stewardship_capacity_principles.md#155-automation). Kelas hanya boleh dinaikkan, tidak pernah diturunkan, dan setiap perubahan dicatat.

**Rutin.** Entri hanya rutin bila kehilangannya tidak mengubah hak, pemulihan, atau kemampuan siapa pun untuk mengajukan keberatan atau mengaudit, dan forum dapat membangunnya kembali sepenuhnya dari entri lain yang disimpan. Contohnya tanda terima, pemberitahuan jadwal dan pengingat, peringatan status, serta log rujukan duplikat.

**Nonrutin.** Semua entri lainnya nonrutin, dan keraguan diputuskan sebagai nonrutin. Apa pun tingkatnya, berikut ini nonrutin.

- keputusan, perintah, atau catatan beralasan yang mengakhiri atau membentuk pokok perkara;
- perkara yang membuka atau memperbaiki [Catatan Kedudukan](definitions/subcore_03.accountability_standing.md#defa312-standing-record), atau mengukuhkan, memperbaiki, atau mencabut Catatan Sertifikasi Sistem atau Institusi;
- entri Catatan Perkara Forum yang mengikat atau menjadi preseden di luar para pihak, seperti pertanyaan untuk diputus, putusan konstitusional, putusan penyelarasan, atau pemulihan untuk seluruh kelas atau secara struktural;
- perintah darurat, sementara, penahanan, atau pembatasan, dan setiap perkara yang menyangkut kebebasan, keselamatan, atau kehilangan tak terpulihkan, termasuk Risiko Eksistensial dan Kapasitas Pemulihan Ekologis;
- perkara bukti terbatas dan entri Catatan Perkara Forum tentang makhluk berperasaan yang dilindungi;
- perkara integritas, yaitu penguasaan, kegagalan mengundurkan diri, rujukan cadangan, penguasaan tingkat keluarga, aktivasi kesinambungan, dan kegagalan kapasitas;
- catatan adjudikasi Status Kesentienan;
 - catatan yang dibuat di atas kertas atau secara luring selama operasi terganggu menurut **CF-15.465 §7** (*Publikasi, Retensi, dan Rekonsiliasi*); dan
- entri yang mencatat penyelesaian atau penutupan sebelumnya sementara keberatan, banding, atau peninjauan sekunder masih berlangsung. Perkara ditutup untuk cadangan fisik hanya pada penyelesaian akhir tanpa peninjauan tertunda.

**Cadangan fisik.** Cadangan fisik adalah salinan tahan lama yang disimpan luring dan terpisah dari sistem forum sendiri, di atas kertas atau media luring sekali tulis, sehingga penguasaan, gangguan, atau ransomware tidak dapat menjangkaunya.
- **Kapan:** Saat penutupan, yaitu penyelesaian akhir tanpa peninjauan tertunda, sistem membuat satu cadangan fisik setiap entri nonrutin dalam Catatan Perkara Forum. Tidak diperlukan permintaan terpisah. Jika perkara dibuka kembali, entri yang ditambahkan kemudian dicadangkan pada penutupan berikutnya.
- **Salinan dini:** Jika sistem digital forum terganggu atau kesinambungan diaktifkan menurut **CF-15.450** (*Kesinambungan Forum*) sebelum perkara ditutup, entri nonrutin yang sudah dibuat segera dicadangkan.
- **Kaitan dengan salinan digital:** Setiap cadangan fisik membawa hash yang mengaitkannya dengan entri digital, dan pemulihan darinya diuji dalam latihan menurut **CF-15.450 §10** (*Latihan dan Pengujian*).
**Tempat penyimpanan:** Bagian publik masuk ke [Perpustakaan Konstitusional](definitions/subcore_03.accountability_forums_and_routing.md#defa22-constitutional-library) dan bagian terbatas ke [Arsip Konstitusional](definitions/subcore_03.accountability_forums_and_routing.md#defa21-constitutional-archive), sebagaimana ditetapkan [§5 Perpustakaan dan Arsip Konstitusional](#5-constitutional-library-and-constitutional-archive).
- **Saat berpindah:** Kelas retensi mengikuti Catatan Perkara Forum pada pemindahan menurut **CF-15.415 §12** (*Prosedur Pemindahan*), dan perkara ditutup sekali, di forum pemimpin terakhirnya.

**Catatan Esensial.** Catatan berikut adalah [Catatan Esensial](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record) karena tatanan konstitusional tidak dapat dibangun kembali tanpanya.

- putusan konstitusional dan doktrin umum, termasuk putusan penyelarasan yang menetapkan doktrin dan pertanyaan untuk diputus oleh forum **Konstitusional**;
- keputusan forum yang mengukuhkan, memperbaiki, atau mencabut Catatan Sertifikasi Sistem atau Institusi;
- catatan adjudikasi Status Kesentienan dan putusan tentang Risiko Eksistensial;
- catatan penguasaan, aktivasi kesinambungan, pemulihan, dan rekonsiliasi;
- register dan indeks Perpustakaan Konstitusional dan Arsip Konstitusional, termasuk hash yang mengaitkan setiap cadangan fisik dengan entri digitalnya;
- setiap [Catatan Benturan Konstitusional](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i3-constitutional-collision-record), termasuk unsur dan tautan wajibnya, dengan tetap menjaga batas akses yang berlaku;
- catatan adopsi dalam rantai adopsi dan catatan kustodi yang diwajibkan oleh [Bab Dua puluh tiga §3.2 Rantai Kustodi](core_22.000_incorporation.md#32-custody-chain);
- setiap [Catatan Kedudukan](definitions/subcore_03.accountability_standing.md#defa312-standing-record) pada slot 5 atau lebih tinggi di Sumbu Kontribusi atau Sumbu Pelanggaran, yang cadangan fisiknya mengikuti [Subinti 10-B §8.5 Cadangan Fisik dan Salinan Bersertifikat](subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies); dan
- setiap catatan pemengaruh utama yang disimpan Kantor Pengungkapan Publik menurut [Subinti 7-I §7.2 Catatan Pemengaruh Utama](subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record); dan
- setiap Catatan Tindakan untuk kekuasaan luar biasa yang diwajibkan [Pasal XXVI-D](core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers) (*Catatan Tindakan untuk Kekuasaan Luar Biasa*), dengan kerahasiaan dan batas akses yang berlaku tetap terjaga.

Cadangan fisik Catatan Esensial disimpan setidaknya di tiga tempat terpisah di wilayah berbeda, dengan kustodian berbeda, sehingga satu bencana, penyitaan, perintah hukum, atau penguasaan tidak dapat menjangkau semua salinan. Bila terdapat lebih dari satu pengadopsi, mereka didorong menyimpan lebih banyak salinan dengan saling menukar salinan tersegel, dan setiap pertukaran mempertahankan batas akses pada dokumen asli.
