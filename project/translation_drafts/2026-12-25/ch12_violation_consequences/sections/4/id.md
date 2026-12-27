<!-- locale: id -->
<!-- source-file-sha256: b5166b1289bd69d91101d500cb22be6ee31cdc7f3e65b222304233414d40f4a1 -->
<!-- canonical-section-sha256: e2334b840932aaa43af226a0f3f4faf8268ffd67d138c8bb678a2e6f8200e52e -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. Desain dan Penegakan Kunci

Secara sederhana, setelah kunci diperlukan menurut [§3.2 Pencegahan — Kunci Kedudukan Umum](#32-prevention--general-standing-locks), bagian ini menjelaskan cara merancang dan menegakkannya, menetapkan dan mengkalibrasinya, menjaganya tetap terlihat dan dapat ditinjau, menentukan kunci khusus yang wajib, serta aturan pelanggaran khusus yang mengubah cakupan atau proses. Bagian ini tidak membuka kembali pengukuran Bab Sepuluh (Penilaian Kedudukan) dan tidak membolehkan kontribusi mengimbangi kunci.

Rancang kunci dalam urutan ini.

- **Tentukan kunci:**
  - Nyatakan apa yang menjadi tempat penautannya ([§4.1 Definisi dan Penerapan](#41-definition-and-attachment)).
  - Jangan buat cakupannya lebih luas dari yang diperlukan oleh risiko ([§4.2 Proporsionalitas dan Kalibrasi](#42-proportionality-and-calibration)).
  - Tampilkan ketentuannya dan pertahankan jalur peninjauan ([§4.3 Keterlihatan Catatan dan Eskalasi](#43-record-visibility-and-escalation)).
- **Terapkan aturan khusus:**
  - Terapkan aturan pelanggaran khusus yang membentuk penautan itu ([§4.4 Aturan Pelanggaran Khusus](#44-special-violation-rules)).
  - Terapkan kunci khusus wajib dengan kolom penautan yang sama ([§4.5 Kunci Khusus](#45-special-locks)).
- **Pisahkan Penahanan Sementara:**
  - Penahanan Sementara bukan kunci, jadi pisahkan dari semuanya ([§4.6 Penahanan Sementara dan Kunci](#46-interim-holds-and-locks)).

**Kontribusi tidak mengimbangi kunci:**

- **Bantuan masa lalu:**
  - Bantuan masa lalu tidak membatalkan kerugian terverifikasi, melewatkan perbaikan, atau membuka jalur terbatas yang terkunci.
  - Aturan tanpa pengimbangan itu berada dalam [Subinti 10-B §4.4 Catatan Kedudukan Tertaut dan Jembatan Tanpa Pengimbangan](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) dan berlaku di sini.
  - Bantuan setelah pelanggaran dapat dihitung sebagai restitusi menurut [§3.1.2 Pemulihan](#312-remedy), dan hanya di sana.
- **Tempat kontribusi diatur:**
  - [§3 Pelanggaran, Koreksi, dan Pencegahan](#3-violation-correction-and-prevention) sudah menyatakan kontribusi tidak menentukan kunci.
  - Yang dapat dilakukan kontribusi diatur dalam [§3 Konsekuensi Kontribusi](core_11.000_contribution_consequences.md#3-contribution-consequences) dan [§4 Pemulihan dan Penilaian Ulang](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment).
