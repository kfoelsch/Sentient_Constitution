<!-- locale: th -->
<!-- source-file-sha256: 5e98aca1faf5d12534088dbf89b9ba6b220c47180f8a672e5cb827f1f68a9b92 -->
<!-- canonical-section-sha256: a2083d33c5ce68e61647ce6f445afd15bd31bfe0ada506573d81c2d59f32af44 -->
<!-- source-title: SUBCORE 17-A: SPECIAL ENFORCEMENT -->
<!-- source-anchor: #subcore-18-a-special-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="subcore-19-a-special-enforcement"></a>
# ซับคอร์ 18-A: การบังคับใช้พิเศษ
<details>
<summary><strong><span style="color: #2563eb;">ตำแหน่งในคลัง (ไม่มีผลบังคับ): โครงสร้างไฟล์และกฎการอ่าน</span></strong></summary>

> ไฟล์นี้เป็น **ส่วนหนึ่งของรัฐธรรมนูญผู้มีความรู้สึก** และ **มีผลผูกพันเมื่ออ่านร่วมกันเท่านั้น** กับแกนหลักและซับคอร์ส่วนที่เหลือเป็นข้อความเดียว มี **ซับคอร์ 18-A** ซึ่งเพิ่มกฎการปฏิบัติตามคำสั่งผูกพันเมื่อขั้นตอนเกี่ยวกับเงิน ทรัพย์สิน หรือกำลัง และการค้นหาและขจัดต้นเหตุของความล้มเหลวในการบังคับใช้ ตามหลัง [บทที่สิบแปด การบังคับใช้](core_18.000_enforcement.md#chapter-eighteen-enforcement) ซึ่งส่งขั้นตอนเหล่านี้มาที่นี่ตาม [บทที่สิบแปด §8 การส่งต่อไปยังการบังคับใช้พิเศษ](core_18.000_enforcement.md#8-routing-to-special-enforcement) และอ่านก่อน [บทที่สิบเก้า ธรรมาภิบาลและความชอบธรรม](core_19.000_governance.md#chapter-nineteen-constitutional-contract-legitimacy-authorization-and-stewardship) เลขบทและการอ้างอิงตรงกับทะเบียน `tools/architecture/chapter_numbers.json`.
>
> - **ขอบเขตรัฐธรรมนูญ:** การคุ้มครองเพิ่มเติมสำหรับเงินและการยึด การใช้หรือขู่ใช้กำลังใด ๆ และการประเมินต้นเหตุของความล้มเหลวในการบังคับใช้
> - **กฎไม่ย้ายที่:** ไฟล์นี้เพิ่มจาก [บทที่สิบแปด การบังคับใช้](core_18.000_enforcement.md#chapter-eighteen-enforcement) และไม่ลดมาตรฐาน ไม่กล่าวซ้ำถึงวิธีออกคำสั่ง ผู้วินิจฉัยข้อพิพาท หรือขอบเขตการจำกัดตามเกณฑ์ขั้นต่ำสิทธิ ซึ่งอยู่ที่เดิม
>
> **ต้นทาง:** [บทที่สิบแปด §8 การส่งต่อไปยังการบังคับใช้พิเศษ](core_18.000_enforcement.md#8-routing-to-special-enforcement)
> **ปลายทาง:** [ซับคอร์ 18-B กระบวนวิธีบังคับใช้พิเศษ](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure)

</details>

<details>
<summary><strong><span style="color: #2563eb;">ร่องรอย</span></strong></summary>

- ต้นทาง:
  - [บทที่สิบแปด](core_18.000_enforcement.md#chapter-eighteen-enforcement) (18.000) (*การบังคับใช้ทั่วไปและการส่งมาที่ไฟล์นี้ตาม §8*);
  - [บทที่สิบสาม §5 ความเป็นจริงของการบังคับใช้และระบบเยียวยา](core_13.000_final_effect_restoration_enforcement.md#5-enforcement-realism-and-remedy-systems) (13.000 §5) (*ขีดความสามารถ เงินทุน และอำนาจตรวจการควบคุมจริง*);
  - [บทที่สิบสอง §4](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) (12.000 §4) (*การออกแบบและบังคับใช้การล็อก*)
- ไฟล์นี้ครอบคลุมวัตถุประสงค์ บทบาท และขอบเขต (§1) เหตุที่มีการบังคับใช้พิเศษ (§2) เกณฑ์ขั้นต่ำร่วม (§3) เงิน ทรัพย์สิน และการยึด (§4) ความรุนแรงที่อาจเกิดและกำลัง (§5) การประเมินต้นเหตุ (§6) วิธีดำเนินการเต็มสำหรับ §§4–6 อยู่ใน [บทเสริม 18-B กระบวนการบังคับใช้พิเศษ](subcore_18.020_special_enforcement_procedure.md#subcore-18-b-special-enforcement-procedure)
- ปลายทาง: [บทที่ยี่สิบ §5](core_20.000_non_regression.md#5-anti-evasion-clause) (20.000 §5) (*ข้อป้องกันการหลีกเลี่ยงที่ไฟล์นี้ต้องไม่จำกัด*)
- อ่านร่วมกับ:
  - [มาตรา XXIX: ความยุติธรรมหลังยืนยันการละเมิด](core_04.050_rights_part_f.md#article-xxix-justice-after-verified-violation) (*รวมเกณฑ์ขั้นต่ำของข้อจำกัด*);
  - [บทที่หก](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties) (6.000) (*การแยกผู้วินิจฉัยจากผู้ปฏิบัติ*);
  - [ซับคอร์ 12-C คำสั่งผลตามมาและการยุบ](subcore_12.030_consequence_orders_dissolution.md#subcore-12-c-consequence-orders-and-dissolution)
</details>

<br>

ซับคอร์ 18-A รับผิดชอบตามรัฐธรรมนูญต่อ **การบังคับใช้พิเศษ** คือการคุ้มครองเพิ่มเติมเมื่อปฏิบัติตาม [คำสั่งผูกพัน](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s14-binding-order) ด้วยการอายัดหรือยึดเงินหรือทรัพย์ เมื่อมีการใช้หรืออาจใช้กำลัง และเมื่อการบังคับใช้ล้มเหลวซ้ำในแบบเดิม
