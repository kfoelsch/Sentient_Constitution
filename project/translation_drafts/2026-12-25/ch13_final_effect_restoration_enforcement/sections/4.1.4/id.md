<!-- locale: id -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 Cakupan pemulihan dan penguncian karena pengulangan berlanjut

Pemulihan tidak berarti pengampunan otomatis, penghapusan catatan, atau pengimbangan kontribusi. Penyelesaian sebagian dapat membenarkan kunci yang lebih sempit hanya jika perlindungan tersisa memadai. Pemulihan kerugian yang selesai tidak mengakhiri kebutuhan pencegahan. Jika bahaya atau pola yang sama terbukti berulang setelah pemulihan selain itu selesai, atau risiko pengulangan terverifikasi tetap ada, kunci kedudukan umum menurut [§3.2 Pencegahan — Kunci Kedudukan Umum](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) dapat ditetapkan atau dilanjutkan (kunci persistensi pengulangan). Ini bukan jenis kunci tersendiri dan tetap harus memenuhi [§4 Desain dan Penegakan Kunci](core_12.000_violation_consequences.md#4-lock-design-and-enforcement). Aturan pemulihan khusus untuk Kunci Layanan Forum, Partisipasi Pemangku Kepentingan, Wewenang Kelembagaan, dan Kepercayaan Antikonstitusional mengatasi aturan umum ini. Kunci Reformasi Pembubaran mengikuti aturan permanensi dalam [§4.2 Kunci Permanen](#42-permanent-locks).
