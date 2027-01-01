<!-- locale: th -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 23f07ff1e48edf03cb20eb532d032a27e4ed860e719a71399551daf1bf4f95b6 -->
<!-- source-title: 3. How to Classify a System -->
<!-- source-anchor: #3-how-to-classify-a-system -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="3-how-to-classify-a-system"></a>
### 3. วิธีจัดประเภทระบบ

<details>
<summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>

- ต้นทาง: [อนุบท 8-B การประเมินการรับรองความสอดคล้องของระบบ](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- อ่านร่วมกับ:
  - [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [ความล้มเหลวแบบลูกโซ่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
  - [ผลกระทบที่มีสาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); และ
  - [การพึ่งพา](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency).

</details>

<br>

*กล่าวอย่างง่าย รัฐธรรมนูญกำหนดว่าสิ่งที่เกี่ยวข้องกับระบบมีความสำคัญเพียงใด ให้กำหนดขอบเขต ประเมินความเสี่ยง ผลกระทบ และการพึ่งพาร่วมกัน ใช้การประเมินกับสภาพการทำงานจริง และยกระดับถึงชั้นสูงสุดที่สภาพนั้นกำหนด ทุกระบบมีชั้นระบบและประเภทการพึ่งพา โดยชั้นกำหนดการตรวจสอบและหน้าที่ทั่วรัฐธรรมนูญ*

จัดประเภทระบบตามลำดับนี้:

1. **ประเมินระบบ:**
   - **ขอบเขต** ([§3.1 ขอบเขตระบบ](#31-system-boundaries)): กำหนดรอบสิ่งที่ระบบส่งผลจริง
   - **มิติ** ([§3.2 มิติการจัดประเภท](#32-classification-dimensions)): ประเมินความเสี่ยง ผลกระทบ และการพึ่งพาร่วมกันภายใต้สภาพจริง
2. **กำหนดชั้นระบบ:** เปรียบเทียบผลกับการทดสอบแต่ละชั้น ([§4 การกำหนดชั้นระบบ](#4-finding-the-system-class)).
3. **บันทึกผลทั้งสอง:** ชั้นผลกระทบและประเภทการพึ่งพา ([§6 ประเภทการพึ่งพา (Dep-A–P)](#6-dependency-types-dep-ap)).
