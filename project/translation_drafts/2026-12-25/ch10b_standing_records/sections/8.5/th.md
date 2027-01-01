<!-- locale: th -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 54be406a480ddd0b9b61e8b50a16d7a0367b9be658c2f4f344efcbcb250a40bb -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 สำรองทางกายภาพและสำเนารับรอง

บันทึกสถานะอยู่ได้นานกว่าระบบแรกที่ถือไว้ และผู้มีความรู้สึกที่บันทึกกล่าวถึงมีส่วนได้เสียในการถือบันทึกนั้น

- **บันทึกสถานะช่องสูงเป็นบันทึกจำเป็น:** บันทึกที่ช่อง 5 ขึ้นไปบนแกนผลงานหรือแกนการละเมิด ([Subcore 10-D §6.1 Table 1 — Slot Display Labels](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) เป็น [Essential Record](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record)
  - **เมื่อใด:** ผู้เก็บจัดสำรองทางกายภาพของทุกรุ่นที่อยู่ช่อง 5 ขึ้นไป เริ่มจากรุ่นแรกที่กำหนดช่อง ([§6.4 การจัดรุ่น](#64-versioning)) ระบบทำตามกฎโดยไม่ต้องร้องขอแยก
  - **ที่ไหน:** สำรองทางกายภาพเก็บเป็นสำรองบันทึกจำเป็นตาม [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) อย่างน้อยสามแห่งในภูมิภาคต่างกัน โดยผู้เก็บต่างกัน ผู้เก็บบันทึกและผู้ใน [Material Control Line](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) ของผู้ถูกบันทึกหรือผู้เก็บไม่ถือสำรอง ([§7.4 ห้ามดูแลตนเอง](#74-no-self-custody))
  - **สิ่งที่คงเดิม:** ผู้เก็บยังถือบันทึกที่ใช้งานตาม [§7.3 ผู้ดูแลบันทึก](#73-record-custodian) มีเพียงสำรองที่เก็บที่อื่น
- **สำเนารับรองเมื่อร้องขอ:** ผู้มีความรู้สึกใด ๆ ขอสำเนาทางกายภาพที่รับรองแล้วของแต่ละบันทึกเกี่ยวกับตนได้ทุกช่อง
  - **สำเนาและค่าใช้จ่าย:**
    - **คืออะไร:** สำเนาถูกต้องของรุ่นปัจจุบันบนกระดาษหรือสื่อกายภาพทนทาน พร้อมรุ่น วันที่ และแฮช ผู้เก็บรับรองว่าเป็นสำเนาถูกต้อง
    - **ตามต้นทุน:** ผู้เก็บเรียกเก็บได้เพียงต้นทุนจริงในการทำ รับรอง และส่งสำเนา ห้ามใช้ค่าใช้จ่ายเพื่อขัดขวาง ชะลอ หรือกำหนดเงื่อนไขอื่น
    - **ยกเว้น:** ผู้เก็บยกเว้นค่าใช้จ่ายแก่ผู้ที่บอกว่าจ่ายไม่ได้ คำบอกเพียงพอ ไม่ต้องพิสูจน์ฐานะ ไต่สวน หรือกำหนดชำระคืน องค์กรที่เก็บบันทึกแบกรับต้นทุนและเรียกคืนจากผู้นั้นไม่ได้
  - **ความเร็ว เนื้อหา และผล:**
    - **เร็วเพียงใด:** คำขอสำเนาไม่ใช่ขั้นตอนระบบหรือสถาบันและไม่ระบุเวลา จึงใช้เวลาเริ่มต้น ([Chapter Two §15.6 Default Window](core_02.040_stewardship_capacity_principles.md#156-default-window)) ผู้เก็บตอบ ตัดสินการยกเว้น และเริ่มทำสำเนาภายในเป้ารับเรื่องระดับ C แล้วส่งภายในขอบเขตสูงสุดระดับ C ([Chapter Sixteen §5 Timely Resolution, Materiality Tiers, and Anti-Delay Discipline](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Subcore 15-B §3 Stage Targets and Outer Bounds](subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds))
    - **สิ่งที่ละได้:** ข้อมูลผู้อื่นและข้อมูลจำกัดถูกงดหรือปกปิดตาม [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) และ **CF-15.415 §10** (*อำนาจจัดการข้อมูลจำกัด*) สำเนาระบุส่วนที่งดและเหตุผลหากคำระบุเองไม่สร้างความเสี่ยงสำคัญ
    - **ไม่ใช่ข้อทักท้วง:** การขอสำเนาไม่ใช่ข้อทักท้วง ไม่หยุดสิ่งใด และไม่ต้องระบุเหตุผล
- **การปฏิเสธเป็นการใช้ผิด:** ผู้เก็บที่ปฏิเสธ ถ่วงเวลา หรือคิดเงินเกินสำหรับคำขอสำเนารับรองเป็นการใช้การเก็บผิดตาม [§8.4 การเก็บไม่ใช่การถ่วงเวลาหรือกรรมสิทธิ์](#84-custody-is-not-delay-and-custody-is-not-ownership)

**ต่อไป:** การวัดคำถาม 2 ดำเนินต่อใน [Subcore 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it) เริ่มที่ [Subcore 10-D — section 3 — Question 2: how good or bad was it?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it)

