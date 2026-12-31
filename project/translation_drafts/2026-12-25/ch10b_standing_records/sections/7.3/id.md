<!-- locale: id -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: cc4f4a4ecfa942f4dee38c90e3549ed6945daa0da65ec9625a35f2ed57e50854 -->
<!-- source-title: 7.3 Record Custodian -->
<!-- source-anchor: #73-record-custodian -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="73-record-custodian"></a>

#### 7.3 Kustodian catatan

Setiap Catatan Status memiliki [**pengelola catatan**](definitions/subcore_03.accountability_governance_architecture.md#defa-s36-record-custodian) bernama yang menyimpan catatan, mengendalikan versi menurut **bagian 6.4**, menerbitkan jalur gugatan menurut **bagian 6.1**, dan bertanggung jawab atas kesinambungannya. Posisinya terpisah dari otoritas pembuka ([§7.1 Pemisahan Tugas](#71-separation-of-duties)).

- **Penguasaan tidak boleh terputus:** Bila kustodian dibubarkan, berkonflik, atau diganti, penguasaan berpindah bersama jejak audit lengkap menurut [Pelestarian Bukti](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) kepada penerus yang disebut Piagam Sistem, Piagam Lembaga, atau penetapan cadangan, atau bila tidak ada, kepada Kustodian Catatan Cadangan ([§9.4 Pengelola Catatan Cadangan](#94-backup-record-custodian)).
- **Bila Kustodian Catatan Cadangan tidak dapat bertindak:** Forum pengawas menurut **bagian 4.7** menyimpan catatan atau menunjuk pemegang yang lulus uji [§7.10 Siapa yang Boleh Memegang Posisi Catatan Status](#710-who-may-hold-a-standing-record-seat). Subjek, pengklaim, atau penggugat boleh segera membawa catatan ke forum itu, dan forum yang menyimpan atau menunjuk pemegang tidak mendengar gugatan catatan tersebut.
- **Satu Catatan Status atau seluruh penyimpanan:** Jika konflik hanya menyangkut satu Catatan Status, hanya Catatan Status itu yang dipindahkan (lihat *Kustodian berkonflik pada satu Catatan Status* di bawah); jika kustodian itu berakhir atau tidak dapat melanjutkan tugasnya, seluruh Catatan Status yang dipegangnya dipindahkan beserta jejaknya.

