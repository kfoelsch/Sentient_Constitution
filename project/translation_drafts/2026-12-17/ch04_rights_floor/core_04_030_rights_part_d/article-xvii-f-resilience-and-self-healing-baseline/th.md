<!-- locale: th -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### มาตรา XVII-F: พื้นฐานความยืดหยุ่นและการรักษาตนเอง

<details>
<summary><strong><span style="color: #2563eb;">การเชื่อมโยง</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">คำนิยาม (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">การดำเนินการ (ไม่มีผลบังคับ)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*พูดง่ายๆ: เมื่อมีสิ่งผิดปกติเกิดขึ้น ระบบจะต้องสังเกตเห็น หยุดความเสียหายไม่ให้แพร่กระจาย และกู้คืน แต่การ "แก้ไขตัวเอง" ไม่สามารถนำมาใช้เพื่อซ่อนสิ่งที่ผิดพลาด ริบสิทธิของใครๆ อย่างเงียบๆ หรือข้ามการค้นหาว่าเหตุใดจึงพัง หากระบบไม่แน่ใจว่าการซ่อมแซมจะได้ผล ระบบควรหยุดทำงานอย่างปลอดภัยแทนที่จะคาดเดา*

บทความนี้กำหนดพื้นฐานการกู้คืน ตั้งแต่การตรวจจับจนถึงการปิดที่สาเหตุที่แท้จริง:

