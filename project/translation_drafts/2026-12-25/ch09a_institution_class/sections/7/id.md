<!-- locale: id -->
<!-- source-file-sha256: 0001dd51af3c357b0519d7ab8810c05abf9dd7ea2016bd9f60feb22237e1f736 -->
<!-- canonical-section-sha256: a686d21444e1130e07582b33ecc13d581031abe1cb4b0ac01f8ffcd8685f7af0 -->
<!-- source-title: 7. Stewardship Criticality Levels -->
<!-- source-anchor: #7-stewardship-criticality-levels -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-stewardship-criticality-levels"></a>
### 7. Tingkat Kekritisan Pengampuan

<details>
<summary><strong><span style="color: #2563eb;">Jejak</span></strong></summary>

- Hulu: [§6 Klasifikasi sebagai Pengampu](#6-classification-as-steward).
- Baca bersama: [CS-20.305](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship) (*Pengampuan Sistem Kritis*).

</details>

<br>

*Secara sederhana: Tiga tingkat pengampuan, CSS-A hingga CSS-C, ditetapkan menurut seberapa besar ketergantungan pada pengampu dan seberapa buruk akibat kegagalannya. Tingkat pengampuan menentukan beratnya kewajiban dalam CS-20.305 (Pengampuan Sistem Kritis).*

Pengampuan harus mencerminkan risiko, dampak sistem, dan ketergantungan. Tingkat pengampuan menentukan skala dan intensitas kewajiban dalam [CS-20.305 — Pengampuan Sistem Kritis](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-critical-system-stewardship).

- **CSS-A (Kritis bagi Sistem):** Pengampu memenuhi salah satu kondisi berikut.
  - Ia merupakan ketergantungan yang tidak atau hampir tidak dapat digantikan bagi operasi, pemulihan, atau tata kelola Kelas A.
  - Kegagalannya akan menimbulkan kondisi yang relevan bagi kelangsungan hidup atau keruntuhan sistem dalam waktu yang diwajibkan.
- **CSS-B (Kekritisan Tinggi):** Pengampu memenuhi salah satu kondisi berikut.
  - Ia merupakan komponen material dengan ketergantungan tinggi bagi operasi, pemulihan, atau tata kelola Kelas B.
  - Kegagalannya akan menyebabkan gangguan luas, sistemik, atau lintas ranah, tanpa hilangnya kondisi kelangsungan hidup secara langsung.
- **CSS-C (Kekritisan Sedang):** Pengampu menjalankan sistem atau ketergantungan Kelas C yang masuk menurut [§6 Klasifikasi sebagai Pengampu](#6-classification-as-steward) (kasus Kelas C bersyarat), dengan dampak koordinasi atau ketergantungan yang signifikan.
  - **Waktu pemulihan:** pada tingkat ini, penggantian atau pemulihan tetap dapat dicapai dalam **14 hari**, batas luar Tingkat B dalam [Bab Tujuh Belas §5 Penyelesaian Tepat Waktu, Tingkat Materialitas, dan Disiplin Antipenundaan](core_17.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*Klasifikasi urgensi dan skala waktu*).

Jika organisasi yang sama juga memengaruhi Kelas A atau B, kelas sistem terdampak tertinggi berlaku menurut [CS-20.305 §4 Penyesuaian Kewajiban](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-4-scaling-obligations). Organisasi tidak boleh dipertahankan pada CSS-C untuk menghindari tingkat lebih tinggi.
