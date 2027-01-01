<!-- locale: th -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### มาตรา XXI: การวิเคราะห์สาเหตุรากฐานและการตอบสนองแบบปรับตัว

<details>
<summary><strong><span style="color: #2563eb;">ที่มาและการเชื่อมโยง</span></strong></summary>

- **หลักฐานและการโต้แย้ง:** **มาตรา XVIII** (*การตรวจสอบ ความโปร่งใส และการยืนยันโดยอิสระ*) และ **มาตรา XVII-A** (*เกณฑ์พื้นฐานด้านความน่าเชื่อถือและความไว้วางใจ*) — บันทึกสาเหตุรากฐานต้องเปิดให้ตรวจสอบและโต้แย้งโดยไม่ลดทอนเกณฑ์เหล่านั้น
- **วงจรชีวิตและการกู้คืน:** **มาตรา XIX** (*วงจรชีวิตของระบบ สภาพแวดล้อม และการย้อนกลับได้*) — การกู้คืนอัตโนมัติต้องไม่ขัดขวางหลักฐานที่จำเป็นต่อการวิเคราะห์สาเหตุรากฐาน สอดคล้องกับความสำคัญของการย้อนกลับได้ในมาตรานี้
- **CS-4.325 / CS-4.345** — CS-4.325 (*ความยั่งยืนแบบปรับตัวและความยืดหยุ่นของระบบนิเวศ*) และ CS-4.345 (*วงจรชีวิตของระบบ สภาพแวดล้อม และการพลิกกลับได้*) — ดำเนินการตอบสนองแบบปรับตัวโดยไม่ใช้แทนเกณฑ์สิทธิที่ระบุไว้ที่นี่
</details>

<details>
<summary><strong><span style="color: #2563eb;">ที่มาและการเชื่อมโยง</span></strong></summary>

