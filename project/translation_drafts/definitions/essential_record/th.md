# Def.A2.4 บันทึกสำคัญ

Unreviewed draft from Def.A2.4, source SHA-256 `0df54c7d7bca8ab04794d6ff358e7395e4cbae669e0f9a05fe6f7ed70ae1a3ce`.

**สถานะการทบทวน:** ยังไม่ได้ทบทวน

<details>
<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>

- เจ้าของ: [Chapter Fifteen §5.7 Keeping Forum Case Records](../core_15.000_forum.md#57-keeping-forum-case-records) (15.000 §5.7) และ [Chapter Twenty-Three §3.2 Custody Chain](../core_22.000_incorporation.md#32-custody-chain); อ่านควบคู่กับ [Subcore 15-D §4 Retention Classes and Physical Backup](../subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup)
- อ่านควบคู่กับ:
  - [Constitutional Library](forums_and_routing.md#defa22-constitutional-library),
  - [Constitutional Archive](forums_and_routing.md#defa21-constitutional-archive),
  - [Forum Case Record](forums_and_routing.md#defa25-forum-case-record),
  - [Auditability](transparency_and_audit.md#defo11-auditability).

</details>

<br>

*กล่าวอย่างง่าย: บันทึกสำคัญเก็บรักษาข้อมูลที่จำเป็นต่อการสร้างระเบียบรัฐธรรมนูญขึ้นใหม่ รวมถึงบันทึกการรับรองและการดูแลรักษา สำเนาทางกายภาพเก็บไว้ในมากกว่าหนึ่งภูมิภาค เพื่อไม่ให้ภัยพิบัติ การยึด หรือการเข้าควบคุมเพียงครั้งเดียวทำลายได้ทั้งหมด*

- **สิ่งนี้คืออะไร**
  - **อยู่ในขอบเขต:** รายการ [Forum Case Record](forums_and_routing.md#defa25-forum-case-record) ที่ไม่ใช่รายการทั่วไป หรือทะเบียน/ดัชนีของ [Constitutional Library](forums_and_routing.md#defa22-constitutional-library) หรือ [Constitutional Archive](forums_and_routing.md#defa21-constitutional-archive) ซึ่งระเบียบรัฐธรรมนูญไม่อาจแก้ไขชดเชยการสูญหายได้ ตามที่ [Subcore 15-D §4 Retention Classes and Physical Backup](../subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) ระบุ
      - [Constitutional Collision Record](interpretation_and_compliance.md#defi-i3-constitutional-collision-record) ทุกรายการเป็นบันทึกสำคัญด้วย
      - บันทึกการรับรองในสายการรับรอง และบันทึกการดูแลรักษาที่ [Chapter Twenty-Three §3.2 Custody Chain](../core_22.000_incorporation.md#32-custody-chain) กำหนด เป็นบันทึกสำคัญด้วย
      - [Standing Record](standing.md#defa312-standing-record) ที่มีตำแหน่งระดับ 5 ขึ้นไปบนแกนใดแกนหนึ่งเป็นบันทึกสำคัญด้วย ([Subcore 10-B §8.5 Physical Backup and Certified Copies](../subcore_10.020_standing_assessment.md#85-physical-backup-and-certified-copies)) สำเนาทางกายภาพต้องอยู่ในอย่างน้อยสามสถานที่แยกกันในภูมิภาคต่างกัน เพื่อไม่ให้ภัยพิบัติ การยึด คำสั่งทางกฎหมาย หรือการเข้าควบคุมใดเข้าถึงทุกสำเนาได้
      - บันทึกของ [Major Influencer](governance_architecture.md#defa-s47-major-influencer) แต่ละรายเป็นบันทึกสำคัญด้วย ([Subcore 7-I §7.2 The Major-Influencer Record](../subcore_07.090_public_disclosure_office.md#72-the-major-influencer-record))
      - Act Record ทุกฉบับสำหรับอำนาจพิเศษภายใต้ [Article XXVI-D](../core_04.040_rights_part_e.md#article-xxvi-d-act-records-for-exceptional-powers) (*Act Records for Exceptional Powers*) เป็นบันทึกสำคัญด้วย
    - **กฎ:** ระบุรายการคดีที่ไม่ใช่รายการทั่วไป รวมถึงทะเบียนหรือดัชนีห้องสมุดที่อยู่ในขอบเขตนี้
    - **ไม่ใช่ข้อแก้ตัว:** การมีแต่เนื้อหาทั่วไปไม่ทำให้เป็นบันทึกสำคัญ
  - **อยู่นอกขอบเขต:** รายการทั่วไป; รายการที่ไม่ใช่รายการทั่วไปตามปกติซึ่งมีสำเนาทางกายภาพหนึ่งชุด; และการดูแลรักษาเพื่อใช้งานของ [Standing Record](standing.md#defa312-standing-record) ซึ่งยังอยู่กับผู้ดูแลบันทึกตาม [Subcore 10-B §7 Record Custody and Opening Authority](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority)
<a id="essential-record-a"></a>
- **วิธีวัดและประเมิน**
  - **มาตรวัดหลัก:** [Accountability measurement family](apex_accountability_leg.md#measuring-accountability) และ [Timeliness measurement family](apex_timeliness_leg.md#measuring-timeliness) — *โครงสร้างแรงจูงใจ อำนาจตลาด และความรับผิดตอบคำถามทำให้หน้าที่เกิดผลจริงหรือไม่?* / *ข้อพิพาท การแก้ไข และการเยียวยาเสร็จทันเวลาที่การเยียวยาจะช่วยได้หรือไม่?*

    **การประเมินหลัก:** ตรวจว่าบันทึกสำคัญแต่ละรายการมีสำเนาในภูมิภาคต่างกันและอยู่กับผู้ดูแลต่างคนกัน และไม่มีภัยพิบัติ การยึด คำสั่ง หรือการเข้าควบคุมใดเข้าถึงทุกสำเนาได้
<a id="essential-record-c"></a>
- **สิ่งที่ต้องเป็นจริง**
  - **ความล้มเหลวหลัก:** การจัดบันทึกสำคัญเป็นรายการที่ไม่ใช่รายการทั่วไปตามปกติ หรือเก็บสำเนาทั้งหมดไว้ที่เดียวหรือภายใต้การควบคุมเดียว ถือว่าไม่เป็นไปตามข้อกำหนด
  - **ความล้มเหลวรอง:** เก็บสำเนาไว้กับกลุ่มฟอรัมที่จัดทำรายการนั้น หรือกับฝ่ายที่มีส่วนได้เสียต่อการสูญหาย
