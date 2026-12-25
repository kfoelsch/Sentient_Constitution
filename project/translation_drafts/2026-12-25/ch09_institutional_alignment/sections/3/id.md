<!-- locale: id -->
<!-- source-file-sha256: a1e5d1a05fabfae5fdc56269311fa717c3824172ff372c2aafcfb59f567d37bf -->
<!-- canonical-section-sha256: 5bc642826b7f37e2f75b90d093de0661300729add970d05fc1e643fe15b9a70c -->
<!-- source-title: 3. Certification Sequence -->
<!-- source-anchor: #3-certification-sequence -->
<!-- translation-status: AI-assisted, unreviewed -->

### 3. Urutan Sertifikasi

```mermaid
flowchart TB
  subgraph Inst["Institusi (dapat dibentuk dan beroperasi tanpa sertifikasi)"]
    direction TB
    I1["1. Klasifikasikan institusi<br/>dan daftarkan sistemnya"]
    I2["2. Nilai risiko dan<br/>rencanakan perlindungan"]
    I3["3. Beroperasi dalam batas tersertifikasi<br/>dan laporkan perubahan material"]
  end
  subgraph Con["Forum Konstitusional dan Pengawasan"]
    direction TB
    C1["A. Verifikasi kelas dan<br/>penilaian risiko independen"]
    C2["B. Evaluasi persyaratan dan<br/>verifikasi pengungkapan risiko"]
    C3["C. Peninjauan independen oleh forum<br/>dan keberatan pemangku kepentingan"]
    C4["D. Catat hasil dan terbitkan<br/>Catatan Sertifikasi Institusional"]
    C5["E. Tinjau kewenangan baru<br/>atau perubahan material"]
    C6["F. Buka kembali sertifikasi sistem<br/>yang terdampak bila diwajibkan"]
    C4 ~~~ C5
  end

  I1 --> I2 --> C1 --> C2 --> C3 --> C4
  C4 -->|Ruang lingkup tersertifikasi| I3 --> C5 --> C6
  C4 -.->|Tidak tersertifikasi:<br/>perbaiki dan ajukan kembali| I2
  C6 -.->|Buka kembali peninjauan| I2
```

Status institusi, ruang lingkup kewenangan yang disertifikasi, dan interaksinya dengan sertifikasi sistem mengikuti aturan hasil yang spesifik. Bab ini tidak menjadikan sertifikasi institusional sebagai prasyarat pembentukan atau kelanjutan operasi.
