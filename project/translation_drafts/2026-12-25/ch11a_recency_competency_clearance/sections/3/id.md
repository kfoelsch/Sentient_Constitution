<!-- locale: id -->
<!-- source-file-sha256: a65cee7fa5f3886c663598e35f2f2561e5b6ab90cadc4ed5ee58dd8c35b1412f -->
<!-- canonical-section-sha256: 21430df235f14377e105dfac7d5fe3414b3a68a07d208e7a622a2bdf4b3e67fd -->
<!-- source-title: 3. Currentness Calculation -->
<!-- source-anchor: #3-currentness-calculation -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-currentness-calculation"></a>
### 3. Perhitungan Keberlakuan Kini

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [Bab Sebelas §3.1 Kebaruan dan Keberlakuan Kini](core_11.000_contribution_consequences.md#31-recency-and-currentness).
- Baca bersama: [Subinti 10-E §3 Isi Catatan Kedudukan yang Digunakan](subcore_10.050_integration_record_processing_order.md#3-contents-of-the-standing-records-used).

</details>

<br>

*Singkatnya, kontribusi lama dihitung lebih sedikit, separuh setiap sepuluh tahun, dan berhenti dihitung bagi izin setelah lima puluh tahun. Catatan integrasi menunjukkan cara memperoleh setiap bobot.*

Kecuali aturan terbit yang lebih khusus bagi peran lebih ketat dan sah secara konstitusional, bobot kedudukan kini memakai waktu paruh 10 tahun, dihitung menurut hari penuh

`currentness weight = 2^(-days / 3652.5)`

Contoh bobot pada umur tahun penuh, jumlah hari tepat dapat sedikit berbeda

| Usia (tahun) | Bobot keberlakuan kini |
|---:|---:|
| 0 | 1.000 |
| 5 | 0.707 |
| 10 | 0.500 |
| 15 | 0.354 |
| 20 | 0.250 |
| 25 | 0.177 |
| 30 | 0.125 |
| 35 | 0.088 |
| 40 | 0.063 |
| 45 | 0.044 |
| 50+ | tidak ada (hanya historis) |

Sistem menerapkan bobot pada tiap kontribusi secara terpisah. Setelah 50 tahun kontribusi tetap dalam catatan historis tetapi tidak memberi bobot izin kini. Kontribusi berlanjut atau dipelihara dapat dibuktikan oleh Catatan Kedudukan kini alih-alih dianggap satu peristiwa lama. Tidak ada aturan kebaruan bagi pelanggaran yang belum selesai. Waktu saja tidak mengoreksi, memulihkan, menggantikan, atau menyelesaikannya.

Jika kontribusi atau masukan keberlakuan kininya digugat, sistem tetap harus menyusun dan menyimpan perhitungan otomatis, mengarahkan gugatan ke peninjauan berwenang, dan menjaga hasil agar dapat diperiksa. Gugatan tidak menghapus catatan kontribusi historis.

Catatan integrasi yang dihitung otomatis menampilkan, untuk setiap kontribusi yang dipakai sebagai masukan keberlakuan kini

- **Sumber dan usia:**
  - catatan kontribusi dan versi yang digunakan;
  - dasar usia atau status berlanjut yang dipakai;
  - bobot keberlakuan kini yang dihasilkan;
- **Cara dihasilkan:**
  - apakah bobot dihasilkan otomatis atau setelah peninjauan gugatan;
  - apakah kontribusi hanya historis untuk tujuan izin; dan
  - apakah aturan terbit khusus peran yang lebih ketat mengganti waktu paruh baku 10 tahun bagi kontribusi ini, dan jika ya aturan dan versi mana.
