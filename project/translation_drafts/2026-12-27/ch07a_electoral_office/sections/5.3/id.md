<!-- locale: id -->
<!-- source-file-sha256: 4e4f44bb10867d2365be39eac00bac5f999bd6797cc44a0121fd038e829fd7f3 -->
<!-- canonical-section-sha256: a7d3b602291f580c68f450d8723b86fd5eeaff83d81933201d283b0e3f4e56ab -->
<!-- source-title: 5.3 Checking the Result -->
<!-- source-anchor: #53-checking-the-result -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="53-checking-the-result"></a>
#### 5.3 Memeriksa Hasil

Sebelum mengesahkan hasil apa pun, kantor memverifikasi hitungan melalui audit tangan statistik, data penghitungan terbuka, dan perangkat pemungutan yang diperkeras:

- **Audit setelah setiap pemungutan:** sebelum hasil disahkan, kantor membandingkan sampel acak surat suara dengan hitungan memakai metode pembatasan risiko yang diterbitkan, dan memperluas sampel hingga memenuhi tingkat keyakinan metode itu. Sampel, metode, dan temuan diterbitkan.
- **Data hitungan yang dapat diperiksa siapa pun:** kantor menerbitkan data surat suara dan rekap yang menjadi dasar hitungan, dalam bentuk yang memungkinkan siapa pun mengulangnya tanpa mengungkap suara makhluk mana pun, sebagaimana diwajibkan Bab Sembilan Belas §6.2 *Catatan, Persyaratan, dan Netralitas Metode* pada *Hasil yang Dapat Diverifikasi*.
- **Mesin:** perangkat lunak atau alat untuk mencatat atau menghitung suara harus memenuhi pengamanan perangkat keras dan verifikasi yang ketat:
  - **Terbuka, tahan lama, dan diuji independen:** desain dan kodenya diterbitkan untuk diperiksa, meninggalkan jejak kertas atau tahan lama lain yang dapat diperiksa setiap makhluk berkesadaran, dan peninjau luar mengujinya sebelum setiap penggunaan;
  - **Tanpa jaringan dan diverifikasi sebelum dan sesudah setiap pemungutan:** mesin pemungutan dan penghitungan harus tidak berjaringan (terisolasi secara fisik, tanpa perangkat nirkabel atau jaringan luar) dan menjalankan instalasi perangkat lunak terverifikasi yang hash kriptografisnya diperiksa sebelum pemungutan dibuka dan diperiksa lagi setelah ditutup; dan
  - **Arsitektur jangka panjang hanya ROM:** pengadopsi harus beralih ke perangkat penanda dan penghitung surat suara hanya-baca (ROM saja), dengan citra ROM, kode sumber, dan desain perangkat keras yang terbuka serta sepenuhnya dapat diaudit sebagai **Tipe O** (*Data Pengungkapan Dasar Pengawasan Publik Terbuka*) menurut [Subinti 4-A §7 Klasifikasi Data](subcore_04.010_data_types.md#7-data-classifications), dengan memori volatil (RAM) hanya sebesar kebutuhan menyimpan satu surat suara sampai dicetak, tanpa penyimpanan persisten yang dapat ditulis.
