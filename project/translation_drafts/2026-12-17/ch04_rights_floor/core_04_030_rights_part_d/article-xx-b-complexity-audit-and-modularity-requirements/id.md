<!-- locale: id -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Pasal XX-B: Audit Kompleksitas dan Persyaratan Modularitas
<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: Prinsip: Bab Dua
  - [§4 Keselamatan](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Evaluasi Sertifikasi Seluruh Sistem](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) melalui
  - [Subcore 8-B §6 Evaluasi Lantai Hak dan Ranah](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), dan
  - [Bab Dua §17.5 Arsitektur Modular dan Disiplin Ketergantungan](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), serta
  - [Bab Dua §20 Penerapan Terpadu](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">Definisi (O · M · A · C)</span></strong></summary>

- [Auditabilitas](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Ketergantungan](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [Integritas Batas Sistem](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)
</details>

<strong><span style="color: #2563eb;">Implementasi:</span></strong> [Pemahaman dan Pengelolaan Kompleksitas](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*Dalam istilah sederhana: kompleksitas tidak boleh digunakan—secara teknis, organisasional, kontraktual, atau prosedural—sebagai penghalang audit, keberatan, atau koreksi.*

Pasal ini menetapkan standar minimum untuk audit kompleksitas, modularitas, larangan pelapisan, dan keselarasan protokol:

- **Audit kompleksitas dan modularitas:** Sistem kritis harus mendukung evaluasi independen atas:
  - kompleksitas;
  - keterikatan ketergantungan;
  - mode kegagalan;
  - batas tempat tanggung jawab atau keteramatan dialihkan.
- **Arsitektur modular:** Sistem kritis **wajib** disusun agar komponennya, tanggung jawab masing-masing, dan ketergantungan antarkomponen dapat diidentifikasi dan diperiksa secara independen. Ketergantungan harus dinyatakan pada antarmuka, tidak boleh lebih luas daripada yang diperlukan fungsi, dan harus dipetakan ke batas yang sama dengan yang diaudit. Tanggung jawab dan keteramatan harus dipertahankan di setiap batas internal. Struktur modular yang menyembunyikan tanggung jawab atau menggagalkan audit seluruh sistem merupakan pelapisan terlarang menurut ketentuan berikutnya dan tidak memenuhi persyaratan ini.
- **Larangan pelapisan:** Kompleksitas tidak boleh digunakan—melalui pelapisan teknis, organisasional, kontraktual, atau prosedural—untuk menggagalkan audit, keberatan, atau koreksi. Ini adalah Lantai Hak bagi disiplin pada tingkat prinsip dalam [Bab Dua §5.2.4 (*Disiplin Kompleksitas sebagai Penghalang*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline).
- **Keselarasan protokol:** Evaluasi harus konsisten dengan:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*Pemahaman dan Pengelolaan Kompleksitas*) — *Pemahaman dan pengelolaan kompleksitas***;
  - persyaratan implementasi presentasi dan arsitektur yang telah diadopsi.

  Jika CS-4.315 (*Pemahaman dan Pengelolaan Kompleksitas*) bertentangan dengan implementasi yang dimasukkan, persyaratan yang menghasilkan [Efek Perlindungan Terbesar](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) berlaku.
