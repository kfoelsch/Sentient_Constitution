<!-- locale: th -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 510c8e147dd75d64fdbf5447182895a0d10263efe0a0dacf13c04936a7b57a07 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. การเก็บบันทึกและอำนาจเปิด

<details>
<summary><strong><span style="color: #2563eb;">เส้นทางอ้างอิง</span></strong></summary>

- ต้นทาง:
  - **หลักการ:**
    - [บท 6 §3 ข้อกำหนดตามรัฐธรรมนูญสี่ที่นั่ง](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*ข้อกำหนดหลักการที่ส่วนนี้ใช้กับบันทึก ห้ามจำกัดที่นี่*);
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **ไฟล์นี้:**
    - [§4.2](#42-silence-is-the-default) (*เหตุเริ่มยืนยัน แจ้งผู้เกี่ยวข้อง*);
    - [§6.1](#61-minimum-record-contents) (*เนื้อหาขั้นต่ำ*);
    - [§6.4](#64-versioning) (*การจัดรุ่น*);
    - [§4.7](#47-forum-boundary) (*เวทีเปิด ปรับ แก้ หรือพักได้*);
  - **นิยามและหลักฐาน:**
    - [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*บันทึก ยืนยัน และสืบได้*);
    - [Evidence Preservation](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*สายการดูแลหลักฐาน*).
- - องค์ประกอบสี่: **ความรับผิดชอบ** (ผู้รับผิดแต่ละรายการ) **การกำกับ** (ไม่ตรวจข้ออ้างตนเอง) เป้าหมายหลัก **ความรุ่งเรือง** และ **ความต่อเนื่อง**
- อ่านร่วมกับ:
  - **กฎบัตรระบบและสถาบัน:**
    - [*System Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s911-system-charter) and
    - [*Institutional Charter*](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s96-institutional-charter) (*เอกสารขอบเขตเผยแพร่ที่แผนบทบาทระบุผู้เปิดและผู้ดูแล*);
    - [บท 5 §6 แผนที่บทบาทกฎบัตรและการดูแลบันทึกยืน](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*เนื้อหา การทบทวน และแบบจัดตั้งกฎบัตร*) — ช่องการเก็บบันทึกสถานะ
  - **ที่นั่งและแผนบทบาท:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*การจัดที่จำเป็นในแผนบทบาท การแยกหน้าที่*);
    - **CI-6.205 §2** (*การแยกหน้าที่และจัดที่นั่ง การจัดของสถาบัน*);
    - **CI-6.205 §3** (*สายอำนาจและการควบคุมมอบหมาย*);
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — ที่บันทึกสี่ที่เป็นชนิด 1–4 พร้อมกฎที่ผิด;
  - **สอบสวนและสำรอง:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) and
    - **CF-15.435 §9** (*บันทึก ส่งต่อ และทางสำรอง*) สำหรับส่งข้อพบยืนยัน;
    - [Subcore 15-A — §6 Lead-Default Limits](subcore_15.010_forum_intake_default_venue.md#6-lead-default-limits) (S15-A §7) (*สำรองกันตัดสินตนเอง*);
  - **การดูแล:**
    - [CS-19.305 §10 inspectable attributable action](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-103-inspectable-attributable-action) (*ผู้อนุมัติ บันทึกระบบไม่ใช่บันทึกสถานะ*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*หยุด ปฏิเสธ บันทึก ส่งต่อ*).
- ปลายทาง: [§8](#8-handling-a-standing-record) (*ผู้ถือจัดการอย่างไรเมื่อกำหนดผู้ดูแลแล้ว*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*ผลคำถาม 3 สืบถึงบันทึกระบุผู้ทำ*).

</details>

<br>

*กล่าวโดยง่าย ส่วนนี้ใช้กฎสี่ที่นั่งใน [บท 6 §3 ข้อกำหนดตามรัฐธรรมนูญสี่ที่นั่ง](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) กับบันทึกสถานะ การขอเปลี่ยน ยืนยันข้อเท็จจริง ลงและเก็บบันทึก และฟังคำทักท้วงเป็นงานแยก สำนักงานที่ยืนยันไม่ลงบันทึกหรือฟังการโต้แย้ง ([§7.1 การแยกหน้าที่](#71-separation-of-duties)) กฎบัตรระบบหรือสถาบันระบุแต่ละที่ในแผนบทบาทตาม [บท 5 §6 แผนที่บทบาทกฎบัตรและการดูแลบันทึกยืน](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) ส่วนนี้ว่าด้วยการกันออกเฉพาะบันทึก ([§7.4 ห้ามดูแลตนเอง](#74-no-self-custody)) ความต่างของผู้ดำเนินการกับผู้มีส่วนได้เสีย ([§7.5 บันทึกสถานะสองชนิดตามผู้เกี่ยวข้อง](#75-two-kinds-of-standing-record-by-subject)) ความขัดแย้งในบันทึกเดียว ([§7.6 ผู้ดูแลขัดกันในบันทึกเดียว](#76-conflicted-custodian-on-a-single-standing-record)) ที่นั่งไม่ระบุ ([§7.7 เมื่อกฎบัตรระบบหรือสถาบันไม่ระบุที่นั่ง](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) ไม่มีกฎบัตรใช้ ([§7.8 ทางสำรองเมื่อกฎบัตรระบบหรือสถาบันไม่ครอบคลุมบันทึก](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)) งานไม่เป็นทางการขนาดเล็ก ([§7.9 บันทึกไม่เป็นทางการและขนาดเล็ก](#79-informal-and-small-scope-records)) และเกณฑ์ผู้ถือที่นั่ง ([§7.10 ใครถือที่นั่งบันทึกสถานะได้](#710-who-may-hold-a-standing-record-seat)) [§8 การจัดการบันทึกสถานะ](#8-handling-a-standing-record) ว่าด้วยการจัดการเมื่อกำหนดผู้ดูแลแล้ว*

