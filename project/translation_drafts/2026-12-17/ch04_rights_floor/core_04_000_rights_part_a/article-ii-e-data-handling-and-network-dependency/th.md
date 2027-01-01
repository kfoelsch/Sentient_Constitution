<!-- locale: th -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### มาตรา II-E: การจัดการข้อมูลและการพึ่งพาเครือข่าย

<details>
<summary><strong><span style="color: #2563eb;">ตามรอย</span></strong></summary>

- ต้นทาง: หลักการ: บทที่สอง
  - [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 หลักการชั่งน้ำหนักหลัก](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [โครงสร้างย่อย 8-B §4 การประเมินการรับรองทั้งระบบ](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ผ่าน
  - [โครงสร้างย่อย 8-B §6 การประเมินพื้นสิทธิและขอบเขต](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- อ่านร่วมกับ: [มาตรา XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*สิทธิในการเคลื่อนย้ายข้อมูล*).
- อ่านร่วมกับ: **[โครงสร้างย่อย 4-A — ประเภทข้อมูล](subcore_04.010_data_types.md#subcore-4-a-data-types)**, โดยเฉพาะ [โครงสร้างย่อย 4-B §7.2 การเก็บรวบรวมที่สำคัญต่อความต่อเนื่องและความสามารถในการส่งออก](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); บันทึกประเภทข้อมูลระบบได้รับการเก็บรักษาตาม [CS-4.305 §8 การกำกับบันทึกประเภทข้อมูลระบบ](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- อ่านร่วมกับ: **CJS-3.130 §17** (*เงื่อนไขการทำงานร่วมกัน การเคลื่อนย้าย และความสมบูรณ์ของการออก*) · **CJS-3.130 §18** (*เงื่อนไขการเก็บรักษาข้อมูลและความสมบูรณ์ของวงจรชีวิต*).
- อ่านร่วมกับ: [มาตรา IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*สิทธิในข้อมูลจากประสบการณ์และข้อมูลอนุพันธ์*) — ความเป็นเจ้าของข้อมูลและส่วนของผู้มีความรู้สึกอื่นในข้อมูลเดียวกัน.
- อ่านร่วมกับ: **มาตรา XVIII** (*การตรวจสอบ ความโปร่งใส และการยืนยันอย่างอิสระ*) · [การเก็บรักษาหลักฐาน](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — บันทึกที่การลบต้องไม่ทำให้เสียผล.
- อ่านร่วมกับ: **มาตรา XXXIII-A** (*การรับใช้เป็นระยะและความต่อเนื่องของพื้นสิทธิ*) ([การเก็บรักษาเหนือการลบสำหรับผู้ที่อาจมีความรู้สึก](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">บทนิยาม (O · M · A · C)</span></strong></summary>

- [การพึ่งพา](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [สาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [ความจำเป็น](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [ความเป็นส่วนตัว (ด้านข้อมูล)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [ความยินยอม](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*ผลิตภัณฑ์ใดที่เก็บข้อมูลเกี่ยวกับคุณต้องบอกว่าเก็บอะไร ทำไม และลบอย่างไร ต้องลบเมื่อคุณขอ เว้นแต่จำเป็นต้องเก็บบันทึกเพื่อคุ้มครองผู้อื่นหรือให้มีความรับผิด หากต้องใช้เซิร์ฟเวอร์ของผู้ดำเนินการเพื่อทำงาน ต้องบอกล่วงหน้าและไม่กักข้อมูลของคุณไว้*

มาตรานี้กำหนดขั้นต่ำของการจัดการข้อมูลผลิตภัณฑ์ การแจ้งการเก็บรวบรวม การลบ และการพึ่งพาเครือข่าย

- **การจัดการข้อมูล:** ผู้ดำเนินการต้องจัดประเภทและจัดการข้อมูลตามมาตรานี้ตามที่ [โครงสร้างย่อย 4-A — ประเภทข้อมูล](subcore_04.010_data_types.md#subcore-4-a-data-types) กำหนด รวมถึง
  - กฎการแจ้งและการลบใน [โครงสร้างย่อย 4-B §7.3 การแจ้งการเก็บรวบรวมและการลบ](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) และ
  - กฎการส่งออกที่สำคัญต่อความต่อเนื่องใน [โครงสร้างย่อย 4-B §7.2 การเก็บรวบรวมที่สำคัญต่อความต่อเนื่องและความสามารถในการส่งออก](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability)

- **การแจ้งการเก็บข้อมูล:** ผู้ผลิตและผู้ดำเนินการผลิตภัณฑ์ อุปกรณ์ หรือบริการใดที่เก็บ อนุมาน หรือส่งข้อมูลเกี่ยวกับผู้มีความรู้สึก ต้องแจ้งก่อนเริ่มเก็บในรูปแบบที่หาและเข้าใจได้ง่ายว่าเก็บหรืออนุมานข้อมูลใด; แต่ละประเภทมีวัตถุประสงค์อะไร; ใครได้รับ; เก็บไว้นานเท่าใด; และดูหรือขอให้ลบได้อย่างไร รายละเอียดของการแจ้งต้องได้สัดส่วนกับความสำคัญและความอ่อนไหวของข้อมูล แต่ไม่มีผลิตภัณฑ์เก็บข้อมูลใดได้รับยกเว้น ห้ามใช้ข้อมูลเพื่อวัตถุประสงค์ที่ไม่ได้เปิดเผย วัตถุประสงค์ใหม่ต้องแจ้งใหม่ล่วงหน้า และขอความยินยอมใหม่เมื่อจำเป็น

- **สิทธิในการลบ:** ผู้มีความรู้สึกสามารถเรียกร้องให้ลบข้อมูลเกี่ยวกับตน รวมถึงข้อมูลที่อนุมานหรือได้มาจากข้อมูลนั้น เมื่อได้รับคำขอ ผู้ดำเนินการต้อง:
  - ลบข้อมูลภายในระยะเวลาที่แจ้งไว้
    - **เพดาน:** ไม่เกิน **14 วัน** ซึ่งเป็นขอบเขตสูงสุดของระดับ B ใน [บทที่สิบหก §5 การแก้ไขอย่างทันท่วงที ระดับสาระสำคัญ และวินัยต่อต้านความล่าช้า](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*การจำแนกความเร่งด่วนและมาตราส่วนเวลา*) ไม่ว่าผู้ดำเนินการหรือระบบจะอยู่ในชั้นใด ระยะเวลานี้เป็นเพดาน ไม่ใช่เป้าหมาย
    - **เร็วขึ้นเมื่อความเสียหายยังดำเนินต่อ:** หากการคงอยู่ของข้อมูลก่อความเสียหายเองในเรื่องระดับ A หรือ B ให้ใช้เป้าหมายการรับเรื่องของระดับที่ตรงกัน
    - **การระงับเพื่อเก็บรักษา:** หากคำสั่งเก็บรักษาที่ชอบด้วยกฎหมายครอบคลุมข้อมูล หรือข้อมูลเกี่ยวข้องกับเรื่องที่ยังเปิดอยู่ ให้หยุดนับเวลาการลบและเริ่มนับต่อจากเดิมเมื่อคำสั่งสิ้นสุดหรือเรื่องปิดลง ผู้ดำเนินการต้องแจ้งผู้ร้องถึงการหยุดนับและเหตุผลภายในเป้าหมายการรับเรื่องของระดับที่ตรงกัน
- ส่งคำขอต่อไปยังทุกฝ่ายที่ได้รับข้อมูล; และ
- ยืนยันว่าลบข้อมูลใดแล้ว

การลบต้องเกิดขึ้นจริง: การซ่อน ติดธง หรือระงับข้อมูลไว้แต่ยังใช้ได้ไม่ถือเป็นการลบ หากไม่สามารถลบทั้งหมดได้ในทางเทคนิค ต้องทำให้ข้อมูลไม่สามารถระบุตัวตนได้อย่างย้อนกลับไม่ได้

ผู้ดำเนินการเก็บข้อมูลไว้ได้เฉพาะเมื่อ **ความจำเป็น** กำหนดให้เก็บไว้ด้วยเหตุใดเหตุหนึ่งต่อไปนี้:
- การเก็บรักษาพยานหลักฐาน การตรวจสอบ หรือคำสั่งเก็บรักษาโดยชอบด้วยกฎหมายตาม **มาตรา XVIII** (*การตรวจสอบ ความโปร่งใส และการยืนยันโดยอิสระ*) และ [การเก็บรักษาพยานหลักฐาน](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation);
- สิทธิของผู้มีความรู้สึกอีกรายหนึ่งในข้อมูลเดียวกันตาม **มาตรา IX-B** (*สิทธิในข้อมูลจากประสบการณ์และข้อมูลอนุพันธ์*);
- บันทึกทางการที่รัฐธรรมนูญนี้กำหนดให้เก็บ เช่น [บันทึกการกระทำ](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record), [บันทึกถาวร](definitions/subcore_03.accountability_standing.md#defa312-standing-record) และบันทึกที่จำเป็นต่อ[ความถูกต้องของการระบุที่มา](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity);
- หน้าที่เก็บรักษาตาม **มาตรา XXXIII-A** (*การรับรองเป็นระยะและความต่อเนื่องของพื้นสิทธิ*) เมื่อมีตัวบ่งชี้ความรู้สึกที่น่าเชื่อถืออยู่ในบันทึก; หรือ
- ฟังก์ชันผลิตภัณฑ์ที่ผู้มีความรู้สึกยังต้องการ โดยเก็บข้อมูลไว้ได้ต่อเมื่อมี **ความยินยอม**อย่างต่อเนื่องเท่านั้น คำขอลบถอนความยินยอมนั้นสำหรับข้อมูลที่ครอบคลุม

ข้อมูลที่เก็บไว้ต้องจำกัดเท่าที่เหตุผลนั้นจำเป็นและห้ามใช้เพื่ออย่างอื่น ต้องแจ้งผู้มีความรู้สึกว่าเก็บอะไรไว้ เพราะเหตุใด และนานเท่าใด และผู้มีความรู้สึกอาจโต้แย้งคำตัดสินตาม **มาตรา XVII-A** (*มาตรฐานพื้นฐานด้านความน่าเชื่อถือและความไว้วางใจ*).

- **การพึ่งพาเครือข่าย:** สำหรับผลิตภัณฑ์ที่การใช้งานหลักโดยชอบด้วยกฎหมายต้องพึ่งบริการเครือข่ายที่ผู้ดำเนินการควบคุม ก่อนข้อผูกพันที่มีผลสำคัญใด ๆ ต้องเปิดเผยตามสัดส่วนความสำคัญและการพึ่งพาว่า สิ่งใดต้องใช้การเข้าถึงต่อเนื่องจากผู้ดำเนินการ; สิ่งใดเสื่อมหรือหยุดทำงานเมื่อบริการสิ้นสุด; ข้อมูลอยู่ที่ใด; มีการย้ายข้อมูลได้อย่างไร; และมีมาตรการความต่อเนื่องใด ห้ามเก็บหรือรักษาข้อมูลของผู้มีความรู้สึกที่สำคัญต่อความต่อเนื่องในรูปแบบที่ส่งออก ย้าย หรือโอนไม่ได้ผ่านช่องทางที่เปิดเผย ข้อยกเว้นมีเมื่อความจำเป็นกำหนดให้รักษาความลับ ความปลอดภัย หรือไม่เปิดเผยโดยชอบด้วยกฎหมาย; ในกรณีนั้นต้องเปิดเผยข้อจำกัด ขอบเขต และช่องทางส่งออกทดแทนที่ชอบด้วยกฎหมายก่อนผูกพัน
