<!-- locale: th -->
<!-- source-file-sha256: f3344c49915409bdf5b707fb699b18cd45f1fc4891649dc50d2cf7f55a3c4f89 -->
<!-- canonical-section-sha256: 7fd47c7ab5be843b2abac64e9f74980656296a16ad22135da6b491b2d083076a -->
<!-- source-title: 6. Classification as Steward -->
<!-- source-anchor: #6-classification-as-steward -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="6-classification-as-steward"></a>
### 6. การจำแนกเป็นผู้ดูแล

<details>
<summary><strong><span style="color: #2563eb;">การอ้างอิง</span></strong></summary>

- ต้นทาง:
  - **การร่างและบทบาท:**
    - [CJS-23.105 §8](corpus_joint_structure/cjs_23.105_drafting_contracts.md#cjs-23105-8-two-layer-definition-contract-binding-abstraction--owner-detail) (*สัญญานิยามสองชั้น (นามธรรมที่ผูกพัน + รายละเอียดของผู้รับผิดชอบ)*);
    - [CJS-3.105 §0](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#cjs-3105-0-cross-band-role-definition-preface-and-standing-competency-bar-and-clearance-interface) (*คำนำคำจำกัดความบทบาท*);
    - [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward);
    - [Stewardship role](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#stewardship-role);
  - **ประเภท:**
    - [Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap);
    - [Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class).
- ปลายทาง: [§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels); [CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes).
- อ่านร่วมกับ:
  - [Subcore 8-A §3.3 Survival Timeframes](subcore_08.010_system_classification.md#33-survival-timeframes), [Subcore 8-G §9.1 Failure and Resilience](subcore_08.070_duties_by_system_class.md#91-failure-and-resilience) และ [Subcore 8-G §9.2 Continuity](subcore_08.070_duties_by_system_class.md#92-continuity);
  - **CJS-3.130 §16** (*คำศัพท์ความสมบูรณ์และการเปิดเผยการพึ่งพา*);
  - [CS-D03](corpus_systems/cs_00.305_registry_and_reading_rules.md#domain-topic-owner-map-cs-d) (*ระดับการดูแลระบบสำคัญ*).

</details>

<br>

*กล่าวอย่างง่าย สถานะผู้ดูแลขึ้นอยู่กับประเภทระบบของสิ่งที่ดำเนินการ ฟื้นฟู หรือควบคุมจริง ประเภท A หรือ B หรือการพึ่งพา Dep-A / Dep-B ของระบบเหล่านั้น ทำให้เป็นผู้ดูแลระบบสำคัญ ส่วนประเภท C ใช้เฉพาะเมื่อกลายเป็นคอขวด การทดสอบสี่ข้อต่อไปนี้พิสูจน์ความสัมพันธ์ มิใช่ระบบจำแนกอีกชุดหนึ่ง*

บทบาท [Critical system steward](corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md#critical-system-steward) กำหนดว่าใครเป็นผู้ดูแล ส่วนนี้เพิ่มการทดสอบระดับระบบที่ทำให้บทบาทชัดเจน [§7 Stewardship Criticality Levels](#7-stewardship-criticality-levels) กำหนดความเข้มงวดของหน้าที่

การทดสอบใช้**ประเภทผลกระทบ** ([Subcore 8-A §4 Finding the System Class](subcore_08.010_system_classification.md#4-finding-the-system-class)) และ**ประเภทการพึ่งพา** ([Subcore 8-A §6 Dependency Types (Dep-A–P)](subcore_08.010_system_classification.md#6-dependency-types-dep-ap)) ใน [System Classification Record](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record) ของระบบที่ได้รับผล ไม่สร้างมาตราประเภทระบบแยกต่างหาก กฎกรรมสิทธิ์และสายสัมพันธ์อยู่ใน [CS-19.305 §13 Relationship to System Classes](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-13-relationship-to-system-classes)

องค์กรเป็น**ผู้ดูแลระบบสำคัญ** หากข้อใดข้อหนึ่งต่อไปนี้เป็นจริง

- **ดูแลระบบประเภท A หรือ B:** การดูแลหมายถึงดำเนินงาน กำกับ ฟื้นฟู หรือถืออำนาจที่มีสาระสำคัญเหนือระบบ
- **ดูแลการพึ่งพา Dep-A หรือ Dep-B ของระบบประเภท A หรือ B:** รวมส่วนประกอบที่กระจุกตัว ชั้นโครงสร้างพื้นฐาน หรือเส้นทางฟื้นฟูที่ระบบขาดไม่ได้ในการดำเนินงาน ฟื้นฟู หรือกำกับ ดู [Subcore 8-A Dep-A](subcore_08.010_system_classification.md#dep-a-absolute-dependency) และ [Subcore 8-A Dep-B](subcore_08.010_system_classification.md#dep-b-operational-dependency)
- **ดูแลระบบหรือการพึ่งพาประเภท C และเข้าเกณฑ์ความสัมพันธ์อย่างน้อยหนึ่งข้อด้านล่าง:** เป็นกรณีประเภท C ที่มีเงื่อนไข
  - **คอขวด:** โดยทั่วไปองค์กรเป็นคอขวดของผู้พึ่งพาประเภท A หรือ B หรือของการประสานงานประเภท C ที่ผู้มีสำนึกไม่สามารถทดแทนได้จริงในเวลาที่กำหนด
  - **ความเสียหายเทียบเคียง:** ใช้เมื่อความล้มเหลวหรือถอนตัวขององค์กรทำให้ผู้พึ่งพาเสียหายพอ ๆ กับความล้มเหลวประเภท B จนรักษาหน้าที่หลักแม้ในโหมดลดสมรรถนะไม่ได้

กฎอื่นที่ตามมามีดังนี้

- ผู้ดำเนินงานประเภท C ที่ไม่เข้าเกณฑ์ความสัมพันธ์ยังคงอยู่ภายใต้หน้าที่ปกติของประเภทระบบใน [Subcore 8-G Duties by System Class](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) โดยไม่มีข้อกำหนดเพิ่มเติม **CS-19.305** (*การดูแลระบบสำคัญ*)
- หากชั้นประเภท C กลายเป็นสิ่งที่หน้าที่ประเภท A หรือ B ขาดไม่ได้ ให้จำแนกระบบใหม่ตาม [Subcore 8-A §5.2 Class B](subcore_08.010_system_classification.md#52-class-b-critical-high-dependency-systemically-significant-systems) และใช้ข้อสันนิษฐานประเภท A หรือ B
- ประเภท L และ P เพียงอย่างเดียวไม่ทำให้องค์กรเป็นผู้ดูแล

**ตัวบ่งชี้ความสัมพันธ์** ข้อใดข้อหนึ่งเพียงพอที่จะแสดงความสัมพันธ์ประเภท A/B หรือ C ที่มีเงื่อนไข แต่ไม่แทนผลจำแนกประเภทระบบ

- มีการควบคุมแต่ผู้เดียวหรือกระจุกตัวสูงต่อการดำเนินงาน การบำรุงรักษา หรือส่วนประกอบสำคัญ
- มีความเชี่ยวชาญ การเข้าถึง หรืออำนาจที่ผู้อื่นไม่อาจให้ได้เพื่อความต่อเนื่องหรือฟื้นฟู
- เป็นคอขวดในเส้นทางแทรกแซง แทนที่การควบคุม หรือฟื้นฟูที่เลี่ยงไม่ได้ในเวลาที่กำหนด
- ความล้มเหลวจะสร้างความเสี่ยงระดับระบบเทียบได้กับความล้มเหลวบางส่วนของประเภทระบบที่ได้รับผล

**ไม่ใช่ผู้ขายทุกราย** ผู้จัดหา [Subcore 8-A Dep-L](subcore_08.010_system_classification.md#dep-l-limited-dependency) หรือ [Subcore 8-A Dep-P](subcore_08.010_system_classification.md#dep-p-no-meaningful-external-dependency) หรือผู้มีส่วนร่วมอื่นที่มีขอบเขตจำกัดและทดแทนได้ ไม่เป็นผู้ดูแลเพียงเพราะอยู่ในสายการพึ่งพา A/B
