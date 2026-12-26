<!-- locale: id -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 74a80791545a0d4dd39f8c1314fb2b2c2fa97f9106b5a631571ddc287069c63d -->
<!-- source-title: 3.4 Remedy Parity and Lock Preconditions -->
<!-- source-anchor: #34-remedy-parity-and-lock-preconditions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-remedy-parity-and-lock-preconditions"></a>
#### 3.4 Kesetaraan Pemulihan dan Prasyarat Kunci

Secara sederhana, menerbitkan kunci murah, sedangkan menjalankan perbaikan, pemulihan, dan peninjauan mahal. Jika dibiarkan, separuh bab yang murah terus berjalan sementara yang mahal kekurangan sumber daya. Subbagian ini menghubungkan keduanya. Kunci biasa tidak dapat melekat sebelum berkas pemulihan untuk temuan pelanggaran yang sama benar-benar dibuka. Bila pekerjaan pemulihan atau restorasi pengadopsi untuk suatu kelas kunci terlambat dari batas waktunya, kunci biasa baru pada kelas itu secara bawaan mengambil bentuk paling ringan dan yang sudah ada ditinjau. Kunci paling berat dikecualikan agar penumpukan pemulihan tidak dapat melepaskannya.

Subbagian ini memiliki empat bagian.

- [§3.4.1 Prasyarat Pembukaan Pemulihan](#341-opened-remedy-precondition);
- [§3.4.2 Ambang Kesetaraan Pemulihan](#342-remedy-parity-tripwire);
- [§3.4.3 Pengecualian dari Ambang](#343-exemptions-from-the-tripwire); dan
- [§3.4.4 Mengukur Kesetaraan Pemulihan](#344-measuring-remedy-parity).
