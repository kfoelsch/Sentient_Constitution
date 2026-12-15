<!-- Current-source integration draft; AI-assisted, unreviewed, not ready for synchronization.
Source: subcore_03.010_definition_structure.md SHA-256: 82b22b97f8ea0c20b7be38249887a3ef2328c9f313fd7c13705f9028f918fc89
Historical input: project/translation_drafts/2026-12-15/group_b_extracted/id__subcore_03.010_definition_structure.md
Sections 1–4.1 carried forward pending comparison; §§4.2–4.4 and §5 prose updated. Navigation and trace require review.
-->

<!-- Extracted staging only; AI-assisted, unreviewed, not ready for synchronization.
Input: project/translation_drafts/2026-11-27/ch03_subcore_resync/id__subcore_03.010_definition_structure.md
Input SHA-256: b5ff88da5f1e5819b8b7a93c6ad352d6013e7310879efc530562f13ad5fe784a
Source: subcore_03.010_definition_structure.md; commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0
-->

<!-- Staging addition: translation of pinned Subcore 3-A §§1–5. Source: subcore_03.010_definition_structure.md#subcore-3-a-definition-structure-and-component-requirements; base commit da1576d8d; SHA-256 6e488274511782344a06015ecd65acff99333f3ff12ddaeaceb68118d117e2a0. Dibantu AI; parsial; belum terintegrasi; belum ditinjau; belum siap disinkronkan. Tujuan tautan dipertahankan persis dari sumber terpaku; perutean tautan akan ditangani saat integrasi tujuan. -->
<a id="subcore-3-a-definition-structure-and-component-requirements"></a>
# SUBCORE 3-A: STRUKTUR DEFINISI DAN PERSYARATAN KOMPONEN

<details>
<summary><strong><span style="color: #2563eb;">Penempatan korpus (non-operatif): struktur berkas dan aturan baca</span></strong></summary>

