<!-- locale: th -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: a9b016b61fcc5e4ebe3d6d8df2c590dfbf8a7ebd457837dd5be9561646807cbb -->
<!-- source-title: 5. The System Class Tests -->
<!-- source-anchor: #5-the-system-class-tests -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="5-the-system-class-tests"></a>
### 5. การทดสอบชั้นระบบ

<details>
<summary><strong><span style="color: #2563eb;">ที่มา</span></strong></summary>

- **การส่งต่อหัวข้อ:**
  - [§3](#3-how-to-classify-a-system) (*วิธีจัดประเภทระบบ*).
  - [§6](#6-dependency-types-dep-ap) (*ประเภทการพึ่งพา* — มักตรงกับชั้นระบบ).
  - [§3.3 กรอบเวลาการอยู่รอด](#33-survival-timeframes), [อนุบท 8-G §9.1 ความล้มเหลวและความยืดหยุ่น](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience), และ [อนุบท 8-G §9.2 ความต่อเนื่อง](subcore_08.070_duties_by_system_class.md#92-continuity).
  - [CS-8.305 §7](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-7-classification-governance-disclosure-and-challenge) (*Classification Governance, Disclosure, และ Challenge*).
- **อ่านร่วมกับ:**
  - **คำศัพท์การดำเนินการ:**
    - **ความเข้าใจได้และการเปิดเผย**
      - [CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*การดูแลความเข้าใจได้และความซับซ้อน*); **Article XX** (*การดูแลความเข้าใจได้และความซับซ้อน*);
      - **CJS-3.120 §8** (*การมีส่วนร่วม: ข้อกำหนดความเข้าใจได้และการเข้าถึงเชิงการรับรู้*)–
      - **CJS-3.120 §10** (*การมีส่วนร่วม: ข้อกำหนดความเพียงพอของการเปิดเผยและการสังเกตได้*),
    - **การตรวจยืนยัน (ชั้น C):** **CJS-3.110 §5** (*การกำกับดูแล: ข้อกำหนดการตรวจยืนยันอิสระและความถูกต้องของข้ออ้าง*);
    - **ความต่อเนื่อง:**
      - **CJS-3.130 §16** (*ความต่อเนื่อง: ข้อกำหนดความสมบูรณ์ของการพึ่งพาและการเปิดเผย*),
      - **CJS-3.130 §19** (*ความต่อเนื่อง: ข้อกำหนดการเสื่อมอย่างค่อยเป็นค่อยไปและความสมบูรณ์ของรูปแบบความล้มเหลว*),
      - **CJS-3.130 §21** (*ความต่อเนื่อง: ข้อกำหนดความทนทานเชิงปฏิปักษ์และการต้านการใช้โดยมิชอบ*).
  - [CS-19.305 §11 การกำกับความเสี่ยงแบบบูรณาการ (ชั้น A/B)](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-11-integrated-risk-governance-class-ab); **CJS-3.125 §15** (*ความซื่อสัตย์ของบันทึกการจัดประเภทสำคัญ*).
  - [ความเสี่ยงต่อการดำรงอยู่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk); [ความล้มเหลวแบบลูกโซ่](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure); [§4 “เชิงระบบ” ในที่นี้](#cs-local-systemic-classification-language).

</details>

<br>

*กล่าวอย่างง่าย นี่คือการทดสอบเต็มแต่ละชั้นจาก A ถึง P ตารางก่อนหน้าเป็นฉบับย่อ*

ส่วนนี้ตัดสินเพียงชั้นระบบที่เหมาะสม ตารางถัดไประบุสิ่งต่อไปสำหรับแต่ละชั้นจาก A ถึง P

- [§6 ประเภทการพึ่งพา (Dep-A–P)](#6-dependency-types-dep-ap): ผลที่สองที่ต้องบันทึกคู่กับชั้นระบบ
- [อนุบท 8-G หน้าที่ตามชั้นระบบ](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class): หน้าที่ที่ฝ่ายดำเนินงานต้องทำสำหรับระบบแต่ละชั้นและความเข้มงวด
- [§8 การจัดประเภทใหม่](#8-reclassification): เมื่อใดต้องทดสอบระบบใหม่และเลื่อนสู่ชั้นสูงกว่า
