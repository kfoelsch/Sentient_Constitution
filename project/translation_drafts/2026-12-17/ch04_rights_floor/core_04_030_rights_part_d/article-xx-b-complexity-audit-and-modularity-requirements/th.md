<!-- locale: th -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### Article XX-B: ข้อกำหนดการตรวจสอบความซับซ้อนและสถาปัตยกรรมแบบโมดูล
<details>
<summary><strong><span style="color: #2563eb;">การเชื่อมโยง</span></strong></summary>

- หลักการต้นทาง: บทที่สอง
  - [§4 ความปลอดภัย](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 การประเมินการรับรองทั้งระบบ](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) ผ่าน
  - [Subcore 8-B §6 การประเมินพื้นสิทธิและขอบเขต](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), และ
  - [บทที่สอง §17.5 สถาปัตยกรรมแบบโมดูลและวินัยด้านการพึ่งพา](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), และ
  - [บทที่สอง §20 การประยุกต์แบบบูรณาการ](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details>
<summary><strong><span style="color: #2563eb;">คำจำกัดความ (O · M · A · C)</span></strong></summary>

- [ความสามารถในการตรวจสอบ](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [การพึ่งพา](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [ความสมบูรณ์ของขอบเขตระบบ](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)

</details>

<strong><span style="color: #2563eb;">การนำไปปฏิบัติ:</span></strong> [การดูแลความเข้าใจได้และความซับซ้อน](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

*กล่าวอย่างง่าย: ห้ามใช้ความซับซ้อน ไม่ว่าจะเป็นด้านเทคนิค องค์กร สัญญา หรือกระบวนการ เป็นกำแพงขัดขวางการตรวจสอบ การโต้แย้ง หรือการแก้ไข*

บทความนี้กำหนดพื้นฐานสำหรับการตรวจสอบความซับซ้อน สถาปัตยกรรมแบบโมดูล การห้ามซ้อนชั้น และการจัดแนวโพรโทคอล:

- **การตรวจสอบความซับซ้อนและสถาปัตยกรรมแบบโมดูล:** ระบบสำคัญต้องรองรับการประเมินโดยอิสระในเรื่องต่อไปนี้:
  - ความซับซ้อน;
  - การเชื่อมโยงของการพึ่งพา;
  - รูปแบบความล้มเหลว;
  - ขอบเขตที่มีการส่งต่อความรับผิดชอบหรือความสามารถในการสังเกตการณ์
- **สถาปัตยกรรมแบบโมดูล:** ระบบสำคัญ **ต้อง** มีโครงสร้างที่ระบุและตรวจสอบส่วนประกอบ ความรับผิดชอบของแต่ละส่วน และการพึ่งพาระหว่างส่วนประกอบได้อย่างอิสระ ต้องประกาศการพึ่งพาที่ส่วนเชื่อมต่อ จำกัดให้ไม่กว้างเกินกว่าหน้าที่จำเป็น และจัดทำแผนที่ให้ตรงกับขอบเขตที่ตรวจสอบ ต้องรักษาความรับผิดชอบและความสามารถในการสังเกตการณ์ข้ามทุกขอบเขตภายใน โครงสร้างโมดูลที่ปกปิดความรับผิดชอบหรือขัดขวางการตรวจสอบทั้งระบบถือเป็นการซ้อนชั้นตามข้อกำหนดถัดไป และไม่เป็นไปตามข้อกำหนดนี้
- **ห้ามซ้อนชั้น:** ห้ามใช้ความซับซ้อนผ่านการซ้อนชั้นทางเทคนิค องค์กร สัญญา หรือกระบวนการ เพื่อขัดขวางการตรวจสอบ การโต้แย้ง หรือการแก้ไข นี่คือพื้นสิทธิสำหรับวินัยระดับหลักการใน [บทที่สอง §5.2.4 (*วินัยห้ามใช้ความซับซ้อนเป็นเครื่องขัดขวาง*)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline)
- **การจัดแนวโพรโทคอล:** การประเมินต้องสอดคล้องกับ:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*การดูแลความเข้าใจได้และความซับซ้อน*) — *การดูแลความเข้าใจได้และความซับซ้อน***;
  - ข้อกำหนดการนำเสนอและสถาปัตยกรรมที่นำมาใช้

  หาก CS-4.315 (*การดูแลความเข้าใจได้และความซับซ้อน*) ขัดแย้งกับการนำไปปฏิบัติที่รวมไว้ ให้ใช้ข้อกำหนดที่มี [ผลคุ้มครองสูงสุด](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect)
