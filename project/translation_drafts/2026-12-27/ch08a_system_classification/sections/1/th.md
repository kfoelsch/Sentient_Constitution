<!-- locale: th -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. วัตถุประสงค์ บทบาท และขอบเขต

<details>
<summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>

- ต้นทาง: [บทที่แปด การรับรองความสอดคล้องของระบบ](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000); [อนุบท 8-B การประเมินการรับรองความสอดคล้องของระบบ](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- อ่านร่วมกับ:
  - [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [ผลกระทบที่มีสาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [การพึ่งพา](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency); และ
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*กลไกการจัดประเภทระบบ*).

</details>

<br>

*กล่าวอย่างง่าย ไฟล์นี้ระบุความสำคัญที่เกี่ยวข้องกับระบบ ทุกระบบได้ชั้นผลกระทบและประเภทการพึ่งพาตามผลจริง ชั้นระบบกำหนดระดับการตรวจสอบ หน้าที่ และการดูแลทั่วรัฐธรรมนูญ*

**วัตถุประสงค์:** อนุบท 8-A กำหนดมาตรฐานรัฐธรรมนูญเดียวในการจัดประเภทระบบตามความเสี่ยง ผลกระทบ และการพึ่งพาจริง ให้หน้าที่ การกำกับดูแล และการดูแลตามความรับผิดชอบสอดคล้องกับสิ่งที่มีความสำคัญ

**บทบาท:** ตำแหน่ง:

- [บทที่แปด การรับรองความสอดคล้องของระบบ](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) และ [อนุบท 8-B — การรับรองความสอดคล้องของระบบ — การประเมิน](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) ใช้การจัดประเภทระบบกับการรับรองและการทบทวน
- [บทที่สาม คำนิยามพื้นฐาน](core_03.000_definitions_home.md#chapter-three-foundational-definitions) กำหนดคำนิยามมาตรฐานของ *ความเสี่ยง*, *ผลกระทบที่มีสาระสำคัญ*, และ *การพึ่งพา*; อนุบทนี้กำหนดวิธีจัดประเภทระบบโดยใช้ความหมายเหล่านั้น
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*กลไกการจัดประเภทระบบ*) กำหนดขั้นตอนบันทึก เปิดเผย ตรวจสอบ และคัดค้านการจัดประเภท §9 (*กระบวนการคัดค้านการจัดประเภทแบบเบา*) กำหนดวิธีดำเนินข้อคัดค้านเกี่ยวกับ [สาระสำคัญเฉพาะด้าน](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) ดำเนินไปตามช่องทางนั้น
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*การดูแลระบบสำคัญ*) กำหนดหน้าที่ผู้ดูแล [อนุบท 9-A §6 การจัดประเภทในฐานะผู้ดูแล](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) ตัดสินว่าใครเป็นผู้ดูแล

**ขอบเขตอนุบท:** อนุบทนี้ครอบคลุม

- **การจัดประเภทระบบ:**
  - [§3 วิธีจัดประเภทระบบ](#3-how-to-classify-a-system) กำหนดขั้นตอน ขอบเขตระบบ มิติหลัก (ความเสี่ยง ผลกระทบ การพึ่งพา และผลรวม) กรอบเวลารอดชีวิต ความสำคัญเชิงปฏิบัติการ และพลวัตตามเวลาและเชิงปฏิปักษ์;
  - [§4 การกำหนดชั้นระบบ](#4-finding-the-system-class) กำหนดลำดับการทดสอบ กฎชั้นสูงสุดที่ใช้ได้ และเส้นความเสี่ยง พร้อมเปรียบเทียบชั้นผลกระทบทั้งห้าตามความเสี่ยง ผลกระทบ และการพึ่งพา;
  - [§5 การทดสอบชั้นระบบ](#5-the-system-class-tests) ระบุการทดสอบเต็มสำหรับ **ชั้น A**, **ชั้น B**, **ชั้น C**, **ชั้น L**, และ **ชั้น P**;
  - [§6 ประเภทการพึ่งพา (Dep-A–P)](#6-dependency-types-dep-ap) นิยามประเภทการพึ่งพามาตรฐาน (**Dep-A** ถึง **Dep-P**);
- **หน้าที่และการจัดประเภทใหม่:**
  - [§7 หน้าที่ของแต่ละชั้นระบบ](#7-duties-for-each-system-class) ชี้หน้าที่ตามระดับซึ่งกำหนดโดย [อนุบท 8-G หน้าที่ตามชั้นระบบ](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) กำหนด;
  - [§8 การจัดประเภทใหม่](#8-reclassification) กำหนดเวลาประเมินใหม่ ความลึกของการประเมิน สิ่งที่ยกระดับระบบ และวิธีที่คนภายในรายงานการข้ามเส้น;
- **ข้อคัดค้านและตัวอย่าง:**
  - [§9 กระบวนการคัดค้านการจัดประเภทแบบเบา](#9-light-classification-challenge-procedure) กำหนดวิธีคัดค้านการจัดประเภทโดยไม่ปิดใครลง และ
  - [§10 ตัวอย่างการใช้ทั่วไป](#10-ordinary-application-examples) แสดงการใช้การทดสอบกับตลาด แพลตฟอร์ม และตัวกลางอื่น
