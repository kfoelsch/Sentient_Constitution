<!-- locale: th -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: cdfb4ff7442fd477fbbc8ad9b5089f71cb030b08c57f6793d28902ffc112025d -->
<!-- source-title: Article II-F: Continuity and Operator Shutdown -->
<!-- source-anchor: #article-ii-f-continuity-and-operator-shutdown -->
<!-- translation-status: AI-assisted, unreviewed -->

#### มาตรา II-F: ความต่อเนื่องและการยุติบริการของผู้ดำเนินการ

<details>
<summary><strong><span style="color: #2563eb;">บทที่เกี่ยวข้อง</span></strong></summary>

การเยียวยาตามบท II ใช้แนวทางตีความต้นบท รวมถึงการคัดค้าน การเยียวยา ความยุติธรรม และการส่งต่อคดี [§2.1.3](#213-interpretive-hubs) · XVII-A · XVII-B · XXIX
</details>

<details>
<summary><strong><span style="color: #2563eb;">การสืบย้อน</span></strong></summary>

- ต้นทาง: หลักการ: บทที่สอง
  - [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 หลักการแลกเปลี่ยนแกนกลาง](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)
  - [Subcore 8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
  - [Subcore 8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- อ่านร่วมกับ: [II-E](#article-ii-e-data-handling-and-network-dependency) · เส้นทางเปิดเผยและส่งออกที่บทนี้อาศัย
- อ่านร่วมกับ: **CJS-3.130 §17** (*เงื่อนไขการทำงานร่วมกัน การพกพา และความสมบูรณ์ของการออก*) · **CJS-3.130 §18** (*เงื่อนไขการเก็บข้อมูลและความสมบูรณ์ตลอดวงจรชีวิต*).
- อ่านร่วมกับ: [2.050 §19.6](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes) (2.050 §19.6).
- อ่านร่วมกับ: [13.000 §5.1](core_13.000_final_effect_restoration_enforcement.md#51-remediation-capacity-and-funding) (13.000 §5.1) · [บทที่สิบสาม §5.4 อำนาจป้องกันการหลบเลี่ยงและตรวจสอบเบื้องหลัง](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority).
</details>

<details>
<summary><strong><span style="color: #2563eb;">คำจำกัดความ (O · M · A · C)</span></strong></summary>

- [การพึ่งพา](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [ความรับผิดชอบข้ามรุ่น](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [O](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [M](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [A](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [C](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-c)
- [ความมีนัยสำคัญ](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [ความประมาท](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-c)

</details>

<br>

*กล่าวอย่างง่าย: ผู้ดำเนินการต้องวางแผนการปิดบริการ แจ้งล่วงหน้าอย่างเป็นธรรมและให้เวลาย้ายเมื่อเกิดขึ้น และการล้มละลายหรือขายกิจการไม่ลบล้างหน้าที่เหล่านี้*

มาตรานี้กำหนดหน้าที่ด้านความต่อเนื่องของผู้ดำเนินการก่อน ระหว่าง และหลังการปิดบริการ:
- **การวางแผนความต่อเนื่อง:** สำหรับหมวดผลิตภัณฑ์ที่มีการพึ่งพาสูงและถูกรวมไว้ ผู้ดำเนินการต้องมีแผนที่ใช้ได้จริงหากบริการหยุดหรือผู้ดำเนินการถอนตัว ตัวอย่างเช่น การฝากทรัพย์ไว้ในเอสโครว์ การส่งมอบให้ผู้สืบทอด โหมดในเครื่องหรือระหว่างเพื่อน ระบบส่งออก และคำมั่นเทียบเท่า มาตรการเหล่านี้ต้องป้องกันการผลักภาระความเสียหายระยะยาวให้ผู้มีความรู้สึกหรือกักพวกเขาไว้ในผลิตภัณฑ์ที่ใช้ไม่ได้ และต้องเป็นไปตามความรับผิดชอบระหว่างรุ่นและมาตรา I-C
- **การปิดบริการ:** การยุติบริการที่มีสาระสำคัญต้องมีการแจ้งเป็นเอกสาร ช่วงเวลาเปลี่ยนย้ายหรือดำเนินงานขั้นต่ำที่ได้สัดส่วน และการส่งออกหรือส่งมอบข้อมูลสำคัญต่อความต่อเนื่องที่ใช้ได้จริงตามช่องทางส่งออกที่เปิดเผยไว้ตามมาตรา II-E โดยเก็บข้อมูลตลอดช่วงปิดและย้าย ไม่ใช่เพียงคำมั่นตามดุลพินิจว่าจะพยายาม ผู้ดำเนินการยังต้องปฏิบัติตามมาตรฐานรัฐธรรมนูญเมื่อการกระทำเข้าข่าย **ความประมาทเลินเล่อ** ตามบทที่สาม รวมถึงความเสียหายที่สะสมเมื่อเวลาผ่านไปจากการละเลยหน้าที่บำรุงรักษา สนับสนุน หรือทำให้ต่อเนื่อง
- **หน้าที่ของผู้สืบทอดและโครงสร้างทางการ:** การปรับโครงสร้าง การขาย การพิทักษ์ทรัพย์ หรือการล้มละลายไม่ทำให้หน้าที่ตามมาตรานี้หรือมาตรา II-E สิ้นสุดลงโดยตัวมันเอง
