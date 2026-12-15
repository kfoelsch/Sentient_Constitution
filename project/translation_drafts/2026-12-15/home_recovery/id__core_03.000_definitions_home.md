<!-- Extracted historical staging; unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/id__core_03.000_definitions_home.md
Input SHA-256: 68a0616ce468e2d19cc5b1d59362924b7cb8c3be9250371dd70c26861c880804
Source: core_03.000_definitions_home.md; commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
-->

<!-- Staging addition: translation of current source §1 only. Source: core_03.000_definitions_home.md#1-purpose-role-and-scope; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. -->
<a id="1-purpose-role-and-scope"></a>
### Tambahan staging — §1 Tujuan, Peran, dan Cakupan

*Dalam bahasa sederhana: bab ini adalah kamus. Setiap istilah yang didefinisikan memiliki satu tempat resmi; bab-bab berikutnya menerapkan istilah itu, bukan diam-diam mendefinisikannya ulang.*

**Tujuan:** Bab Tiga menjawab apa arti setiap istilah dasar, termasuk Tumpukan Wewenang dan Hierarki Internal serta Korpus, dan di mana satu tempat resminya (**bagian 2**).

**Peran:** Bab ini adalah lapisan penamaan dalam tumpukan definisi dan memuat istilah yang digunakan lapisan lainnya:

- Subcore bab ini menyediakan mekanismenya, yang dianggap tetap oleh bab ini:
  - [Subcore 3-A](../../subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements) menjelaskan bagaimana setiap definisi dibangun;
  - [Subcore 3-B](../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) menjelaskan arti kegagalan memenuhi definisi yang berlaku; dan
  - [Subcore 3-C](../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) menjelaskan siapa yang harus membuktikan kepatuhan, dan bagaimana.