> Berkas ini **bagian dari Sentient Constitution**: berkas [subcore](../../../../subcore_03.080_band_integrative.md#subcore) yang melekat pada [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions), berkekuatan sama dengan bab itu, dan mengikat hanya bersama berkas bernomor `core_*` serta bagian subcore lainnya yang dibaca sebagai satu teks. Hingga 2026-11-20, berkas ini merupakan bab tersendiri. Isinya adalah **Subcore 3-A**: struktur definisi dan keselarasan komponen (O/M/A/C). **Subcore 3-B** — integritas definisi, pengelakan, dan ketidakpatuhan — ada di [`subcore_03.020_definition_integrity.md`](../../../../subcore_03.020_definition_integrity.md). Penomoran bab dan rujukan silang sesuai dengan teks terintegrasi. Urutan baca, pemisahan yang mengikat/mendukung, dan metadata edisi korpus dipelihara di [README.md](../../../../README.md).
>
> **Hulu:** [Chapter Three](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions), bab tempat berkas ini melekat.
> **Hilir:** [Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance); [Subcore 3-C](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification).

</details>

<details>
<summary><strong><span style="color: #2563eb;">Panduan pembaca (non-operatif): tumpukan definisi dan letak Subcore 3-A</span></strong></summary>

> **Chapter Three, termasuk subcore-nya,** membentuk tumpukan definisi konstitusional; **[CJS](../../../../corpus_joint_structure.md)** memuat definisi operasional yang menerapkannya:
> - **Subcore 3-A (berkas ini)** — struktur definisi O/M/A/C dan keselarasan komponen: setiap definisi menghubungkan **Ontologis (O)** (apa itu), daftar **Pengukuran (M)** yang terjalin dengan kewajiban **Penilaian (A)** (bagaimana harus diukur dan dinilai), serta **Kepatuhan (C)** (apa yang harus berlaku) ([§3 Komponen Definisi dan Pemenuhan Bersama](../../../../subcore_03.010_definition_structure.md#3-definition-components-and-joint-satisfaction); [§4 Persyaratan Integritas Definisi](../../../../subcore_03.010_definition_structure.md#4-definition-integrity-requirement)).
> - **Subcore 3-B** — integritas definisi, pengelakan, dan ketidakpatuhan ([Subcore 3-B](../../../../subcore_03.020_definition_integrity.md#subcore-3-b-definition-integrity-evasion-and-non-compliance)).
> - **Subcore 3-C** — beban pembuktian, keterlacakan definisi, keteramatan, verifikasi di bawah batas keamanan, dan aksesibilitas verifikasi ([Beban Pembuktian, Keterlacakan, dan Verifikasi](../../../../subcore_03.030_burden_traceability_verification.md#subcore-3-c-burden-of-proof-traceability-and-verification)).
> - **Bab Tiga dan Subcore 3-D sampai 3-O** — kosakata bersama untuk pengukuran, evaluasi, dan kepatuhan: satu berkas puncak untuk tiap tujuan dan kaki ([Subcore 3-D](../../../../subcore_03.040_apex_accountability_leg.md#subcore-3-d-accountability-tetrad-leg) sampai 3-I) dan satu berkas pita untuk tiap pita ([Subcore 3-K](../../../../subcore_03.070_band_accountability.md#subcore-3-k-accountability-definitions) sampai 3-J); urutan baca dan peta ada di [Chapter Three compass](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).
> - **CJS** — definisi operasional untuk istilah lintas implementasi ([CJS-3.105](../../../../corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-operational-cluster-library-odef), pustaka klaster operasional); terapkan rumah kanonis Chapter Three — jangan definisikan ulang. Taksonomi domain dan protokol dalam **CS**, **CI**, dan **CF** mengikuti aturan yang sama.
>
> Navigasi tambahan:
> - **Aturan anti-relokasi:** alur kerja prosedural, mekanika penegakan, dan skema klasifikasi di luar lingkup definisi tidak boleh diserap ke bab ini.

</details>

<br>

Subcore 3-A adalah pemilik konstitusional **struktur definisi dan keselarasan komponen**.

<a id="1-purpose-role-and-scope"></a>
### 1. Tujuan, Peran, dan Lingkup
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - [Preamble §1 The Model](../../../../core_00.000_preamble.md#the-model);
  - [Chapter Two §1 Purpose, Role, and Scope](../../../../core_02.000_values_principles.md#1-purpose-role-and-scope) (2.000 §1) (*values and constraints this definition stack serves*);
  - [Chapter Two §14.2 Definitional Layer and Required Disciplines](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines) (2.030 §14.2) (*Chapter Three and its subcore govern the meaning, evaluation, and satisfaction conditions of every term*).
- Tetrad leg(s): **oversight**, **accountability** (definitions must be assessable and enforceable on observable behavior). Primary aim(s): **Flourishing** and **Continuity**. [material stake](../../../../core_00.000_preamble.md#material-stake) scaling applies chapter-wide.
- Downstream:
  - within this Subcore:
    - [§3.2 Measurement Components](#32-measurement-components-m--how-it-must-be-measured) and
    - [§3.3 Assessment Components](#33-assessment-components-a--how-it-must-be-assessed) (*Measurement (M) register interwoven with the assessment duty; O/M/A/C entry shape used by Chapter Three's definitions*);
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement);
  - in the rest of the definition stack:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Chapter Three Compass and Definition Map](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map) (3.000).
- Read with:
  - [Chapter One — constitutional owner register](../../../../core_01.000_constitutional_map.md#6-principles-definitions-and-rights) and
  - [Authority Stack and Internal Hierarchy](../../../../subcore_03.080_band_integrative.md#authority-stack-and-internal-hierarchy);
  - [Constitutional Constraint](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) — later enforcement, governance, implementation, measurement, audit, and classification mechanics must comply.

</details>

**Tujuan:** Subcore 3-A menetapkan cara setiap definisi konstitusional dibangun. Definisi harus menyatakan apa istilah itu (O), bagaimana diukur (M) dan dinilai (A), serta apa yang harus berlaku dalam praktik (C). Keempat bagian harus selaras dan terpenuhi bagi seluruh sistem sebagaimana benar-benar berjalan.

**Peran:** Subcore 3-A adalah lapisan pertama tumpukan definisi. Mekanisme penegakan, tata kelola, implementasi, pengukuran, audit, dan klasifikasi selanjutnya wajib mematuhi [Batasan Konstitusional](../../../../subcore_03.080_band_integrative.md#constitutional-constraint). Bab Dua menyatakan nilai dan batasan; Subcore 3-B menjelaskan kegagalan memenuhi definisi; Subcore 3-C menetapkan siapa yang harus membuktikan kepatuhan dan bagaimana. [Bab Tiga](../../../../core_03.000_definitions_home.md#chapter-three-foundational-definitions) merangkum definisi lengkap dalam Subcore 3-D sampai 3-O, satu berkas puncak untuk setiap tujuan dan kaki serta satu berkas pita untuk setiap pita, sebagaimana tercantum dalam [kompas Bab Tiga](../../../../core_03.000_definitions_home.md#6-compass-and-definition-map).

**Cakupan:** Subcore ini mencakup empat jenis komponen, tugas masing-masing dan pemenuhan bersama (bagian 3, termasuk 3.1–3.4), persyaratan integritas definisi (bagian 4), dan konsistensi tumpukan definisi (bagian 5). Penentuan kegagalan definisi berlaku berada di Subcore 3-B; beban pembuktian, keterlacakan, dan verifikasi di Subcore 3-C; definisi kanonis di Bab Tiga.

### 2. Mengapa Definisi Memerlukan Struktur Tetap

*Dalam istilah sederhana: kata yang dapat berarti apa pun yang nyaman tidak melindungi siapa pun. Berkas ini memastikan setiap istilah dalam Constitution dapat diperiksa berdasarkan apa yang benar-benar terjadi.*

Aturan hanya sekuat kata-kata yang digunakannya. Jika istilah seperti *keselamatan* atau *perlakuan adil* menyebut tujuan tetapi tidak menjelaskan cara mengukurnya atau apa yang harus benar dalam praktik, siapa pun dapat mengaku telah memenuhinya. Berkas ini memberi setiap definisi empat bagian yang sama (apa istilah itu, bagaimana mengukurnya, bagaimana menilainya, dan apa yang harus berlaku) serta mewajibkan keempatnya terpenuhi untuk sistem sebagaimana sistem itu benar-benar berjalan. Dengan demikian, seorang sentien dapat meminta pertanggungjawaban sistem atas kata-kata yang telah disanggupinya.

**Berlandaskan pada:**

- Preamble:
  - [Tetrad Konstitusional](../../../../core_00.000_preamble.md#constitutional-tetrad): kaki-kaki yang dijalankan berkas ini:
    - [Accountability](../../../../subcore_03.040_apex_accountability_leg.md#accountability): keputusan dapat dimintai pertanggungjawaban atas setiap bagian ketentuan yang digunakannya;
    - [Oversight](../../../../subcore_03.055_apex_oversight_leg.md#oversight): setiap istilah dapat diperiksa berdasarkan apa yang benar-benar terjadi;
  - [Dua Tujuan Konstitusional](../../../../core_00.000_preamble.md#two-constitutional-aims): kedua tujuan yang dilayani berkas ini:
    - [Flourishing](../../../../core_00.000_preamble.md#flourishing): istilah yang tidak dapat diartikan sesuka hati melindungi para sentien;
    - [Continuity](../../../../core_00.000_preamble.md#continuity): struktur tetap menjaga definisi tetap kokoh seiring teks berkembang;
- Prinsip Chapter Two:
  - [§5 Kebenaran (Batasan Integritas Epistemik)](../../../../core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint);
  - [§14.1 Prinsip Konstitusional Tanpa Jalan Pintas](../../../../core_02.030_constitutional_interpretation.md#141-constitutional-no-bypass-principle);
  - [§14.2 Lapisan Definisi dan Disiplin yang Diwajibkan](../../../../core_02.030_constitutional_interpretation.md#142-definitional-layer-and-required-disciplines);
- Pasal Chapter Four:
  - [Article XVIII](../../../../core_04.030_rights_part_d.md#article-xviii-audit-transparency-and-independent-verification) (*Audit, Transparansi, dan Verifikasi Independen*);
  - [Article XX-A](../../../../core_04.030_rights_part_d.md#article-xx-a-proportional-comprehensibility-right) (*Hak atas Keterpahaman Proporsional*).

<a id="3-definition-components-and-joint-satisfaction"></a>
### 3. Komponen Definisi dan Pemenuhan Bersama

*Dalam istilah sederhana: setiap definisi konstitusional dibangun dari bagian-bagian yang saling terkait — apa istilah itu (O), bagaimana harus diukur dan dinilai (daftar Pengukuran yang terjalin dengan penilaian, M/A), dan apa yang harus berlaku dalam praktik (C) — dan bagian-bagian itu harus tetap selaras. Memenuhi satu bagian sambil menghindari yang lain tidaklah cukup. Operasi penegakan, tata kelola, dan pengukuran berada di bab selanjutnya dan harus patuh pada ketentuan yang ditetapkan bab ini.*

Setiap definisi konstitusional WAJIB dibangun dari bagian-bagian yang saling terkait, masing-masing dengan tepat satu tugas:
- **Ontologis (O)** — hal yang dibahas oleh istilah.
- **Pengukuran (M)** — ukuran yang berlaku pada tiap lapisan. Pengarahan pengukuran menunjukkan bukti yang tepat untuk penilaian; pengarahan itu tidak menetapkan hasil lulus/gagal.
- **Penilaian (A)** — cara istilah harus dinilai. Dalam setiap entri definisi pada Subcore 3-D hingga 3-O, daftar **Pengukuran (M)** terjalin dalam komponen **Penilaian (A)**. Lihat [§3.3 Komponen Penilaian](#33-assessment-components-a--how-it-must-be-assessed).
- **Kepatuhan (C)** — hal yang harus benar dalam praktik.

Bagian-bagian tersebut WAJIB tetap selaras dalam setiap definisi. Penegakan, tata kelola, implementasi, operasi pengukuran, audit, dan mekanika klasifikasi di luar lingkup definisi termasuk dalam bab selanjutnya; semuanya WAJIB patuh pada [Batasan Konstitusional](../../../../subcore_03.080_band_integrative.md#constitutional-constraint) yang ditetapkan di sini.

Setiap definisi yang berlaku WAJIB terpenuhi bagi seluruh sistem sebagaimana sistem itu benar-benar berjalan — termasuk sistem yang tersebar di antara para sentien, mesin, dan lokasi. Bagian O, M, A, dan C WAJIB semuanya lulus bersama-sama, pada lingkup evaluasi dan kondisi pengujian yang sama. Meluluskan satu bagian dengan mengecualikan sebagian sistem, mempersempit hal yang dihitung, atau melemahkan bagian lain tidaklah cukup.

<a id="31-ontological-components-o--what-it-is"></a>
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

Setiap entri definisi dalam Subcore 3-D sampai 3-O wajib memuat persyaratan O dengan bentuk komponen Ontologis yang dinyatakan dalam bagian ini.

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

Setiap entri definisi dalam Subcore 3-D sampai 3-O wajib memuat persyaratan M dengan bentuk komponen Pengukuran yang dinyatakan dalam bagian ini.

<a id="33-assessment-components-a--how-it-must-be-assessed"></a>

#### 3.3 Komponen Penilaian (A) — Cara Menilainya
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [Subcore 3-A opening](#subcore-3-a-definition-structure-and-component-requirements)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — A component role within O/M/A/C decomposition.
- Downstream: [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B); [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C) — exclusive enforcement pathway for evaluation requirements defined in Subcores 3-A and 3-B; [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C) — evidence sufficiency for that enforcement.
- Read with: [Chapter Three §3 Independent Definitions](../../../../core_03.000_definitions_home.md#3-independent-definitions) (3.000) — applicable definitions that govern assessment scope and conditions; assessment requirements apply consistently with every applicable Chapter Three definition within its admission scope.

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

Setiap entri definisi dalam Subcore 3-D sampai 3-O wajib memuat persyaratan A dengan bentuk komponen Penilaian yang dinyatakan dalam bagian ini.

Ketika aturan penilaian ini diuji, putusan harus berlandaskan bukti nyata yang cukup — bukan hanya klaim atau dokumen — dan aturan yang sama harus berlaku di mana pun istilah itu berlaku.

<a id="34-compliance-components-c--what-must-be-true-in-practice"></a>
#### 3.4 Komponen Kepatuhan (C) — Hal yang Harus Benar dalam Praktik

*Dalam istilah sederhana: bagian C menjawab satu pertanyaan — **apa yang benar-benar harus berlaku, dan kapan istilah ini dilanggar?** Bagian ini menyatakan kondisi dunia nyata yang wajib dipenuhi dan kegagalan yang dihitung — berdasarkan perilaku dan dampak yang dapat dilihat, bukan klaim sistem tentang dirinya sendiri.*

Bagian Kepatuhan (C) menyatakan kondisi dunia nyata yang harus berlaku agar suatu istilah terpenuhi. Bagian ini harus bertumpu pada perilaku dan dampak yang dapat diamati — bukan klaim, dokumen, atau niat yang dinyatakan sistem itu sendiri.

Dalam definisi istilah individual di Chapter Three, bagian Kepatuhan (C) muncul di bawah judul **Hal yang harus berlaku**. Bidangnya berfungsi sebagai berikut:

- **Kegagalan utama:** saat istilah dilanggar pada lapisan utama — misalnya ukuran utama kosong, tidak dapat dilacak, atau bertentangan dengan cara kerja sistem yang sesungguhnya.
- **Kegagalan sekunder:** *(jika berlaku)* saat istilah dilanggar pada lapisan sekunder — misalnya pemeriksaan utama tampak stabil tetapi hal yang lebih luas tetap menggagalkan istilah, seperti kerusakan sistem yang menjadi sandaran atau sistem terkait yang berinteraksi dengannya.
- **Kegagalan tersier:** *(jika berlaku)* saat istilah dilanggar pada lapisan tersier — misalnya proksi atau metrik dianggap cukup dengan sendirinya, atau penyimpangan yang diketahui diabaikan atau tidak diperbaiki.

Tidak setiap definisi mencantumkan ketiga lapisan kegagalan. Sebagian istilah hanya menyatakan kegagalan utama; lainnya menambahkan kegagalan sekunder atau tersier jika istilah memerlukan kondisi pelanggaran yang selaras dengan lapisannya.

Lapisan kegagalan tidak harus berpadanan satu banding satu dengan lapisan ukuran. Definisi dapat menyatakan kegagalan sekunder atau tersier tanpa menetapkan ukuran pada lapisan itu. Kegagalan tersebut dinilai menurut ukuran yang dinyatakan definisi, dan ketiadaan lapisan ukuran tidak pernah mempersempit cakupan kegagalan.

Di semua lapisan, bagian C wajib:

- menyatakan hasil yang dapat diamati dan ditegakkan;
- menyatakan kapan definisi terpenuhi atau dilanggar;
- tetap terikat pada perilaku dan dampak nyata, bukan hanya label, kategori formal, atau tujuan yang dinyatakan.

Beberapa hal memang **tidak** dimasukkan ke bagian C:

- hal yang dibahas oleh istilah — itu termasuk dalam O;
- ukuran yang berlaku atau cara penilaian harus berlangsung — itu termasuk dalam M dan A.

Setiap entri definisi dalam Subcore 3-D sampai 3-O wajib memuat persyaratan C dengan bentuk komponen Kepatuhan yang dinyatakan dalam bagian ini.

<a id="4-definition-integrity-requirement"></a>
### 4. Persyaratan Integritas Definisi
<!-- English source navigation; localization pending. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream: [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction) — O/M/A/C component structure and whole-system joint-satisfaction rule.
- Downstream:
  - within this Subcore:
    - [§4.4 Interpretation Rule under Ambiguity](#44-interpretation-rule-under-ambiguity);
    - [§5 Consistency across the Definition Stack](#5-consistency-across-the-definition-stack);
  - in Subcores 3-B and 3-C:
    - [Subcore 3-B, section 3 — Definition Integrity and Anti-Evasion Constraints](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) (S3-B);
    - [Subcore 3-C, section 3 — Exclusive Enforcement and Burden Allocation](../../../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (S3-C);
    - [Subcore 3-C, section 7 — Compliance Evidence Standard](../../../../subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C).
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — operative meaning for every “reasonably foreseeable” in Subcores 3-A to 3-C.

</details>

<br>

*Dalam istilah sederhana: membangun definisi dengan benar saja tidak cukup — definisi harus tetap utuh saat diterapkan. Definisi tidak boleh dipenuhi sepotong-sepotong, dilemahkan lewat penafsiran, atau dimanipulasi dengan memangkas lingkup — termasuk dengan mengoptimalkan ukuran ketika hasil yang diwakilinya memburuk. Jika bahasa memungkinkan lebih dari satu pembacaan, pilih pembacaan yang mempertahankan seluruh cakupan perlindungan.*

<a id="41-core-integrity-conditions"></a>
#### 4.1 Kondisi Inti Integritas
Setiap definisi harus tetap utuh saat diterapkan. Bagian-bagian yang saling terkait sebagaimana diwajibkan [§3 Komponen Definisi dan Pemenuhan Bersama](#3-definition-components-and-joint-satisfaction) harus:
- tetap selaras satu sama lain;
- semuanya terpenuhi bersama; memenuhi satu atau dua bagian saja tidak cukup;
- terpenuhi pada sistem dan kondisi yang sama — satu bagian tidak dapat diluluskan pada irisan sempit dan bagian lain pada irisan yang berbeda.

Kegagalan pada bagian mana pun berarti definisi tidak terpenuhi.

<a id="42-non-compliance-by-structural-or-applied-weakening"></a>
<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 Pelemahan Menggugurkan Definisi

Bagian ini mengatur bagaimana definisi dibangun dan dibaca. Apakah suatu sistem dalam praktik gagal memenuhi definisi, dan pola pengelakan mana yang diperhitungkan, ditetapkan oleh [Subcore 3-B §3 Integritas Definisi dan Batasan Antipengelakan](../../../../subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) dan [§4 Ketidakpatuhan dari Perilaku Sistem yang Teramati](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior).

Definisi tidak terpenuhi jika cara definisi itu dibangun, dibaca, atau diterapkan memungkinkan satu bagian terpenuhi sambil:
- melemahkan, menghindari, atau bertentangan dengan bagian lain
- menghasilkan hasil yang tidak memenuhi makna penuh, persyaratan penilaian, dan persyaratan dunia nyata dari definisi ketika seluruh sistem berjalan
- membiarkannya lolos hanya sebagian, hanya untuk kasus terpilih, atau hanya dalam kondisi tertentu — kelulusan yang tidak akan bertahan dalam kondisi yang sebenarnya diwajibkan definisi

<a id="43-construction-constraints"></a>
#### 4.3 Batasan Penyusunan
Definisi harus ditulis agar:
- semua bagian (O, M, A, C) hanya dapat dipenuhi bersama dalam kondisi yang mencerminkan perilaku dan hasil sistem yang sebenarnya;
- tidak ada bagian yang dapat dipenuhi dengan menggeneralisasi, memecah-mecah, mempersempit lingkup evaluasi, atau mendeskripsikan sesuatu dengan menghilangkan unsur, interaksi, atau dampak sistem yang benar-benar penting;
- Tidak ada ukuran yang menggantikan hasil yang hendak ditangkapnya:
  - ukuran yang menyimpang dari hasil nyata yang diwakilinya (lihat [Penyimpangan Proksi](../../../../subcore_03.085_band_oversight.md#proxy-divergence)) tidak dapat memenuhi definisi
  - pilihan ukuran tidak boleh mempersempit apa yang harus dinilai atau dipenuhi dalam praktik
- tidak ada asumsi yang tak dinyatakan, ketergantungan tersembunyi, atau kondisi yang dihilangkan yang mengubah atau melemahkan hal yang harus dinilai atau berlaku dalam praktik.


<a id="44-interpretation-rule-under-ambiguity"></a>
#### 4.4 Aturan Penafsiran dalam Ambiguitas
Jika definisi dapat dibaca secara masuk akal dengan lebih dari satu cara, gunakan pembacaan yang mempertahankan maknanya secara utuh, sebagaimana diwajibkan [Bab Dua §14.3](../../../../core_02.030_constitutional_interpretation.md#143-ambiguity-resolution): pembacaan dengan [Dampak Perlindungan Terpenuh](../../../../subcore_03.080_band_integrative.md#fullest-protective-effect), bukan yang dicapai melalui [Kekakuan Abstrak](../../../../subcore_03.080_band_integrative.md#abstract-strictness). Pembacaan itu mengatur penerapan definisi, menjaga ketelitian penilaian, dan mempertahankan persyaratan dunia nyata.
Definisi rusak jika penerapannya menimbulkan salah satu masalah berikut:
- definisi bertentangan dengan dirinya sendiri;
- cakupan yang dinyatakan kurang dari yang sebenarnya perlu dicakup; atau
- sistem lolos satu bagian sementara bagian wajib lainnya dilewati.
Definisi yang rusak dengan sendirinya tidak patuh pada Subcore ini, sekalipun sistem tampak berjalan baik dan belum terjadi masalah.
Definisi yang rusak tidak pernah mendukung temuan kepatuhan. Cacat definisi tidak membenarkan penghindaran atau penundaan penilaian. Sampai definisi diperbaiki di rumah kanoniknya, nilai sistem menurut pembacaan dengan Dampak Perlindungan Terpenuh yang diizinkan oleh rumusan dan tujuannya, bersama semua definisi lain yang berlaku.
Jika satu pembacaan yang wajar melemahkan perlindungan, mempersempit pemeriksaan, atau menurunkan hasil nyata yang diwajibkan dibanding pembacaan lain yang diizinkan rumusan dan struktur, pembacaan yang lebih lemah itu tidak diperbolehkan.

<a id="5-consistency-across-the-definition-stack"></a>
### 5. Konsistensi di Seluruh Tumpukan Definisi
<!-- Trace and definition links use English labels pending localization. -->
<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- Upstream:
  - Principles:
    - [§4 Definition Integrity Requirement](#4-definition-integrity-requirement)
    - [§3 Definition Components and Joint Satisfaction](#3-definition-components-and-joint-satisfaction).
- Downstream: [Subcore 3-B, section 4 — Non-Compliance from Observable System Behavior](../../../../subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior) (S3-B); [Subcore 3-C, section 4 — Definition Traceability Requirement](../../../../subcore_03.030_burden_traceability_verification.md#4-definition-traceability-requirement) (S3-C); Subcore 3-C sections **4**, **3**, **5**, and **6** where “reasonably foreseeable” appears without an inline Chapter Three pointer.
- Read with: [Subcore 3-N — Foreseeability and Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) (S3-N) — the rule for every “reasonably foreseeable” in Subcores 3-A to 3-C. The term itself is defined at [Reasonably Foreseeable](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable) in Subcore 3-N.

</details>


<strong><span style="color: #2563eb;">Definisi:</span></strong> [Foreseeability](../../../../subcore_03.085_band_oversight.md#foreseeability) · [O](../../../../subcore_03.085_band_oversight.md#foreseeability) · [M](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [A](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-a) · [C](../../../../subcore_03.085_band_oversight.md#foreseeability-diligence-c)

*Dalam istilah sederhana: definisi harus tetap utuh di seluruh tumpukan definisi dalam dunia nyata. Bagian-bagiannya harus tetap selaras dalam operasi normal, terdegradasi, dan di bawah tekanan adversarial, sepanjang waktu, dalam interaksi dengan sistem lain, pada setiap situasi yang dapat diperkirakan secara wajar, dan menurut setiap pembacaan wajar atas kata-katanya.*

Di mana pun “dapat diperkirakan secara wajar” muncul dalam Subcore 3-A sampai 3-C, artinya tepat seperti definisi [Dapat Diperkirakan dan Dapat Diperkirakan Secara Wajar](../../../../subcore_03.085_band_oversight.md#foreseeability-and-reasonably-foreseeable) dalam Subcore 3-N (bagian dari Def.O2 Kebenaran dan Integritas Epistemik), tanpa pelonggaran. Setiap penggunaan harus menunjuk jelas ke definisi itu.
Bagian-bagian definisi harus tetap konsisten di seluruh:
- rentang kondisi operasi sistem, termasuk operasi normal, terdegradasi, tekanan adversarial, perubahan dari waktu ke waktu, dan interaksi dengan sistem lain, jika relevan;
- setiap kondisi yang [dapat diperkirakan secara wajar](../../../../subcore_03.085_band_oversight.md#reasonably-foreseeable);
- setiap pembacaan wajar yang diizinkan oleh rumusan dan struktur definisi.

---

**Previous file:** [core_03.000_definitions_home.md](../../../../core_03.000_definitions_home.md)

**Next file:** [subcore_03.020_definition_integrity.md](../../../../subcore_03.020_definition_integrity.md)
