<!-- locale: id -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 Pengurutan Sengketa

<a id="dispute-sequencing"></a>
Di dalam sistem, institusi, atau bidang keputusan yang sudah disahkan, sengketa biasa berjalan dalam dua langkah:

- Pertama, sengketa memakai jalur keberatan dan proses hukum [Partisipasi Sistem Pemangku Kepentingan](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) yang dipublikasikan.
- Bab ini mengirim perkara ke forum yang sesuai dengan kepentingan utamanya menurut **bagian 4** bila jalur itu:
  - membiarkan hasil tetap disengketakan;
  - tidak ada;
  - dikuasai; atau
  - tidak dapat secara sah memberi pemulihan yang diperlukan.

Tiga aturan mencegah urutan ini menjadi alat penundaan:

- Forum **Integritas**, **Domain Forum Teknis**, **Lingkungan**, dan **Konstitusional** memimpin secara bawaan jika bidangnya merupakan kepentingan utama. Ini urutan normal dalam proses tersebut.
- Proses internal yang belum selesai, label "penghabisan upaya", atau klaim bahwa peninjauan internal belum selesai tidak boleh menunda forum utama, menggantikan putusan pokoknya, atau menghabiskan batas waktu **Pasal XXX-C** (*Batas Minimum Penyelesaian Tepat Waktu dan Anti-Penundaan*).
- Akses langsung tetap terbuka jika menunggu secara material membahayakan hak, bukti, independensi, atau cara praktis memulihkan yang hilang.

```mermaid
flowchart TB
  dispute["Sengketa biasa dalam sistem yang telah berwenang"]
  challengePath[["Jalur keberatan Partisipasi Sistem Pemangku Kepentingan yang diterbitkan<br/><br/>Di luar bab ini"]]
  stillOpen["Masih dipersengketakan, tidak ada, dikuasai, atau tidak dapat memberi pemulihan"]
  route["Bab Lima belas merutekan menurut kepentingan utama"]
  lead["Keluarga utama: Makhluk Berperasaan, Teknis, Institusional, Lingkungan, Integritas, atau Konstitusional"]
  direct["Akses langsung jika penundaan membahayakan hak, bukti, independensi, atau pemulihan"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
