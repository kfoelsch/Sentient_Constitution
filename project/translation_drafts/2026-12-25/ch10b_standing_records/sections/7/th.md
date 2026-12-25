<!-- locale: th -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 5db5d6afd71815375ea3b1e0aa84709f4d77442a04b82dd11707ed62637ebc76 -->
<!-- source-title: 7. Record Custody and Opening Authority -->
<!-- source-anchor: #7-record-custody-and-opening-authority -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-record-custody-and-opening-authority"></a>

### 7. การเก็บบันทึกและอำนาจเปิด

<details>
<summary><strong><span style="color: #2563eb;">เส้นทางอ้างอิง</span></strong></summary>

- ต้นทาง:
  - **หลักการ:**
    - [Chapter Six §3 *Four-Seat Constitutional Requirement*](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) (6.000 §3) (*ข้อกำหนดหลักการที่ส่วนนี้ใช้กับบันทึก ห้ามจำกัดที่นี่*);
    - [Chapter Two §19.3 *Plural detection and review*](core_02.050_governance_incentive_application.md#193-misalignment-detection) (2.050 §19.3);
  - **ไฟล์นี้:**
    - [§4.2](#42-silence-is-the-default) (*เหตุเริ่มยืนยัน แจ้งผู้เกี่ยวข้อง*);
    - [§6.1](#61-minimum-record-contents) (*เนื้อหาขั้นต่ำ*);
    - [§6.4](#64-versioning) (*การจัดรุ่น*);
    - [§4.7](#47-forum-boundary) (*เวทีเปิด ปรับ แก้ หรือพักได้*);
  - **นิยามและหลักฐาน:**
    - [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*บันทึก ยืนยัน และสืบได้*);
    - [Evidence Preservation](definitions/transparency_and_audit.md#defo13-evidence-preservation) (*สายการดูแลหลักฐาน*).
- หลักสี่ประการ: **accountability** (a named actor answers for every entry); **การกำกับ** (no party verifies its own claim). เป้าหมายหลัก: **ความรุ่งเรือง** and **ความต่อเนื่อง**.
- อ่านร่วมกับ:
  - **กฎบัตรระบบและสถาบัน:**
    - [*System Charter*](definitions/systems_institutions_charters.md#defc-s911-system-charter) and
    - [*Institutional Charter*](definitions/systems_institutions_charters.md#defc-s96-institutional-charter) (*เอกสารขอบเขตเผยแพร่ที่แผนบทบาทระบุผู้เปิดและผู้ดูแล*);
    - [Chapter Five §6 *The Charter Role Map and Standing-Record Custody*](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6);
    - **CI-6.205 §6** (*เนื้อหา ทบทวน และแบบจัดตั้งกฎบัตรระบบและสถาบัน*) — the Standing-Record custody field;
  - **ที่นั่งและแผนบทบาท:**
    - [Subcore 6-A — **Subcore 6-A §3** *Seat Placement and Functional Separation*](subcore_06.010_constitutional_lanes.md#3-seat-placement-and-functional-separation) (*การจัดที่จำเป็นในแผนบทบาท การแยกหน้าที่*);
    - **CI-6.205 §2** (*การแยกหน้าที่และจัดที่นั่ง การจัดของสถาบัน*);
    - **CI-6.205 §3** (*สายอำนาจและการควบคุมมอบหมาย*);
    - [Subcore 6-A §7 Seat Catalog — Process-Role Archetypes and Operational Boundaries](subcore_06.010_constitutional_lanes.md#7-seat-catalog--process-role-archetypes-and-operational-boundaries) — ที่บันทึกสี่ที่เป็นชนิด 1–4 พร้อมกฎที่ผิด;
  - **สอบสวนและสำรอง:**
    - [Subcore 6-A §9 No Self-Investigation](subcore_06.010_constitutional_lanes.md#9-no-self-investigation) and
    - **CF-16.435 §9** (*บันทึก ส่งต่อ และทางสำรอง*) สำหรับส่งข้อพบยืนยัน;
    - [Subcore 16-A — §6 Lead-Default Limits](subcore_16.010_forum_intake_default_venue.md#6-lead-default-limits) (S16-A §7) (*สำรองกันตัดสินตนเอง*);
  - **การดูแล:**
    - [CS-20.305 §10 inspectable attributable action](corpus_systems/cs_20.305_critical_system_stewardship.md#cs-20305-103-inspectable-attributable-action) (*ผู้อนุมัติ บันทึกระบบไม่ใช่บันทึกสถานะ*);
    - [Chapter Two §16.5](core_02.040_stewardship_capacity_principles.md#165-duty-to-resist) (2.040 §16.5) (*หยุด ปฏิเสธ บันทึก ส่งต่อ*).
- ปลายทาง: [§8](#8-handling-a-standing-record) (*ผู้ถือจัดการอย่างไรเมื่อกำหนดผู้ดูแลแล้ว*); [Subcore 10-D §3 Question 2 measures only Standing Records entered under this section and §8](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*ผลคำถาม 3 สืบถึงบันทึกระบุผู้ทำ*).

</details>

<br>

*กล่าวโดยง่าย ส่วนนี้ใช้กฎสี่ที่นั่งใน [Chapter Six §3 Four-Seat Constitutional Requirement](core_06.000_functional_independence_separation_of_duties.md#3-four-seat-constitutional-requirement) กับบันทึกสถานะ การขอเปลี่ยน ยืนยันข้อเท็จจริง ลงและเก็บบันทึก และฟังคำทักท้วงเป็นงานแยก สำนักงานที่ยืนยันไม่ลงบันทึกหรือฟังการโต้แย้ง ([§7.1 Separation of Duties](#71-separation-of-duties)) กฎบัตรระบบหรือสถาบันระบุแต่ละที่ในแผนบทบาทตาม [Chapter Five §6 The Charter Role Map and Standing-Record Custody](core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) ส่วนนี้ว่าด้วยการกันออกเฉพาะบันทึก ([§7.4 No Self-Custody](#74-no-self-custody)) ความต่างของผู้ดำเนินการกับผู้มีส่วนได้เสีย ([§7.5 Two Kinds of Standing Record by Subject](#75-two-kinds-of-standing-record-by-subject)) ความขัดแย้งในบันทึกเดียว ([§7.6 Conflicted Custodian on a Single Standing Record](#76-conflicted-custodian-on-a-single-standing-record)) ที่นั่งไม่ระบุ ([§7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed](#77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed)) ไม่มีกฎบัตรใช้ ([§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record)) งานไม่เป็นทางการขนาดเล็ก ([§7.9 Informal and Small-Scope Records](#79-informal-and-small-scope-records)) และเกณฑ์ผู้ถือที่นั่ง ([§7.10 Who May Hold a Standing-Record Seat](#710-who-may-hold-a-standing-record-seat)) [§8 Handling a Standing Record](#8-handling-a-standing-record) ว่าด้วยการจัดการเมื่อกำหนดผู้ดูแลแล้ว*

