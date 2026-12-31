<!-- locale: id -->
<!-- source-file-sha256: 98d8ee26b96fa0925607c6109c8a1fd87e67d37e6685cd93db6e244364c81778 -->
<!-- canonical-section-sha256: b527f769d2dd92470028e69b4febce9dbc6a6e5e63adc6953a281ae7e81157e9 -->
<!-- source-title: 9. Act Records and Attributable Handoffs -->
<!-- source-anchor: #9-act-records-and-attributable-handoffs -->
<!-- translation-status: AI-assisted, unreviewed -->

### 9. Catatan Tindakan dan Serah Terima yang Dapat Diatribusikan

<a id="9-act-records-and-attributable-handoffs"></a>

<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu:
  - [§3](#3-four-seat-constitutional-requirement) – [§8](#8-emergency-and-urgent-action);
  - [Catatan Tindakan yang Mengikat secara Material](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record);
  - [Tindakan yang Dapat Diatribusikan](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s12-attributable-action);
  - [Integritas Atribusi](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
  - [Integritas Catatan](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity).
- Hilir: [CS-19.305 §10 tindakan yang dapat diperiksa dan diatribusikan](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action); [S6-A §6 — aturan kursi bersama](subcore_06.010_constitutional_lanes.md#ci-46-shared-seat-rules); §9; [`materially_binding_act_record.schema.json`](implementation/schemas/materially_binding_act_record.schema.json) (*bentuk dasar yang dapat diperiksa mesin, pendukung proses dan bukan definisi kedua*).
- Baca bersama: [§5 Pengalihan ke Kursi yang Keliru](#5-wrong-seat-routing); [S3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard).
</details>

*Dengan kata sederhana: setiap tindakan yang mengikat secara material memiliki Catatan Tindakan yang menunjukkan apa yang terjadi, siapa yang menduduki setiap kursi, apa yang diputuskan, dan ke mana tantangan harus diajukan.*

Setiap tindakan yang mengikat secara material harus memiliki [Catatan Tindakan yang Mengikat secara Material](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record) (**Catatan Tindakan**) yang dapat diidentifikasi. Catatan Tindakan dapat diwujudkan dalam satu catatan resmi khusus proses yang berlaku atau dalam rangkaian catatan resmi tertaut yang dapat diatribusikan dan menjaga integritas. Dokumen duplikat terpisah tidak diperlukan jika catatan resmi yang ada atau rangkaian tertaut itu dengan jelas mengidentifikasi semua unsur wajib, mempertahankan tautan dan riwayat versinya, serta tetap dapat diakses melalui jalur catatan resmi yang berwenang.

Catatan Tindakan setidaknya harus mengidentifikasi:

- identitas catatan yang stabil, versi terkini, serta cap waktu material untuk pembuatan dan perubahan;
- tindakan, cakupan material, status, dan otoritas yang mengaturnya;
- kursi pemrakarsa, pemegang, dan kewenangannya;
- kursi verifikasi atau otorisasi, pemegang, standar yang berlaku, penetapan, kondisi atau alasan material, serta waktu penetapan;
- kursi pencatatan, pemegang, kewenangan penitipan, dan versi yang dicatat;
- kursi keberatan atau jalur gugatan yang dipublikasikan serta status gugatan atau koreksi saat ini;
- setiap delegasi, pengunduran diri, penggantian, penggabungan yang diizinkan, atau penyimpangan darurat; dan
- bukti dan tautan catatan yang material, serah terima, penolakan, kondisi, keberatan yang belum terselesaikan, tenggat, versi yang digantikan, dan koreksi yang diperlukan untuk merekonstruksi tindakan.

Suatu proses dapat mensyaratkan lebih dari batas minimum ini, misalnya kolom tambahan atau lebih ketat sesuai jenis pekerjaannya. Proses tersebut tidak boleh menghilangkan atau bertentangan dengan butir mana pun di atas, atau menyimpan catatan dalam bentuk yang tidak lagi memungkinkan tindakan direkonstruksi.

Aturan privasi, kerahasiaan, dan keamanan yang sah menentukan siapa yang boleh melihat materi yang dilindungi dan bagaimana materi itu dibagikan. Aturan tersebut tidak pernah membenarkan penghapusan jejak resmi atau membuatnya tidak dapat digunakan ketika peninjau yang berwenang memerlukannya untuk memeriksa, menggugat, mengoreksi tindakan, atau meminta pemulihan.

Log menunjukkan siapa melakukan apa, tetapi dengan sendirinya tidak membuktikan bahwa tindakan itu sah. Log, tanda tangan, jejak model, daftar periksa, atau pengesahan yang dibuat oleh makhluk berkesadaran atau sistem yang melakukan tindakan memiliki peran terbatas:

- Materi ini dapat menjadi bukti atau ditautkan ke Catatan Tindakan.
- Materi ini tidak dapat menggantikan peninjauan dan keputusan independen ataupun Catatan Tindakan resmi itu sendiri.
