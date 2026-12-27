<!-- locale: th -->
<!-- source-file-sha256: 8a9072b4a60a89a97fbfbb08a97025a600be51c9273e86d13aacab56d6529d08 -->
<!-- canonical-section-sha256: 94003910c6632ff5468be11070b623a050489b1d0754e7be8e97848498c46a6d -->
<!-- source-title: 5.1 Type I Access and Handling Duties -->
<!-- source-anchor: #51-type-i-access-and-handling-duties -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="51-type-i-access-and-handling-duties"></a>
#### 5.1 หน้าที่เข้าถึงและจัดการข้อมูลประเภท I

<details>
<summary><strong><span style="color: #2563eb;">เส้นทางอ้างอิง</span></strong></summary>

- Topic routing (mandatory read-with): [Subcore 4-B §7.1 การเป็นเจ้าของอัตลักษณ์ตนเองและการกู้คืน](subcore_04.020_data_governance_and_control.md#71-identity-self-ownership-and-recoverability).
- Topic routing (mandatory read-with): [Subcore 4-A §4](subcore_04.010_data_types.md#4-access-posture-bands) (*Access-posture bands* — restricted by default; shared anti-abuse limits; shared consent integrity; Type H, Type I, and Type K anti-capture limits).
- อ่านร่วมกับ: [§7 ประเภท N](#7-type-n-neurocognitive-and-internal-data); **มาตรา VII-A** (*การเป็นเจ้าของร่างกายตนเอง*); **CJS-3.130 §17** (*interoperability, portability, and exit-integrity terms*); **มาตรา XXVII-A** (*ข้อจำกัดด้านความมั่นคง ข่าวกรอง และอำนาจลับ*).

</details>

<br>

*กล่าวโดยย่อ ใช้ข้อมูลส่วนบุคคลเฉพาะเพื่อวัตถุประสงค์ที่ให้หรืออนุญาต และเท่าที่จำเป็น การแบ่งปันต่อจำเป็นต้องมีความยินยอมของบุคคลหรืออำนาจอื่นที่รัฐธรรมนูญระบุ รักษาการเป็นเจ้าของอัตลักษณ์และการกู้คืนให้เกิดขึ้นจริง และอย่าใช้ข้อมูลเพื่อติดตามถาวรหรือกีดกันการมีส่วนร่วม*

**หน้าที่หลัก** ข้อมูลส่วนบุคคลต้องรับใช้วัตถุประสงค์ที่เก็บหรือได้รับอนุญาต เช่น การดูแล บริการที่ร้องขอ การตรวจสอบ การระบุผู้กระทำ หรือความรับผิดชอบ โดยไม่ทำให้บุคคลเสี่ยงโดยไม่จำเป็น ถูกบีบบังคับ หรือสูญเสียอิสระ

**การเข้าถึง** ระบบต้อง
- จำกัดการเข้าถึงเท่าที่จำเป็นต่อวัตถุประสงค์ที่อนุญาต รวมถึงการตรวจสอบ การวินิจฉัย และความสมบูรณ์ของระบบ เมื่อยืนยัน**อัตลักษณ์ ความเป็นผู้สร้าง หรือความเป็นเจ้าของ** ให้ใช้หน้าที่ความสมบูรณ์**ประเภท K**ใน [§6 ประเภท K](#6-type-k-key--identity-and-verification-data) ด้วย
- สำหรับการเปิดเผยเกินวัตถุประสงค์และช่องทางที่อนุญาตใน [Subcore 4-A §4.6.2 การเปิดเผย ความยินยอม และการแบ่งปัน](subcore_04.010_data_types.md#462-disclosure-consent-and-sharing) ให้กำหนดอย่างใดอย่างหนึ่ง
  - ความยินยอมที่เป็นไปตามมาตรฐานร่วมด้านความสมบูรณ์ของความยินยอมใน [Subcore 4-A §4 ระดับการเข้าถึง](subcore_04.010_data_types.md#4-access-posture-bands)
  - **ข้อยกเว้นที่มีเหตุผลและบันทึกไว้**ตาม **CJS-3.125 §12** (*ข้อกำหนดภาระการให้เหตุผลและข้อจำกัด*)
  - อำนาจตาม [Subcore 4-A §4.6.4 ชีวประวัติและการใช้ทางประวัติศาสตร์](subcore_04.010_data_types.md#464-biography-and-historical-use)
- รักษาหน้าที่ด้าน**การถอน การหมุนเวียน การแก้ไข และการกู้คืน**ตาม [Subcore 4-B §7.1 การเป็นเจ้าของอัตลักษณ์ตนเองและการกู้คืน](subcore_04.020_data_governance_and_control.md#71-identity-self-ownership-and-recoverability)

**การจัดการ — ข้อห้าม** ข้อจำกัดร่วมเพื่อป้องกันการครอบครองประเภท H, I และ K รวมถึงการรวมศูนย์ การขึ้นบัญชีเฝ้าติดตามโดยระบบความมั่นคงหรือข่าวกรอง การติดตามข้ามบริบท และการทำโปรไฟล์เชื่อมโยงความเชื่อ อยู่ใน [Subcore 4-A §4 ระดับการเข้าถึง](subcore_04.010_data_types.md#4-access-posture-bands) ข้อห้ามขาย แลกเปลี่ยน ซื้อเพื่อขายต่อ หรือรวบรวม**ข้อมูลส่วนบุคคลประเภท I**เพื่อเป็นนายหน้าหรือหาประโยชน์อยู่ใน [กฎการส่งต่อ](subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) ของส่วนเดียวกัน