- **สิ่งนี้ต้องการ:** ทุกระบบที่ครอบคลุมในบทความนี้จะต้องสามารถกู้คืนจากความล้มเหลวได้ ยิ่งระบบมีผลกระทบมากเท่าไร คนอื่นๆ ก็จะยิ่งต้องพึ่งพามันมากขึ้นเท่านั้น และยิ่งมีความเสี่ยงมากขึ้นเท่าไร การฟื้นตัวจะต้องแข็งแกร่งขึ้นเท่านั้น ตามนี้ครับ [**10 การออกแบบความยืดหยุ่นและการรักษาตนเอง**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) ใน **II** และ [**การรักษาตนเอง**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) ใน **III**.
- **แจ้งปัญหาในเวลา:** ระบบจะต้องตรวจพบข้อผิดพลาด การชะลอตัว การพังทลายบางส่วน และการละเมิดข้อจำกัดตามรัฐธรรมนูญอย่างรวดเร็วเพียงพอและมองเห็นได้ชัดเจนเพียงพอ เพื่อให้เป็นไปตามมาตรฐานการเก็บบันทึกข้อมูลใน **ข้อ XVI-ก** (*การตรวจสอบและหลักฐานที่สังเกตได้*) ([ความสามารถในการตรวจสอบ](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)). สิ่งนี้ใช้กับกระบวนการกู้คืนไม่ใช่เฉพาะกับการทำงานปกติเท่านั้น
- **เก็บความเสียหายไว้:** การกู้คืนจะต้องจำกัดขอบเขตของความล้มเหลว ขณะกำลังกู้คืน ระบบจะต้องไม่:
  - ส่งต่อความล้มเหลวไปยังส่วนอื่นหรือระบบอื่น (ดู [ความล้มเหลวแบบเรียงซ้อน](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - เปลี่ยนแปลงข้อมูลที่เก็บไว้ ข้อมูลประจำตัว ภาระผูกพัน หรือการตั้งค่าที่เป็นของความรู้สึก ผู้ปฏิบัติงาน หรือระบบอื่น ๆ **ข้างนอก** พื้นที่ที่ได้ประกาศไว้ว่าชำรุดและอยู่ระหว่างการซ่อมแซม
    - ข้อยกเว้นประการเดียวคือการเปลี่ยนแปลงที่ได้รับการบันทึกและติดตามได้จากใครก็ตามที่ทำการเปลี่ยนแปลงนั้น **ข้อ XVI-ก** (*การตรวจสอบและหลักฐานที่สังเกตได้*) ([ความสามารถในการตรวจสอบ](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) และในกรณีที่ผู้อื่นได้รับผลกระทบอย่างมีนัยสำคัญ จะต้องแจ้งให้ทราบตามสัดส่วน การอนุญาต หรือการส่งมอบที่พวกเขาสามารถท้าทายได้ ซึ่งสอดคล้องกับ **IV**;
  - ขยายอำนาจของตนเอง — การอนุญาต การเข้าถึง หรือขอบเขตการดำเนินการที่อาจทำ — นอกเหนือจากที่ถือไว้ก่อนที่จะเกิดความล้มเหลว
- **เมื่อไม่แน่ใจ ให้ล้มเหลวอย่างปลอดภัย:** หากไม่ชัดเจนว่าการซ่อมแซมอัตโนมัติจะทำงานได้ ระบบจะต้องหยุดการทำงานอย่างปลอดภัย แยกปัญหา (กักกัน) หรือควบคุมด้วยมืออย่างเป็นระเบียบ แทนที่จะพยายามซ่อมแซมที่เป็นเพียงการเดาเท่านั้น เมื่อตัวเลือกมีค่าเท่ากัน ตัวเลือกที่เลิกทำได้ง่ายที่สุดจะชนะภายใต้ [การย้อนกลับได้](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) การตั้งค่าใน **ข้อ XXI-B** (*การตั้งค่าความสามารถในการตรวจสอบ ความท้าทาย และความสามารถในการพลิกกลับได้*)
- **ไม่มีการปกปิด:** การกู้คืนอัตโนมัติจะต้องไม่ซ่อน ลบ หรือชะลอหลักฐานที่จำเป็นในการหาสาเหตุความล้มเหลวที่เกิดขึ้น **ข้อ XXI** (*การวิเคราะห์สาเหตุที่แท้จริงและการตอบสนองแบบปรับตัว*)
  - ทุกการดำเนินการกู้คืน ทุกความพยายามในการกู้คืน และทุกความพยายามในการกู้คืนที่ถูกระงับหรือบล็อกจะต้องถูกบันทึกไว้ภายใต้ **ข้อ XVI-ก** (*ความสามารถในการตรวจสอบและหลักฐานที่สังเกตได้*) และแต่ละข้อสามารถถูกท้าทายได้ (ดู [ความสามารถในการแข่งขัน](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)).
- **สิทธิ์จะได้รับการคุ้มครองในโหมดลดขนาด:** เมื่อระบบทำงานในโหมดลดขนาดหรือโหมดสำรอง ระบบยังคงต้องป้องกัน **IV** ชั้นสิทธิ. หากทำไม่ได้ ก็จะต้องทำให้ปัญหาบานปลายอย่างเปิดเผย แทนที่จะตัดความคุ้มครองเหล่านั้นออกไปอย่างเงียบๆ
  - การคุ้มครอง Rights Floor ที่อ่อนแอลงอย่างเงียบๆ ในนามของ "การรักษาตนเอง" ถือเป็นการละเมิดรัฐธรรมนูญฉบับนี้ กรณีดังกล่าวตกอยู่ภายใต้ **ข้อ XVII-C** (*การห้ามการไว้วางใจที่ผิดพลาดและการพึ่งพาที่ทำให้เข้าใจผิด*) (การห้ามการไว้วางใจที่ผิดพลาด) และ **ข้อ XXXIII** (*การกำกับดูแลการเปลี่ยนแปลง ความต่อเนื่อง และการปรับฐานใหม่*) (การกำกับดูแลการเปลี่ยนแปลง)
- **ข้อจำกัดของระบบที่ทำงานด้วยตัวเอง:** เมื่อระบบอิสระสูงซ่อมแซมตัวเอง **ข้อ XVII-E** (*ใช้ระบบอัตโนมัติระดับสูงและความสมบูรณ์ของกระบวนการที่ใช้เครื่องมือเป็นสื่อกลาง*)
  - อำนาจในการฟื้นตัวไม่อาจถูกใช้เพื่อเลี่ยงสิทธิในการท้าทายของใครก็ได้ (ดู [ความสามารถในการแข่งขัน](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)) ความท้าทายภายใต้ **ข้อ XVII-A** (*ความน่าเชื่อถือและความน่าเชื่อถือพื้นฐาน*) หรือการตรวจสอบโดยอิสระภายใต้ **ข้อ XVIII** (*การตรวจสอบ ความโปร่งใส และการตรวจสอบที่เป็นอิสระ*)
- **วิธีแก้ปัญหาไม่ใช่การแก้ไข:** หากการกู้คืนอัตโนมัติทำให้ระบบทำงานอีกครั้งแต่ยังมีข้อบกพร่องที่ทราบอยู่ สถานะของระบบจะเป็นแบบชั่วคราว ไม่ใช่ที่สิ้นสุด มันจะต้องดำเนินการ:
  - หน้าที่เปิดเพื่อค้นหาสาเหตุที่แท้จริงภายใต้ **ข้อ XXI** (*การวิเคราะห์สาเหตุที่แท้จริงและการตอบสนองแบบปรับตัว*);
  - กำหนดเวลาที่เปิดเผยเมื่อคาดว่าจะแก้ไขข้อบกพร่องภายใต้ **ข้อ XVI-ก** (*การตรวจสอบและหลักฐานที่สังเกตได้*)
- **ไม่มีความล่าช้าไม่มีที่สิ้นสุด:** ทำให้ภาระงานของผู้ปฏิบัติงานลดลง (ดู [ภาระที่หลีกเลี่ยงได้](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) และ [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)) จะต้องไม่ถูกนำมาใช้เป็นเหตุให้เลื่อนการแก้ไขข้อบกพร่องที่มีผลกระทบต่อความปลอดภัยหรือสิทธิขั้นต่ำอย่างไม่มีกำหนด