- Subcore 3-D sampai 3-O memuat setiap definisi secara lengkap: satu berkas tujuan untuk setiap tujuan dan kaki (3-D sampai 3-I) serta satu berkas pita untuk setiap pita (3-J sampai 3-O), yang tercantum dalam [kompas](../../core_03.000_definitions_home.md#6-compass-and-definition-map). Bab ini adalah ikhtisarnya.
- Bab-bab berikutnya dan teks implementasi menerapkan istilah Bab Tiga menurut aturan di **bagian 2**.
- [Bab Empat](../../core_04.000_rights_part_a.md#chapter-four-foundational-rights) memuat Lantai Hak. Bacalah untuk hak-haknya, lalu kembali ke sini untuk ketepatan istilah dalam penafsiran, audit, dan ajudikasi.

Dua aturan mengatur cara bab lain memenuhi suatu definisi Bab Tiga setelah memanggilnya:

- definisi mandiri, setelah dipanggil, dipenuhi sepenuhnya pada bagian Ontologis, Pengukuran, Penilaian, dan Kepatuhannya (**bagian 3**); dan
- anggota suatu klaster dependen dipenuhi bersama-sama, dan tidak ada anggota yang menjadi jalan pintas untuk menghindari yang lain (**bagian 4**).

**Cakupan bab:** Bab ini mencakup:

- tempat kanonik dan aturan tanpa duplikasi (**bagian 2**);
- aturan untuk definisi mandiri (**bagian 3**) dan klaster dependen (**bagian 4**);
- cara kerja definisi dan pembuktian, dinyatakan sebagai satu baris untuk tiap jaminan, dengan aturan lengkap dalam berkas subcore bab ini (**bagian 5**);
- kompas dan peta definisi, beserta direktori alfabetis yang menunjukkan tempat tiap definisi (**bagian 6**); dan
- dua definisi lengkap—satu definisi mandiri dan satu klaster dependen—ditampilkan sebagai contoh lengkap struktur setiap definisi (**bagian 7**, yang menutup bab ini).

<!-- Staging addition: translation of current source §2 only. Source: core_03.000_definitions_home.md#2-why-definitions-have-one-home; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; unreviewed. Other sections remain unreconciled; retain this addition separately from the legacy body. -->
<a id="2-why-definitions-have-one-home"></a>
### Tambahan staging — §2 Mengapa Definisi Memiliki Satu Rumah

*Dalam bahasa sederhana: setiap istilah terdefinisi memiliki satu rumah resmi. Rumah itu menentukan makna istilah tersebut. Berkas lain boleh menerapkannya, tetapi tidak boleh diam-diam mendefinisikannya ulang.*

Konstitusi hanya sekokoh makna kata-katanya. Jika satu istilah dapat didefinisikan di dua tempat, suatu aturan dapat dipersempit tanpa amendemen, hanya dengan menerapkan definisi yang lebih lemah. Memberi setiap istilah satu rumah memungkinkan setiap pembaca, forum, dan pengadopsi menemukan makna yang mengendalikan; setiap perubahan menjadi terlihat dan mengikuti proses amendemen yang berlaku bagi rumah tersebut.

Tiga aturan menjaga setiap istilah terdefinisi tetap di satu tempat:

- Setiap definisi konstitusional, deskripsi definisi, dan konsep ketertelusuran terklaster harus memiliki satu **rumah kanonik** dalam korpus ini — satu tempat resmi yang mengendalikan makna istilah, jangkauannya, dan apa yang dihitung sebagai pemenuhannya.
  - Tidak ada teks terinkorporasi atau implementasi yang boleh membuat definisi kedua, penjelasan yang bersaing, atau pernyataan ulang yang lebih sempit atas istilah yang rumah kanoniknya telah ditetapkan oleh Konstitusi ini atau peta arsitektur korpus yang diadopsi di bawahnya.
- Teks implementasi terinkorporasi hanya boleh menerapkan istilah kanonik dengan menunjuk kembali ke rumah itu, lalu menyatakan kriteria, prosedur, klasifikasi, kontrol, atau kondisi khusus lapisan dalam cakupan yang ditetapkan.
  - Jika teks itu memakai label lokal atau singkatan, teks tersebut harus menyatakannya dengan jelas. Rumusan lokal itu bukan definisi baru. Rumusan tersebut menjadi resmi hanya jika rumah kanonik istilah itu diamendemen untuk memasukkannya.
- Jika rumusan di luar rumah kanonik tampak memperluas, mempersempit, mengganti, atau bersaing dengan definisi kanonik, definisi kanonik yang berlaku. Jika memungkinkan, baca rumusan luar itu sebagai rincian implementasi. Jika tidak, rumusan yang bersaing tidak berlaku sejauh terdapat konflik.

<!-- Staging addition: translation of pinned current source §3. Source: core_03.000_definitions_home.md#3-independent-definitions; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="3-independent-definitions"></a>
### Tambahan staging — §3 Definisi Mandiri

*Dalam bahasa sederhana: definisi mandiri adalah blok bangunan yang dapat digunakan kembali. Definisi ini berdiri sendiri, kecuali suatu klaster mewajibkan definisi-definisi itu dipenuhi bersama.*

**Definisi Mandiri** adalah blok bangunan semantik yang dapat digunakan dalam berbagai definisi. Definisi ini menetapkan konstruksi ontologis, pengukuran, penilaian, dan kepatuhan yang dipakai bersama. Terapkan definisi tersebut di mana pun definisi itu relevan secara material bagi perilaku sistem, hasil, cakupan evaluasi, atau penentuan kepatuhan.

Definisi Mandiri dan Semi-Mandiri tidak mensyaratkan pemenuhan bersama dengan definisi lain, kecuali definisi Klaster Dependen secara tegas mewajibkannya ([bagian 4 — Aturan Klaster Dependen](#4-dependent-cluster-rules)). [§3.1 Pemanggilan, Pemenuhan, dan Kepatuhan](#31-invocation-satisfaction-and-compliance) berlaku setiap kali suatu Definisi Mandiri dipanggil.

<a id="31-invocation-satisfaction-and-compliance"></a>
#### 3.1 Pemanggilan, Pemenuhan, dan Kepatuhan

*Dalam bahasa sederhana: ketika suatu definisi mandiri berlaku, definisi itu harus dipanggil, ditelusuri, dan dipenuhi sepenuhnya — tidak boleh memilih bagian yang nyaman saja.*

Subbagian ini memiliki enam bagian:

- [§3.1.1 Pemanggilan yang Diwajibkan](#311-required-invocation);
- [§3.1.2 Ketertelusuran Definisi yang Dipanggil](#312-traceability-of-invoked-definitions);
- [§3.1.3 Pemenuhan Penuh](#313-full-satisfaction);
- [§3.1.4 Konsistensi dengan Definisi Lain](#314-consistency-with-other-definitions); dan
- [§3.1.5 Pemanggilan Selektif dan Fragmentasi adalah Pengelakan](#315-selective-invocation-and-fragmentation-are-evasion).

<a id="311-required-invocation"></a>
##### 3.1.1 Pemanggilan yang Diwajibkan

*Dalam bahasa sederhana: jika suatu definisi penting bagi perkara, definisi itu harus digunakan.*

Jika suatu Definisi Mandiri secara material berpengaruh pada keputusan kepatuhan, keputusan itu harus menggunakan definisi tersebut dan menerapkannya dengan benar. Keputusan kepatuhan yang mengabaikan definisi yang demikian atau menerapkannya secara keliru tidak sah.

<a id="312-traceability-of-invoked-definitions"></a>
##### 3.1.2 Ketertelusuran Definisi yang Dipanggil

*Dalam bahasa sederhana: setiap definisi yang digunakan dalam evaluasi harus dapat ditelusuri, bagian demi bagian, hingga apa yang benar-benar dilakukan sistem.*

Semua Definisi Mandiri yang dipanggil dalam evaluasi sistem harus dicantumkan secara tegas dalam pemetaan Ketertelusuran Definisi ([Subcore 3-C §4 Persyaratan Ketertelusuran Definisi](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement)). Pemetaan tersebut harus mencakup setiap komponen definisi:

- Ontologis (O);
- Pengukuran (M);
- Penilaian (A); dan
- Kepatuhan (C).

Untuk setiap Definisi Mandiri yang dipanggil, pemetaan ketertelusuran harus menunjukkan hubungan definisi itu dengan hal-hal yang dapat diamati dilakukan sistem dan dengan penentuan apakah sistem mematuhi aturan. Pemetaan tersebut harus menggambarkan sistem sebagaimana benar-benar dijalankan, dengan seluruh fungsinya, bukan versi yang dipersempit atau hanya untuk pengujian.

<a id="313-full-satisfaction"></a>
##### 3.1.3 Pemenuhan Penuh

*Dalam bahasa sederhana: memenuhi sebagian dari suatu definisi bukan berarti memenuhinya.*

Setelah suatu Definisi Mandiri dipanggil, sistem harus memenuhi keempat komponennya: apa arti istilah itu (O), bagaimana istilah itu diukur (M), bagaimana istilah itu dinilai (A), dan apa yang harus benar dalam praktik (C). Keempat komponen itu dipenuhi bersama, sebagaimana diwajibkan [Subcore 3-A §3 Komponen Definisi dan Pemenuhan Bersama](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction). Memenuhi hanya sebagian komponen, atau hanya menerapkan bagian yang menguntungkan, merupakan ketidakpatuhan.

<a id="314-consistency-with-other-definitions"></a>
##### 3.1.4 Konsistensi dengan Definisi Lain

*Dalam bahasa sederhana: suatu definisi dibaca bersama definisi lain yang berlaku bagi sistem yang sama, pada waktu yang sama, dan dalam kondisi yang sama.*

Definisi Mandiri berdiri sendiri, tetapi tidak diterapkan secara terpisah. Definisi tersebut harus selaras dengan setiap definisi lain yang berlaku bagi sistem yang sama, dinilai atas fungsi yang sama, dalam kondisi evaluasi yang sama, dan pada titik waktu yang sama. [Subcore 3-B §3 Batasan Integritas Definisi dan Anti-Pengelakan](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) dan [§4 Ketidakpatuhan dari Perilaku Sistem yang Dapat Diamati](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) mewajibkan hal ini.

<a id="315-selective-invocation-and-fragmentation-are-evasion"></a>
##### 3.1.5 Pemanggilan Selektif dan Fragmentasi adalah Pengelakan

*Dalam bahasa sederhana: memilih definisi yang akan digunakan demi memperoleh jawaban yang lebih menguntungkan adalah pengelakan. Begitu pula memecah sistem menjadi bagian-bagian agar tiap bagian lolos sementara keseluruhannya gagal.*

Pemanggilan selektif, penghilangan definisi yang relevan secara material, dan penerapan yang mengubah, melemahkan, atau menghindari penentuan kepatuhan merupakan pengelakan. Demikian pula penggunaan Definisi Mandiri untuk memecah, mengisolasi, atau mendistribusikan ulang kepatuhan sehingga menghalangi evaluasi sistem secara menyeluruh dalam kondisi penilaian yang diwajibkan. [Subcore 3-B §3 Batasan Integritas Definisi dan Anti-Pengelakan](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) dan [§4 Ketidakpatuhan dari Perilaku Sistem yang Dapat Diamati](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) mengatur tindakan tersebut.

<!-- Staging addition: translation of pinned current source §4. Source: core_03.000_definitions_home.md#4-dependent-cluster-rules; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="4-dependent-cluster-rules"></a>
### Tambahan staging — §4 Aturan Klaster Dependen

*Dalam bahasa sederhana: anggota klaster harus dibaca dan dipenuhi bersama — tak satu pun boleh menjadi jalan pintas untuk menghindari persyaratan bersama.*

**Klaster Dependen** adalah kelompok definisi yang harus dipenuhi bersama, dalam cakupan yang ditetapkan oleh tiap klaster. [§4.1 Pemanggilan Bersama dan Pemenuhan](#41-joint-invocation-and-satisfaction) dan [§4.2 Interaksi Definisi Mandiri dan Konteks Penuh](#42-standalone-definitions-interaction-and-full-context) berlaku bagi setiap klaster. Klaster dependen **Def.O1–Def.I1** berada dalam berkas pita konstitusional — lihat [Klaster A-Z](#clusters-a-z) dan [kompas](#6-compass-and-definition-map).

<a id="41-joint-invocation-and-satisfaction"></a>

#### 4.1 Pemanggilan Bersama dan Pemenuhan

Jika suatu definisi — atau bagian mana pun darinya — termasuk dalam klaster dependen, definisi atau bagian itu tidak boleh diterapkan, dipenuhi, atau dinilai secara tersendiri. Jika anggota klaster merupakan bagian dari satu persyaratan, semuanya harus dipenuhi. Memenuhi hanya sebagian bukanlah kepatuhan.

Ini adalah versi klaster dari [Prinsip Anti-Segmentasi](core_02.030_constitutional_interpretation.md#1411-anti-segmentation-principle): suatu persyaratan tidak boleh dipecah menjadi bagian-bagian agar hanya bagian yang mudah yang dipenuhi.

Setiap klaster menunjukkan penerapan aturan ini dalam catatan singkat berlabel **Anti-bypass**. Catatan itu:
- menyebut bagian-bagian klaster, yang disebut *kompartemen*;
- menyebut kewajiban yang dilindungi oleh bagian-bagian tersebut; dan
- diakhiri dengan tautan kembali ke Prinsip Anti-Segmentasi.

Catatan itu tidak mengulangi aturan ini, karena aturan ini sudah berlaku bagi setiap klaster.

<a id="42-standalone-definitions-interaction-and-full-context"></a>

#### 4.2 Interaksi Definisi Mandiri dan Konteks Penuh

Definisi yang termasuk dalam klaster dependen tetap terikat oleh klaster itu, sekalipun diberi label Mandiri atau Semi-Mandiri. Ketika klaster berlaku, semua anggotanya harus dipenuhi bersama dalam seluruh konteks dunia nyata sistem. Tidak satu pun anggota boleh dipisahkan, diberi label ulang, atau diterapkan sendiri dengan cara yang mengubah apakah sistem mematuhi aturan.

<!-- Staging addition: translation of pinned current source §5. Source: core_03.000_definitions_home.md#5-how-definitions-and-proof-work; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. Preserve separately from the legacy body. -->
<a id="5-how-definitions-and-proof-work"></a>
### Tambahan staging — §5 Cara Kerja Definisi dan Pembuktian

*Dalam bahasa sederhana: suatu kata dalam Konstitusi ini harus memiliki arti yang dapat diperiksa; tidak seorang pun boleh menang dengan mempertahankan kata itu sambil menghindari tujuannya; dan siapa pun yang menyatakan patuh harus membuktikannya. Aturan lengkapnya terdapat dalam tiga berkas subcore bab ini.*

Jaminan ini berlaku bagi setiap definisi dan setiap klaim kepatuhan menurut Konstitusi ini:

- **Setiap definisi dapat diperiksa:** setiap definisi menyatakan apa istilah itu, bagaimana ia diukur, bagaimana ia dinilai, dan apa yang harus benar dalam praktik; keempat bagian itu harus dipenuhi dalam sistem sebagaimana benar-benar berjalan ([Subcore 3-A](subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements), *Struktur Definisi*).
- **Tidak boleh menang dengan mengelak:** mempertahankan kata-kata definisi sambil menggagalkan tujuannya — dengan mempersempit penerapannya, memecah suatu bahaya menjadi bagian-bagian terlalu kecil untuk dihitung, atau menguji hanya di tempat masalah tidak ada — berarti gagal memenuhi definisi itu ([Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance), *Integritas Definisi*).
- **Pihak yang mengklaim kepatuhan membuktikannya:** beban pembuktian berada pada pihak yang mengklaim patuh, bukan pada sentien yang terdampak; buktinya harus dapat ditelusuri, terbuka untuk diperiksa, dan dapat diuji pihak lain, sekalipun keamanan membatasi bagaimana atau kapan bukti ditampilkan ([Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification), *Beban Pembuktian, Ketertelusuran, dan Verifikasi*).

Setiap berkas subcore memuat aturan lengkapnya. Tidak satu pun boleh mempersempit ketentuan pada bagian ini.

<a id="chapter-five-foundational-definitions"></a>

<!-- Staging addition: translation of pinned current source §6. Source anchor: core_03.000_definitions_home.md#6-compass-and-definition-map; base commit da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. AI-assisted; partial; unintegrated; unreviewed; not ready for synchronization. The linked definition and cluster names remain in their canonical English form so their stable labels and alphabetical order are preserved. -->
<a id="6-compass-and-definition-map"></a>
### Tambahan staging — §6 Kompas dan Peta Definisi

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu:
  - [Tetrad Konstitusional](../../core_00.000_preamble.md#constitutional-tetrad);
  - [Dua Tujuan Konstitusional](../../core_00.000_preamble.md#two-constitutional-aims);
  - [kepentingan material](../../core_00.000_preamble.md#material-stake); dan
  - [§2 Ikhtisar Pengukuran dalam Preambule](../../core_00.000_preamble.md#2-measurements-overview).
- Hilir: orientasi konstitusional bagi semua definisi pita Bab Tiga dan klaster dependen **Def.**
- Baca bersama:
  - [Definisi Mandiri](../../core_03.000_definitions_home.md#3-independent-definitions),
  - [§3.1 Pemanggilan, Pemenuhan, dan Kepatuhan](../../core_03.000_definitions_home.md#31-invocation-satisfaction-and-compliance),
  - [§4.1 Pemanggilan Bersama dan Pemenuhan](../../core_03.000_definitions_home.md#41-joint-invocation-and-satisfaction), dan
  - aturan meta [§4.2 Interaksi Definisi Mandiri dan Konteks Penuh](../../core_03.000_definitions_home.md#42-standalone-definitions-interaction-and-full-context) sebelum menerapkan klaster dependen apa pun.
</details>

<br>

*Dalam bahasa sederhana: Bab Tiga diurutkan menurut dua tujuan dan empat kaki Tetrad. Tabel pertama mencantumkan berkas apex, satu untuk setiap tujuan dan kaki; tabel kedua mencantumkan berkas pita, tempat definisi berada; dan direktori alfabetis mencantumkan setiap definisi berdasarkan namanya.*

Definisi Bab Tiga diurutkan menurut [Dua Tujuan Konstitusional](../../core_00.000_preamble.md#two-constitutional-aims) dan [Tetrad Konstitusional](../../core_00.000_preamble.md#constitutional-tetrad).

**Berkas apex.** Setiap berkas apex memuat definisi utama untuk satu tujuan atau kaki, peta perinciannya menjadi definisi pita, dan rumpun pengukurannya.

| Tujuan atau kaki | Jenis | Subcore | Berkas |
|---|---|---|---|
| Tujuan atau kaki | Jenis | Subcore | Berkas |
|---|---|---|---|
| **Accountability** | Kaki Tetrad | [3-D](../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) | [subcore_03.040_apex_accountability_leg.md](../../subcore_03.040_apex_accountability_leg.md) |
| **Continuity** | Tujuan konstitusional | [3-E](../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim) | [subcore_03.045_apex_continuity_aim.md](../../subcore_03.045_apex_continuity_aim.md) |
| **Flourishing** | Tujuan konstitusional | [3-F](../../subcore_03.050_apex_flourishing_aim.md#subcore-3-f-flourishing-constitutional-aim) | [subcore_03.050_apex_flourishing_aim.md](../../subcore_03.050_apex_flourishing_aim.md) |
| **Oversight** | Kaki Tetrad | [3-G](../../subcore_03.055_apex_oversight_leg.md#subcore-3-g-oversight-tetrad-leg) | [subcore_03.055_apex_oversight_leg.md](../../subcore_03.055_apex_oversight_leg.md) |
| **Participation** | Kaki Tetrad | [3-H](../../subcore_03.060_apex_participation_leg.md#subcore-3-h-participation-tetrad-leg) | [subcore_03.060_apex_participation_leg.md](../../subcore_03.060_apex_participation_leg.md) |
| **Timeliness** | Kaki Tetrad | [3-I](../../subcore_03.065_apex_timeliness_leg.md#subcore-3-i-timeliness-tetrad-leg) | [subcore_03.065_apex_timeliness_leg.md](../../subcore_03.065_apex_timeliness_leg.md) |



**Berkas pita.** Setiap berkas pita memuat definisi lengkap: istilah mandiri, semi-mandiri, dan klaster dependen.

| Pita | Subcore | Berkas | Rentang klaster **Def.** |
|---|---|---|---|
| Pita | Subcore | Berkas | Rentang klaster **Def.** |
|---|---|---|---|
| **Accountability** | [3-J](../../subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) | [subcore_03.070_band_accountability.md](../../subcore_03.070_band_accountability.md) | **Def.A1–Def.A4** |
| **Continuity** | [3-K](../../subcore_03.075_band_continuity.md#subcore-3-k-continuity-definitions) | [subcore_03.075_band_continuity.md](../../subcore_03.075_band_continuity.md) | **Def.C1–Def.C4** |
| **Integrative** (lintas-kaki) | [3-L](../../subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions) | [subcore_03.080_band_integrative.md](../../subcore_03.080_band_integrative.md) | **Def.I1** |
| **Oversight** | [3-M](../../subcore_03.085_band_oversight.md#subcore-3-m-oversight-definitions) | [subcore_03.085_band_oversight.md](../../subcore_03.085_band_oversight.md) | **Def.O1–Def.O2** |
| **Participation** | [3-N](../../subcore_03.090_band_participation.md#subcore-3-n-participation-definitions) | [subcore_03.090_band_participation.md](../../subcore_03.090_band_participation.md) | **Def.P1–Def.P4** |
| **Constitutional Performance** | [3-O](../../subcore_03.095_band_performance.md#subcore-3-o-constitutional-performance-definitions) | [subcore_03.095_band_performance.md](../../subcore_03.095_band_performance.md) | tidak ada; hanya memuat rumpun pengukuran, dan istilahnya berada di pita Continuity |



Semua dua belas berkas adalah berkas subcore yang melekat pada bab ini dan memiliki kekuatan yang sama. Kedua tujuan dan kaki Ketepatan Waktu tidak memiliki berkas pita sendiri. Istilahnya berada dalam berkas pita di atas, dan berkas apex masing-masing memetakan lokasinya.

---

Direktori alfabetis di bawah ini adalah daftar yang dapat ditelusuri untuk setiap nama definisi dan klaster. Direktori ini menunjukkan lokasi; tidak mengubah makna nama-nama tersebut.

<details>
<summary><strong><span style="color: #2563eb;">Direktori alfabetis: definisi dan klaster</span></strong></summary>

> Direktori ini hanya panduan pembaca. Direktori ini tidak menambah, menghapus, mengurutkan ulang, atau mempersempit kewajiban yang mengikat dalam bab ini. Makna operatif tetap berada pada entri definisi di bawah.

Direktori ini mencantumkan **Definitions A–Z** dan **Clusters A–Z** secara terpisah. Setiap label definisi Bab Tiga yang terlihat dicantumkan satu kali, dan setiap judul klaster bernomor dicantumkan satu kali. Tautan menggunakan anchor stabil hanya untuk navigasi; tautan tersebut tidak menciptakan aturan perutean, entri penunjuk, rumah alternatif, atau definisi rintisan. Aturan pemenuhan bersama bagi klaster dependen dinyatakan di atas dalam [bagian 4 — Aturan Klaster Dependen](#4-dependent-cluster-rules).

<a id="independent-definitions-a-z"></a>
<a id="semi-independent-definitions-a-z"></a>
<a id="dependent-clusters-a-z"></a>
<a id="definitions-a-z-unified"></a>
<a id="all-definitions-and-clusters-a-z"></a>
<a id="definitions-a-z"></a>

#### Definitions A–Z

- [Abstract Strictness](../../subcore_03.080_band_integrative.md#abstract-strictness)
- [Accessibility](../../subcore_03.090_band_participation.md#accessibility)
- [Accountability](../../subcore_03.040_apex_accountability_leg.md#accountability)
- [Adjudication and Dispute Resolution](../../subcore_03.070_band_accountability.md#adjudication-and-dispute-resolution)
- [Adoption Charter](../../subcore_03.075_band_continuity.md#adoption-charter)
- [Adoption Transition](../../subcore_03.075_band_continuity.md#adoption-transition)
- [Adoption Transition Record](../../subcore_03.075_band_continuity.md#adoption-transition-record)
- [Adversarial, Scaled, and Exploited Conditions](../../subcore_03.085_band_oversight.md#adversarial-scaled-and-exploited-conditions)
- [Animal Cruelty](../../subcore_03.070_band_accountability.md#animal-cruelty)
- [Animal Life](../../subcore_03.090_band_participation.md#animal-life)
- [Anti-Capture](../../subcore_03.075_band_continuity.md#anti-capture)
- [Anti-Constitutional Misconduct Review](../../subcore_03.070_band_accountability.md#anti-constitutional-misconduct-review)
- [Anti-Displacement Floor](../../subcore_03.075_band_continuity.md#anti-displacement-floor)
- [Assembly](../../subcore_03.090_band_participation.md#assembly)
- [Attributable Action](../../subcore_03.070_band_accountability.md#attributable-action)
- [Attribution Integrity](../../subcore_03.070_band_accountability.md#attribution-integrity)
- [Auditability](../../subcore_03.085_band_oversight.md#auditability)
- [Authority Stack and Internal Hierarchy](../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy)
- [Autonomous Coercion Tool](../../subcore_03.070_band_accountability.md#autonomous-coercion-tool)
- [Autonomous Lethal System](../../subcore_03.070_band_accountability.md#autonomous-lethal-system)
- [Avoidable Burden](../../subcore_03.075_band_continuity.md#avoidable-burden)
- [Best-Interest Standard](../../subcore_03.090_band_participation.md#best-interest-standard)
- [Binding Stakeholder Choice — Decision-Resolution Requirements](../../subcore_03.090_band_participation.md#binding-stakeholder-choice--decision-resolution-requirements)
- [Bodily-Maintenance Access](../../subcore_03.075_band_continuity.md#bodily-maintenance-access)
- [Burden-Reduction Duty](../../subcore_03.075_band_continuity.md#burden-reduction-duty)
- [Business Creation](../../subcore_03.090_band_participation.md#business-creation)
- [Capability Requirement](../../subcore_03.085_band_oversight.md#capability-requirement)
- [Cascading Failure](../../subcore_03.075_band_continuity.md#cascading-failure)
- [Cause Finding](../../subcore_03.075_band_continuity.md#cause-finding)
- [Certification Condition](../../subcore_03.075_band_continuity.md#certification-condition)
- [Certification Denial](../../subcore_03.075_band_continuity.md#certification-denial)
- [Certification Pass](../../subcore_03.075_band_continuity.md#certification-pass)
- [Certification Revocation](../../subcore_03.075_band_continuity.md#certification-revocation)
- [Challenge Path](../../subcore_03.075_band_continuity.md#challenge-path)
- [Charter Pointer](../../subcore_03.075_band_continuity.md#charter-pointer)
- [Charter Role Map](../../subcore_03.075_band_continuity.md#charter-role-map)
- [Chartered Party](../../subcore_03.075_band_continuity.md#chartered-party)
- [Cited System](../../subcore_03.075_band_continuity.md#cited-system)
- [Class Repair Window](../../subcore_03.070_band_accountability.md#class-repair-window)
- [Classification-Scaled Governance](../../subcore_03.085_band_oversight.md#classification-scaled-governance)
- [Clean Recertification](../../subcore_03.075_band_continuity.md#clean-recertification)
- [Coercion and Manipulation](../../subcore_03.090_band_participation.md#coercion-and-manipulation)
- [Collective Accountability Failure](../../subcore_03.070_band_accountability.md#collective-accountability-failure)
- [Collective Harm Boundary](../../subcore_03.070_band_accountability.md#collective-harm-boundary)
- [Collective Organization](../../subcore_03.090_band_participation.md#collective-organization)
- [Combatant / Non-Combatant Distinction](../../subcore_03.070_band_accountability_3.md#combatant--non-combatant-distinction)
- [Commercial Compliance](../../subcore_03.090_band_participation.md#commercial-compliance)
- [Competency Bar](../../subcore_03.070_band_accountability.md#competency-bar)
- [Competency Clearance](../../subcore_03.070_band_accountability.md#competency-clearance)
- [Consent](../../subcore_03.090_band_participation.md#consent)
- [Consent, Sexual](../../subcore_03.090_band_participation.md#consent-sexual)
- [Constitutional Archive](../../subcore_03.070_band_accountability.md#constitutional-archive)
- [Constitutional Charter](../../subcore_03.075_band_continuity.md#constitutional-charter)
- [Constitutional Collision](../../subcore_03.080_band_integrative.md#constitutional-collision)
- [Constitutional Collision Record](../../subcore_03.080_band_integrative.md#constitutional-collision-record)
- [Constitutional Community](../../subcore_03.090_band_participation.md#constitutional-community)
- [Constitutional Constraint](../../subcore_03.080_band_integrative.md#constitutional-constraint)
- [Constitutional Contract Layer](../../subcore_03.080_band_integrative.md#constitutional-contract-layer)
- [Constitutional Efficiency](../../subcore_03.075_band_continuity.md#constitutional-efficiency)
- [Constitutional Emergency and Contingency](../../subcore_03.075_band_continuity.md#constitutional-emergency-and-contingency)
- [Constitutional Library](../../subcore_03.070_band_accountability.md#constitutional-library)
- [Contest Seat](../../subcore_03.070_band_accountability.md#contest-seat)
- [Contestability](../../subcore_03.070_band_accountability.md#contestability)
- [Contested-Sentient Life](../../subcore_03.090_band_participation.md#contested-sentient-life)
- [Contingent Claim](../../subcore_03.070_band_accountability.md#contingent-claim)
- [Continuity (Constitutional Aim)](../../subcore_03.045_apex_continuity_aim.md#subcore-3-e-continuity-constitutional-aim)
- [Contribution Nature](../../subcore_03.070_band_accountability.md#contribution-nature)
- [Corpus](../../subcore_03.080_band_integrative.md#corpus)
- [Creative Work Attribution](../../subcore_03.075_band_continuity.md#creative-work-attribution)
- [Cross-System Extraction](../../subcore_03.075_band_continuity.md#cross-system-extraction)
- [Cruelty](../../subcore_03.070_band_accountability.md#cruelty)
- [Decentralization](../../subcore_03.070_band_accountability.md#decentralization)
- [Dependency](../../subcore_03.075_band_continuity.md#dependency)
- [Derived Information](../../subcore_03.080_band_integrative.md#derived-information)
- [Derived Sentient](../../subcore_03.090_band_participation.md#derived-sentient)
- [Developing Sentient](../../subcore_03.090_band_participation.md#developing-sentient)
- [Dignity and Equal Moral Standing](../../subcore_03.090_band_participation.md#dignity-and-equal-moral-standing)
- [Direct Case](../../subcore_03.070_band_accountability.md#direct-case)
- [Distributed Understanding](../../subcore_03.075_band_continuity.md#distributed-understanding)
- [Documented Legitimacy Mechanism](../../subcore_03.080_band_integrative.md#documented-legitimacy-mechanism)
- [Domain-Specific Materiality](../../subcore_03.085_band_oversight.md#domain-specific-materiality)
- [Due Process](../../subcore_03.070_band_accountability.md#due-process)
- [Duty to Resist](../../subcore_03.070_band_accountability.md#duty-to-resist)
- [Ecological Footprint](../../subcore_03.075_band_continuity.md#ecological-footprint)
- [Ecological Integrity](../../subcore_03.075_band_continuity.md#ecological-integrity)
- [Ecological Recovery Capacity](../../subcore_03.075_band_continuity.md#ecological-recovery-capacity)
- [Educational Agency](../../subcore_03.090_band_participation.md#educational-agency)
- [Elevated Communicative Life](../../subcore_03.090_band_participation.md#elevated-communicative-life)
- [Emergency and Contingency](../../subcore_03.075_band_continuity.md#emergency-and-contingency)
- [Emergency Pre-Deliberation Action (Binding Collective Choice)](../../subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice)
- [Enforcement Record](../../subcore_03.070_band_accountability.md#enforcement-record)
- [Environmental Preconditions](../../subcore_03.075_band_continuity.md#environmental-preconditions)
- [Epistemic Integrity](../../subcore_03.085_band_oversight.md#epistemic-integrity)
- [Essential Record](../../subcore_03.070_band_accountability.md#essential-record)
- [Essential-Environment Non-Commodification](../../subcore_03.075_band_continuity.md#essential-environment-non-commodification)
- [Evaluation Completeness Constraint](../../subcore_03.085_band_oversight.md#evaluation-completeness-constraint)
- [Event-Contract Market](../../subcore_03.070_band_accountability.md#event-contract-market)
- [Evidence Preservation](../../subcore_03.085_band_oversight.md#evidence-preservation)
- [Existential Risk](../../subcore_03.075_band_continuity.md#existential-risk)
- [Expression](../../subcore_03.090_band_participation.md#expression)
- [Fair Compensation](../../subcore_03.075_band_continuity.md#fair-compensation)
- [Family and Care Relationships](../../subcore_03.090_band_participation.md#family-and-care-relationships)
- [Feasibility](../../subcore_03.070_band_accountability.md#feasibility)
- [Flourishing](../../subcore_03.050_apex_flourishing_aim.md#flourishing-constitutional)
- [Force Majeure](../../subcore_03.070_band_accountability.md#force-majeure)
- [Foreseeability](../../subcore_03.085_band_oversight.md#foreseeability)
- [Formation Check](../../subcore_03.070_band_accountability.md#formation-check)
- [Forum Case Record](../../subcore_03.070_band_accountability.md#forum-case-record)
- [Forum Family, Constitutional](../../subcore_03.070_band_accountability.md#forum-family-constitutional)
- [Forum Family, Environment](../../subcore_03.070_band_accountability.md#forum-family-environment)
- [Forum Family, Institutional](../../subcore_03.070_band_accountability.md#forum-family-institutional)
- [Forum Family, Integrity](../../subcore_03.070_band_accountability.md#forum-family-integrity)
- [Forum Family, Sentient](../../subcore_03.070_band_accountability.md#forum-family-sentient)
- [Forum Family, Technical](../../subcore_03.070_band_accountability.md#forum-family-technical)
- [Foundational Constitutional Choice](../../subcore_03.080_band_integrative.md#foundational-constitutional-choice)
- [Freedom (Bounded Agency)](../../subcore_03.090_band_participation.md#freedom-bounded-agency)
- [Fresh Review](../../subcore_03.075_band_continuity.md#fresh-review)
- [Full Certification](../../subcore_03.075_band_continuity.md#full-certification)
- [Fullest Protective Effect](../../subcore_03.080_band_integrative.md#fullest-protective-effect)
- [Game of Chance](../../subcore_03.070_band_accountability.md#game-of-chance)
- [Gate](../../subcore_03.085_band_oversight.md#gate)
- [Gate Criteria](../../subcore_03.085_band_oversight.md#gate-criteria)
- [Gated Pathway](../../subcore_03.070_band_accountability.md#gated-pathway)
- [Go-Live](../../subcore_03.075_band_continuity.md#go-live)
- [Good Faith](../../subcore_03.070_band_accountability.md#good-faith)
- [Governance](../../subcore_03.070_band_accountability.md#governance)
- [Governance Violation](../../subcore_03.075_band_continuity.md#governance-violation)
- [Graduated Capability](../../subcore_03.090_band_participation.md#graduated-capability)
- [Harassment and Bullying](../../subcore_03.070_band_accountability.md#harassment-and-bullying)
- [Hard Content](../../subcore_03.090_band_participation.md#hard-content)
- [Harm](../../subcore_03.070_band_accountability.md#harm)
- [Harm Minimization (Tradeoff Selection)](../../subcore_03.070_band_accountability.md#harm-minimization-tradeoff-selection)
- [Heightened Scrutiny](../../subcore_03.085_band_oversight.md#heightened-scrutiny)
- [High-Impact and Systemic Harm Publication Constraint](../../subcore_03.085_band_oversight.md#high-impact-and-systemic-harm-publication-constraint)
- [Identity Data Protection](../../subcore_03.075_band_continuity.md#identity-data-protection)
- [Incentive Alignment](../../subcore_03.080_band_integrative.md#incentive-alignment)
- [Incentive Alignment — Baseline Constitutional Alignment](../../subcore_03.080_band_integrative.md#incentive-alignment--baseline-constitutional-alignment)
- [Incentive Alignment — Contingent Claims, Games of Chance, and Event-Contract Markets](../../subcore_03.080_band_integrative.md#incentive-alignment--contingent-claims-games-of-chance-and-event-contract-markets)
- [Incentive Alignment — Strategic, Scaled, and Adversarial Evaluation](../../subcore_03.080_band_integrative.md#incentive-alignment--strategic-scaled-and-adversarial-evaluation)
- [Incentive Alignment, Proxy Integrity, and Contingent Settlement](../../subcore_03.080_band_integrative.md#incentive-alignment-proxy-integrity-and-contingent-settlement)
- [Independence](../../subcore_03.070_band_accountability.md#independence)
- [Indigenous Continuity](../../subcore_03.075_band_continuity.md#indigenous-continuity)
- [Influence Pathway](../../subcore_03.070_band_accountability.md#influence-pathway)
- [Info-Sphere](../../subcore_03.090_band_participation.md#info-sphere)
- [Initiating Seat](../../subcore_03.070_band_accountability.md#initiating-seat)
- [Innovation Reward and Anti-Enclosure](../../subcore_03.080_band_integrative.md#innovation-reward-and-anti-enclosure)
- [Insider Advantage](../../subcore_03.070_band_accountability.md#insider-advantage)
- [Instantiation Consent](../../subcore_03.090_band_participation.md#instantiation-consent)
- [Institution](../../subcore_03.075_band_continuity.md#institution)
- [Institution Class](../../subcore_03.075_band_continuity.md#institution-class)
- [Institutional Alignment Certification](../../subcore_03.075_band_continuity.md#institutional-alignment-certification)
- [Institutional Authority Standing Lock](../../subcore_03.070_band_accountability.md#institutional-authority-standing-lock)
- [Institutional Certification Record](../../subcore_03.075_band_continuity.md#institutional-certification-record)
- [Institutional Charter](../../subcore_03.075_band_continuity.md#institutional-charter)
- [Institutional Data Types and Handling](../../subcore_03.075_band_continuity.md#institutional-data-types-and-handling)
- [Institutional Development](../../subcore_03.075_band_continuity.md#institutional-development)
- [Intake Target](../../subcore_03.075_band_continuity.md#intake-target)
- [Interested Party](../../subcore_03.070_band_accountability.md#interested-party)
- [Intergenerational Responsibility](../../subcore_03.075_band_continuity.md#intergenerational-responsibility)
- [Interim Hold](../../subcore_03.070_band_accountability.md#interim-hold)
- [Interim Protection](../../subcore_03.075_band_continuity.md#interim-protection)
- [Irreversible Deprivation Measure](../../subcore_03.070_band_accountability.md#irreversible-deprivation-measure)
- [Irreversible Harm](../../subcore_03.070_band_accountability.md#irreversible-harm)
- [Jurisdiction](../../subcore_03.070_band_accountability.md#jurisdiction)
- [Language, Culture, and Heritage](../../subcore_03.075_band_continuity.md#language-culture-and-heritage)
- [Lead Forum](../../subcore_03.075_band_continuity.md#lead-forum)
- [Leisure and Rest](../../subcore_03.075_band_continuity.md#leisure-and-rest)
- [Lifespan Equivalent Unit (LEQU)](../../subcore_03.090_band_participation.md#lifespan-equivalent-unit-lequ)
- [Likeness and Documentary Depiction Interface](../../subcore_03.075_band_continuity.md#likeness-and-documentary-depiction-interface)
- [Market Concentration Threshold](../../subcore_03.070_band_accountability.md#market-concentration-threshold)
- [Market Structure](../../subcore_03.070_band_accountability.md#market-structure)
- [Material](../../subcore_03.085_band_oversight.md#material)
- [Material Control Line](../../subcore_03.070_band_accountability.md#material-control-line)
- [Material Degradation](../../subcore_03.085_band_oversight.md#material-degradation)
- [Material Impact](../../subcore_03.085_band_oversight.md#material-impact)
- [Material Risk](../../subcore_03.085_band_oversight.md#material-risk)
- [Materiality](../../subcore_03.085_band_oversight.md#materiality)
- [Materiality Integrity Constraint](../../subcore_03.085_band_oversight.md#materiality-integrity-constraint)
- [Materiality Tier](../../subcore_03.075_band_continuity.md#materiality-tier)
- [Materiality under Uncertainty](../../subcore_03.085_band_oversight.md#materiality-under-uncertainty)
- [Materially Binding Act](../../subcore_03.070_band_accountability.md#materially-binding-act)
- [Materially Binding Act Record](../../subcore_03.070_band_accountability.md#materially-binding-act-record)
- [Meaningful Agency](../../subcore_03.090_band_participation.md#meaningful-agency)
- [Merits Determination](../../subcore_03.070_band_accountability.md#merits-determination)
- [Minority](../../subcore_03.090_band_participation.md#minority)
- [Misaligned Reward Correction](../../subcore_03.080_band_integrative.md#misaligned-reward-correction)
- [Misalignment Detection](../../subcore_03.080_band_integrative.md#misalignment-detection)
- [Movement and Relocation](../../subcore_03.090_band_participation.md#movement-and-relocation)
- [Natural Systems Standing](../../subcore_03.090_band_participation.md#natural-systems-standing)
- [Necessity](../../subcore_03.070_band_accountability.md#necessity)
- [Negligence](../../subcore_03.070_band_accountability.md#negligence)
- [New Material Authority](../../subcore_03.075_band_continuity.md#new-material-authority)
- [No-Bypass](../../subcore_03.080_band_integrative.md#no-bypass)
- [Non-Compliance](../../subcore_03.080_band_integrative.md#non-compliance)
- [Non-Compliance Finding Profile](../../subcore_03.070_band_accountability.md#non-compliance-finding-profile)
- [Non-Imposition (Cooperative Interaction)](../../subcore_03.090_band_participation.md#non-imposition-cooperative-interaction)
- [Non-Separation](../../subcore_03.090_band_participation.md#non-separation)
- [Non-Statelessness](../../subcore_03.090_band_participation.md#non-statelessness)
- [Occupancy Continuity](../../subcore_03.075_band_continuity.md#occupancy-continuity)
- [One-System Evaluation](../../subcore_03.075_band_continuity.md#one-system-evaluation)
- [Open Systems, Data, and Auditing](../../subcore_03.080_band_integrative.md#open-systems-data-and-auditing)
- [Openness Aspiration](../../subcore_03.075_band_continuity.md#openness-aspiration)
- [Operating Party](../../subcore_03.085_band_oversight.md#operating-party)
- [Operator](../../subcore_03.075_band_continuity.md#operator)
- [Outcome-Resolution Source](../../subcore_03.070_band_accountability.md#outcome-resolution-source)
- [Oversight](../../subcore_03.055_apex_oversight_leg.md#oversight-constitutional)
- [Parent-System Relationship](../../subcore_03.090_band_participation.md#parent-system-relationship)
- [Participant Standing](../../subcore_03.070_band_accountability.md#participant-standing)
- [Participation](../../subcore_03.060_apex_participation_leg.md#participation-constitutional)
- [Personhood](../../subcore_03.090_band_participation.md#personhood)
- [Pilot](../../subcore_03.075_band_continuity.md#pilot)
- [Portfolio](../../subcore_03.075_band_continuity.md#portfolio)
- [Press and Journalistic Activity](../../subcore_03.085_band_oversight.md#press-and-journalistic-activity)
- [Primary-Stakes Routing](../../subcore_03.070_band_accountability.md#primary-stakes-routing)
- [Privacy (Informational)](../../subcore_03.075_band_continuity.md#privacy-informational)
- [Procedural Fairness](../../subcore_03.090_band_participation.md#procedural-fairness)
- [Process](../../subcore_03.075_band_continuity.md#process)
- [Productive Capacity](../../subcore_03.075_band_continuity.md#productive-capacity)
- [Proportionality](../../subcore_03.070_band_accountability.md#proportionality)
- [Proportionate Cross-System Support](../../subcore_03.075_band_continuity.md#proportionate-cross-system-support)
- [Protected Characteristic Proxying and Disparate Impact](../../subcore_03.090_band_participation.md#protected-characteristic-proxying-and-disparate-impact)
- [Protected Characteristics](../../subcore_03.090_band_participation.md#protected-characteristics)
- [Protected Data and Internal-State Publication Constraint](../../subcore_03.085_band_oversight.md#protected-data-and-internal-state-publication-constraint)
- [Protected Internal-State Boundary](../../subcore_03.075_band_continuity.md#protected-internal-state-boundary)
- [Protected Intimate-Signal Gating and **Article VII-E** (*Adult Consensual Commercial Sexual Services and Sexual Exploitation*) Status Circumvention](../../subcore_03.090_band_participation.md#protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention)
- [Protected Reporting (Whistleblowing)](../../subcore_03.070_band_accountability.md#protected-reporting-whistleblowing)
- [Protected Reporting Retaliation and Access Interference](../../subcore_03.070_band_accountability.md#protected-reporting-retaliation-and-access-interference)
- [Provisional Certification](../../subcore_03.075_band_continuity.md#provisional-certification)
- [Proxy Divergence](../../subcore_03.085_band_oversight.md#proxy-divergence)
- [Psychological Harm](../../subcore_03.070_band_accountability.md#psychological-harm)
- [Public Oversight Baseline Disclosure](../../subcore_03.085_band_oversight.md#public-oversight-baseline-disclosure)
- [Publication Integrity](../../subcore_03.070_band_accountability.md#publication-integrity)
- [Publication Truthfulness and Recklessness Floor](../../subcore_03.085_band_oversight.md#publication-truthfulness-and-recklessness-floor)
- [Reasonably Foreseeable](../../subcore_03.085_band_oversight.md#reasonably-foreseeable)
- [Recertification](../../subcore_03.075_band_continuity.md#recertification)
- [Record Custodian](../../subcore_03.070_band_accountability.md#record-custodian)
- [Record Integrity](../../subcore_03.070_band_accountability.md#record-integrity)
- [Record Seat](../../subcore_03.070_band_accountability.md#record-seat)
- [Record-Opening Authority](../../subcore_03.070_band_accountability.md#record-opening-authority)
- [Redress and Remediation](../../subcore_03.070_band_accountability.md#redress-and-remediation)
- [Refuge from Non-Compliance](../../subcore_03.090_band_participation.md#refuge-from-non-compliance)
- [Reliance Limits](../../subcore_03.075_band_continuity.md#reliance-limits)
- [Remediation Readiness](../../subcore_03.070_band_accountability.md#remediation-readiness)
- [Remedy System](../../subcore_03.070_band_accountability.md#remedy-system)
- [Reopened Review](../../subcore_03.075_band_continuity.md#reopened-review)
- [Reopening Trigger](../../subcore_03.075_band_continuity.md#reopening-trigger)
- [Reproductive Autonomy](../../subcore_03.090_band_participation.md#reproductive-autonomy)
- [Residual Risk / Misalignment](../../subcore_03.075_band_continuity.md#residual-risk--misalignment)
- [Restorative Justice](../../subcore_03.070_band_accountability.md#restorative-justice)
- [Reversibility](../../subcore_03.075_band_continuity.md#reversibility)
- [Review and Correction Duty](../../subcore_03.075_band_continuity.md#review-and-correction-duty)
- [Review Case](../../subcore_03.070_band_accountability.md#review-case)
- [Risk](../../subcore_03.075_band_continuity.md#risk)
- [Risk Disclosure](../../subcore_03.085_band_oversight.md#risk-disclosure)
- [Risk Evaluation](../../subcore_03.075_band_continuity.md#risk-evaluation)
- [Safe Conditions](../../subcore_03.075_band_continuity.md#safe-conditions)
- [Safety (Constitutional Constraint)](../../subcore_03.075_band_continuity.md#safety-constitutional-constraint)
- [Security-Sensitive Disclosure Balance](../../subcore_03.085_band_oversight.md#security-sensitive-disclosure-balance)
- [Self-Determination](../../subcore_03.090_band_participation.md#self-determination)
- [Self-Healing](../../subcore_03.075_band_continuity.md#self-healing)
- [Sentience Non-Exclusion](../../subcore_03.090_band_participation.md#sentience-non-exclusion)
- [Sentience Status Adjudication](../../subcore_03.090_band_participation.md#sentience-status-adjudication)
- [Sentience-Status Adjudication Record](../../subcore_03.090_band_participation.md#sentience-status-adjudication-record)
- [Sentient](../../subcore_03.090_band_participation.md#sentient)
- [Shared-System Capacity](../../subcore_03.075_band_continuity.md#shared-system-capacity)
- [Short-Horizon Governance Defect](../../subcore_03.075_band_continuity.md#short-horizon-governance-defect)
- [Single Catastrophic Incident](../../subcore_03.070_band_accountability.md#single-catastrophic-incident)
- [Stakeholder](../../subcore_03.090_band_participation.md#stakeholder)
- [Stakeholder Emergency and Contingency](../../subcore_03.075_band_continuity.md#stakeholder-emergency-and-contingency)
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](../../subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice)
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](../../subcore_03.090_band_participation.md#stakeholder-rights-collision-record-binding-stakeholder-choice)
- [Stakeholder Weight](../../subcore_03.090_band_participation.md#stakeholder-weight)
- [Standardization](../../subcore_03.070_band_accountability.md#standardization)
- [Standing Effect](../../subcore_03.070_band_accountability.md#standing-effect)
- [Standing Lock](../../subcore_03.070_band_accountability.md#standing-lock)
- [Standing Record](../../subcore_03.070_band_accountability.md#standing-record)
- [Stay](../../subcore_03.070_band_accountability.md#stay)
- [Stewardship](../../subcore_03.075_band_continuity.md#stewardship)
- [Stewardship Defect](../../subcore_03.075_band_continuity.md#stewardship-defect)
- [Strategic Stewardship Obligation](../../subcore_03.075_band_continuity.md#strategic-stewardship-obligation)
- [Substantive Fairness](../../subcore_03.090_band_participation.md#substantive-fairness)
- [Substrate Class](../../subcore_03.090_band_participation.md#substrate-class)
- [Subversion](../../subcore_03.070_band_accountability.md#subversion)
- [Surveillance Boundary](../../subcore_03.075_band_continuity.md#surveillance-boundary)
- [Sustainability](../../subcore_03.075_band_continuity.md#sustainability)
- [Sustained High-Gravity Pattern](../../subcore_03.070_band_accountability.md#sustained-high-gravity-pattern)
- [System](../../subcore_03.075_band_continuity.md#system)
- [System Alignment Certification](../../subcore_03.075_band_continuity.md#system-alignment-certification)
- [System Boundaries](../../subcore_03.075_band_continuity.md#system-boundaries)
- [System Boundary Integrity](../../subcore_03.075_band_continuity.md#system-boundary-integrity)
- [System Capture](../../subcore_03.075_band_continuity.md#system-capture)
- [System Certification Record](../../subcore_03.075_band_continuity.md#system-certification-record)
- [System Charter](../../subcore_03.075_band_continuity.md#system-charter)
- [System Classification Record](../../subcore_03.075_band_continuity.md#system-classification-record)
- [System Creation](../../subcore_03.090_band_participation.md#system-creation)
- [System Data Types Record](../../subcore_03.075_band_continuity.md#system-data-types-record)
- [Systemic](../../subcore_03.075_band_continuity.md#systemic)
- [Systemic Lock-In](../../subcore_03.075_band_continuity.md#systemic-lock-in)
- [Systemic Materiality](../../subcore_03.075_band_continuity.md#systemic-materiality)
- [Tier Window](../../subcore_03.075_band_continuity.md#tier-window)
- [Timeliness](../../subcore_03.065_apex_timeliness_leg.md#timeliness-constitutional)
- [Timely Resolution](../../subcore_03.070_band_accountability.md#timely-resolution)
- [Training-Data Use](../../subcore_03.075_band_continuity.md#training-data-use)
- [Transparency](../../subcore_03.085_band_oversight.md#transparency)
- [Trust](../../subcore_03.075_band_continuity.md#trust)
- [Trust Degradation and Misleading Reliance](../../subcore_03.075_band_continuity.md#trust-degradation-and-misleading-reliance)
- [Trustworthiness](../../subcore_03.075_band_continuity.md#trustworthiness)
- [Truth (Constitutional Constraint)](../../subcore_03.085_band_oversight.md#truth-constitutional-constraint)
- [Under Challenge](../../subcore_03.070_band_accountability.md#under-challenge)
- [Unified Incident](../../subcore_03.070_band_accountability.md#unified-incident)
- [Unified Incident Record](../../subcore_03.070_band_accountability.md#unified-incident-record)
- [Urgent Protection](../../subcore_03.075_band_continuity.md#urgent-protection)
- [Use of Force](../../subcore_03.070_band_accountability.md#use-of-force)
- [Verifiability](../../subcore_03.085_band_oversight.md#verifiability)
- [Verified Inputs for Standing](../../subcore_03.070_band_accountability.md#verified-inputs-for-standing)
- [Verify-or-Authorize Seat](../../subcore_03.070_band_accountability.md#verify-or-authorize-seat)
- [Violation Nature](../../subcore_03.070_band_accountability.md#violation-nature)
- [Volitional Integrity](../../subcore_03.090_band_participation.md#volitional-integrity)
- [Voluntary Discontinuation](../../subcore_03.075_band_continuity.md#voluntary-discontinuation)
- [Weapons of Mass Harm](../../subcore_03.070_band_accountability.md#weapons-of-mass-harm)
- [Wellbeing](../../subcore_03.075_band_continuity.md#wellbeing)


<a id="clusters-a-z"></a>

#### Clusters A–Z

- [Def.P1 Animal Life, Sentient Life, and Sentience Status](../../subcore_03.090_band_participation.md#defp1-animal-life-sentient-life-and-sentience-status)
- [Def.P2 Binding Stakeholder Choice](../../subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice)
- [Def.A1 Collective Harm Boundary, Harm, and Harassment and Bullying](../../subcore_03.070_band_accountability.md#defa1-collective-harm-boundary-harm-and-harassment-and-bullying)
- [Def.I1 Corpus and Authority Stack](../../subcore_03.080_band_integrative.md#defi1-corpus-and-authority-stack)
- [Def.P4 Developing Sentient, Best-Interest Standard, and Graduated Capability](../../subcore_03.090_band_participation.md#defp4-developing-sentient-best-interest-standard-and-graduated-capability)
- [Def.A2 Forum Families and Dispute Routing](../../subcore_03.070_band_accountability.md#defa2-forum-families-and-dispute-routing)
- [Def.C1 Labor and Economic Floor: Compensation, Organization, Safe Conditions, Leisure, and Creative Work](../../subcore_03.075_band_continuity.md#defc1-labor-and-economic-floor-compensation-organization-safe-conditions-leisure-and-creative-work)
- [Def.C3 Privacy (Informational) — Peer-Level Cluster Head](../../subcore_03.075_band_continuity.md#defc3-privacy-informational--peer-level-cluster-head)
- [Def.P3 Self-Determination, Meaningful Agency, Expression, Educational Agency, and Volitional Integrity](../../subcore_03.090_band_participation.md#defp3-self-determination-meaningful-agency-expression-educational-agency-and-volitional-integrity)
- [Def.A3 Standing State, Contribution, and Violation](../../subcore_03.070_band_accountability.md#defa3-standing-state-contribution-and-violation)
- [Def.C2 Stewardship, Governance Discipline, and Shared-System Capacity](../../subcore_03.075_band_continuity.md#defc2-stewardship-governance-discipline-and-shared-system-capacity)
- [Def.O1 Transparency, Auditability, and Verification](../../subcore_03.085_band_oversight.md#defo1-transparency-auditability-and-verification)
- [Def.C4 Trust and Trustworthiness](../../subcore_03.075_band_continuity.md#defc4-trust-and-trustworthiness)
- [Def.O2 Truth and Epistemic Integrity](../../subcore_03.085_band_oversight.md#defo2-truth-and-epistemic-integrity)
- [Def.A4 Use of Force, Autonomous Coercion, Autonomous Lethal Systems, and Weapons of Mass Harm](../../subcore_03.070_band_accountability.md#defa4-use-of-force-autonomous-coercion-autonomous-lethal-systems-and-weapons-of-mass-harm)

</details>

<!-- Staging addition: terjemahan §7 dari sumber terkini yang dipatok. Sumber: core_03.000_definitions_home.md#7-two-complete-definitions; commit dasar da1576d8d; SHA-256 c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418. Dibantu AI; parsial; belum diintegrasikan; belum ditinjau; belum siap disinkronkan. Salinan contoh tetap tunduk pada naskah kanonisnya. -->
<a id="7-two-complete-definitions"></a>
### 7. Dua Definisi Lengkap

*Secara sederhana: dua definisi nyata disalin lengkap untuk menunjukkan bentuk setiap definisi dalam Konstitusi ini. Tidak ada versi singkat dari suatu definisi: definisi berlaku hanya sebagai teks lengkapnya.*

Bagian ini menampilkan dua definisi persis sebagaimana terdapat di tempat kanonisnya: satu definisi mandiri dan satu klaster dependen. Keduanya adalah contoh untuk dibaca, bukan teks terpisah. Setiap salinan dijaga identik dengan tempat kanonisnya, dan tempat kanonis itulah yang mengendalikan.

**Definisi tidak memiliki bentuk ringkas.** Nama definisi, baris bahasa sederhananya, atau ringkasan di tempat lain tidak pernah menggantikan definisi itu. Definisi hanya dipanggil, dipenuhi, dan dinilai berdasarkan teks lengkapnya, dengan seluruh bagiannya ([bagian 3](#3-independent-definitions) dan [bagian 4](#4-dependent-cluster-rules)).

Setiap definisi memiliki bagian yang sama:

- **Jejak**, yang menyatakan asal definisi dan apa yang harus dibaca bersamanya;
- baris ***Secara sederhana***, yang membantu pembaca tetapi tidak pernah mempersempit definisi;
- **Apa itu**, bagian Ontologis (O), yang menetapkan apa yang termasuk dan tidak termasuk cakupan;
- **Cara mengukur dan menilai**, bagian Pengukuran (M) dan Penilaian (A), yang menjelaskan cara memeriksa definisi; dan
- **Apa yang harus berlaku**, bagian Kepatuhan (C), yang menetapkan apa yang dianggap sebagai kegagalan.

Klaster dependen menambahkan kepala sebelum para anggotanya. Kepala tersebut menyatakan kapan klaster berlaku, mencantumkan anggotanya, dan menyebutkan, di bawah **Anti-penghindaran**, bagian-bagian yang tidak boleh dipenuhi satu per satu.

<a id="71-an-independent-definition-no-bypass"></a>
#### 7.1 Definisi Mandiri: No-Bypass

[No-Bypass](subcore_03.080_band_integrative.md#no-bypass) adalah salah satu definisi mandiri yang paling singkat. Tempat kanonisnya adalah [Subcore 3-L](subcore_03.080_band_integrative.md#subcore-3-l-integrative-definitions).

<!-- ch3-example:start subcore_03.080_band_integrative.md#no-bypass #### No-Bypass -->

---

##### No-Bypass

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Downstream: Principles: [Chapter Two §14.1 Constitutional No-Bypass Principle](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle) (2.030 §14.1); [Article XXVIII-B](core_04.040_rights_part_e.md#article-xxviii-b-periodic-revalidation-and-transparent-change) (*Periodic Revalidation and Transparent Change*) (anti-bypass floor on constitutional change).
- Read with:
  - [Authority Stack and Internal Hierarchy](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy),
  - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability),
  - [Auditability](subcore_03.085_band_oversight.md#auditability), and
  - [Contestability](subcore_03.070_band_accountability.md#contestability). Cluster-local **Anti-bypass** rules apply this definition inside their own cluster.

</details>

<br>

*In plain terms: a constitutional requirement follows the act, not its packaging. Changing the label, route, owner, forum, document, or timing of the same act does not lift the requirement. Emergency, contract, certification, and similar framings are allowed only when the step itself follows this Constitution. Whether a requirement was met is judged on checkable evidence of what the act does, not on its own label or paperwork.*

- **What it is**
  - **In scope:** A constitutional requirement attaches to the substantive act.
    - **No escape by repackaging:** The requirement cannot be avoided by changing any of these for the same act:
      - its label;
      - its route;
      - its owner, including a supplier, partner, or other system that performs or bears the act;
      - its forum;
      - its document; or
      - its timing.
      Packaging the act as a special process does not skip it either.
    - **Judged on substance:** Whether a requirement was met is judged on what the act substantively is and does, shown by evidence that can be checked, not on the actor's own label, self-report, or paperwork.
    - **Special framings:** The following framings, and comparable ones, are allowed only if the step itself follows this Constitution:
      - emergency designation;
      - Adoption Transition planning;
      - implementation detail;
      - custody transfer;
      - certification;
      - contract;
      - standing consequence;
      - institutional restructuring;
      - efficiency, cost, innovation, or scale justification; and
      - administrative convenience.
    - **What they may never bypass:** No framing may be used to bypass:
      - Rights-Floor minimums;
      - the rules for lawfully changing the Constitution;
      - [Contestability](subcore_03.070_band_accountability.md#contestability);
      - [Auditability](subcore_03.085_band_oversight.md#auditability);
      - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability); or
      - functional independence and separation of duties.
  - **Out of scope:** an ordinary choice of form, route, or timing that leaves every constitutional requirement for the act in force.
- **How to measure and assess**
  - **Primary measure:** [Accountability measurement family](subcore_03.040_apex_accountability_leg.md#measuring-accountability) — *Do reward structures, market power, and answerability keep duties real?* Use it here to ask whether the same substantive act still carries every constitutional requirement after its label, route, owner, forum, document, or timing has changed.

    **Primary assessment:** Compare the act as framed with the act as it substantively is. A requirement counts as bypassed if it would have applied under the plain framing and does not apply under the chosen one, with no change in what the act does.
- **What must hold**
  - **Primary failure:** Any of these is non-compliant:
    - avoiding a constitutional requirement by changing the label, route, owner, forum, document, or timing of the same act;
    - using an allowed framing whose own step does not follow this Constitution;
    - a no-bypass statement or review step that leaves the act's actual treatment unchanged; or
    - accepting the actor's own label, self-report, or paperwork as proof that a requirement was met.
<!-- ch3-example:end -->

<a id="72-a-dependent-cluster-binding-stakeholder-choice"></a>
#### 7.2 Klaster Dependen: Pilihan Pemangku Kepentingan yang Mengikat

[Pilihan Pemangku Kepentingan yang Mengikat](subcore_03.090_band_participation.md#defp2-binding-stakeholder-choice) adalah klaster dependen terkecil, dengan tiga anggota. Tempat kanonisnya adalah [pita Partisipasi](subcore_03.090_band_participation.md).

<!-- ch3-example:start subcore_03.090_band_participation.md#binding-stakeholder-choice-cluster #### Def.P2 Binding Stakeholder Choice -->

---

##### Def.P2 Binding Stakeholder Choice

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Owner floor: [Chapter Twenty-One §6.3](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice) (21.000 §6.3) (*Decision-Resolution Requirements for Binding Stakeholder Choice*).
- Read with:
  - [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers);
  - [System Charter](subcore_03.075_band_continuity.md#system-charter),
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter);
  - [Stakeholder Status and Weight](subcore_03.090_band_participation.md#stakeholder-status-and-weight),
  - [Governance](subcore_03.070_band_accountability.md#governance),
  - [Constitutional Contract Layer](subcore_03.080_band_integrative.md#constitutional-contract-layer),
  - [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice),
  - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight),
  - [Article XII](core_04.010_rights_part_b.md#article-xii-stakeholder-system-participation-representation-and-due-process) (*Stakeholder System Participation, Representation, and Due Process*),
  - [Article XXVII-B: Rights-Collision Procedure and Restorative Alignment](core_04.040_rights_part_e.md#article-xxvii-b-rights-collision-procedure-and-restorative-alignment), and
  - [Chapter Two §12.1.5](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test) (2.020 §12.1.5).
- Layer: **Stakeholder System Participation (SSP)** — voice inside already-authorized systems. Distinct from **Constitutional Contract Layer (CCL)** authorization.
- Constitutional frame: **Participation** leg; **Flourishing** aim (primary); scales with [material stake](core_00.000_preamble.md#material-stake) via [Materiality](subcore_03.085_band_oversight.md#materiality).
- Cross-leg note: integrative with **Accountability** procedural integrity.
- Chapter Two basis: Chapter Two §14.1, §5.2, §17.4, §14, §16 (see [Chapter Three compass](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000) map).
- Implementation publication: institutional
  - **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) /
  - **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) files carry local process and weighting substance;
  - [System Charter](subcore_03.075_band_continuity.md#system-charter) or
  - [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) /
  - **CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 10 points to those files without absorbing them.

</details>

<br>

*In plain terms: when sentients who are affected by a system disagree about a decision that will stick, there must be a published fair process — who gets a say, how much influence anyone may have, how the decision gets made and challenged, and how conflicts among rights get written down — not back-room power.*

**Admission scope.** This cluster applies when a real disagreement requires a binding stakeholder choice inside a system, institution, or decision domain that is already authorized — especially where any of these is at issue:

- who may take part;
- how they are represented;
- how much influence they get;
- rights-affecting outcomes; or
- rights-collision records.

Outside that cluster's scope, the individual pieces may still guide procedure without pulling in the whole compound requirement.

Where admission scope is met, this cluster is the place those rules live together inside the **Stakeholder System Participation** layer. It covers:

- **how the decision gets made** — a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence;
- **who gets how much say** — published, bounded weighting by impact, dependency, standing, or similar factors, open to contest and revalidation; and
- **what the Stakeholder Rights-Collision Record must show when rights collide** — the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.

It does not replace:

- [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice);
- equal-weight authorization rules under **[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**; or
- emergency exception controls under [Emergency Pre-Deliberation Action (Binding Collective Choice)](subcore_03.075_band_continuity.md#emergency-pre-deliberation-action-binding-collective-choice).

When any of those stakeholder-choice questions is in play, read the cluster members together rather than treating one as enough on its own.

**System Charter and Institutional Charter relationship:**

- **The System Charter or Institutional Charter points to the rules:** A governing [System Charter](subcore_03.075_band_continuity.md#system-charter) or [Institutional Charter](subcore_03.075_band_continuity.md#institutional-charter) states operated scope and, where this cluster's admission scope applies, **points to** the published process rules that satisfy this cluster. The System Charter or Institutional Charter does not itself carry:
  - the decision sequence;
  - the weighting model; or
  - the rights-collision record.
- **Where the pointers lead for institutions:** Those [Charter Pointers](subcore_03.075_band_continuity.md#charter-pointer) ordinarily resolve to:
  - the **CI-4.205 §1** (*Stakeholder Oversight, Notification, and Binding-Governance Pathway Integrity*) participation-window / decision-path materials; and
  - the **CI-4.205 §2** (*Anti-Concentration and Participation-Legitimacy Safeguards*) weighting publication file (**CI-6.205 §6** (*System and Institutional Charter Contents, Review, and Formation Template*) field 9).
- **Failure:** Either of these fails both the System Charter or Institutional Charter duty and this cluster:
  - dead Charter Pointers; or
  - System Charter or Institutional Charter text offered as a substitute for those rules.

**Cluster members.** This cluster comprises:

- [Binding Stakeholder Choice — Decision-Resolution Requirements](subcore_03.090_band_participation.md#binding-collective-choice-decision-resolution-process);
- [Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#stakeholder-representation-and-weight-limits-binding-stakeholder-choice);
- [Stakeholder Rights-Collision Record (Binding Stakeholder Choice)](subcore_03.090_band_participation.md#rights-collision-record-binding-stakeholder-choice);
- [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice), as the governance owner floor for the compound requirement.

**Anti-bypass.** Compartments: deliberation, representation, weighting, record, and rights-collision. Checking one while the others fail is non-compliant; none of these counts as compliance on its own:

- a published sequence without meaningful stakeholder representation;
- a weighting model that cannot be contested or revalidated; or
- a binding rights-affecting outcome without the required rights-collision record.

See **Anti-Segmentation Principle**.

*Measurements (family routing):* Measured under the Participation measurement family. Find the concrete measures on the member definitions below.

###### Binding Stakeholder Choice — Decision-Resolution Requirements

*In plain terms: when material disagreement requires a binding stakeholder choice inside an already-authorized domain, there must be a published, transparent, auditable sequence for participation, representation, contest, and any proportional influence — not ad hoc power.*

- **What it is**
  - **In scope:** A **Stakeholder System Participation** layer requirement: when material disagreement requires a binding stakeholder choice within an already-authorized:
    - system;
    - institution; or
    - bounded decision domain,
    the process must provide a published, transparent, and auditable sequence for:
      - affected-party participation;
      - representation;
      - contestability; and
      - any proportional influence.
      The sequence must not substitute ad hoc power for recorded process.
  - **Out of scope:**
    - informal straw polls;
    - unilateral operator decrees; or
    - Foundational Constitutional Choice equal-weight voting rules used inside already-authorized Stakeholder System Participation decisions.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether the full published sequence is real — deliberation, plural evaluation where stakes rise, and lawful reopening — not a rubber stamp.

    **Primary assessment:**
    - **Structured sequence:** verify the full sequence is:
      - pre-published; and
      - audit-equipped.
    - **Local deliberation first:** verify the sequence opens with meaningful opportunity for affected participants to:
      - deliberate;
      - submit reasons; and
      - preserve materially different views.
    - **Plural evaluation where stakes rise:** when any of the following rises:
      - impact;
      - irreversibility;
      - [Dependency](subcore_03.075_band_continuity.md#dependency); or
      - uncertainty,
      verify plural and appropriately independent evaluation rather than:
      - sole-authority lock-in; or
      - unchallengeable interpretation lock-in.
    - **Review and divergence reopening:** verify materially binding outcomes remain challengeable. Verify reopening through applicable lawful challenge and review routes consistent with [Contestability](subcore_03.070_band_accountability.md#contestability) when any of the following arises:
      - results turned out meaningfully different from what was expected;
      - important new evidence comes to light; or
      - the process itself is shown to have been defective.
- **What must hold**
  - **Primary failure:**
    - skipping the published sequence;
    - sham deliberation;
    - rubber-stamp plural review; or
    - foreclosing challenge or lawful reopening where required.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Representation and Weight Limits (Binding Stakeholder Choice)

*In plain terms: within already-authorized governance, weighting by impact, dependency, standing, or similar factors must be published, bounded against single-factor dominance, and open to contest and revalidation — and must not replace foundational equal-weight authorization rules.*

- **What it is**
  - **In scope:** Limits on how much say affected sentients may have — **weighting** — in binding stakeholder choices *inside* already-authorized [Governance](subcore_03.070_band_accountability.md#governance). How much say a stakeholder gets may track:
    - [Material Impact](subcore_03.085_band_oversight.md#material-impact);
    - [Dependency](subcore_03.075_band_continuity.md#dependency);
    - **standing**; or
    - similar factors.
    These limits do **not** replace one-person-one-vote [Foundational Constitutional Choice](subcore_03.080_band_integrative.md#foundational-constitutional-choice) rules. Read [Preamble §3.2 governance-layer discipline](core_00.000_preamble.md#32-governance-layers) to tell which set of rules applies (**[Chapter Twenty-One §6.1 Entitlement and Eligibility](core_21.000_governance.md#61-entitlement-and-eligibility)**).
  - **Out of scope:**
    - foundational constitutional choice equal-weight rules; or
    - informal straw polls that do not set binding stakeholder weights.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether weighting rules are published, bounded against single-factor dominance, and subject to contest and periodic revalidation.

    **Primary assessment:** Weighting rules must be:
    - published;
    - bounded against single-factor dominance; and
    - subject to contest and periodic revalidation.
    Cross-check against:
    - [Stakeholder Weight](subcore_03.090_band_participation.md#stakeholder-weight); and
    - **Article XII** (*Stakeholder System Participation, Representation, and Due Process*)
    where applicable.
- **What must hold**
  - **Primary failure:**
    - unpublished weights;
    - unchecked single-factor dominance; or
    - absent contest or revalidation where periodic review is required for the mechanism class.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).

---

###### Stakeholder Rights-Collision Record (Binding Stakeholder Choice)

*In plain terms: when a binding stakeholder choice turns on a material conflict among rights or structural duties, the Stakeholder Rights-Collision Record must show the tension, alternatives, least-restrictive rationale, trade-offs, uncertainty treatment, and review or reversal triggers.*

- **What it is**
  - **In scope:** The Stakeholder Rights-Collision Record elements required when a binding stakeholder choice **turns on material conflict** among:
    - constitutional Rights Floors;
    - protections; or
    - structural duties —
    the **Stakeholder System Participation** record discipline read together with:
    - [Chapter Two §12.1.5 Rights-Collision Procedure](core_02.020_interaction_interpretation.md#1215-rights-collision-decision-test); and
    - **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*).
  - This Stakeholder Rights-Collision Record is the Stakeholder System Participation instance of the [Constitutional Collision Record](subcore_03.080_band_integrative.md#constitutional-collision-record). Its elements map to the required Collision Record elements, and do not narrow them:
    - rights in tension → the operative rule and triggering facts;
    - feasible alternatives → alternatives considered;
    - least-restrictive rationale and accepted trade-offs → the basis for selection;
    - uncertainty treatment → evidence and uncertainty; and
    - review or reversal triggers → review triggers.
  - **Out of scope:**
    - ordinary meeting minutes; or
    - the Chapter Two rights-collision procedure itself when no binding stakeholder choice turns on the conflict.
- **How to measure and assess**
  - **Primary measure:** [Participation measurement family](subcore_03.060_apex_participation_leg.md#measuring-participation-preamble-measurement-family) — *Can affected sentients take part fairly — voice, access, learning, and privacy?* Use it here to ask whether binding rights-affecting stakeholder choices carry a usable rights-collision record — not silent or opaque trade-offs.

    **Primary assessment:** The Stakeholder Rights-Collision Record must identify:
    - rights in tension;
    - feasible alternatives;
    - least-restrictive rationale;
    - accepted trade-offs;
    - uncertainty treatment; and
    - review or reversal triggers —
    consistent with **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) and Chapter Two §12.3 (*Minimization of Avoidable Burden*). Do not treat this list as narrowing **Article XXVII-B** (*Rights-Collision Procedure and Restorative Alignment*) where that article imposes additional duties.
- **What must hold**
  - **Primary failure:**
    - a binding stakeholder choice is finalized without a clear written account of how colliding rights were resolved, when those rights effects matter; or
    - the required Stakeholder Rights-Collision Record pieces are missing when a real rights conflict is in play.
  - Owner floor: [Chapter Twenty-One §6.3 Decision-Resolution Requirements for Binding Stakeholder Choice](core_21.000_governance.md#63-decision-resolution-requirements-for-binding-stakeholder-choice).
<!-- ch3-example:end -->
