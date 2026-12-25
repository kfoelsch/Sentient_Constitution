<!-- locale: th -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 0ee63d4902799b08dccd3ef43eebfee275b96f2810ce479dd3c6c5fc53d1c261 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 เกณฑ์กระตุ้นความสมดุลการเยียวยา

*กล่าวอย่างง่าย เมื่อการเยียวยาหรือฟื้นฟูของข้อจำกัดประเภทหนึ่งล่าช้า ข้อจำกัดใหม่ประเภทนั้นใช้รูปแบบเบาที่สุดโดยปริยาย และข้อเดิมเข้าสู่การทบทวน*

ผู้รับใช้ข้อกำหนดต้องเผยแพร่จำนวนต่อไปนี้ในแต่ละช่วงเวลาและข้อจำกัดแต่ละประเภทที่ดูแล

- ข้อจำกัดทั่วไปที่ออก
- การเยียวยาที่เริ่ม
- การเยียวยาที่เสร็จ
- การฟื้นฟูที่ตัดสินแล้ว และ
- การประเมินใหม่ที่ค้าง

เมื่อการเริ่มเยียวยาหรือทบทวนฟื้นฟูของข้อจำกัดประเภทหนึ่งเกินขอบเขตเวลาตามระดับใน [บทที่สิบเจ็ด §5 การแก้ไขทันเวลา ระดับสาระสำคัญ และวินัยต้านความล่าช้า](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline)

- ข้อจำกัดทั่วไปใหม่ประเภทนั้นใช้ **เปิดพร้อมมาตรการคุ้มครอง** ตาม [§3 ผลสถานะขั้นสุดท้าย](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect) โดยปริยาย เว้นแต่บันทึกระบุความเสียหายย้อนคืนไม่ได้หรือความเสี่ยงความปลอดภัยเฉพาะที่ต้อง **ปิดกั้น**
- ข้อจำกัดทั่วไปเดิมประเภทนั้นเข้าสู่การประเมินใหม่ภาคบังคับตาม [§4 การฟื้นฟูและประเมินใหม่](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) ภายในช่วงเวลาเดียวกัน และ
- บันทึกความล้มเหลวด้านขีดความสามารถเป็นความล้มเหลวด้านความยั่งยืนตาม [§5.2 ความยั่งยืนของระบบเยียวยา](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) และส่งตามกฎความล้มเหลวด้านขีดความสามารถของ [บทที่สิบหก §6 การโอน การรวม และการห้ามตัดสินตนเอง — ความต่อเนื่องและการต้านการครอบงำ](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) ไปนอกกลุ่มหรือระบบที่ถูกตั้งคำถาม
