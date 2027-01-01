<!-- locale: th -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 เปรียบเทียบชั้นระบบ

*กล่าวอย่างง่าย อ่านจากชั้น A ลงไปและหยุดที่ชั้นแรกที่ผ่านการทดสอบใดก็ตาม หากไม่มี ระบบอยู่ชั้น P แล้วอ่านการทดสอบเต็ม*

ตารางนี้สรุปการทดสอบตามมิติ การทดสอบเต็มใน [§5 การทดสอบชั้นระบบ](#5-the-system-class-tests) ใช้บังคับ

| ชั้นระบบ | ความเสี่ยง | ผลกระทบ | การพึ่งพา |
|--------------|------|--------|------------|
| **ชั้น A** | อย่างน้อย 25 LEQU ต่อปี หรือที่น่าเชื่อถือ [ความเสี่ยงต่อการดำรงอยู่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) ที่ระบบก่อได้เอง หรือไม่มีสิ่งใดที่เป็นอิสระจากระบบหยุดได้ทัน | ความล้มเหลวทำให้สูญเสียเงื่อนไขการอยู่รอดโดยตรง (นับเมื่อรวมกับการทดสอบการพึ่งพาเท่านั้น) | ไม่มีสิ่งทดแทนที่ใช้ได้ในกรอบเวลาการอยู่รอด (นับร่วมกับการทดสอบผลกระทบเท่านั้น) |
| **ชั้น B** | อย่างน้อย 5 LEQU ต่อปี หรือส่วนสนับสนุนสำคัญต่อความเสี่ยงที่น่าเชื่อถือ [ความเสี่ยงต่อการดำรงอยู่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) ที่ต้องอาศัยความล้มเหลวอิสระอีกอย่างและมาตรการอิสระหยุดได้ทัน | ความล้มเหลวหยุดหน้าที่หลักของผู้พึ่งพา แต่ลำพังไม่ทำให้สูญเสียเงื่อนไขการอยู่รอดทันที (นับร่วมกับการทดสอบการพึ่งพาเท่านั้น) | จำเป็นต่อการทำงานปกติของผู้พึ่งพา แต่ยังทดแทนได้ในกรอบเวลาการอยู่รอด (นับร่วมกับการทดสอบผลกระทบเท่านั้น) |
| **ชั้น C** | อย่างน้อย 1 LEQU ต่อปี หรือศักยภาพข้ามสาขา [ความล้มเหลวแบบลูกโซ่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) | กำหนดการประสานงานระหว่างประชากรหรือสถาบันอย่างสำคัญ หรือมีผลสำคัญถึงหลายชุมชน | การพึ่งพากว้างขวาง ยั่งยืน และทดแทนยากในประชากร องค์กร หรือระบบขนาดใหญ่ |
| **ชั้น L** | อย่างน้อย 1/5 LEQU ต่อปี | ผลสำคัญนอกหน่วยส่วนตัว แต่จำกัดในท้องถิ่นและควบคุมได้ | การพึ่งพาภายนอกที่สำคัญ แต่จำกัดและทดแทนได้ |
| **ชั้น P** (ต้องครบทั้งสาม) | ต่ำกว่า 1/5 LEQU ต่อปี | ผลอยู่ส่วนตัวหรือต่ำกว่าทุกเกณฑ์ของ [สาระสำคัญเฉพาะด้าน](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) | ไม่มีการพึ่งพาภายนอกที่สำคัญ |

<a id="cs-local-systemic-classification-language"></a>
**“เชิงระบบ” ในที่นี้ (การจัดประเภท):** ในบัญชีชั้นผลกระทบนี้ **“เชิงระบบ”** หมายถึงศักยภาพข้ามสาขา [ความล้มเหลวแบบลูกโซ่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) ข้ามผู้พึ่งพา มิใช่เพียงผลขนาดใหญ่หรือแพร่หลาย การใช้คำนี้**ต่างจาก**อีกสองสิ่ง:

- ความต่อเนื่อง [เชิงระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) และ [สาระสำคัญเชิงระบบ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality), ซึ่งมีความหมายด้านปฏิสัมพันธ์และการขยายผล
- กรอบเวลาข้อพิพาท**ระดับ A/B/C/L/P** ใน [บทที่สิบหก §5 การแก้ไขทันท่วงที ระดับสาระสำคัญ และวินัยต้านความล่าช้า](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline), ซึ่งเทียบกันเพียงตัวอักษร
