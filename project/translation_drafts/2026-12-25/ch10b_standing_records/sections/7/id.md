<!-- locale: id -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. Penguasaan Catatan dan Otoritas Pembukaan

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu:
  - **Prinsip:**
    - [Bab Enam §3 *Ketentuan Konstitusional Empat Posisi*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*ketentuan prinsip yang diterapkan bagian ini pada Catatan Status dan tidak boleh dipersempit di sini*);
    - [Bab Dua §19.3 *Deteksi dan Peninjauan Majemuk*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **Berkas ini:**
    - [§4.2](#42-silence-is-the-default) (*pemicu terverifikasi; pemberitahuan kepada subjek*);
    - [§6.1](#61-minimum-record-contents) (*isi minimum*);
    - [§6.4](#64-versioning) (*versi*);
    - [§4.7](#47-forum-boundary) (*forum dapat membuka, memperbarui, mengoreksi, atau mengesampingkan*);
  - **Definisi dan bukti:**
    - [Subkor 3-A sampai 3-C](subcore_03.010_definition_structure.md) (*catatan, verifikasi, dan keterlacakan*);
    - [Pelestarian Bukti](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*rantai penguasaan bukti*).
- Pilar Tetrad: **pertanggungjawaban** (pelaku bernama bertanggung jawab atas setiap entri); **pengawasan** (tidak ada pihak yang memverifikasi klaimnya sendiri). Tujuan utama: **Berkembang** dan **Kesinambungan**.
- Baca bersama:
  - **Piagam Sistem dan Lembaga:**
    - [*Piagam Sistem*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) dan
    - [*Piagam Lembaga*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*dokumen cakupan terbitan yang peta perannya menyebut otoritas pembuka dan kustodian bagi cakupan berpiagam*);
    - [Bab Lima §6 *Peta Peran Piagam dan Penguasaan Catatan Status*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*Isi Piagam Sistem dan Lembaga, Peninjauan, dan Templat Pembentukan*) — kolom penguasaan Catatan Status;
  - **Posisi dan peta peran:**
    - [Subkor 6-A — **Subkor 6-A §3** *Penempatan Posisi dan Pemisahan Fungsional*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*penempatan wajib pada peta peran piagam; pemisahan tugas*);
    - **CI-6.205 §2** (*Pemisahan Fungsional dan Penempatan Posisi Kelembagaan*);
    - **CI-6.205 §3** (*rantai wewenang dan kendali pendelegasian*);
    - [Subkor 6-A §7 Katalog Posisi — Pola Peran Proses dan Batas Operasional](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — empat posisi catatan sebagai jenis 1–4, dengan aturan posisi yang salah;
  - **Investigasi dan cadangan:**
    - [Subkor 6-A §9 Larangan Investigasi Sendiri](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) dan
    - **CF-15.435 §9** (*Catatan, Rujukan, dan Jalur Cadangan*) untuk serah terima temuan terverifikasi;
    - [Subkor 15-A — §6 Batas Penetapan Utama](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*cadangan untuk mencegah penghakiman sendiri*);
  - **Penatalayanan:**
    - [CS-19.305 §10 Tindakan Teratribusi yang Dapat Diperiksa](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*siapa mengizinkan; log bukan Catatan Status*);
    - [Bab Dua §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*hentikan, tolak, dokumentasikan, eskalasi*).
- Hilir: [§8](#8-handling-a-standing-record) (*tugas pemegang setelah penguasaan ditetapkan*); [Subkor 10-D §3 Pertanyaan 2 hanya mengukur Catatan Status yang dimasukkan menurut bagian ini dan §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subkor 10-F Integrasi Status](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*dampak Pertanyaan 3 terlacak ke catatan teratribusi*).

</details>

<br>

*Sederhananya: bagian ini menerapkan aturan empat posisi dalam [Bab Enam §3 Ketentuan Konstitusional Empat Posisi](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) pada Catatan Status. Meminta perubahan, memverifikasi fakta, menulis dan menyimpan catatan, serta mendengar gugatan adalah tugas terpisah. Kantor yang memverifikasi tidak memasukkan catatan atau mendengar gugatannya ([§7.1 Pemisahan Tugas](#71-separation-of-duties)). Piagam Sistem atau Lembaga menyebut pemegang tiap posisi melalui Peta Peran Piagam dalam [Bab Lima §6 Peta Peran Piagam dan Penguasaan Catatan Status](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody). Bagian ini mengatur pengecualian pihak ([§7.4 Larangan Penguasaan Sendiri](#74-no-self-custody)), perbedaan catatan operator dan pemangku kepentingan ([§7.5 Dua Jenis Catatan Status menurut Subjek](#75-two-kinds-of-standing-record-by-subject)), kustodian berkonflik pada satu catatan ([§7.6 Kustodian Berkonflik pada Satu Catatan Status](#76-conflicted-custodian-on-a-single-standing-record)), posisi tanpa nama ([§7.7 Bila Piagam Sistem atau Lembaga Tidak Menamai Posisi](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)), ketiadaan piagam yang berlaku ([§7.8 Cadangan Bila Tidak Ada Piagam Sistem atau Lembaga yang Menjangkau Catatan](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)), skala kerja informal dan kecil ([§7.9 Catatan Informal dan Bercakupan Kecil](#79-informal-and-small-scope-records)), serta syarat pemegang posisi ([§7.10 Siapa yang Boleh Memegang Posisi Catatan Status](#710-who-may-hold-a-standing-record-seat)). Selanjutnya [§8 Penanganan Catatan Status](#8-handling-a-standing-record) menjelaskan penanganan setelah penguasaan ditetapkan.*

