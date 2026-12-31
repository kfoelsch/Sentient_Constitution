<!-- locale: th -->
<!-- source-file-sha256: 4a3e6f7c8aaa6fca7f25228f78a1c47eae1da4619e7437e114749a367da0d0ef -->
<!-- canonical-section-sha256: 63aae9ad681d108aa0bfdaff51eb61cda12c85672c480dda1d2d7470f5e0b06b -->
<!-- source-title: 4.3 Rest State and Archival -->
<!-- source-anchor: #43-rest-state-and-archival -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="43-rest-state-and-archival"></a>
#### 4.3 สถานะพักและการจัดเก็บถาวร

*กล่าวโดยง่าย เมื่อคืนสถานะครบและไม่มีเรื่องค้าง บันทึกละเมิดส่วนใหญ่จะพ้นการใช้งานและจัดเก็บ ไม่ถูกลบ ผลร้ายแรงที่สุดยังใช้งานอยู่*

ตาม [§3.1 ความใหม่และความเป็นปัจจุบัน](core_11.000_contribution_consequences.md#31-recency-and-currentness) ความเป็นปัจจุบันของผลงานมีครึ่งชีวิต บันทึกละเมิดต้องมีสถานะพักด้วย มิฉะนั้นผลที่ยุติแล้วจะติดผู้มีความรู้สึกไม่สิ้นสุดและกลายเป็นสถานะถาวรที่ [ส่วนย่อย 10-B §4.1 บันทึกสถานะ ประเภทและผู้เกี่ยวข้อง](subcore_10.020_standing_assessment.md#41-standing-records-kinds-and-subjects) ห้าม เมื่อคืนสถานะครบและไม่มีข้อจำกัด หน้าที่เยียวยาหรือแก้ไขค้าง บันทึกจะพ้นการบูรณาการที่ใช้งาน

- ผลระดับ **1**, **2** หรือ **3** จัดเก็บเมื่อคืนสถานะครบ
- ผลระดับ **4**, **5** หรือ **6** จัดเก็บหลังระยะเวลาที่เผยแพร่ซึ่งต้องไม่เกินครึ่งชีวิตผลงานตาม [§3.1 ความใหม่และความเป็นปัจจุบัน](core_11.000_contribution_consequences.md#31-recency-and-currentness)
- ผลระดับ **7**, **8** หรือ **9** คงใช้งานไม่มีกำหนดภายใต้กฎคืนสถานะใน [§4.5 ข้อจำกัดพิเศษ](core_12.000_violation_consequences.md#45-special-locks) และบทที่สิบสี่

ถอดประกาศสาธารณะตาม [§3.3 ประกาศสาธารณะเรื่องข้อวินิจฉัยการละเมิด](#33-public-notice-of-violation-findings) เมื่อจัดเก็บบันทึกสถานะละเมิด

การจัดเก็บไม่ใช่การลบ [การรักษาหลักฐาน](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) ยังคงอยู่ เวทีเข้าถึงบันทึกจัดเก็บได้เมื่อแสดงเป็นเอกสารว่าเกี่ยวกับความเสี่ยงเกิดซ้ำในเรื่องที่ยังดำเนินอยู่ และบันทึกการจัดเก็บในประวัติรุ่นตาม [ส่วนย่อย 10-B §6.4 การจัดการรุ่น](subcore_10.020_standing_assessment.md#64-versioning) บันทึกที่จัดเก็บไม่มีผลต่อช่องทางควบคุม ไม่เปิดแก่ผู้ควบคุมช่องทาง และไม่เป็นข้อมูลเข้าของเกณฑ์สมรรถนะ ยกเว้นเกณฑ์ที่เผยแพร่สำหรับช่องทางอ่อนไหวสูงเฉพาะระบุระยะย้อนหลังยาวกว่าและข้อความนั้นผ่าน [ความจำเป็น](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) และ [ความได้สัดส่วน](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality)
