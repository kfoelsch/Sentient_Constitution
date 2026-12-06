<!--
Draft provenance
- Locale/variety: id (see translations/id/README.md)
- Snapshot date: 2026-11-27
- Edition: SC-Corpus-2026.11.25
- Source snapshot: base commit da1576d8d; working-tree snapshot 2026-11-27
- Current source: subcore_03.010_definition_structure.md
- Current source SHA-256 values:
- core_03.000_definitions_home.md: c7305c4f280f6f95944fb031b8dcb950255ceaea1c01fe52cf36ad42f625f418
- subcore_03.010_definition_structure.md: 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
- subcore_03.020_definition_integrity.md: 16668b35e47635750f5f97dd804a1a54d1af59511dfe45509f8c0e4495d83cd3
- subcore_03.030_burden_traceability_verification.md: 32693eb4cbeae61f0a2a9b33c6c6d1024414c7179812be050babc4b36d5dc20a
- Raw material: translations/id/core_02_definition_structure.md (old Chapter Two definition structure); legacy structure retained for mapping
- Method: AI-assisted resynchronization started from existing localized translation; not yet source-reconciled
- Review status: in progress; unreviewed by fluent reader; do not synchronize
-->

> **Chapter 3 resync draft (2026-11-27):** Subcore 3-A definition structure. This is a carried-forward legacy translation awaiting current-source section/heading/body/link reconciliation. Keep in `project/translation_drafts/`; not ready for synchronization.

<!-- Staging addition: translation of pinned Subcore 3-A §§1–5. Source: subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements; base commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. Dibantu AI; parsial; belum terintegrasi; belum ditinjau; belum siap disinkronkan. Tujuan tautan dipertahankan persis dari sumber terpaku; perutean tautan akan ditangani saat integrasi tujuan. -->
<a id="subcore-3-a-definition-structure-and-component-requirements"></a>
# SUBCORE 3-A: STRUKTUR DEFINISI DAN PERSYARATAN KOMPONEN

<details>
<summary><strong><span style="color: #2563eb;">Penempatan korpus (non-operatif): struktur berkas dan aturan baca</span></strong></summary>

