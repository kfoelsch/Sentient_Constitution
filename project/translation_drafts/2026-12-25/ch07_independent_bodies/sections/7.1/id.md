<!-- locale: id -->
<!-- source-file-sha256: 9afd6b9242c04da1b47bbc495a89a8182bc279127cc66e6f36f213d09c10ed8d -->
<!-- canonical-section-sha256: 956091932ba81e6dd83089699f2b7e6f1da9dedcc5a4c74e5fb77276db16738f -->
<!-- source-title: 7.1 How the Bodies Connect -->
<!-- source-anchor: #71-how-the-bodies-connect -->
<!-- translation-status: AI-assisted, unreviewed -->

#### 7.1 Hubungan Antarbadan

Bagan menunjukkan kantor dalam enam kelompok. Garis antarkelompok berarti kantor di dalamnya bekerja erat menurut subinti, dan label menunjukkan pertukaran utama. Hubungan ringan, seperti dari Keuangan ke kantor informasi dan teknis, tidak ditampilkan. Hubungan tiap kantor ada di [§7.3 Kantor](#73-the-offices) pada *Bekerja dengan*. Bagan membantu membaca, sedangkan subinti dan entri §7.2 (*Keluarga Forum*) serta §7.3 (*Kantor*) berlaku.

```mermaid
flowchart TB
    subgraph SV["Layanan bagi makhluk berkesadaran"]
        A["Kantor Pemilihan"]
        K["Kantor Kreasi dan Penemuan Publik"]
        V["Kantor Pendidikan Publik"]
        O["Kantor Konsuler dan Perjanjian Publik"]
        L["Kantor Pemulihan dan Restorasi Publik"]
    end
    subgraph IS["Layanan informasi"]
        D["Kantor Informasi Publik"]
        I["Kantor Pengungkapan Publik"]
        F["Kantor Keselamatan Publik"]
        X["Kantor Intelijen Publik"]
    end
    subgraph GO["Tata kelola dan pengawasan"]
        C["Kantor Penatalayanan Publik"]
        B["Kantor Kebijakan Publik"]
        G["Kantor Audit Publik"]
        M["Kantor Cadangan Dukungan Publik"]
        W["Kantor Peninjauan Kekuasaan Luar Biasa"]
    end
    subgraph FI["Keuangan"]
        H["Kantor Pajak Publik"]
        N["Kantor Kompensasi Publik"]
        R["Kantor Pengadaan Kontrak Publik"]
        U["Kantor Dana Cadangan Publik"]
    end
    subgraph TE["Teknis"]
        E["Kantor Risiko Publik"]
        J["Kantor Evaluasi Penelitian Publik"]
        T["Kantor Evaluasi Akar Penyebab Publik"]
        S["Kantor Standar Publik"]
        Y["Kantor Kesehatan Publik"]
    end
    subgraph IE["Infrastruktur dan ekologi"]
        P["Kantor Infrastruktur Publik"]
        Q["Kantor Ekologi Publik"]
    end
    GO ---|"prioritas dan evaluasi"| SV
    GO ---|"ukuran untuk keputusan"| IS
    GO ---|"bukti untuk keputusan"| TE
    GO ---|"rencana dan prioritas"| IE
    FI ---|"gaji, staf, dan perkiraan"| GO
    FI ---|"pendanaan dan kontrak"| IE
    IS ---|"daftar, registri, dan data hasil"| SV
    IS ---|"data dan bukti"| TE
    SV ---|"bukti dan standar"| TE
    IE ---|"standar dan bukti"| TE
```

Tiga kantor melayani setiap badan sehingga hubungan masing-masing tidak digambar.

- **Audit:** Kantor Audit Publik memverifikasi angka setiap badan menurut §4 (*Pendanaan Terlindungi*) dan §5 (*Kapasitas Darurat dan Lonjakan*).
- **Cadangan:** Kantor Cadangan Publik memegang cadangan setiap badan menurut §4.2 (*Cadangan*).
- **Cadangan staf:** Kantor Dukungan Publik menyimpan gambaran staf setiap badan dan meminjamkan staf terlatih menurut §5.4 (*Staf untuk Lonjakan*).

Kantor Pajak Publik membayar batas minimum pendanaan setiap badan, dan Kantor Evaluasi Akar Penyebab Publik dapat memimpin analisis kegagalan badan mana pun.
