<!-- locale: th -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. การกำหนดชั้นระบบ

<details>
<summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>

- **การส่งต่อหัวข้อ:**
  - [§3](#3-how-to-classify-a-system) (*วิธีจัดประเภทระบบ* — บทที่สาม (*คำนิยามพื้นฐาน*) กำหนดความหมาย อนุบทนี้นำไปใช้).
  - [§6](#6-dependency-types-dep-ap) (*ประเภทการพึ่งพา* — เป็นแกนคู่กับบัญชีนี้).
- **ปลายทาง:**
  - **กฎสำหรับแต่ละชั้นระบบ:** [§5 การทดสอบชั้นระบบ](#5-the-system-class-tests).
  - **สิ่งที่ตามมาจากชั้นระบบ:** [§7 หน้าที่ของแต่ละชั้นระบบ](#7-duties-for-each-system-class); [§8 การจัดประเภทใหม่](#8-reclassification).
- **อ่านร่วมกับ:**
  - **คำนิยาม:**
    - [ผลกระทบที่มีสาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [สาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [การกำกับดูแลตามการจัดประเภท](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **คำศัพท์การดำเนินการ:**
      - [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [การพึ่งพา](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [ความล้มเหลวแบบลูกโซ่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [ความเสี่ยงต่อการดำรงอยู่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [เชิงระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [สาระสำคัญเชิงระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [บันทึกการจัดประเภทระบบ](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **ส่วนที่เกี่ยวข้อง:**
    - [บทที่สิบหก §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*ระดับสาระสำคัญของเวที A/B/C/L/P เทียบเพียงตัวอักษร*).
    - [อนุบท 9-A §6 การจัดประเภทในฐานะผู้ดูแล](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS ตามชั้นผลกระทบและ Dep-A / Dep-B ชั้น C มีเงื่อนไข).

</details>

<br>

*กล่าวอย่างง่าย นี่คือขั้นที่ 2 ของการจัดประเภทระบบ เริ่มจากผลความเสี่ยง เปรียบเทียบกับแต่ละชั้น และเลือกชั้นสูงสุดที่ตรง*

ส่วนนี้นำความเสี่ยง ผลกระทบ และการพึ่งพาที่ประเมินตาม [§3 วิธีจัดประเภทระบบ](#3-how-to-classify-a-system) แล้วหาชั้น**ผลกระทบ**ของระบบ ได้แก่ ความรุนแรงและลักษณะเชิงโครงสร้างของผลและหน้าที่ร่วมตามระดับที่ระบบรับ ให้ทำตามลำดับนี้:

1. **ทดสอบความเสี่ยงก่อน:** LEQU ที่เสี่ยงต่อปีกำหนดชั้นต่ำสุด ([§4.1 เส้นความเสี่ยง](#41-risk-line)).
2. **ใช้การทดสอบอื่น:** เริ่มจากชั้น A ([§5.1 ชั้น A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) แล้วลดลงถึงชั้น P ([§5.5 ชั้น P](#55-class-p-personal-private-use-isolated-and-experimental-systems)).
3. **เลือกชั้นสูงสุดที่ใช้ได้:** เมื่อหลายชั้นอาจตรง ให้ใช้การจัดประเภท**สูงสุดที่ใช้ได้** เมื่อความเสี่ยงที่น่าเชื่อกระทบสิ่งต่อไปนี้
   - **สำคัญต่อการอยู่รอด** ระบบ
   - **ขั้นพื้นฐาน** โครงสร้างพื้นฐาน
   - **ขนาดใหญ่** ความเป็นอยู่ที่ดีของสิ่งมีความรู้สึก
4. **เมื่อไม่แน่นอน:** กำกับดูแลตามชั้นสูงสุดที่เป็นไปได้จนกว่าจะคลี่คลาย ([CS-8.305 §1.2 การจัดประเภทและความเสี่ยงต่อการดำรงอยู่](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