- [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 ความจริง](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [จตุรธรรมรัฐธรรมนูญ](core_00.000_preamble.md#constitutional-tetrad) · [เป้าหมายตามรัฐธรรมนูญสองประการ](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [การย้อนกลับได้](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [การผูกขาดระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">คำนิยาม · การประเมิน · การปฏิบัติตาม</span></strong></summary>

- [สาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [การผูกขาดระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [ต่อต้านการผูกขาดระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [การตรวจสอบได้](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [สิทธิในการโต้แย้ง](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">คำนิยาม · การประเมิน · การปฏิบัติตาม</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*กล่าวโดยสรุป: **มาตรา XXI** (*การวิเคราะห์สาเหตุรากฐานและการตอบสนองแบบปรับตัว*) เป็นเกณฑ์ขั้นต่ำให้ค้นหาปัญหาที่แท้จริงและแก้ให้ตรงจุด เมื่อเกิดสิ่งผิดพลาด เสื่อมลง หรือล้มเหลวซ้ำ คุณมีสิทธิมากกว่าคำแถลงข่าวหรือการแก้ปัญหาเฉพาะหน้า ระบบต้องหาสาเหตุจริงของความเสียหาย รวมถึงสาเหตุที่ปรากฏช้าหรือสะสมตามเวลา แก้สาเหตุเหล่านั้นเมื่อทำได้ และเก็บบันทึกให้ผู้อื่นตรวจสอบและโต้แย้งได้ อนุญาตให้ควบคุมความเสียหายเร่งด่วน แต่ไม่อนุญาตให้แก้ถาวรโดยไม่วินิจฉัยอย่างตรงไปตรงมา*

เมื่อพบความเสื่อม ความไม่เสถียร หรือความเสี่ยงเชิงระบบ ผู้มีความรู้สึกและระบบมีสิทธิได้รับ **ความเข้มงวดในการวินิจฉัยที่เกิดขึ้นจริง** ไม่ใช่การตอบสนองเชิงสัญลักษณ์ ความเข้มงวดนี้ต้องระบุและบันทึกสาเหตุหลักและสาเหตุร่วมในเวลาที่เหมาะสม (รวมสาเหตุทางตรง ทางอ้อม ล่าช้า หรือสะสมเมื่อมีนัยสำคัญ) มีการประเมินแบบหลากหลายหรืออิสระเมื่อเดิมพันและความเสี่ยงการครอบงำสมควร และมุ่งแก้ที่สาเหตุ ไม่ใช่เพียงอาการ พร้อมควบคุมชั่วคราวและติดตามเมื่อจำเป็น

มาตรานี้กำหนด **เกณฑ์ขั้นต่ำตามรัฐธรรมนูญ** สำหรับการวิเคราะห์สาเหตุรากฐานและการตอบสนองแบบปรับตัวภายใต้ [เป้าหมายตามรัฐธรรมนูญสองประการ](core_00.000_preamble.md#two-constitutional-aims):

- **ความรุ่งเรือง:** ผู้มีความรู้สึกที่ได้รับผลกระทบจากความล้มเหลวเรียนรู้ได้ว่าเกิดอะไรขึ้น มีส่วนในการวินิจฉัยตามสัดส่วนของผลกระทบ และได้รับการแก้ไขที่มุ่งสู่สาเหตุจริง ไม่ใช่การตอบสนองเชิงสัญลักษณ์ การโยนความผิด หรือการอุดอาการที่ปล่อยปัญหารากฐานไว้
- **ความต่อเนื่อง:** ระบบปรับตัวต่อความเสื่อมและความเสี่ยงเพื่อป้องกันการเกิดซ้ำ เมื่อขนาดและการพึ่งพาเพิ่มขึ้น โดยคงความยืดหยุ่น หลักฐาน และการย้อนกลับได้ระหว่างทดสอบและปรับปรุงการแก้ไข

การดำเนินการโดยชอบต้องผ่าน [จตุรธรรมรัฐธรรมนูญ](core_00.000_preamble.md#constitutional-tetrad) ตามสัดส่วนของ [เดิมพันที่มีนัยสำคัญ](core_00.000_preamble.md#material-stake):

- **การมีส่วนร่วม:** ในการรายงานความล้มเหลว นำเสนอหลักฐาน และโต้แย้งการวินิจฉัยที่ผิวเผิน ถูกครอบงำ หรือไม่ครบถ้วน ตามสัดส่วนผลกระทบและการพึ่งพา
- **การกำกับดูแล:** ผ่านการวิเคราะห์เหตุที่มีเอกสารรองรับ การประเมินแบบหลากหลายหรืออิสระเมื่อความเสี่ยงการครอบงำหรือเดิมพันกำหนด และการรักษาร่องรอยหลักฐานที่การกู้คืนอัตโนมัติห้ามลบ
- **ความรับผิดรับชอบ:** ผู้ตอบสนองต้องรับผิดชอบหากรักษาแต่เพียงอาการ ขัดขวางการสอบหาสาเหตุรากฐานกล่าวเกินระดับความมั่นใจ หรือไม่ใช้การแก้ไขตามสัดส่วนเมื่อรู้สาเหตุแล้ว
- **ความทันท่วงที:** ในการเปิดการวินิจฉัย การควบคุมชั่วคราว การติดตาม และงานแก้ไขก่อนความล่าช้าจะทำให้ความเสียหายแพร่กระจาย หลักฐานเสื่อม หรือเกิดความล้มเหลวซ้ำ

ความเข้มงวดในการวินิจฉัยต้องตรวจสอบและโต้แย้งได้ ต้องสอดคล้องกับ [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*ความยั่งยืนแบบปรับตัวและความยืดหยุ่นของระบบนิเวศ*) ตลอดจนสภาพแวดล้อมทดสอบและยืนยันตาม [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*วงจรชีวิตของระบบ สภาพแวดล้อม และการพลิกกลับได้*) และ **มาตรา XVIII-A** (*การตรวจสอบได้และหลักฐานที่สังเกตได้*)
