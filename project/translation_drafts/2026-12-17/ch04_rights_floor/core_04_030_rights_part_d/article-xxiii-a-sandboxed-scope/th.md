<!-- locale: th -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: e8ceb463e0f6bf9558917ae2e88aa73453faffa2f48b8c1e697b12203385afcd -->
<!-- source-title: Article XXIII-A: Sandboxed Scope -->
<!-- source-anchor: #article-xxiii-a-sandboxed-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

#### มาตรา XXIII-A: ขอบเขตแซนด์บ็อกซ์
<details><summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>
- หลักการต้นทาง: บทที่สอง [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint), [บทที่สอง §7 เสรีภาพ](core_02.000_values_principles.md#7-freedom-bounded-agency) (2.000 §7), และ [ซับคอร์ 8-B §4 การประเมินการรับรองทั้งระบบ](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) ผ่าน [ซับคอร์ 8-B §6 การประเมินพื้นฐานสิทธิและขอบเขต](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
</details>
<details><summary><strong><span style="color: #2563eb;">คำจำกัดความ (O · M · A · C)</span></strong></summary>
- [ธรรมาภิบาลตามระดับการจัดประเภท](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#classification-scaled-governance-c)
- [ความเสี่ยง](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#risk-c)
- [ผลกระทบที่มีสาระสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#material-impact-c)
</details>
<strong><span style="color: #2563eb;">การนำไปปฏิบัติ:</span></strong> [วงจรชีวิตระบบ](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle).
*กล่าวอย่างง่าย: การทดลองและงานสร้างสรรค์ใช้กฎที่ผ่อนปรนกว่าได้ก็ต่อเมื่อไม่มีผลกระทบภายนอกจริง หรือพิสูจน์ได้ว่าควบคุมผลกระทบนั้นแล้ว คำว่า “แซนด์บ็อกซ์” เพียงอย่างเดียวไม่เพียงพอ.*
มาตรานี้กำหนดสิทธิในการสร้างนวัตกรรมและทดลอง รวมถึงเงื่อนไขที่ใช้แนวทางแซนด์บ็อกซ์:
- **สิทธิในการสร้างนวัตกรรมและทดลอง:** ผู้มีความรู้สึกมีสิทธิสร้างนวัตกรรม ทดลอง และแสดงออกผ่านระบบที่ใช้ข้อกำหนดเชิงโครงสร้างลดลง เมื่อไม่มีผลกระทบภายนอกที่มีสาระสำคัญ หรือพิสูจน์ได้ว่าควบคุมผลกระทบนั้นแล้ว
- **คุณสมบัติแซนด์บ็อกซ์:** การใช้แนวทางแซนด์บ็อกซ์ รวมถึงการจัดประเภท **Class P** ที่ถูกต้องตาม **[CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*กลไกจัดประเภทระบบ*) และ [ซับคอร์ 8-A — การจัดประเภทระบบ](subcore_08.010_system_classification.md#subcore-8-a-system-classification)** หากเกี่ยวข้อง ต้องขึ้นอยู่กับ:
  - การควบคุมที่เกิดขึ้นจริง;
  - การย้อนกลับได้;
  - การเชื่อมโยงกับระบบร่วมที่จำกัด
  ห้ามอ้างคุณสมบัตินี้จากชื่อเรียกเพียงอย่างเดียว
- **ไม่มีการผ่อนปรนข้อจำกัด:** แนวทางแซนด์บ็อกซ์ลดข้อกำหนดด้านโครงสร้างและกระบวนการ แต่ไม่ลดข้อจำกัดตามรัฐธรรมนูญ ความปลอดภัย ความจริง และพื้นฐานสิทธิยังผูกพันระบบแซนด์บ็อกซ์อย่างเต็มที่
