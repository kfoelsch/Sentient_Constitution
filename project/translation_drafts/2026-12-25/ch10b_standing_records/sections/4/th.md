<!-- locale: th -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: 14abcb15ce8da25128f620065bdebe3966e29b77d1ecb052c353cff0e67e7ac7 -->
<!-- source-title: 4. Question 1 — What Happened? -->
<!-- source-anchor: #4-question-1--what-happened -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-question-1--what-happened"></a>


### 4. คำถาม 1 — เกิดอะไรขึ้น?

<details>
<summary><strong><span style="color: #2563eb;">เส้นทางอ้างอิง</span></strong></summary>

- ต้นทาง: [§3](#3-the-three-questions) (*กรอบสามคำถาม*); [Subcores 3-A to 3-C](subcore_03.010_definition_structure.md) (*บันทึก การยืนยัน และการสืบจากนิยามถึงผล*).
- หลักสี่ประการ ได้แก่ **การมีส่วนร่วม** และ **การกำกับ** (การโต้แย้งได้และช่องทางทักท้วง) เป้าหมายหลัก **ความรุ่งเรือง** และ **ความต่อเนื่อง** (บันทึกที่สืบได้แยกข้อพบการมีส่วนช่วยกับการละเมิดเพื่อวัดภายหลัง)
- **ปลายทาง:**
  - [§4.2](#42-silence-is-the-default) through [§4.7](#47-forum-boundary) (*กฎคำถาม 1*);
  - [§5](#5-question-1-event-type-guide--what-kind-of-help-or-harm-occurred) through [§8](#8-handling-a-standing-record) (*ชนิดเหตุการณ์ ข้อกำหนดบันทึก การเก็บรักษา และการจัดการ*);
  - [Subcore 10-D §3](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it) through [Subcore 10-D §8 Question 2 measurement](subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); and
  - [Subcore 10-F Standing Integration](subcore_10.060_standing_integration.md#subcore-10-f-standing-integration--question-3-what-follows) (S10-F) (*คำถาม 3*).

</details>

<br>

*กล่าวโดยง่าย คำถาม 1 กำหนดเรื่องราวที่มีขอบเขตและโต้แย้งได้ ระบุผู้เกี่ยวข้อง เหตุการณ์หรือรูปแบบ ช่วงเวลา ข้อเท็จจริงยืนยัน และสถานะบันทึกก่อนพิจารณาระดับหรือผล ความช่วยเหลือและการละเมิดใช้บันทึกแยกกันเพื่อไม่ให้ลบกัน บันทึกเหล่านี้ไม่ใช่คะแนนนิยมและป้ายคลุมเครือ*

**บันทึกสถานะ**คือบันทึกมีขอบเขตที่ไฟล์นี้ใช้สำหรับผู้เกี่ยวข้อง ขอบเขตหน้าที่ ช่วงบันทึก สถานะทบทวน และบริบทตัดสินเฉพาะ ก่อนวัดต้องระบุ

- **ผู้เกี่ยวข้องและเวลา:**
  - บันทึกสถานะเกี่ยวกับใครหรืออะไร
  - เกี่ยวกับเหตุการณ์มีขอบเขตหรือรูปแบบที่กำหนด
  - การกระทำและผลที่เกี่ยวข้องเกิดเมื่อใดและที่ใด
- **ข้อเท็จจริงและสถานะ:**
  - ข้อเท็จจริงใดยืนยันแล้วและใดยังโต้แย้ง
  - หลักฐาน การระบุความรับผิด และช่องทางทักท้วงใดรองรับข้อพบ และ
  - สถานะทบทวน แก้ไข และแทนที่ปัจจุบันของบันทึก

แผนภาพตามเหตุการณ์เพื่อดูว่าเปิดบันทึกสถานะหรือไม่และบันทึกมีอะไร หัวข้อย่อยต่อไปกำหนดแต่ละกฎ ทาง “ไม่” แยกจากทางหลักไปขวา

```mermaid
flowchart TB
    SP1["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    SP2["&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"]
    E(["เหตุการณ์<br/><br/>เหตุการณ์มีขอบเขตหรือรูปแบบการกระทำซ้ำที่กำหนด"])
    D{"§4.3, §4.5, §6<br/><br/>เหตุเริ่มที่ยืนยันแล้วหรือไม่?"}
    O["§7 เปิดบันทึก<br/><br/>ผู้มีอำนาจที่ระบุอนุมัติ<br/>ผู้ดูแลแยกต่างหากลงรายการ<br/>§4.2 แจ้งผู้เกี่ยวข้อง"]
    C["§4 สิ่งที่ทุกบันทึกระบุ<br/><br/>ผู้เกี่ยวข้อง ขอบเขต ช่วงเวลา<br/>เหตุการณ์มีขอบเขตหรือรูปแบบที่กำหนด<br/>ข้อเท็จจริงยืนยันและโต้แย้ง<br/>หลักฐาน การระบุความรับผิด ช่องทักท้วง<br/>สถานะทบทวน แก้ไข แทนที่"]
    subgraph K["§4.1 บันทึกสองชนิด ไม่รวมเป็นคะแนนสุทธิ"]
        Con["§4.1 บันทึกสถานะการมีส่วนช่วย<br/><br/>ความช่วยเหลือยืนยัน<br/>10-D §4.2 วัดบนแกนการมีส่วนช่วย"]
        Vio["§4.1 บันทึกสถานะการละเมิด<br/><br/>ความเสียหายยืนยันรวมความล้มเหลวด้านความรับผิด<br/>10-D §4.2 วัดบนแกนการละเมิด"]
        Con ~~~ Vio
    end
    L["§4.4 บันทึกเชื่อมโยง<br/><br/>ผู้เกี่ยวข้องหนึ่งอาจมีหลายบันทึกตามเวลา<br/>บันทึกเกี่ยวข้องอ้างข้ามแต่ไม่หักล้างกัน"]
    X[["10-F — คำถาม 3<br/><br/>นอกไฟล์นี้<br/>ผลมาจากบันทึก<br/>และไม่เขียนบันทึกใหม่"]]
    N["§4.3 ไม่ใช่เหตุเริ่ม<br/><br/>ข้อกล่าวหา ความนิยม<br/>หรือความเห็นต่างที่คุ้มครอง"]
    S(["§4.2 ไม่มีบันทึกเป็นปกติ<br/><br/>การไม่มีเป็นภาวะปกติ<br/>ไม่บอกอะไรเกี่ยวกับใคร"])
    E --> D
    D ~~~ SP1
    SP1 ~~~ SP2
    D -->|ใช่| O
    D -->|ไม่| N
    N --> S
    O --> C
    C --> K
    K --> L
    L -.->|"§4.1 — ทุกผล<br/>ต้องสืบกลับถึงบันทึก"| X
    style E fill:#1e293b,stroke:#64748b,color:#ffffff
    style N fill:#1e293b,stroke:#ea580c,color:#ffffff
    style S fill:#1e293b,stroke:#64748b,color:#ffffff
    style D fill:#1e293b,stroke:#ea580c,color:#ffffff
    style O fill:#1e293b,stroke:#ea580c,color:#ffffff
    style C fill:#1e293b,stroke:#db2777,color:#ffffff
    style Con fill:#1e293b,stroke:#db2777,color:#ffffff
    style Vio fill:#1e293b,stroke:#db2777,color:#ffffff
    style K fill:#0f172a,stroke:#64748b,color:#ffffff,stroke-dasharray: 5 5
    style L fill:#1e293b,stroke:#db2777,color:#ffffff
    style X fill:#1e293b,stroke:#9333ea,color:#ffffff
    style SP1 fill:none,stroke:none,color:#111111
    style SP2 fill:none,stroke:none,color:#111111
```

