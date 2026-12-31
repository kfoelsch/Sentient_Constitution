<!-- locale: th -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: 35960ab8baf977553ff6fb60be30e637056030028680c102325f5cf394efaf9f -->
<!-- source-title: Article XIX-B: Progressive Deployment and Reversibility -->
<!-- source-anchor: #article-xix-b-progressive-deployment-and-reversibility -->
<!-- translation-status: AI-assisted, unreviewed -->

#### มาตรา XIX-B: การนำระบบใช้งานเป็นลำดับขั้นและความสามารถในการย้อนกลับ
<details>
<summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>

- หลักการต้นทาง: บทที่สอง
  - [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 หลักการจัดการข้อแลกเปลี่ยน](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles), และ
  - [Subcore 8-B §4 การประเมินการรับรองทั้งระบบ](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ผ่าน
  - [Subcore 8-B §6 การประเมินสิทธิขั้นพื้นฐานและขอบเขต](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>

<details>
<summary><strong><span style="color: #2563eb;">คำจำกัดความ (O · M · A · C)</span></strong></summary>

- [ความสามารถในการย้อนกลับ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [ความได้สัดส่วน](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#proportionality-c)

</details>

<br>

*โดยสรุป: ระบบที่สำคัญต้องเผยแพร่การเปลี่ยนแปลงเป็นขั้นตอน บันทึกแต่ละขั้น และคงวิธีย้อนกลับไว้ ระบบท้องถิ่นขนาดเล็กอาจเปลี่ยนบ่อยและรวดเดียวได้ หากแจ้งผู้เข้าร่วม ย้อนแก้การเปลี่ยนแปลงที่เป็นอันตรายได้อย่างรวดเร็ว และไม่ทำให้ผู้เข้าร่วมสูญเสียสิ่งที่สั่งสมไว้โดยไม่มีคำเตือน หากย้อนกลับทั้งหมดไม่ได้ ต้องมีแผนจำกัดความเสียหายหรือชดเชยสิ่งที่สูญเสียไป*

สำหรับระบบ **Class A, Class B และ Class C** การเปลี่ยนแปลงที่ขยายผลกระทบของระบบหรือทำให้ผู้อื่นพึ่งพาระบบมากขึ้น ต้องดำเนินไปเป็นขั้นตอนที่มีการบันทึก แต่ละขั้นต้องมีเหตุผลและบันทึกเป็นลายลักษณ์อักษร ปฏิบัติตาม **[CS-4.345 — วงจรชีวิตของระบบ](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)** และมีวิธีย้อนกลับและจำกัดผลของการเปลี่ยนแปลงเมื่อทำได้

- **การเปลี่ยนแปลงบ่อย (Class L):** ระบบ Class L อาจเผยแพร่การเปลี่ยนแปลงบ่อย แม้ทุกวัน และไม่จำเป็นต้องทยอยใช้งาน หาก:
  - แจ้งผู้เข้าร่วมเกี่ยวกับการเปลี่ยนแปลงที่มีผลสำคัญต่อพวกเขา—สิ่งที่ทำได้ สิ่งที่ครอบครอง หรือกติกาที่ใช้เล่นหรือทำงาน—ไม่ช้ากว่าเวลาที่การเปลี่ยนแปลงมีผล (โดยทั่วไปบันทึกการเปลี่ยนแปลงสาธารณะก็เพียงพอ);
  - สามารถย้อนกลับหรือแก้ไขการเปลี่ยนแปลงที่เป็นอันตรายได้อย่างรวดเร็ว;
  - การเปลี่ยนแปลงไม่พรากสิ่งที่ผู้เข้าร่วมได้รับหรือสร้างสะสมไว้ เช่น ความก้าวหน้า สถานะ สิ่งของมีค่า หรือชื่อเสียง โดยไม่มีการแจ้งและช่องทางโต้แย้ง; และ
  - การเปลี่ยนแปลงที่ทำให้ผลของระบบเกินขอบเขตที่กำหนด หรือทำให้ผู้เข้าร่วมพึ่งพาระบบจนถอนตัวได้ยาก ต้องนำไปสู่การประเมินชั้นของระบบใหม่ตาม **CS-8.305** (*กลไกการจัดประเภทระบบ*) และ **Subcore 8-A** (*การจัดประเภทระบบ*) จนกว่าจะเสร็จสิ้นการทบทวน การเปลี่ยนแปลงนั้นต้องปฏิบัติตามกฎของชั้นที่สูงกว่า
- **วิธีย้อนกลับ (ทุกชั้น):** ระบบต้องมีวิธีแก้ไขความเสียหายให้ได้สัดส่วนกับความเสียหายที่อาจก่อ วิธีดังกล่าวรวมถึง:
  - ย้อนกลับ;
  - จำกัดผลกระทบ; และ
  - ฟื้นฟูหรือชดเชยสิ่งที่สูญเสียไป เมื่อไม่อาจย้อนกลับทั้งหมดได้

  สำหรับระบบ Class L การเก็บเวอร์ชันก่อนหน้า หรือสำรองข้อมูลที่กู้คืนได้ มักเพียงพอ
- **เมื่อการเผยแพร่อาจทำให้แก้ไขไม่ได้ (ทุกชั้น):** หากการเผยแพร่อาจก่อ [ความเสียหายที่ย้อนคืนไม่ได้](definitions/subcore_03.accountability_harm_and_proportionality.md#defa16-irreversible-harm) หรือขัดขวางถาวรต่อการฟื้นฟูสิทธิขั้นพื้นฐานหรือข้อกำหนดตามรัฐธรรมนูญอื่น ห้ามดำเนินการโดยไม่มีมาตรการป้องกันก่อนเผยแพร่ที่เข้มงวดขึ้น—แสดงความจำเป็น เหตุที่ไม่มีทางเลือกที่ย้อนกลับได้ และมาตรการที่จำกัดความเสี่ยง—พร้อมเปิดเผยเหตุผลเป็นลายลักษณ์อักษรแก่ผู้มีส่วนได้เสียที่ได้รับผลกระทบก่อนเผยแพร่ ตาม [บทที่สอง §12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) (*หลักการจัดการข้อแลกเปลี่ยน*) และ [ความสามารถในการย้อนกลับ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) ในบทที่สาม.
