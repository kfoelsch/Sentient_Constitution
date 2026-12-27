<!-- locale: id -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Pelemahan Menggagalkan Definisi

Bagian ini mengatur cara definisi dibangun dan dibaca. Apakah sistem gagal memenuhi definisi dalam praktik, serta pola pengelakan mana yang diperhitungkan, ditetapkan oleh [Subcore 3-B §3 Integritas Definisi dan Batas Antipengelakan](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) dan [§4 Ketidakpatuhan dari Perilaku Sistem yang Teramati](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

Definisi tidak terpenuhi jika cara penyusunan, pembacaan, atau penerapannya memungkinkan satu bagian terpenuhi sambil
- melemahkan, menghindari, atau bertentangan dengan bagian lain
- menghasilkan hasil yang tidak memenuhi makna, penilaian, dan persyaratan dunia nyata definisi secara penuh ketika seluruh sistem berjalan
- membiarkannya lulus hanya sebagian, hanya untuk kasus terpilih, atau hanya dalam kondisi tertentu, padahal kelulusan itu tidak bertahan dalam kondisi yang sebenarnya diwajibkan definisi
