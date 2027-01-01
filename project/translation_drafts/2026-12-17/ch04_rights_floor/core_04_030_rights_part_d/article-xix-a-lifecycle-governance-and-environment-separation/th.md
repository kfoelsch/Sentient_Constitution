<!-- locale: th -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: f43019ac15498f991dbe981f04a26d5e44188b8830241d777a79c41092dc6c01 -->
<!-- source-title: Article XIX-A: Lifecycle Governance and Environment Separation -->
<!-- source-anchor: #article-xix-a-lifecycle-governance-and-environment-separation -->
<!-- translation-status: AI-assisted, unreviewed -->

#### มาตรา XIX-A: การกำกับดูแลวงจรชีวิตและการแยกสภาพแวดล้อม
<details>
<summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>

- หลักการต้นทาง: บทที่สอง
  - [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [ซับคอร์ 8-B §4 การประเมินการรับรองทั้งระบบ](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ต่อเนื่องถึง
  - [ซับคอร์ 8-B §6 การประเมินสิทธิขั้นพื้นฐานและโดเมน](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), และ
  - [บทที่สอง §20 การประยุกต์แบบบูรณาการ](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">คำจำกัดความ (O · M · A · C)</span></strong></summary>

- [ธรรมาภิบาลตามระดับการจัดประเภท](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [ความรับผิดรับชอบ](definitions/subcore_03.apex_accountability_leg.md#accountability) · [O](definitions/subcore_03.apex_accountability_leg.md#accountability) · [M](definitions/subcore_03.apex_accountability_leg.md#accountability-m) · [A](definitions/subcore_03.apex_accountability_leg.md#accountability-a) · [C](definitions/subcore_03.apex_accountability_leg.md#accountability-c)

</details>

<br>

*กล่าวโดยง่าย: ยิ่งระบบมีความสำคัญมากเท่าใด ก็ยิ่งต้องแยกเวอร์ชันที่กำลังสร้าง ทดสอบ และใช้งานจริงออกจากกันอย่างเข้มงวดมากขึ้น สำหรับระบบที่สำคัญที่สุด หมายถึงห่วงโซ่สภาพแวดล้อมแยกจากกันครบถ้วน สำหรับระบบท้องถิ่นขนาดเล็ก หมายถึงการแยกให้เพียงพอเพื่อไม่ให้การเปลี่ยนแปลงที่ผิดพลาดทำลายสิ่งที่ผู้เข้าร่วมมีอยู่ในระบบ ไม่ว่าอย่างไร ห้ามใช้สิ่งใดที่ทำงานอยู่นอกเวอร์ชันใช้งานจริงเพื่อหลบเลี่ยงมาตรการคุ้มครองของเวอร์ชันนั้น*

มาตรานี้กำหนดขั้นต่ำสำหรับความสมบูรณ์ของสภาพแวดล้อม:

- **ระบบ Class A, Class B และ Class C — แยกเต็มรูปแบบ:** ระบบเหล่านี้ ซึ่งจัดประเภทภายใต้ **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*กลไกจัดประเภทระบบ*) และ [Subcore 8-A — การจัดประเภทระบบ](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** ต้องทำงานในสภาพแวดล้อมแยกจากกัน เช่น:
  - การพัฒนา;
  - การทดสอบ;
  - ขั้นเตรียมใช้งาน;
  - การใช้งานจริง (“production”); และ
  - โครงการนำร่อง ตามความเหมาะสม

  สภาพแวดล้อมเหล่านี้ต้องมี:
  - กฎเป็นลายลักษณ์อักษรเกี่ยวกับการย้ายการเปลี่ยนแปลงจากสภาพแวดล้อมหนึ่งไปยังอีกสภาพแวดล้อมหนึ่ง;
  - การแยกสภาพแวดล้อมออกจากกันจริง; และ
  - มาตรการควบคุมเพื่อไม่ให้สิ่งใดที่ทำงานอยู่นอกสภาพแวดล้อมใช้งานจริงหลบเลี่ยงมาตรการคุ้มครองของสภาพแวดล้อมนั้นได้
- **ระบบ Class L — การแยกตามสัดส่วน:** ระบบ Class L ไม่จำเป็นต้องมีห่วงโซ่สภาพแวดล้อมแยกครบถ้วน ผู้ดำเนินการอาจสร้าง ทดสอบ และเปลี่ยนแปลงระบบ ณ ที่เดิม รวมถึงเปลี่ยนกฎ เนื้อหา การตั้งค่า และโค้ดบ่อยครั้ง แต่ต้อง:
  - ตรวจสอบการเปลี่ยนแปลงแต่ละครั้งให้เพียงพอก่อนหรือขณะเริ่มใช้งาน เพื่อค้นหาอันตรายต่อผู้เข้าร่วมที่คาดการณ์ได้อย่างสมเหตุสมผล;
  - ปกป้องข้อมูล ตัวตน และสิ่งมีค่าที่ผู้เข้าร่วมมีอยู่ในระบบจากความเสียหายที่เกิดจากการเปลี่ยนแปลงที่ผิดพลาดหรือเชิงทดลอง เช่น เก็บสำรองข้อมูลที่กู้คืนได้; และ
  - ไม่ใช้เวอร์ชันทดสอบหรือทดลองเพื่อหลบเลี่ยงมาตรการคุ้มครองที่ใช้กับระบบจริง
- **ระบบ Class P:** ระบบ Class P ที่จัดประเภทอย่างถูกต้องอยู่ภายใต้ **Article XXIII** (*นวัตกรรม การทดลอง และเสรีภาพในการสร้างสรรค์*) ตราบเท่าที่ยังคงถูกควบคุมให้อยู่ในขอบเขต
