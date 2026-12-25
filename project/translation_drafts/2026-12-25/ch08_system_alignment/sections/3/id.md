<!-- locale: id -->
<!-- source-file-sha256: 219761e9eb86bd6e2fc867cff1ff771e3ab96fae22217383aff1b28ce62b6edc -->
<!-- canonical-section-sha256: aa86da9bf62a8f3d47683d0ebaa5b4a9983b9feaa93ed3b751b1796ebf3b701c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Urutan Sertifikasi

```mermaid
flowchart TB
  subgraph Sys["Sistem dan Pihak Pengoperasi"]
    direction TB
    S1["1. Klasifikasikan sistem<br/>dan ajukan bukti"]
    S2["2. Nilai risiko dan<br/>rencanakan perlindungan"]
    S3["3. Selesaikan pemberitahuan dan<br/>prasyarat mulai beroperasi"]
    S4["4. Operasikan, pantau,<br/>dan tanggapi insiden"]
  end
  subgraph Con["Forum Konstitusional dan Pengawasan"]
    direction TB
    C1["A. Verifikasi kelas dan<br/>penilaian risiko independen"]
    C2["B. Evaluasi bidang dan<br/>verifikasi pengungkapan risiko"]
    C3["C. Peninjauan independen oleh forum<br/>dan keberatan pemangku kepentingan"]
    C4["D. Terbitkan keputusan dan<br/>syarat sertifikasi"]
    C5["E. Verifikasi prasyarat dan<br/>terbitkan Catatan Sertifikasi"]
    C6["F. Dengar keberatan,<br/>sertifikasi ulang, atau buka kembali"]
    C4 ~~~ C5
    C5 ~~~ C6
  end
  ST[["Bab Sepuluh: Catatan Status<br/>(hanya masukan terverifikasi)"]]

  S1 --> S2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Tersertifikasi| S3 --> C5 --> S4 --> C6
  C4 -.->|Tidak tersertifikasi:<br/>tahan mulai operasi dan perbaiki| S2
  C6 -.->|Sertifikasi ulang atau buka kembali| S2
  C5 -.->|Hanya masukan terverifikasi| ST
```

Keputusan dapat berupa sertifikasi penuh, sementara, atau tidak tersertifikasi menurut standar yang berlaku. Syarat sertifikasi yang wajib dipenuhi sebelum mulai beroperasi harus diselesaikan dan diverifikasi secara independen. Prosedur forum, hasil, dan aturan mulai operasi terdapat dalam [Subinti 8-D](subcore_08.040_system_alignment_certification_forum_process_outcomes.md).
