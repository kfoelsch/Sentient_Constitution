<!-- locale: th -->
<!-- source-file-sha256: c92c163e09772d31a26768a122fc0e6698be973d3b07ab9a88351dffb8e2f20b -->
<!-- canonical-section-sha256: a10f7f49cfd47a8af4fa57c81edb9f2eedb2e94e87270e7dbf97b9630d11bbf5 -->
<!-- source-title: 7. Procedural Test 3 — Authority-Chain and Custody Validity -->
<!-- source-anchor: #7-procedural-test-3--authority-chain-and-custody-validity -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="7-procedural-test-3--authority-chain-and-custody-validity"></a>
### 7. การทดสอบเชิงกระบวนการ 3 — ความชอบของสายอำนาจและการเก็บรักษา
<details>
<summary><strong><span style="color: #2563eb;">ร่องรอย</span></strong></summary>

- ก่อนหน้า [§6](#6-procedural-test-2--procedural-validity-and-proposal-publication-integrity) ความสมบูรณ์ของการเผยแพร่ข้อเสนอในการทดสอบเชิงกระบวนการ 2
- ขั้นต่อไป [§12](#12-ratification-and-adoption) เอกสารและข้อคาดหวังการเก็บรักษา รวมถึงข้อกำหนดความสอดคล้องตามนิยาม [*ประมวล*](definitions/subcore_03.integrative_corpus_and_authority.md#defi13-corpus) ในบทที่สาม
- อ่านร่วมกับ
  - [ความสมบูรณ์ของบันทึก](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity) และ [ความสมบูรณ์ของการระบุที่มา](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) เป็นการทดสอบทั่วไปที่ส่วนนี้ใช้
  - นิยาม [*ประมวล*](definitions/subcore_03.integrative_corpus_and_authority.md#defi13-corpus) ในบทที่สาม (*นิยามพื้นฐาน*) และ [README.md](README.md) สำหรับรหัสฉบับ
  - [ประมวลและลำดับอำนาจ](definitions/subcore_03.integrative_corpus_and_authority.md#defi1-corpus-and-authority-stack) (กลุ่ม Def.I1)
</details>

<br>

*กล่าวง่าย ๆ การทดสอบเชิงกระบวนการ 3 ตรวจสายการเก็บรักษา หากไม่มีใครบอกได้ว่าข้อความใดเป็นทางการ ใครอนุมัติ หรือมีผลเมื่อใด การแก้ไขนั้นย่อมไม่ผูกพันตามรัฐธรรมนูญ*

ข้อเสนอแก้ไขเป็นโมฆะเว้นแต่บันทึกการแก้ไขเข้า [ความสมบูรณ์ของบันทึก](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s118-record-integrity) และสายอำนาจเข้า [ความสมบูรณ์ของการระบุที่มา](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) สำหรับการแก้ไข:

- **บันทึก:** มีเอกสารรับรอง รหัสฉบับ วันที่มีผล และสายการเก็บรักษาที่สอดคล้องและเชื่อถือได้ โดยวัดตาม **ส่วนที่ 12** (*การให้สัตยาบันและการรับรอง*) และการควบคุมการเก็บรักษา**คลังข้อความ**;
- **อำนาจ:** ทุกคนบอกได้ว่าข้อความใดเป็นทางการ ใครอนุมัติ ด้วยอำนาจใด และมีผลเมื่อใด
