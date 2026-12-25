<!-- locale: th -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 4bc16aac5810869ea96b5121958120257b41f790a476d7e9f06ae9b4c271f7a1 -->
<!-- source-title: 7.7 When a System Charter or Institutional Charter Leaves a Seat Unnamed -->
<!-- source-anchor: #77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="77-when-a-system-charter-or-institutional-charter-leaves-a-seat-unnamed"></a>

#### 7.7 เมื่อกฎบัตรระบบหรือสถาบันไม่ระบุที่นั่ง

เมื่อทางปกติใช้ไม่ได้ บันทึกไปที่ใดขึ้นกับสามคำถามที่แผนภาพเรียงไว้ ส่วนนี้ว่าด้วยกฎบัตรระบบหรือสถาบันที่ไม่ระบุที่นั่ง [§7.8 Fallback When No System Charter or Institutional Charter Reaches the Standing Record](#78-fallback-when-no-system-charter-or-institutional-charter-reaches-the-standing-record) ครอบคลุมกรณีไม่มีกฎบัตรถึงบันทึก

<details>
<summary><strong><span style="color: #2563eb;">คำแนะนำผู้อ่าน (ไม่มีผลบังคับ): อ่านแผนภาพอย่างไร</span></strong></summary>

> กล่าวโดยง่าย สำนักงานที่กฎบัตรระบุจัดการบันทึก หากไม่ระบุที่ กฎบัตรใช้ไม่ได้จนแก้ และส่งบันทึกไปผู้มีอำนาจกับผู้ดูแลสำรองหรือเวที หากไม่มีกฎบัตรครอบคลุม การจัดที่เผยแพร่ของสถาบันชี้ขาด หากไม่มีก็ส่งยืนยันอิสระ หรือองค์กรที่อาศัยบันทึกสำหรับงานไม่เป็นทางการขนาดเล็ก
>
> ทุกทางจบกล่องเดียว สำนักงานหนึ่งยืนยันข้อเท็จจริง อีกแห่งลงและเก็บ แล้ว [§8 Handling a Standing Record](#8-handling-a-standing-record) กำกับการจัดการ ลูกศรทึบเป็นทางหลัก เส้นจุดคือการส่งต่อที่ระบุส่วน กล่องขอบคู่เป็นของบทอื่น กล่องสุดท้ายดึงผลสถานะจากบันทึกโดยไม่เขียนใหม่ แผนภาพไม่เพิ่มหน้าที่ ที่นั่ง หรือเขตข้อมูล

</details>

<br>

```mermaid
flowchart TB
    S(["§7.2, §7.3 บันทึกต้องมี<br/>ผู้มีอำนาจเปิด<br/>และผู้ดูแลบันทึก"])
    Q1{"§7.7, §7.8<br/>กฎบัตรระบบหรือสถาบัน<br/>ครอบคลุมบันทึกหรือไม่?"}
    Q2{"§7.7<br/>ที่จำเป็นทุกที่<br/>ระบุและมีผู้ถือหรือไม่?"}
    Q3{"§7.8<br/>มีการจัดที่นั่ง<br/>เผยแพร่หรือไม่?"}
    G["§7.7 ไม่ระบุหรือที่ว่าง<br/><br/>กฎบัตรใช้ไม่ได้จนแก้<br/>ผู้มีอำนาจสำรองยืนยัน ผู้ดูแลสำรองเก็บ<br/>หรือเวทีตาม §4.7 รับ<br/>บันทึกคงครบกับผู้ดูแลเดียว"]
    N["§7.2, §7.3 ผู้ระบุทำงาน<br/><br/>แผนบทบาทระบุชื่อ<br/>ยังใช้ข้อกันออก §7.4 ถึง §7.6"]
    L["§7.8 การจัดที่เผยแพร่ชี้ขาด<br/><br/>ที่ยืนยันหรืออนุมัติ: ยืนยัน<br/>ที่บันทึก: เก็บ<br/>ที่เริ่มต้นไม่ทำทั้งสอง"]
    I["§7.8 ไม่มีการจัดที่เผยแพร่ด้วย<br/><br/>ยืนยันอิสระตาม §7.4 หรือ<br/>องค์กรที่อาศัยตาม §7.9 สำหรับบันทึกเล็กไม่เป็นทางการ"]
    X[["บทที่ห้า §6.7<br/><br/>นอกไฟล์นี้<br/>บันทึกช่องว่าง ช่วงตอบสนอง<br/>และคืนการดูแล"]]
    E["§8 ลงและเก็บบันทึกสถานะ<br/><br/>สำนักงานหนึ่งยืนยัน อีกแห่งลงและเก็บ<br/>ทุกรายการระบุผู้ทำและอำนาจ<br/>§8 กำกับการจัดการต่อไป"]
    T[["10-F — คำถาม 3<br/><br/>นอกไฟล์นี้<br/>ผลสถานะมาจากบันทึก<br/>ไม่เขียนบันทึกใหม่"]]
    S --> Q1
    Q1 -->|"ใช่"| Q2
    Q1 -->|"ไม่"| Q3
    Q2 -->|"ไม่"| G
    Q2 -->|"ใช่"| N
    Q3 -->|"ใช่"| L
    Q3 -->|"ไม่"| I
    G -.->|"§7.7 กระบวนช่องว่าง"| X
    G --> E
    N --> E
    L --> E
    I --> E
    E -.->|"§8 ทุกผล<br/>ต้องสืบถึงรายการระบุผู้ทำ"| T
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style Q1 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q2 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style Q3 fill:#1e293b,stroke:#ea580c,color:#ffffff
    style G fill:#1e293b,stroke:#db2777,color:#ffffff
    style N fill:#1e293b,stroke:#2563eb,color:#ffffff
    style L fill:#1e293b,stroke:#2563eb,color:#ffffff
    style I fill:#1e293b,stroke:#ea580c,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style E fill:#1e293b,stroke:#db2777,color:#ffffff
    style T fill:#1e293b,stroke:#9333ea,color:#ffffff
```

กฎบันทึกตามกฎบัตรดังกล่าวอยู่เต็มใน [Subcore 10-A §5 Unnamed Seats in a System Charter or Institutional Charter](subcore_10.010_standing_record_event_types_fields_custody.md#5-unnamed-seats-in-a-system-charter-or-institutional-charter) หลักประกันคือ

- **ใช้ไม่ได้จนแก้:** กฎบัตรไม่ระบุที่จำเป็นหรือทางอิสระเป็นโมฆะ และห้ามเปลี่ยนให้เป็นเช่นนั้น [Chapter Five §6.7 Gaps in the Map for Operator Standing Records](core_05.000_charters.md#67-gaps-in-the-map-for-operator-standing-records) กำกับช่องว่าง
- **ห้ามเติมทางอื่น:** เมื่อที่จำเป็นว่างโดยไม่มีผู้แทนถูกต้อง ไม่มีใครทำหน้าที่นั้น บันทึกไปผู้มีอำนาจและผู้ดูแลสำรอง หรือเวทีตาม [§4.7 Forum Boundary](#47-forum-boundary) แต่ละบันทึกอยู่ครบกับผู้ดูแลเดียว
- **จากในสายออกนอก:** เมื่อแจ้งช่องว่างถึงเวที นายทะเบียน หรือผู้มีอำนาจสำรอง บันทึกในสำนักงานสายควบคุมของฝ่ายกฎบัตรย้ายไปผู้ดูแลสำรองพร้อมร่องรอยเต็ม
- **เข้าถึงไม่ใช่อำนาจ:** ผู้ดูแลที่ถูกขอให้ถือที่ไม่ได้มอบหมายปฏิเสธ ลงคำขอและช่องว่าง ส่งบันทึกต่อ และคงหน้าที่หยุด ลง รักษา แจ้ง ส่งต่อ

