<!-- locale: th -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: f7393408e3393d210dc9575f56d7a3cfc955af67c53c8843609be3ec356517af -->
<!-- source-title: 8. Handling a Standing Record -->
<!-- source-anchor: #8-handling-a-standing-record -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="8-handling-a-standing-record"></a>

### 8. การจัดการบันทึกสถานะ

<details>
<summary><strong><span style="color: #2563eb;">เส้นทางอ้างอิง</span></strong></summary>

- ต้นทาง:
  - **ไฟล์นี้:**
    - [§7](#7-record-custody-and-opening-authority) (*ผู้ถือแต่ละที่นั่งและผู้ถูกกันออก*);
    - [§4.2](#42-silence-is-the-default) (*ตัวกระตุ้นยืนยันแล้ว การแจ้งผู้ถูกบันทึก*);
    - [§6.1](#61-minimum-record-contents) (*เนื้อหาขั้นต่ำ สถานะทบทวน*);
    - [§6.4](#64-versioning) (*การจัดการรุ่น*);
  - **หลักฐาน:**
    - [Evidence Preservation](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) (*สายการเก็บหลักฐาน*)
- องค์ประกอบสี่: **ความรับผิดชอบ** (ผู้รับผิดแต่ละรายการ) **การกำกับ** (ไม่ตรวจข้ออ้างตนเอง) เป้าหมายหลัก **ความรุ่งเรือง** และ **ความต่อเนื่อง**
- อ่านร่วม:
  - **หลักฐานและเจตนาดี:**
    - [Subcore 3-C §7](subcore_03.030_burden_traceability_verification.md#7-compliance-evidence-standard) (S3-C §7) (*มาตรฐานหลักฐานที่ที่นั่งตรวจสอบใช้กับคำกล่าวผู้บันทึกและฝ่าย*);
    - [Good Faith](definitions/subcore_03.oversight_truth_and_publication.md#defa-i4-good-faith) (*สันนิษฐานความตรงไปตรงมา ไม่ใช่ความถูกต้อง*);
  - **ข้อทักท้วง:**
    - [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) และ
    - [Article XVII-A](core_04.030_rights_part_d.md#article-xvii-a-reliability-and-trustworthiness-baseline) (*ข้อทักท้วงบันทึกสถานะถูกลงและส่งต่อก่อนการยื่นใด ๆ*);
    - [Chapter Fifteen §5](core_15.000_forum.md#5-forum-cases-intakes-seats-records-and-contests) (15.000 §5) (*ข้อพิพาทบันทึกสถานะเมื่อถึงเวที*);
  - **เวลาและสำเนา:**
    - [Chapter Sixteen §5](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (*เวลาระดับที่การเก็บยืดไม่ได้*) และ
    - [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*การทำงานร่วม การพกพา และความสมบูรณ์ในการออก*) (*สิ่งที่สำเนาบันทึกของตนอาจละได้*);
    - [Article XXX-C](core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor) (*การแก้ไขทันเวลาและขั้นต่ำต้านล่าช้า*) และ
    - [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) (*บันทึกจำเป็นและที่เก็บสำรองกายภาพ*)
- ปลายทาง: [Subcore 10-D §3 Question 2 measures only Standing Records entered under §7 and this section](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*ผลคำถาม 3 ติดตามถึงบันทึกที่ระบุที่มาได้*)

</details>

<br>

*กล่าวโดยง่าย เมื่อกำหนดผู้เก็บแล้ว มีกฎห้าข้อสำหรับผู้มีความรู้สึกและสำนักงานที่ถือบันทึกสถานะ คำกล่าวของผู้บันทึกเดิมเป็นหลักฐานให้ชั่งน้ำหนัก เป็นคำตัดสินไม่ได้ ([§8.1 คำกล่าวของผู้บันทึกเป็นข้อมูลนำเข้า](#81-recorder-statements-are-inputs)) ทุกการเปลี่ยนแปลงระบุผู้ทำ อำนาจ และผู้ร้องขอ ([§8.2 การลงรายการพร้อมระบุผู้ทำ](#82-attributed-entry)) เมื่อมีข้อทักท้วงให้บันทึกและส่งต่อในวันที่ได้รับ ([§8.3 ข้อทักท้วงที่ได้รับต่อบันทึกสถานะ](#83-challenge-received-on-the-standing-record)) ปัญหาการเก็บไม่ใช่เหตุให้รอ และการเก็บไม่ใช่กรรมสิทธิ์ ([§8.4 การเก็บไม่ใช่การถ่วงเวลาหรือกรรมสิทธิ์](#84-custody-is-not-delay-and-custody-is-not-ownership)) บันทึกระดับสูงมีสำรองทางกายภาพหลายภูมิภาค และทุกคนขอสำเนาทางกายภาพที่รับรองแล้วของตนได้ตามต้นทุน ([§8.5 สำรองทางกายภาพและสำเนารับรอง](#85-physical-backup-and-certified-copies)).*

