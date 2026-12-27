<!-- locale: id -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: b70dc8cb33d775b5a369c5cf30452413c8a1d89b112630d4efeffa1c90996c45 -->
<!-- source-title: 8.3 Moving to a Higher System Class -->
<!-- source-anchor: #83-moving-to-a-higher-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="83-moving-to-a-higher-system-class"></a>
#### 8.3 Berpindah ke Kelas Sistem Lebih Tinggi

*Secara sederhana: sistem diuji dengan cara yang sama setiap kali. Jika faktanya berubah, lakukan uji yang sama lagi.*

Sistem naik ketika memenuhi uji kelas lebih tinggi. Tidak ada uji terpisah untuk perpindahan:

- **Risiko dahulu:** sistem yang LEQU tahunan berisikonya mencapai rentang lebih tinggi pada [§4.1 Garis Risiko](#41-risk-line) sekurang-kurangnya berada pada kelas itu.
- **Lalu semua uji lain:** [§5 Uji Kelas Sistem](#5-the-system-class-tests) juga mencantumkan tanda yang menuntut peninjauan ulang kelas sistem. Sistem dapat naik lebih dari satu kelas sekaligus.
- **Penggunaan bermusuhan dihitung:**
  - **Yang dicakup:** penggunaan adversarial, eksploitasi strategis, dan penyalahgunaan terkoordinasi
  - **Kapan dihitung:** bila meningkatkan risiko, dampak, atau ketergantungan secara material
  - **Cara menilai:** menurut [§3.6 Dinamika Adversarial dan Strategis](#36-adversarial-and-strategic-dynamics)