> Berkas ini **bagian dari Sentient Constitution**: berkas [subcore](subcore_03.080_band_integrative.md#subcore) yang melekat pada [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions), berkekuatan sama dengan bab itu, dan mengikat hanya bersama berkas bernomor `core_*` serta bagian subcore lainnya yang dibaca sebagai satu teks. Hingga 2026-11-20, berkas ini merupakan bab tersendiri. Isinya adalah **Subcore 3-A**: struktur definisi dan keselarasan komponen (O/M/A/C). **Subcore 3-B** — integritas definisi, pengelakan, dan ketidakpatuhan — ada di [`subcore_03.020_definition_integrity.md`](subcore_03.020_definition_integrity.md). Penomoran bab dan rujukan silang sesuai dengan teks terintegrasi. Urutan baca, pemisahan yang mengikat/mendukung, dan metadata edisi korpus dipelihara di [README.md](README.md).
>
> **Hulu:** [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions), bab tempat berkas ini melekat.
> **Hilir:** [Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (non-operatif): tumpukan definisi dan letak Subcore 3-A</span></strong></summary>

> **Chapter Three, termasuk subcore-nya,** membentuk tumpukan definisi konstitusional; **[CJS](corpus_joint_structure.md)** memuat definisi operasional yang menerapkannya:
> - **Subcore 3-A (berkas ini)** — struktur definisi O/M/A/C dan keselarasan komponen: setiap definisi menghubungkan **Ontologis (O)** (apa itu), daftar **Pengukuran (M)** yang terjalin dengan kewajiban **Penilaian (A)** (bagaimana harus diukur dan dinilai), serta **Kepatuhan (C)** (apa yang harus berlaku) ([§3 Komponen Definisi dan Pemenuhan Bersama](subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 Persyaratan Integritas Definisi](subcore_03.010_definition_structure.md#4-definition-integrity-requirement)).
> - **Subcore 3-B** — integritas definisi, pengelakan, dan ketidakpatuhan ([Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)).
> - **Subcore 3-C** — beban pembuktian, keterlacakan definisi, keteramatan, verifikasi di bawah batas keamanan, dan aksesibilitas verifikasi ([Beban Pembuktian, Keterlacakan, dan Verifikasi](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)).
> - **Chapter Three** — kosakata bersama untuk pengukuran, evaluasi, dan kepatuhan (definisi mandiri, berkelompok, dan paket pada bagian 1–3 di lima berkas pita Tetrad dan berkas tujuan konstitusional: [tujuan Flourishing](subcore_03.050_apex_flourishing_aim.md), [Oversight](subcore_03.085_band_oversight.md), [Participation](subcore_03.090_band_participation.md), [Accountability](subcore_03.070_band_accountability.md), [Continuity](subcore_03.075_band_continuity.md), [Integrative](subcore_03.080_band_integrative.md)); urutan baca dan peta ada di [Chapter Three Part A](core_03.000_definitions_home.md#6-compass-and-definition-map).
> - **CJS** — definisi operasional untuk istilah lintas implementasi ([CJS-3.105](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef), pustaka klaster operasional); terapkan rumah kanonis Chapter Three — jangan definisikan ulang. Taksonomi domain dan protokol dalam **CS**, **CI**, dan **CF** mengikuti aturan yang sama.
>
> Navigasi tambahan:
> - **Aturan anti-relokasi:** alur kerja prosedural, mekanika penegakan, dan skema klasifikasi di luar lingkup definisi tidak boleh diserap ke bab ini.

</details>

<br>

Subcore 3-A adalah pemilik konstitusional **struktur definisi dan keselarasan komponen**.

### 1. Tujuan, Peran, dan Lingkup
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu:
  - [Preamble §1 Model](core_00.000_preamble.md#the-model);
  - [Chapter Two §1 Tujuan, Peran, dan Lingkup](core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*nilai dan batasan yang dilayani tumpukan definisi ini*).
- Hulu: [pembukaan Subcore 3-A](#subcore-3-a-definition-structure-and-component-requirements) — penguraian O/M/A/C dan kewajiban keselarasan internal.
- Kaki Tetrad: **oversight**, **accountability** (definisi harus dapat dinilai dan ditegakkan berdasarkan perilaku yang dapat diamati). Tujuan utama: **Flourishing** dan **Continuity**. Skala [material stake](core_00.000_preamble.md#material-stake) berlaku di seluruh bab.
- Hilir:
  - [§3.2 Komponen Pengukuran](#32-measurement-components-m--how-it-must-be-measured) dan
  - [§3.3 Komponen Penilaian](#33-assessment-components-a--how-it-must-be-assessed) (daftar Pengukuran (M) terjalin dengan kewajiban penilaian; bentuk entri O/M/A/C dalam bab ini);
  - [§4 Persyaratan Integritas Definisi](#4-definition-integrity-requirement);
  - [Subcore 3-B, bagian 3 — Integritas Definisi dan Batasan Anti-Pengelakan](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
  - [Subcore 3-C, bagian 3 — Penegakan Eksklusif dan Alokasi Beban](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
  - [Kompas dan Peta Definisi Chapter Three](core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- Baca bersama:
  - [Chapter One — daftar pemilik konstitusional](core_01.000_constitutional_map.md#6-principles-definitions-and-rights) dan
  - [Tumpukan Wewenang dan Hierarki Internal](subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Batasan Konstitusional](subcore_03.080_band_integrative.md#constitutional-constraint) — mekanika penegakan, tata kelola, implementasi, pengukuran, audit, dan klasifikasi selanjutnya harus patuh;
  - [CJS-3.105 §1 Kompas konstitusional dan peta klaster](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) — definisi operasional berlaku, dan TIDAK BOLEH mendefinisikan ulang rumah kanonis Chapter Three.

</details>

<br>

*Dalam istilah sederhana: Chapter Three dan subcore-nya adalah tumpukan definisi konstitusional — dibangun (Subcore 3-A), dijaga integritasnya (Subcore 3-B), diperiksa (Subcore 3-C), dan diberi nama (Chapter Three). Subcore 3-A membangun setiap definisi dari bagian-bagian yang saling terkait — apa arti istilah (O), bagaimana harus diukur dan dinilai (daftar pengukuran yang terjalin dengan penilaian, M/A), dan apa yang harus berlaku dalam praktik (C). Definisi operasional lintas implementasi ada dalam keluarga struktur bersama ([CJS-3.105 §1 kompas konstitusional dan peta klaster](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)); definisi itu menerapkan istilah Chapter Three dan tidak mendefinisikannya ulang.*

**Tujuan:** Subcore 3-A menetapkan cara membangun setiap definisi konstitusional. Definisi lebih dari sekadar nama. Definisi harus menyatakan apa istilah itu (Ontologis, O), bagaimana istilah diukur (Pengukuran, M) dan dinilai (Penilaian, A), serta apa yang harus benar dalam praktik (Kepatuhan, C). Keempat bagian harus selaras dan semuanya harus terpenuhi untuk keseluruhan sistem sebagaimana sistem itu benar-benar berjalan.

**Peran:** Subcore 3-A adalah lapisan pertama dalam tumpukan definisi:

- [Chapter Two](core_02.000_values_principles.md#chapter-02-part-a-purpose-and-the-flourishing-aim) menyatakan nilai dan batasan yang dilayani definisi.
- [Subcore 3-B](subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance) menyatakan arti kegagalan memenuhi definisi yang berlaku dalam praktik.
- [Subcore 3-C](subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification) menyatakan siapa yang harus membuktikan kepatuhan dan caranya.
- [Chapter Three](core_03.000_definitions_home.md#chapter-three-foundational-definitions) adalah ikhtisar definisi kanonis. Subcore 3-D sampai 3-O memuatnya secara lengkap dengan bentuk yang ditetapkan di sini: satu berkas puncak untuk setiap tujuan dan kaki ([Subcore 3-D](subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) hingga 3-I) dan satu berkas pita untuk setiap pita ([Subcore 3-J](subcore_03.070_band_accountability.md#subcore-3-j-accountability-definitions) hingga 3-O), yang tercantum dalam [kompas Chapter Three](core_03.000_definitions_home.md#6-compass-and-definition-map).
- Mekanika penegakan, tata kelola, implementasi, pengukuran, audit, dan klasifikasi selanjutnya harus patuh pada [Batasan Konstitusional](subcore_03.080_band_integrative.md#constitutional-constraint) yang ditetapkan di sini.

**Lingkup bab:** Bab ini mencakup:

- empat jenis komponen, tugas masing-masing, dan aturan bahwa keempatnya dipenuhi bersama (**bagian 3**, termasuk **bagian 3.1** sampai **bagian 3.4**);
- Persyaratan Integritas Definisi (**bagian 4**); dan
- konsistensi di seluruh tumpukan definisi (**bagian 5**).

Bab ini menyerahkan:

- hal yang dianggap sebagai kegagalan definisi yang berlaku kepada Subcore 3-B;
- beban pembuktian, keterlacakan, dan verifikasi kepada Subcore 3-C; dan
- definisi kanonis itu sendiri kepada Chapter Three.

### 2. Mengapa Definisi Memerlukan Struktur Tetap

*Dalam istilah sederhana: kata yang dapat berarti apa pun yang nyaman tidak melindungi siapa pun. Berkas ini memastikan setiap istilah dalam Constitution dapat diperiksa berdasarkan apa yang benar-benar terjadi.*

Aturan hanya sekuat kata-kata yang digunakannya. Jika istilah seperti *keselamatan* atau *perlakuan adil* menyebut tujuan tetapi tidak menjelaskan cara mengukurnya atau apa yang harus benar dalam praktik, siapa pun dapat mengaku telah memenuhinya. Berkas ini memberi setiap definisi empat bagian yang sama (apa istilah itu, bagaimana mengukurnya, bagaimana menilainya, dan apa yang harus berlaku) serta mewajibkan keempatnya terpenuhi untuk sistem sebagaimana sistem itu benar-benar berjalan. Dengan demikian, seorang sentien dapat meminta pertanggungjawaban sistem atas kata-kata yang telah disanggupinya.

**Berlandaskan pada:**

- Preamble:
  - [Tetrad Konstitusional](core_00.000_preamble.md#constitutional-tetrad): kaki-kaki yang dijalankan berkas ini:
    - [Accountability](subcore_03.040_apex_accountability_leg.md#accountability): keputusan dapat dimintai pertanggungjawaban atas setiap bagian ketentuan yang digunakannya;
    - [Oversight](subcore_03.055_apex_oversight_leg.md#oversight): setiap istilah dapat diperiksa berdasarkan apa yang benar-benar terjadi;
  - [Dua Tujuan Konstitusional](core_00.000_preamble.md#two-constitutional-aims): kedua tujuan yang dilayani berkas ini:
    - [Flourishing](core_00.000_preamble.md#flourishing): istilah yang tidak dapat diartikan sesuka hati melindungi para sentien;
    - [Continuity](core_00.000_preamble.md#continuity): struktur tetap menjaga definisi tetap kokoh seiring teks berkembang;
- Prinsip Chapter Two:
  - [§5 Kebenaran (Batasan Integritas Epistemik)](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Prinsip Konstitusional Tanpa Jalan Pintas](core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
- Pasal Chapter Four:
  - [Article XVII](core_04.020_rights_part_c.md#article-xvii-audit-transparency-and-independent-verification) (*Audit, Transparansi, dan Verifikasi Independen*);
  - [Article XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-proportional-comprehensibility-right) (*Hak atas Keterpahaman Proporsional*).

### 3. Komponen Definisi dan Pemenuhan Bersama

*Dalam istilah sederhana: setiap definisi konstitusional dibangun dari bagian-bagian yang saling terkait — apa istilah itu (O), bagaimana harus diukur dan dinilai (daftar Pengukuran yang terjalin dengan penilaian, M/A), dan apa yang harus berlaku dalam praktik (C) — dan bagian-bagian itu harus tetap selaras. Memenuhi satu bagian sambil menghindari yang lain tidaklah cukup. Operasi penegakan, tata kelola, dan pengukuran berada di bab selanjutnya dan harus patuh pada ketentuan yang ditetapkan bab ini.*

Setiap definisi konstitusional WAJIB dibangun dari bagian-bagian yang saling terkait, masing-masing dengan tepat satu tugas:
- **Ontologis (O)** — hal yang dibahas oleh istilah.
- **Pengukuran (M)** — ukuran yang berlaku pada tiap lapisan. Pengarahan pengukuran menunjukkan bukti yang tepat untuk penilaian; pengarahan itu tidak menetapkan hasil lulus/gagal.
- **Penilaian (A)** — cara istilah harus dinilai. Dalam definisi daun Chapter Three, daftar **Pengukuran (M)** terjalin dalam komponen **Penilaian (A)**. Lihat [§3.3 Komponen Penilaian](#33-assessment-components-a--how-it-must-be-assessed).
- **Kepatuhan (C)** — hal yang harus benar dalam praktik.

Bagian-bagian tersebut WAJIB tetap selaras dalam setiap definisi. Penegakan, tata kelola, implementasi, operasi pengukuran, audit, dan mekanika klasifikasi di luar lingkup definisi termasuk dalam bab selanjutnya; semuanya WAJIB patuh pada [Batasan Konstitusional](subcore_03.080_band_integrative.md#constitutional-constraint) yang ditetapkan di sini.

Setiap definisi yang berlaku WAJIB terpenuhi bagi seluruh sistem sebagaimana sistem itu benar-benar berjalan — termasuk sistem yang tersebar di antara para sentien, mesin, dan lokasi. Bagian O, M, A, dan C WAJIB semuanya lulus bersama-sama, pada lingkup evaluasi dan kondisi pengujian yang sama. Meluluskan satu bagian dengan mengecualikan sebagian sistem, mempersempit hal yang dihitung, atau melemahkan bagian lain tidaklah cukup.

#### 3.1 Komponen Ontologis (O) — Apa Itu

*Dalam istilah sederhana: bagian O menjawab satu pertanyaan sederhana — **apa yang dibahas oleh istilah ini?** Bagian ini menamai sesuatu dan menetapkan batasnya. Bagian ini tidak menyatakan cara mengukur atau menilai istilah, dan tidak menyatakan hal yang membuat istilah lulus atau gagal; itu dijelaskan kemudian.*

Bagian Ontologis (O) menjelaskan hal yang dibahas oleh istilah. Bagian ini tidak boleh menyatakan cara mengukur atau menilai istilah, juga tidak boleh menyatakan hal yang membuatnya lulus atau gagal — hal itu masuk ke bagian Pengukuran (M), Penilaian (A), dan Kepatuhan (C). Bagian ini juga harus sesuai dengan cara kerja sistem yang sesungguhnya: nama, kategori resmi, yurisdiksi, atau tujuan yang dinyatakan tidak menentukan cakupan istilah jika perilaku atau dampak nyata menunjukkan hal lain.

Dalam definisi, bagian O ditulis sebagai daftar singkat bidang berlabel. Tiap bidang menjawab pertanyaan sederhana:

- **Dalam lingkup:** hal yang benar-benar dicakup oleh istilah. Cantumkan bagian nyata sistem, cara bagian itu bekerja bersama, ketergantungannya, dan dampak yang benar-benar penting bagi istilah ini.
- **Di luar lingkup:** hal yang tidak dicakup istilah. Sebutkan konsep yang berdekatan, rumah sesama istilah, atau kasus biasa di luar pokok bahasan — bukan label kosong, pengganti di atas kertas, atau pembingkaian tidak patuh lainnya. Itu termasuk dalam C (**Kegagalan Utama**).
- **Bergantung pada:** *(hanya jika berlaku)* hal lain yang telah didefinisikan dan menjadi dasar istilah ini — misalnya batas, lantai minimum, atau sasaran yang diasumsikan telah tersedia. Jika istilah hanya masuk akal setelah hal lain itu ada, sebutkan di sini.

Beberapa hal memang **tidak** dimasukkan ke bagian O:

- hal yang menjadi masukan istilah atau kelompok yang menaunginya — itu termasuk dalam rujukan silang definisi, bukan di sini;
- cara istilah diukur atau dinilai — itu termasuk dalam M dan A;
- hal yang dianggap memenuhi atau melanggar istilah — itu termasuk dalam C, termasuk label atau dokumen yang mengklaim pemenuhan tanpa dampak nyata.

Definisi daun Chapter Three wajib memuat persyaratan O tersebut dengan bentuk komponen Ontologis yang dinyatakan dalam bagian ini.

<a id="32-measurement-components-m--how-it-must-be-measured"></a>

#### 3.2 Komponen Pengukuran (M) — Cara Mengukurnya

*Dalam istilah sederhana: bagian M menjawab satu pertanyaan — **apa yang harus kita lihat untuk menilai istilah ini?** Bagian ini menyebutkan ukuran yang berlaku. Bagian ini tidak menyatakan apakah istilah lulus atau gagal; hal itu dijelaskan kemudian.*

Bagian Pengukuran (M) menyatakan ukuran yang berlaku bagi istilah pada tiap lapisan. Bagian ini mengarahkan penilaian ke bukti yang tepat. Bagian ini tidak boleh menyatakan hal yang dianggap lulus atau gagal — itu hanya termasuk dalam bagian Kepatuhan (C).

Dalam definisi daun Chapter Three, M terjalin dengan bagian Penilaian (A) di bawah judul yang ditujukan kepada pembaca **Cara mengukur dan menilai**. Tiap lapisan menyebutkan ukurannya terlebih dahulu, lalu penilaian pasangannya tepat pada baris di bawahnya. Bidangnya berfungsi sebagai berikut:

- **Ukuran utama:** hal utama yang pertama diperiksa — jejak bukti pertama yang harus diikuti evaluator untuk istilah ini dalam konteks ini.
- **Ukuran sekunder:** *(jika berlaku)* ukuran tambahan yang wajib disertakan bersama ukuran utama, bukan tambahan opsional. Ukuran ini memperluas penilaian agar masalah tidak tersembunyi di balik potongan bukti yang sempit.
- **Ukuran tersier:** *(jika berlaku)* pemeriksaan integritas terhadap ukuran itu sendiri — terutama saat angka, label, laporan diri, atau kategori formal dapat menggantikan hasil nyata.

Tidak setiap definisi memerlukan ketiga lapisan. Sebagian istilah hanya menyatakan ukuran utama; lainnya menambahkan ukuran sekunder atau tersier jika istilah itu memerlukan pemeriksaan yang lebih luas atau mendalam.

Beberapa hal memang **tidak** dimasukkan ke bagian M:

- hal yang dianggap memenuhi atau melanggar istilah — itu termasuk dalam C;
- hal yang dibahas oleh istilah — itu termasuk dalam O;
- kewajiban penilaian secara lengkap — itu termasuk dalam A (meskipun setiap ukuran dipasangkan dengan penilaiannya pada baris di bawah).

Definisi daun Chapter Three wajib memuat persyaratan M dengan bentuk komponen Pengukuran yang dinyatakan dalam bagian ini.

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 Komponen Penilaian (A) — Cara Menilainya
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: Prinsip: [pembukaan Subcore 3-A](#subcore-3-a-definition-structure-and-component-requirements); [§3 Komponen Definisi dan Pemenuhan Bersama](#3-definition-components-and-joint-satisfaction) — peran komponen A dalam penguraian O/M/A/C.
- Hilir: [Subcore 3-B, bagian 3 — Integritas Definisi dan Batasan Anti-Pengelakan](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subcore 3-C, bagian 3 — Penegakan Eksklusif dan Alokasi Beban](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — jalur penegakan eksklusif bagi persyaratan evaluasi dalam Subcore 3-A dan 3-B; [Subcore 3-C, bagian 7 — Standar Bukti Kepatuhan](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — kecukupan bukti untuk penegakan itu.
- Baca bersama: [Definisi Mandiri Chapter Three](core_03.000_definitions_home.md#3-interdependent-definitions) (3.000) — definisi yang berlaku dan mengatur lingkup serta kondisi penilaian; persyaratan penilaian berlaku selaras dengan setiap definisi Chapter Three yang berlaku dalam lingkup penerimaannya.

</details>

<br>

*Dalam istilah sederhana: bagian A menjawab satu pertanyaan — **bagaimana istilah ini harus dinilai?** Bagian ini menjelaskan hal yang harus diperiksa evaluator, kondisi pemeriksaannya, dan cara menangani ketidakpastian. Bagian ini tidak menyatakan apakah istilah lulus atau gagal; hal itu dijelaskan kemudian.*

Bagian Penilaian (A) menjelaskan cara menilai definisi. Bagian ini tidak boleh menyatakan hal yang dianggap lulus atau gagal — itu hanya termasuk dalam bagian Kepatuhan (C).

Dalam definisi istilah individual di Chapter Three, pengukuran (M) dan penilaian (A) muncul bersama dalam satu bagian berjudul **Cara mengukur dan menilai**.

Dalam bagian itu, tiap lapisan merupakan pasangan: ukuran dicantumkan lebih dahulu, lalu penilaian untuk ukuran tersebut tepat pada baris di bawahnya. Bidang penilaiannya adalah:

- **Penilaian utama:** cara menilai ukuran utama — hal yang harus dinilai evaluator terlebih dahulu dan cakupan yang harus dicapai penilaian itu (substansi, bukan sekadar label atau dokumen).
- **Penilaian sekunder:** *(jika berlaku)* cara menilai ukuran sekunder — hal yang harus disertakan ketika ukuran utama tampak baik tetapi bukti yang lebih luas tetap penting.
- **Penilaian tersier:** *(jika berlaku)* cara menilai ukuran tersier — pemeriksaan apakah proksi, metrik, atau kategori formal tetap mengikuti hasil nyata.

Di semua lapisan, bagian A wajib:

- menyatakan hal yang harus dinilai;
- menyatakan kondisi saat penilaian harus dilakukan;
- menyatakan cara menangani ketidakpastian jika relevan.

Beberapa hal memang **tidak** dimasukkan ke bagian A:

- hal yang dianggap memenuhi atau melanggar istilah — itu termasuk dalam C;
- hal yang dibahas oleh istilah — itu termasuk dalam O;
- ukuran yang berlaku pada setiap lapisan secara tersendiri — itu termasuk dalam M (meskipun setiap ukuran dipasangkan dengan penilaiannya pada baris di bawahnya).

Definisi daun Chapter Three wajib memuat persyaratan A dengan bentuk komponen Penilaian yang dinyatakan dalam bagian ini.

Ketika aturan penilaian ini diuji, putusan harus berlandaskan bukti nyata yang cukup — bukan hanya klaim atau dokumen — dan aturan yang sama harus berlaku di mana pun istilah itu berlaku.

#### 3.4 Komponen Kepatuhan (C) — Hal yang Harus Benar dalam Praktik

*Dalam istilah sederhana: bagian C menjawab satu pertanyaan — **apa yang benar-benar harus berlaku, dan kapan istilah ini dilanggar?** Bagian ini menyatakan kondisi dunia nyata yang wajib dipenuhi dan kegagalan yang dihitung — berdasarkan perilaku dan dampak yang dapat dilihat, bukan klaim sistem tentang dirinya sendiri.*

Bagian Kepatuhan (C) menyatakan kondisi dunia nyata yang harus berlaku agar suatu istilah terpenuhi. Bagian ini harus bertumpu pada perilaku dan dampak yang dapat diamati — bukan klaim, dokumen, atau niat yang dinyatakan sistem itu sendiri.

Dalam definisi istilah individual di Chapter Three, bagian Kepatuhan (C) muncul di bawah judul **Hal yang harus berlaku**. Bidangnya berfungsi sebagai berikut:

- **Kegagalan utama:** saat istilah dilanggar pada lapisan utama — misalnya ukuran utama kosong, tidak dapat dilacak, atau bertentangan dengan cara kerja sistem yang sesungguhnya.
- **Kegagalan sekunder:** *(jika berlaku)* saat istilah dilanggar pada lapisan sekunder — misalnya pemeriksaan utama tampak stabil tetapi hal yang lebih luas tetap menggagalkan istilah, seperti kerusakan sistem yang menjadi sandaran atau sistem terkait yang berinteraksi dengannya.
- **Kegagalan tersier:** *(jika berlaku)* saat istilah dilanggar pada lapisan tersier — misalnya proksi atau metrik dianggap cukup dengan sendirinya, atau penyimpangan yang diketahui diabaikan atau tidak diperbaiki.

Tidak setiap definisi mencantumkan ketiga lapisan kegagalan. Sebagian istilah hanya menyatakan kegagalan utama; lainnya menambahkan kegagalan sekunder atau tersier jika istilah memerlukan kondisi pelanggaran yang selaras dengan lapisannya.

Di semua lapisan, bagian C wajib:

- menyatakan hasil yang dapat diamati dan ditegakkan;
- menyatakan kapan definisi terpenuhi atau dilanggar;
- tetap terikat pada perilaku dan dampak nyata, bukan hanya label, kategori formal, atau tujuan yang dinyatakan.

Beberapa hal memang **tidak** dimasukkan ke bagian C:

- hal yang dibahas oleh istilah — itu termasuk dalam O;
- ukuran yang berlaku atau cara penilaian harus berlangsung — itu termasuk dalam M dan A.

Definisi daun Chapter Three wajib memuat persyaratan C dengan bentuk komponen Kepatuhan yang dinyatakan dalam bagian ini.

### 4. Persyaratan Integritas Definisi
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [§3 Komponen Definisi dan Pemenuhan Bersama](#3-definition-components-and-joint-satisfaction) — struktur komponen O/M/A/C dan aturan pemenuhan bersama untuk seluruh sistem.
- Hilir:
  - [§4.4 Aturan Penafsiran dalam Ambiguitas](#44-interpretation-rule-under-ambiguity);
  - [§5 Konsistensi di Seluruh Tumpukan Definisi](#5-consistency-across-the-definition-stack);
  - [Subcore 3-B, bagian 3 — Integritas Definisi dan Batasan Anti-Pengelakan](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
  - [Subcore 3-C, bagian 3 — Penegakan Eksklusif dan Alokasi Beban](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
  - [Subcore 3-C, bagian 7 — Standar Bukti Kepatuhan](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C).
- Baca bersama: [Definisi Berkelompok Chapter Three (Foreseeability)](subcore_03.085_band_oversight.md#foreseeability) — arti operatif setiap frasa “reasonably foreseeable” dalam Subcore 3-A sampai 3-C.

</details>

<br>

*Dalam istilah sederhana: membangun definisi dengan benar saja tidak cukup — definisi harus tetap utuh saat diterapkan. Definisi tidak boleh dipenuhi sepotong-sepotong, dilemahkan lewat penafsiran, atau dimanipulasi dengan memangkas lingkup — termasuk dengan mengoptimalkan ukuran ketika hasil yang diwakilinya memburuk. Jika bahasa memungkinkan lebih dari satu pembacaan, pilih pembacaan yang mempertahankan seluruh cakupan perlindungan.*

#### 4.1 Kondisi Inti Integritas
Setiap definisi harus tetap utuh saat diterapkan. Bagian-bagian yang saling terkait sebagaimana diwajibkan [§3 Komponen Definisi dan Pemenuhan Bersama](#3-definition-components-and-joint-satisfaction) harus:
- tetap selaras satu sama lain;
- semuanya terpenuhi bersama; memenuhi satu atau dua bagian saja tidak cukup;
- terpenuhi pada sistem dan kondisi yang sama — satu bagian tidak dapat diluluskan pada irisan sempit dan bagian lain pada irisan yang berbeda.

Kegagalan pada bagian mana pun berarti definisi tidak terpenuhi.

#### 4.2 Ketidakpatuhan akibat Pelemahan Struktural atau Penerapan
Definisi tidak terpenuhi jika cara pembentukan, pembacaan, atau penerapannya memungkinkan satu bagian dipenuhi sambil:
- melemahkan, menghindari, atau bertentangan dengan bagian lain;
- menghasilkan hasil yang tidak memenuhi makna penuh, penilaian, dan persyaratan dunia nyata definisi saat keseluruhan sistem berjalan;
- membiarkannya lulus hanya sebagian, hanya pada kasus pilihan, atau hanya pada kondisi tertentu — kelulusan yang tidak bertahan di bawah kondisi yang sebenarnya diwajibkan definisi.

#### 4.3 Batasan Penyusunan
Definisi harus ditulis agar:
- semua bagian (O, M, A, C) hanya dapat dipenuhi bersama dalam kondisi yang mencerminkan perilaku dan hasil sistem yang sebenarnya;
- tidak ada bagian yang dapat dipenuhi dengan menggeneralisasi, memecah-mecah, mempersempit lingkup evaluasi, atau mendeskripsikan sesuatu dengan menghilangkan unsur, interaksi, atau dampak sistem yang benar-benar penting;
- tidak ada ukuran yang menggantikan hasil yang seharusnya ditangkapnya; ukuran yang menyimpang dari hasil dunia nyata yang diwakilinya (lihat [Penyimpangan Proksi](subcore_03.085_band_oversight.md#proxy-divergence)) tidak dapat memenuhi definisi, dan pemilihan ukuran tidak boleh mempersempit hal yang harus dinilai atau berlaku dalam praktik;
- tidak ada asumsi yang tak dinyatakan, ketergantungan tersembunyi, atau kondisi yang dihilangkan yang mengubah atau melemahkan hal yang harus dinilai atau berlaku dalam praktik.

#### 4.4 Aturan Penafsiran dalam Ambiguitas
Jika definisi dapat dibaca dengan lebih dari satu cara yang wajar, gunakan pembacaan yang mempertahankan makna penuhnya. Pembacaan itu mengatur penerapan definisi. Pembacaan tersebut juga harus menjaga penilaian tetap ketat dan persyaratan dunia nyata tetap utuh.

Definisi tidak dapat digunakan untuk memutuskan kepatuhan sistem jika penerapannya menimbulkan masalah berikut:

- definisi bertentangan dengan dirinya sendiri;
- cakupan yang dinyatakan definisi kurang luas dari hal yang sebenarnya perlu dicakup; atau
- sistem meluluskan satu bagian definisi sementara bagian wajib lainnya dilewati.

Definisi yang rusak tidak patuh dengan sendirinya. Ini tetap berlaku ketika sistem tampak berperilaku baik dan bahkan ketika belum terjadi kesalahan.

Jika salah satu pembacaan yang wajar akan melemahkan perlindungan, mempersempit hal yang wajib diperiksa, atau menurunkan hasil nyata yang disyaratkan dibanding pembacaan lain yang diizinkan oleh kata-kata dan strukturnya, pembacaan yang lebih lemah itu tidak diperbolehkan.

### 5. Konsistensi di Seluruh Tumpukan Definisi
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: Prinsip: [§4 Persyaratan Integritas Definisi](#4-definition-integrity-requirement); [§3 Komponen Definisi dan Pemenuhan Bersama](#3-definition-components-and-joint-satisfaction).
- Hilir: [Subcore 3-B, bagian 4 — Ketidakpatuhan dari Perilaku Sistem yang Dapat Diamati](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, bagian 4 — Persyaratan Keterlacakan Definisi](subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); Subcore 3-C bagian **4**, **3**, **5**, dan **6** saat frasa “reasonably foreseeable” muncul tanpa rujukan Chapter Three langsung.
- Baca bersama: [Definisi Berkelompok Chapter Three (Foreseeability)](subcore_03.085_band_oversight.md#foreseeability) — aturan untuk setiap “reasonably foreseeable” di Subcore 3-A sampai 3-C. Istilahnya sendiri didefinisikan dalam Chapter Three di [Reasonably Foreseeable](subcore_03.085_band_oversight.md#reasonably-foreseeable).

</details>

<br>

<strong><span style="color: #2563eb;">Definisi:</span></strong> [Foreseeability](subcore_03.085_band_oversight.md#foreseeability) · [O](subcore_03.085_band_oversight.md#foreseeability) · [M](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*Dalam istilah sederhana: definisi tidak cukup hanya utuh di atas kertas — bagian-bagiannya harus tetap selaras di seluruh tumpukan definisi dalam dunia nyata. Bagian-bagian itu harus selaras dalam operasi normal, menurun, dan adversarial; sepanjang waktu; di antara sistem yang terhubung; dalam setiap keadaan yang sewajarnya dapat diperkirakan; dan di bawah setiap pembacaan yang adil atas kata-katanya.*

Setiap kali frasa “reasonably foreseeable” muncul di mana pun dalam **Subcore 3-A sampai 3-C**, artinya persis seperti yang dinyatakan definisi Foreseeability dalam Chapter Three, bagian 3 — klaster dependen (Truth and Epistemic Integrity cluster; Foreseeability) — tidak lebih longgar. Setiap penggunaan harus merujuk dengan jelas kepada definisi tersebut.

Bagian-bagian definisi harus tetap selaras di seluruh:
- rentang penuh kondisi tempat sistem berjalan — termasuk operasi normal, operasi menurun, tekanan adversarial, perubahan sepanjang waktu, serta interaksi dengan sistem lain jika relevan;
- setiap kondisi yang sewajarnya dapat diperkirakan, sebagaimana ditetapkan dalam Chapter Three, bagian 3 — klaster dependen (Truth and Epistemic Integrity cluster; Foreseeability) (Foreseeability); dan
- setiap pembacaan wajar yang diizinkan oleh kata-kata dan struktur definisi.

---

<a id="chapter-two-definition-structure-and-component-requirements"></a>
# BAB DUA: STRUKTUR DEFINISI DAN PERSYARATAN KOMPONEN

<details>
<summary><strong><span style="color: #2563eb;">Letak dalam korpus (non-operatif): struktur berkas dan aturan baca</span></strong></summary>

> Berkas ini adalah **uji coba bahasa pembaca** atas [Bab Dua bahasa Inggris](../../core_02.000_definition_structure.md). **Bukan** bagian mengikat Konstitusi Makhluk Sadar. **Bukan** konstitusi kedua. **Bukan** edisi kirim. **Disematkan** pada `SC-Corpus-2026.08.09`. Jika terjemahan ini dan sumber bahasa Inggris tampak berselisih, berkas bernomor [`core_02_definition_structure.md`](../../core_02.000_definition_structure.md) yang menang. Urutan baca dan metadata edisi tetap di [README.md](../../README.md). Metode dan glosarium: [translations/id/README.md](README.md).
>
> **Sebelumnya (lokal ini):** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)
>
> **Berikutnya (bahasa ini):** [core_03_definition_integrity.md](core_03_definition_integrity.md)
> **Alur baca:** §1 tujuan dan peran (O/M/A/C) → §2 integritas definisi → **§3 konsistensi di seluruh tumpukan definisi**.

</details>

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (non-operatif): tumpukan definisi dan di mana Bab Dua hidup</span></strong></summary>

> Bab **Dua sampai Lima** membentuk tumpukan definisi konstitusional; **[CJS](../../corpus_joint_structure.md)** membawa definisi operasional yang menerapkannya:
> - **Bab Dua (berkas ini)** — struktur definisi O/M/A/C dan keselarasan komponen: setiap definisi menautkan **Ontologis (O)** (apa itu), daftar **Pengukuran (M)** yang dijalin dengan kewajiban **Penilaian (A)** (cara harus diukur dan dinilai), dan **Kepatuhan (C)** (apa yang harus berlaku) ([§1 Tujuan dan Peran](core_02_definition_structure.md#1-tujuan-dan-peran); [§2 Persyaratan Integritas Definisi](core_02_definition_structure.md#2-persyaratan-integritas-definisi)).
> - **Bab Tiga** — integritas definisi, pengelakan, dan ketidakpatuhan ([Bab Tiga](core_03_definition_integrity.md#bab-tiga-integritas-definisi-pengelakan-dan-ketidakpatuhan)).
> - **Bab Empat** — beban pembuktian, ketelusuran definisi, observabilitas, verifikasi di bawah batas keamanan, dan aksesibilitas verifikasi ([Bab Empat — Beban Pembuktian, Ketelusuran, dan Verifikasi](../../core_04.000_burden_traceability_verification.md#chapter-four-burden-of-proof-traceability-and-verification)).
> - **Bab Lima** — kosa kata bersama untuk pengukuran, evaluasi, dan kepatuhan (definisi mandiri, berkelompok, dan paket di bagian 1–3 lintas lima berkas pita Tetrad dan berkas tujuan konstitusional: [Tujuan Berkembang](core_05_apex_flourishing_aim.md), [Pengawasan](../../core_05.050_band_oversight.md), [Partisipasi](../../core_05.055_band_participation.md), [Pertanggungjawaban](../../core_05.035_band_accountability.md), [Kesinambungan](../../core_05.040_band_continuity.md), [Integratif](../../core_05.045_band_integrative.md)); urutan baca dan peta di [Bagian A](core_05__definitions_home.md#kompas-dan-peta-definisi-bab-lima).
> - **CJS** — definisi operasional bagi istilah lintas-implementasi ([CJS-5.105](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) pustaka klaster operasional); terapkan rumah kanonik Bab Lima — jangan mendefinisikannya ulang. Taksonomi ranah dan protokol di **CS**, **CI**, dan **CF** mengikuti aturan yang sama.
>
> Navigasi tambahan:
> - **Aturan anti-relokasi:** alur kerja prosedural, mekanika penegakan, dan skema klasifikasi di luar cakupan definisional tidak boleh diserap ke dalam bab ini.

</details>

<br>

Bab Dua adalah pemilik konstitusional atas **struktur definisi dan keselarasan komponen**.

*Dalam bahasa sederhana: Bab Dua sampai Lima adalah tumpukan definisi konstitusional — dibangun (Dua), dijaga jujur (Tiga), diperiksa (Empat), dinamai (Lima). Bab Dua membangun setiap definisi dari bagian-bagian tertaut — apa suatu istilah (O), cara harus diukur dan dinilai (daftar pengukuran yang dijalin dengan penilaian, M/A), dan apa yang harus berlaku dalam praktik (C). Definisi operasional lintas-implementasi hidup di [CJS](../../corpus_joint_structure.md) ([CJS-5.105 — Istilah Operasional Lintas-Implementasi](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map)); mereka menerapkan istilah Bab Lima dan tidak mendefinisikannya ulang.*

<br>


<a id="1-purpose-and-role"></a>
### 1. Tujuan dan Peran
<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu: [Pembukaan §1 Model](core_00_preamble.md#the-model) — [Tetrad Konstitusional](core_00_preamble.md#constitutional-tetrad), [Dua Tujuan Konstitusional](core_00_preamble.md#two-constitutional-aims), dan penskalaan [taruhan material](core_00_preamble.md#material-stake) berlaku di seluruh bab lewat jejak rujukan setiap bagian; [Bab Satu §1 Tujuan dan Peran](core_01_a_values_principles.md#1-purpose-and-role) (*nilai dan batasan yang dilayani tumpukan definisi ini*).
- Hulu: [Pembukaan Bab Dua](#bab-dua-struktur-definisi-dan-persyaratan-komponen) — dekomposisi O/M/A/C dan persyaratan keselarasan internal.
- Kaki Tetrad: **pengawasan**, **pertanggungjawaban** (definisi harus dapat dinilai dan ditegakkan atas perilaku yang dapat diamati). Tujuan utama: **Berkembang** dan **Kesinambungan**. Penskalaan [taruhan material](core_00_preamble.md#material-stake) berlaku di seluruh bab.
- Hilir: [§1.2 Komponen Pengukuran](#12-measurement-components) dan [§1.3 Komponen Penilaian](#13-assessment-components) (*daftar Pengukuran (M) yang dijalin dengan kewajiban penilaian; bentuk entri O/M/A/C dalam bab ini*); [§2 Persyaratan Integritas Definisi](#2-persyaratan-integritas-definisi); [Bab Tiga, bagian 1 — Integritas Definisi dan Batasan Anti-Pengelakan](core_03_definition_integrity.md#1-integritas-definisi-dan-batasan-anti-pengelakan); [Bab Empat, bagian 1 — Penegakan Eksklusif dan Alokasi Beban](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation); [kompas dan peta definisi Bab Lima](core_05__definitions_home.md#kompas-dan-peta-definisi-bab-lima).
- Baca bersama: [Pembukaan — daftar pemilik konstitusional](core_00_preamble.md#4-prinsip-definisi-dan-hak) dan [Tumpukan wewenang dan hierarki internal](../../core_05.045_band_integrative.md#authority-stack-and-internal-hierarchy); [Batasan Konstitusional](../../core_05.045_band_integrative.md#constitutional-constraint) — penegakan, tata kelola, implementasi, pengukuran, audit, dan mekanika klasifikasi kemudian harus patuh; [CJS-5.105 §1 Kompas konstitusional dan peta klaster](../../corpus_joint_structure/cjs_05.105_cross_implementation_operational_terms.md#cjs-31-constitutional-compass-and-cluster-map) — definisi operasional menerapkan, dan TIDAK BOLEH mendefinisikan ulang, rumah kanonik Bab Lima.

</details>

<br>

*Dalam bahasa sederhana: bagian ini adalah uraian kerja Bab Dua. Ia pemilik lapisan pertama tumpukan definisi: setiap definisi konstitusional dibangun dari bagian-bagian tertaut — apa suatu istilah (O), cara harus diukur dan dinilai (daftar Pengukuran yang dijalin dengan evaluasi, M/A), dan apa yang harus berlaku dalam praktik (C) — dan bagian itu harus tetap selaras. Memenuhi satu sambil mengelak yang lain tidak dihitung. Operasi penegakan, tata kelola, dan pengukuran hidup di bab kemudian dan harus patuh pada apa yang ditetapkan bab ini.*

Setiap definisi konstitusional WAJIB dibangun dari bagian-bagian terkait, dengan tepat satu tugas untuk setiap bagian:
- **Ontologis (O)** — tentang apa istilah itu.
- **Pengukuran (M)** — ukuran mana yang berlaku pada setiap lapisan. Perutean pengukuran mengarahkan penilaian ke bukti yang tepat; perutean ini tidak menetapkan hasil lulus atau gagal.
- **Penilaian (A)** — cara istilah itu harus dinilai. Pada definisi daun Bab Lima, daftar **Pengukuran (M)** dijalin ke dalam komponen **Penilaian (A)**. Lihat [§1.3 Komponen Penilaian](#13-assessment-components).
- **Kepatuhan (C)** — apa yang harus benar dalam praktik.

Bagian itu harus tetap konsisten di dalam setiap definisi. Penegakan, tata kelola, implementasi, operasi pengukuran, audit, dan mekanika klasifikasi di luar cakupan definisional milik bab kemudian; mereka harus patuh pada [Batasan Konstitusional](../../core_05.045_band_integrative.md#constitutional-constraint) yang ditetapkan di sini.

Setiap definisi HARUS dipenuhi untuk keseluruhan sistem sebagaimana benar-benar beroperasi — termasuk sistem yang tersebar di antara sentient, mesin, dan lokasi. Bagian O, M, A, dan C HARUS lulus bersama-sama, pada lingkup evaluasi dan kondisi pengujian yang sama. Lulus pada satu bagian dengan mengecualikan bagian sistem, mempersempit hal yang diperhitungkan, atau melemahkan bagian lain tidaklah memadai.

<a id="11-ontological-components-o--what-it-is"></a>
<a id="11-ontological-components-o-what-it-is"></a>
#### 1.1 Komponen Ontologis (O) — Apa Itu

*Dalam bahasa sederhana: bagian O menjawab satu pertanyaan sederhana — **tentang apa istilah ini?** Ia menamai benda itu dan menarik tepinya. Ia tidak mengatakan cara mengukur atau menilai istilah itu, dan ia tidak mengatakan apa yang dihitung sebagai lulus atau gagal; itu datang kemudian.*

Bagian Ontologis (O) menggambarkan tentang apa istilah itu. Ia tidak boleh mengatakan cara mengukur atau menilai istilah itu, dan ia tidak boleh mengatakan apa yang dihitung sebagai lulus atau gagal — itu hidup di bagian Pengukuran (M), Penilaian (A), dan Kepatuhan (C). Ia juga harus cocok dengan cara sistem benar-benar bekerja: suatu nama, kategori resmi, yurisdiksi, atau tujuan yang dinyatakan tidak menyelesaikan apa yang dicakup suatu istilah ketika perilaku nyata atau efek nyata mengatakan lain.

Pada suatu definisi, bagian O ditulis sebagai daftar pendek ruas berlabel. Setiap ruas menjawab pertanyaan sederhana:

- **Dalam cakupan:** apa yang *memang* dicakup istilah itu. Ini mendaftar bagian nyata sistem, bagaimana mereka bekerja bersama, apa yang mereka andalkan, dan efek yang benar-benar penting bagi istilah ini.
- **Di luar cakupan:** apa yang *tidak* dicakup istilah itu. Namai konsep yang bersebelahan, rumah saudara, atau kasus biasa di luar perihal itu — bukan label kosong, pengganti kertas, atau pembingkaian tidak patuh lain. Itu milik C (**Kegagalan primer**).
- **Bergantung pada:** *(dipakai hanya ketika berlaku)* hal *lain* yang sudah didefinisikan yang di atasnya istilah ini dibangun — misalnya suatu batas, lantai minimum, atau target yang diasumsikannya sudah ada. Jika istilah itu hanya masuk akal setelah hal lain itu ada, ia dinamai di sini.

Beberapa hal dengan sengaja **tidak** masuk bagian O:

- apa yang *diumpankan* istilah itu, atau kelompok lebih besar tempat ia *berada* — itu milik rujukan silang definisi, bukan di sini;
- cara istilah itu diukur atau dinilai — itu milik M dan A;
- apa yang dihitung sebagai memenuhi atau mematahkan istilah itu — itu milik C, termasuk label atau dokumen administrasi yang mengklaim pemenuhan tanpa efek nyata.

Definisi daun Bab Lima harus membawa persyaratan O itu memakai bentuk komponen Ontologis yang dinyatakan dalam bagian ini.

<a id="12-measurement-components"></a>
<a id="12-measurement-components-m--how-it-must-be-measured"></a>
<a id="12-measurement-components-m-how-it-must-be-measured"></a>
#### 1.2 Komponen Pengukuran (M) — Cara Harus Diukur

*Dalam bahasa sederhana: bagian M menjawab satu pertanyaan sederhana — **apa yang harus kita lihat untuk menilai istilah ini?** Ia menamai ukuran yang berlaku. Ia tidak mengatakan apakah istilah itu lulus atau gagal; itu datang kemudian.*

Bagian Pengukuran (M) mengatakan ukuran mana yang berlaku pada suatu istilah pada setiap tingkatan. Ia menunjuk penilaian ke bukti yang tepat. Ia tidak boleh mengatakan apa yang dihitung sebagai lulus atau gagal — itu milik hanya bagian Kepatuhan (C).

Pada definisi daun Bab Lima, M dijalin ke dalam bagian Penilaian (A) di bawah tajuk yang menghadap pembaca **Cara mengukur dan menilai**. Setiap tingkatan menamai ukurannya dulu, lalu penilaian yang cocok pada baris langsung di bawahnya. Ruas bekerja seperti ini:

- **Ukuran primer:** hal utama yang harus dilihat lebih dulu — jejak bukti pertama yang harus diikuti penilai bagi istilah ini dalam konteks ini.
- **Ukuran sekunder:** *(dipakai ketika berlaku)* ukuran tambahan yang harus disertakan bersama yang primer — bukan tambahan opsional. Mereka memperluas pemeriksaan agar suatu masalah tidak dapat bersembunyi di balik irisan bukti yang sempit.
- **Ukuran tersier:** *(dipakai ketika berlaku)* pemeriksaan integritas atas ukuran itu sendiri — terutama di mana angka, label, laporan diri, atau kategori formal dapat menggantikan hasil nyata.

Tidak setiap definisi membutuhkan ketiga tingkatan. Beberapa istilah menyatakan hanya ukuran primer; yang lain menambah ukuran sekunder atau tersier ketika istilah itu membutuhkan pemeriksaan yang lebih luas atau lebih dalam.

Beberapa hal dengan sengaja **tidak** masuk bagian M:

- apa yang dihitung sebagai memenuhi atau mematahkan istilah itu — itu milik C;
- tentang apa istilah itu — itu milik O;
- kewajiban penilaian penuh sendirian — itu milik A (meskipun setiap ukuran dipasangkan dengan penilaiannya pada baris di bawahnya).

Definisi daun Bab Lima harus membawa persyaratan M itu memakai bentuk komponen Pengukuran yang dinyatakan dalam bagian ini.

<a id="13-assessment-components"></a>
<a id="13-assessment-components-a--how-it-must-be-assessed"></a>
<a id="13-assessment-components-a-how-it-must-be-assessed"></a>
#### 1.3 Komponen Penilaian (A) — Cara Harus Dinilai
<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu: Prinsip: [Pembukaan Bab Dua](#bab-dua-struktur-definisi-dan-persyaratan-komponen); [§1 Tujuan dan Peran](#1-tujuan-dan-peran) — peran komponen A di dalam dekomposisi O/M/A/C.
- Hilir: [Bab Tiga, bagian 1 — Integritas Definisi dan Batasan Anti-Pengelakan](core_03_definition_integrity.md#1-integritas-definisi-dan-batasan-anti-pengelakan); [Bab Empat, bagian 1 — Penegakan Eksklusif dan Alokasi Beban](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation) — jalur penegakan eksklusif bagi persyaratan evaluasi yang didefinisikan di Bab Dua dan Tiga; [Bab Empat, bagian 5 — Standar Bukti Kepatuhan](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard) — kecukupan bukti bagi penegakan itu.
- Baca bersama: [Definisi Independen Bab Lima](core_05__definitions_home.md#1-interdependent-definitions) — definisi yang berlaku yang mengatur cakupan dan kondisi penilaian; persyaratan penilaian berlaku secara konsisten dengan setiap definisi Bab Lima yang berlaku di dalam cakupan penerimaannya.

</details>

<br>

*Dalam bahasa sederhana: bagian A menjawab satu pertanyaan sederhana — **cara istilah ini harus dinilai?** Ia mengatakan apa yang harus dilihat penilai, di bawah kondisi apa, dan cara menangani ketidakpastian. Ia tidak mengatakan apakah istilah itu lulus atau gagal; itu datang kemudian.*

Bagian Penilaian (A) menyatakan bagaimana suatu definisi harus dinilai. Bagian ini tidak boleh menetapkan apa yang dianggap lulus atau gagal—hal itu hanya termasuk dalam Bagian Kepatuhan (C).

Dalam definisi istilah individual di Bab Lima, Pengukuran (M) dan Penilaian (A) muncul bersama dalam satu bagian berjudul **Cara mengukur dan menilai**.

Dalam bagian tersebut, setiap lapisan berupa pasangan: ukuran dicantumkan lebih dahulu, lalu penilaian atas ukuran itu berada tepat pada baris di bawahnya. Bidang penilaiannya adalah:

- **Penilaian primer:** cara menilai ukuran primer—apa yang harus dinilai evaluator terlebih dahulu dan apa yang benar-benar harus dicapai oleh pemeriksaan tersebut (substansi, bukan sekadar label atau dokumen).
- **Penilaian sekunder:** *(jika berlaku)* cara menilai ukuran sekunder—apa yang harus disertakan ketika ukuran primer tampak baik, tetapi bukti yang lebih luas tetap penting.
- **Penilaian tersier:** *(jika berlaku)* cara menilai ukuran tersier—memeriksa apakah proksi, metrik, atau kategori formal masih mencerminkan hasil nyata.

Lintas semua tingkatan, bagian A harus:

- mengatakan apa yang harus dinilai;
- mengatakan di bawah kondisi apa penilaian harus terjadi;
- mengatakan cara menangani ketidakpastian di mana itu penting.

Beberapa hal dengan sengaja **tidak** masuk bagian A:

- apa yang dihitung sebagai memenuhi atau mematahkan istilah itu — itu milik C;
- tentang apa istilah itu — itu milik O;
- ukuran mana yang berlaku pada setiap tingkatan sendirian — itu milik M (meskipun setiap ukuran dipasangkan dengan penilaiannya pada baris di bawahnya).

Definisi daun Bab Lima harus membawa persyaratan A itu memakai bentuk komponen Penilaian yang dinyatakan dalam bagian ini.

Saat aturan penilaian ini diuji, penilaian harus bertumpu pada bukti nyata yang memadai—bukan hanya klaim atau dokumen—dan aturan yang sama harus berlaku di mana pun istilah tersebut berlaku.

<a id="14-compliance-components-c--what-must-be-true-in-practice"></a>
<a id="14-compliance-components-c-what-must-be-true-in-practice"></a>
#### 1.4 Komponen Kepatuhan (C) — Apa yang Harus Benar dalam Praktik

*Dalam bahasa sederhana: bagian C menjawab satu pertanyaan sederhana — **apa yang benar-benar harus berlaku, dan kapan istilah ini telah dipatahkan?** Ia menyatakan kondisi dunia nyata yang harus dipenuhi dan kegagalan yang dihitung — berdasarkan apa yang dapat dilihat dalam perilaku dan efek, bukan berdasarkan apa yang diklaim sistem tentang dirinya sendiri.*

Bagian Kepatuhan (C) menyatakan kondisi dunia nyata yang harus berlaku agar suatu istilah dipenuhi. Ia harus bekerja dari perilaku dan efek yang dapat diamati — bukan dari klaim sistem sendiri, dokumen administrasi, atau maksud yang dinyatakan.

Dalam definisi istilah individual di Bab Lima, Bagian Kepatuhan (C) muncul di bawah judul **Apa yang harus terpenuhi**. Bidang-bidangnya bekerja sebagai berikut:

- **Kegagalan primer:** ketika istilah dilanggar pada lapisan primer—misalnya ketika ukuran utama hampa, tidak dapat ditelusuri, atau bertentangan dengan cara sistem benar-benar bekerja.
- **Kegagalan sekunder:** *(dipakai ketika berlaku)* ketika istilah itu dipatahkan pada tingkatan sekunder — misalnya ketika pemeriksaan primer tampak stabil tetapi sesuatu yang lebih luas masih mengalahkan istilah itu, seperti kerusakan pada sistem yang diandalkannya atau sistem terhubung yang berinteraksi dengannya.
- **Kegagalan tersier:** *(dipakai ketika berlaku)* ketika istilah itu dipatahkan pada tingkatan tersier — misalnya ketika suatu indikator pengganti atau metrik diperlakukan sebagai cukup sendirian, atau ketika divergensi yang sudah diketahui diabaikan atau dibiarkan tanpa koreksi.

Tidak setiap definisi mendaftar ketiga tingkatan kegagalan. Beberapa istilah menyatakan hanya kegagalan primer; yang lain menambah kegagalan sekunder atau tersier ketika istilah itu membutuhkan kondisi pelanggaran yang selaras-tingkatan.

Lintas semua tingkatan, bagian C harus:

- menyatakan hasil yang dapat diamati dan ditegakkan;
- menyatakan kapan definisi dipenuhi atau dilanggar;
- tetap terikat pada perilaku dan efek nyata, bukan pada label, kategori formal, atau tujuan yang dinyatakan semata.

Beberapa hal dengan sengaja **tidak** masuk bagian C:

- tentang apa istilah itu — itu milik O;
- ukuran mana yang berlaku atau cara penilaian harus berjalan — itu milik M dan A.

Definisi daun Bab Lima harus membawa persyaratan C itu memakai bentuk komponen Kepatuhan yang dinyatakan dalam bagian ini.

<a id="2-definition-integrity-requirement"></a>
### 2. Persyaratan Integritas Definisi
<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu: [§1 Tujuan dan Peran](#1-tujuan-dan-peran) — struktur komponen O/M/A/C dan aturan pemenuhan-bersama seluruh-sistem.
- Hilir: [§2.4 Aturan Tafsir di bawah Ambiguitas](#24-aturan-tafsir-di-bawah-ambiguitas); [§3 Konsistensi di Seluruh Tumpukan Definisi](#3-konsistensi-di-seluruh-tumpukan-definisi); [Bab Tiga, bagian 1 — Integritas Definisi dan Batasan Anti-Pengelakan](core_03_definition_integrity.md#1-integritas-definisi-dan-batasan-anti-pengelakan); [Bab Empat, bagian 1 — Penegakan Eksklusif dan Alokasi Beban](../../core_04.000_burden_traceability_verification.md#1-exclusive-enforcement-and-burden-allocation); [Bab Empat, bagian 5 — Standar Bukti Kepatuhan](../../core_04.000_burden_traceability_verification.md#5-compliance-evidence-standard).
- Baca bersama: [Definisi Terklaster Bab Lima (Ketekunan Keterdugaan)](../../core_05.050_band_oversight.md#foreseeability) — makna operatif bagi setiap «dapat diduga secara wajar» di Bab Dua sampai Empat.

</details>

<br>

*Dalam bahasa sederhana: membangun definisi dengan benar tidak cukup — ia harus tetap utuh ketika diterapkan. Definisi tidak dapat dipenuhi sepotong-sepotong, dilemahkan oleh tafsir, atau dipermainkan dengan memangkas cakupan — termasuk dengan mengoptimalkan suatu ukuran sementara hasil yang diwakilinya memburuk. Di mana bahasa mengizinkan lebih dari satu bacaan, pilih yang menjaga cakupan pelindung penuh.*

<a id="21-core-integrity-conditions"></a>
#### 2.1 Kondisi Inti Integritas
Setiap definisi harus tetap utuh bersama ketika diterapkan. Bagian-bagian tertaut yang dituntut [§1 Tujuan dan Peran](#1-tujuan-dan-peran) harus:
- tetap setuju satu sama lain
- semua dipenuhi bersama; memenuhi satu atau dua tidak cukup
- dipenuhi pada sistem yang sama dan di bawah kondisi yang sama — Anda tidak dapat meluluskan satu bagian pada irisan sempit dan bagian lain pada irisan berbeda

Gagal pada bagian mana pun berarti definisi tidak dipenuhi.

<a id="22-non-compliance-by-structural-or-applied-weakening"></a>
#### 2.2 Ketidakpatuhan karena Pelemahan Struktural atau Terapan
Suatu definisi tidak dipenuhi jika cara ia dibangun, dibaca, atau diterapkan membiarkan satu bagian dipenuhi sementara:
- merusak, mengelak, atau bertabrakan dengan bagian lain
- menghasilkan hasil yang tidak akan memenuhi makna penuh definisi, penilaian, dan persyaratan dunia nyata ketika seluruh sistem sedang berjalan
- mengizinkannya lulus hanya sebagian, hanya untuk kasus terpilih, atau hanya di bawah kondisi tertentu — kelulusan yang tidak akan bertahan di bawah kondisi yang benar-benar dituntut definisi

<a id="23-construction-constraints"></a>
#### 2.3 Batasan Penyusunan
Definisi harus ditulis sehingga:
- semua bagian (O, M, A, C) hanya dapat dipenuhi secara bersamaan dalam kondisi yang mencerminkan perilaku sistem yang sebenarnya dan hasil yang benar-benar dihasilkannya.
- tidak ada bagian yang dapat dipenuhi dengan menggeneralisasi, memecah-mecah, mempersempit cakupan, atau menggambarkannya dengan cara yang meninggalkan unsur sistem, interaksi, atau efek yang benar-benar penting
- tidak ada ukuran yang boleh menggantikan hasil yang seharusnya ditangkapnya; ukuran yang menyimpang dari hasil nyata yang diwakilinya (../../lihat [Divergensi Proksi](core_05_band_oversight.md#proxy-divergence)) tidak dapat memenuhi definisi, dan pilihan ukuran tidak boleh mempersempit hal yang harus dinilai atau dipenuhi dalam praktik.
- tidak ada asumsi yang tidak dinyatakan, ketergantungan tersembunyi, atau kondisi yang dihilangkan yang boleh mengubah atau melemahkan hal yang harus dinilai atau dipenuhi dalam praktik.

<a id="24-interpretation-rule-under-ambiguity"></a>
#### 2.4 Aturan Tafsir di bawah Ambiguitas
Ketika suatu definisi dapat dibaca dengan lebih dari satu cara yang wajar, pakai bacaan yang menjaga makna penuhnya. Bacaan itu mengatur bagaimana definisi diterapkan. Bacaan itu juga harus menjaga penilaian tetap ketat, dan harus menjaga persyaratan dunia nyata tetap utuh.

Suatu definisi tidak boleh dipakai untuk menilai atau memutuskan kepatuhan jika menerapkannya memaksa kontradiksi di dalam definisi, celah antara cakupan yang dinyatakannya dan apa yang sebenarnya harus dicakup, atau kelulusan pada satu bagian sementara bagian wajib lain dikelak.

Definisi yang rusak dengan sendirinya tidak patuh. Hal ini tetap berlaku sekalipun sistem tampak berfungsi baik dan belum terjadi masalah apa pun.

Jika satu bacaan wajar akan melemahkan pagar pengaman, mempersempit apa yang harus diperiksa, atau menurunkan hasil dunia nyata yang dituntut dibanding bacaan lain yang diizinkan rumusan dan struktur, bacaan yang lebih lemah itu tidak diizinkan.

<a id="3-consistency-across-the-definition-stack"></a>
### 3. Konsistensi di Seluruh Tumpukan Definisi
<details>
<summary><strong><span style="color: #2563eb;">Jejak rujukan</span></strong></summary>

- Hulu: Prinsip: [§2 Persyaratan Integritas Definisi](#2-persyaratan-integritas-definisi); [§1 Tujuan dan Peran](#1-tujuan-dan-peran).
- Hilir: [Bab Tiga, bagian 2 — Ketidakpatuhan dari Perilaku Sistem yang Dapat Diamati](core_03_definition_integrity.md#2-ketidakpatuhan-dari-perilaku-sistem-yang-dapat-diamati); [Bab Empat, bagian 2 — Persyaratan Ketelusuran Definisi](../../core_04.000_burden_traceability_verification.md#2-definition-traceability-requirement); bagian **4.1**, **3**, **5**, dan **6** Bab Empat di mana «dapat diduga secara wajar» muncul tanpa penunjuk sebaris ke Bab Lima.
- Baca bersama: [Definisi Terklaster Bab Lima (Ketekunan Keterdugaan)](../../core_05.050_band_oversight.md#foreseeability) — aturan yang mengatur setiap «dapat diduga secara wajar» di Bab Dua sampai Empat; makna operatif di [Dapat Diduga Secara Wajar](../../core_05.050_band_oversight.md#reasonably-foreseeable) (Bab Lima, bagian 3 — Klaster dependen (klaster Kebenaran dan Integritas Epistemik; Ketekunan Keterdugaan)).

</details>

<strong><span style="color: #2563eb;">Definisi:</span></strong> [Keterdugaan](../../core_05.050_band_oversight.md#foreseeability) · [O](../../core_05.050_band_oversight.md#foreseeability) · [M](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [A](../../core_05.050_band_oversight.md#foreseeability-diligence-a) · [C](../../core_05.050_band_oversight.md#foreseeability-diligence-c)

*Dalam bahasa sederhana: suatu definisi tidak hanya harus tetap utuh di atas kertas — ia harus tetap utuh lintas tumpukan definisi di dunia nyata. Bagiannya harus berjajar dengan cara yang sama lintas operasi normal, terdegradasi, dan adversarial, sepanjang waktu, lintas sistem yang terhubung, dalam setiap situasi yang secara wajar dapat Anda lihat datang, dan di bawah setiap bacaan adil atas kata-katanya.*

Di mana pun «dapat diduga secara wajar» muncul di **Bab Dua sampai Empat**, ia berarti tepat apa yang dikatakan definisi Keterdugaan di Bab Lima, bagian 3 — Klaster dependen (klaster Kebenaran dan Integritas Epistemik; Ketekunan Keterdugaan) — tidak lebih longgar. Setiap pemakaian harus menunjuk dengan jelas kembali ke definisi itu.

Bagian suatu definisi harus tetap konsisten lintas:
- rentang penuh kondisi di bawah mana sistem beroperasi — termasuk operasi normal, operasi terdegradasi, tekanan adversarial, perubahan sepanjang waktu, dan interaksi dengan sistem lain, di mana itu penting.
- setiap kondisi yang dapat diduga secara wajar, sebagaimana dinyatakan di Bab Lima, bagian 3 — Klaster dependen (klaster Kebenaran dan Integritas Epistemik; Ketekunan Keterdugaan) (Keterdugaan)
- setiap bacaan wajar yang diizinkan rumusan dan struktur definisi

---

**Berkas sebelumnya:** [core_01_c_stewardship_capacity_principles.md](core_01_c_stewardship_capacity_principles.md)

**Berkas berikutnya (bahasa ini):** [core_03_definition_integrity.md](core_03_definition_integrity.md)

**Sumber mengikat:** [core_02_definition_structure.md](../../core_02.000_definition_structure.md)

<!-- STAGING ADDITION — source: subcore_03.010_definition_structure.md#2-why-definitions-need-a-fixed-structure; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. AI-assisted draft; unreviewed. The remaining legacy material is unreconciled. -->

## TAMBAHAN DRAF — BAGIAN SUMBER TERKINI §2 (PENATAAN AKHIR MENUNGGU)

### 2. Mengapa Definisi Memerlukan Struktur yang Tetap

*Dalam istilah sederhana: kata yang dapat berarti apa pun yang nyaman tidak melindungi siapa pun. Berkas ini memastikan setiap istilah dalam Konstitusi dapat diperiksa berdasarkan apa yang benar-benar terjadi.*

Suatu aturan hanya sekuat kata-kata yang digunakannya. Jika istilah seperti *keselamatan* atau *perlakuan yang adil* menyebut suatu tujuan tetapi tidak mengatakan cara mengukurnya atau apa yang harus benar dalam praktik, siapa pun dapat mengaku telah memenuhinya. Berkas ini memberi setiap definisi empat bagian yang sama (apa arti istilah itu, cara mengukurnya, cara menilainya, dan apa yang harus berlaku) serta mewajibkan keempatnya terpenuhi sebagaimana sistem benar-benar beroperasi. Dengan demikian, seorang sentien dapat meminta pertanggungjawaban sistem berdasarkan kata-kata yang telah disanggupinya.

**Berlandaskan pada:**

- Preambule:
  - [Tetrad Konstitusional](../../../core_00.000_preamble.md#constitutional-tetrad): unsur-unsur yang dijalankan berkas ini:
    - [Akuntabilitas](../../../subcore_03.040_apex_accountability_leg.md#accountability): suatu keputusan dapat dimintai pertanggungjawaban atas setiap bagian dari ketentuan yang digunakannya;
    - [Pengawasan](../../../subcore_03.055_apex_oversight_leg.md#oversight): setiap istilah dapat diperiksa berdasarkan apa yang benar-benar terjadi;
  - [Dua Tujuan Konstitusional](../../../core_00.000_preamble.md#two-constitutional-aims): kedua tujuan yang dilayani berkas ini:
    - [Keberkembangan](../../../core_00.000_preamble.md#flourishing): istilah yang tidak dapat diubah artinya sesuka hati melindungi para sentien;
    - [Kesinambungan](../../../core_00.000_preamble.md#continuity): struktur tetap menjaga definisi tetap kokoh seiring berkembangnya teks;
- Prinsip-prinsip Bab Dua:
  - [§5 Kebenaran (Kendala Integritas Epistemik)](../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Prinsip Konstitusional Tanpa Jalan Pintas](../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
- Pasal-pasal Bab Empat:
  - [Pasal XIX](../../../core_04.020_rights_part_d.md#article-xix-audit-transparency-and-independent-verification) (*Audit, Transparansi, dan Verifikasi Independen*);
  - [Pasal XXVI-A](../../../core_04.030_rights_part_e.md#article-xxvi-a-proportional-comprehensibility-right) (*Hak atas Keterpahaman yang Proporsional*).
