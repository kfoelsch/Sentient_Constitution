<!-- locale: id -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 Peta Pemisahan Empat Kursi

Setiap **Tindakan yang Mengikat secara Substansial** harus mematuhi pengaman berikut dalam tindakan yang sama:

- Kursi pemrakarsa tidak boleh memverifikasi atau mengotorisasi tindakannya sendiri.
- Kursi verifikasi atau otorisasi tidak boleh menyimpan catatan resmi atas tindakan itu.
- Kursi verifikasi atau otorisasi tidak boleh meninjau keberatan terhadap tindakan itu.
- Kursi verifikasi atau otorisasi dan kursi peninjauan keberatan harus berada di luar [Rantai Kendali Substansial](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) kursi pemrakarsa.

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (tidak mengikat): peta pemisahan empat kursi</span></strong></summary>

> Peta ini menunjukkan keempat fungsi dan penelusuran yang lazim atas suatu tindakan beserta Catatan Tindakannya. Peta ini tidak menambahkan kursi kelima, tidak menetapkan urutan yang berlaku universal, dan tidak mengubah aturan Bab 6 tentang independensi, penggabungan kursi yang proporsional, tindakan darurat, atau penyaluran keberatan.

</details>

<br>

```mermaid
flowchart TB
    I["Kursi pemrakarsa<br/><br/>Meminta, mengusulkan, mengoperasikan,<br/>mengklaim, atau memulai tindakan"]
    V["Kursi verifikasi atau otorisasi<br/><br/>Memeriksa bukti dan kewenangan;<br/>memverifikasi, mengotorisasi, menolak, atau memberi syarat"]
    R["Kursi penyimpanan catatan resmi<br/><br/>Memasukkan, mengubah, memelihara,<br/>dan memublikasikan Catatan Tindakan"]
    C["Kursi peninjauan keberatan<br/><br/>Menerima dan meninjau keberatan;<br/>mengoreksi, membatasi, atau menyalurkan"]
    I -->|tindakan atau permintaan| V
    V -->|penetapan| R
    R -->|catatan resmi mendukung| C
    C -->|hasil tinjauan| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
