<!-- locale: th -->
<!-- source-file-sha256: f01085193e361d5624cd392d6560d6282795cee2116d9dce1195eef12acc3a4f -->
<!-- canonical-section-sha256: 690c8f9249fd5430cff8c282cd9ff3e61ee8f47e55725160121a81b9f8605cc6 -->
<!-- source-title: CHAPTER NINETEEN: ENFORCEMENT -->
<!-- source-anchor: #chapter-nineteen-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="chapter-nineteen-enforcement"></a>
# บทที่สิบเก้า: การบังคับใช้
<details>
<summary><strong><span style="color: #2563eb;">ตำแหน่งในคลัง (ไม่มีผลบังคับ): โครงสร้างไฟล์และกฎการอ่าน</span></strong></summary>

> ไฟล์นี้เป็น **ส่วนหนึ่งของรัฐธรรมนูญผู้มีความรู้สึก** และ **มีผลผูกพันเมื่ออ่านร่วมกันเท่านั้น** กับส่วนแกนที่เหลือเป็นข้อความเดียว มี **บทที่สิบเก้า** (*การบังคับใช้*) ว่าด้วยวิธีและผู้ปฏิบัติตาม [คำสั่งผูกพัน](definitions/accountability_and_redress.md#defa-s14-binding-order) จากกระบวนการกำหนดสถานะ เวที และการรับรอง ตลอดจนการป้องกันการหลีกเลี่ยงหรือถ่วงเวลา ตามหลัง [บทที่สิบหก มาตรฐาน การส่งต่อ และคดีของเวที](core_16.000_forum.md#chapter-sixteen-standards-routing-and-forum-cases) และ [บทที่สิบเจ็ด กลุ่มเวที การยกระดับ การระงับเรื่องทันเวลา และการสนับสนุน](core_17.000_forum_families_escalation_timeliness_support.md#chapter-seventeen-forum-families-escalation-timely-resolution-and-support) ซึ่งระบุผู้ตัดสิน และอ่านก่อน [ซับคอร์ 19-A — การบังคับใช้พิเศษ](subcore_19.010_special_enforcement.md#subcore-19-a-special-enforcement) ที่เพิ่มกฎเฉพาะ และ [บทที่ยี่สิบ การกำกับดูแล](core_20.000_governance.md#chapter-twenty-constitutional-contract-legitimacy-authorization-and-stewardship) ที่กำกับอำนาจผู้ปฏิบัติตามคำสั่ง เลขบทและการอ้างอิงตรงกับทะเบียน `tools/architecture/chapter_numbers.json`
>
> - **ขอบเขตรัฐธรรมนูญ:** วิธีที่คำสั่งเป็นจริง ผู้ปฏิบัติ เวลา และสิ่งป้องกันการหลีกเลี่ยง ถ่วงเวลา หรือแอบละทิ้ง
> - **กฎไม่ย้ายที่:** บทนี้ไม่กล่าวซ้ำถึงวิธีได้มาซึ่งคำสั่งหรือผู้วินิจฉัยข้อพิพาท บทที่สร้างคำสั่งยังคงกฎของตน และ [§1](#1-purpose-role-and-scope) ระบุสิ่งที่บทนี้ครอบคลุมและเว้นไว้

</details>

<details>
<summary><strong><span style="color: #2563eb;">ร่องรอย</span></strong></summary>

- ต้นทาง:
  - **สถานะและผลตามมา:**
    - [ซับคอร์ 10-F — การบูรณาการสถานะ — คำถาม 3: อะไรตามมา](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (*ลำดับคำตัดสินที่ก่อผลตามมา*);
    - [บทที่สิบสอง §4](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) (12.000 §4) (*การออกแบบและบังคับใช้การล็อก*);
    - [บทที่สิบสาม](core_13.000_final_effect_restoration_enforcement.md#chapter-thirteen-final-standing-effect-restoration-and-enforcement) (13.000) (*ผลสถานะขั้นสุดท้าย และ §5 ความเป็นจริงของการบังคับใช้และระบบเยียวยา*)
  - **ความประพฤติมิชอบและเวที:**
    - [ซับคอร์ 14-A §6](subcore_14.010_misconduct_pattern_applications.md#6-shielding-misconduct-and-failing-to-enforce) (*การปกป้องความประพฤติมิชอบและการไม่บังคับใช้*);
    - [บทที่สิบหก](core_16.000_forum.md#chapter-sixteen-standards-routing-and-forum-cases) (16.000) (*เวทีและเขตอำนาจ*)
- ไฟล์นี้ครอบคลุมวัตถุประสงค์และเหตุผล (§§1–2) คำสั่งและผู้ปฏิบัติ (§§3–4) กำหนดเวลาและการหลีกเลี่ยง (§§5–6) ขอบเขตการส่งมอบ (§7) และการส่งต่อบังคับใช้พิเศษ (§8)
- ปลายทาง:
  - **ซับคอร์การบังคับใช้:**
    - [ซับคอร์ 19-A — การบังคับใช้พิเศษ](subcore_19.010_special_enforcement.md#subcore-19-a-special-enforcement) (S19-A);
    - [ซับคอร์ 19-B — กระบวนวิธีบังคับใช้พิเศษ](subcore_19.020_special_enforcement_procedure.md#subcore-19-b-special-enforcement-procedure) (S19-B);
    - [ซับคอร์ 19-C — ความรุนแรงในครอบครัวและการควบคุมบีบบังคับ](subcore_19.030_domestic_violence_and_coercive_control.md#subcore-19-c-domestic-violence-and-coercive-control);
    - [ซับคอร์ 19-D — การคุ้มครองผู้เสี่ยงความรุนแรงและผู้รอดชีวิต](subcore_19.040_violence_risk_and_survivor_safeguards.md#subcore-19-d-safeguards-for-those-at-risk-of-violence-and-survivors)
  - **การคุ้มครองร่วม:** [ซับคอร์ 19-E — การมีส่วนร่วมที่คำนึงถึงบาดแผลทางใจ การติดต่อปลอดภัย และการคุ้มครองข้อมูล](subcore_19.050_trauma_informed_participation_safe_contact_and_data_protection.md#subcore-19-e-trauma-informed-participation-safe-contact-and-data-protection)
  - **อำนาจพิเศษ:** [ซับคอร์ 19-F — การกำกับอำนาจพิเศษ](subcore_19.060_exceptional_powers_oversight.md#subcore-19-f-exceptional-powers-oversight) และ [ซับคอร์ 19-G — การป้องกัน](subcore_19.070_defense.md#subcore-19-g-defense)
  - **ต้านการหลีกเลี่ยง:** [บทที่ยี่สิบเอ็ด §5](core_21.000_non_regression.md#5-anti-evasion-clause) (21.000 §5) (*ข้อป้องกันการหลีกเลี่ยงที่บทนี้ต้องไม่จำกัด*)
- อ่านร่วมกับ:
  - **การแยกและเกณฑ์ขั้นต่ำสิทธิ:**
    - [บทที่หก](core_06.000_functional_independence_separation_of_duties.md#chapter-six-functional-independence-and-separation-of-duties) (6.000) (*การแยกผู้วินิจฉัยจากผู้ปฏิบัติ*);
    - [บทที่สี่ §2.1](core_04.000_rights_part_a.md#21-practical-enforcement) (4.000 §2.1) (*การบังคับใช้เกณฑ์ขั้นต่ำสิทธิในทางปฏิบัติ*);
    - [มาตรา XVII-B: สิทธิในการชดใช้และเยียวยา](core_04.030_rights_part_d.md#article-xvii-b-right-to-redress-and-remedy)
  - **หน่วยงานสาธารณะและมาตรฐานประเมิน:**
    - [ซับคอร์ 7-L — สำนักงานเยียวยาและฟื้นคืนสาธารณะ](subcore_07.120_public_remedy_and_restoration_office.md#subcore-7-l-public-remedy-and-restoration-office) (*การจัดการเยียวยาหลังคำสั่งและส่งการผิดนัดไปบังคับใช้*);
    - [ซับคอร์ 3-C §3](subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) (*การใช้คำว่าบังคับใช้อีกความหมาย คือเส้นทางเฉพาะของมาตรฐานประเมินในซับคอร์ 3-A ถึง 3-C ไม่ใช่การปฏิบัติตามคำสั่ง*)
</details>

<br>

บทที่สิบเก้ารับผิดชอบตามรัฐธรรมนูญต่อ **วิธีปฏิบัติตาม [คำสั่งผูกพัน](definitions/accountability_and_redress.md#defa-s14-binding-order)** ว่าใครทำได้ ภายในเวลาใด และมีการป้องกันการหลีกเลี่ยงหรือถ่วงเวลาอย่างไร
