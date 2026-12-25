<!-- locale: th -->
<!-- source-file-sha256: ea0ca0b79dfa47394eda875aa282c7e9e457e98ac85f36c69b6e38b8ea17ac8c -->
<!-- canonical-section-sha256: 9431bc9dfd87607870e1ef359e60bd34c21e51880a82db829558af29df5bde03 -->
<!-- source-title: 6. Slot Grammar and Shared Scaling -->
<!-- source-anchor: #6-slot-grammar-and-shared-scaling -->
<!-- translation-status: AI-assisted, unreviewed -->

### 6. ไวยากรณ์ช่องและมาตราส่วนร่วม

<details>
<summary><strong><span style="color: #2563eb;">เส้นทางอ้างอิง</span></strong></summary>

- ต้นทาง: [§4 มิติข้อมูลเข้าด้านขนาดและความร้ายแรง](#4-magnitude-and-severity-input-dimensions).
- อ่านร่วม: [§8 มาตรา LEQU สัดส่วนรวม — แกนคุณูปการและแกนละเมิด](#8-unified-proportional-lequ-scale--contribution-and-violation-axes).

</details>

<br>

<a id="651-what-the-slot-grammar-does"></a>
<a id="661-what-the-slot-grammar-does"></a>
<a id="671-what-the-slot-grammar-does"></a>
<a id="711-what-the-slot-grammar-does"></a>

*กล่าวอย่างง่าย ส่วนนี้ตั้งชื่อที่สอดคล้องกันให้เก้าตำแหน่งในแต่ละแกนที่แยกกันสองแกน และอธิบายมาตราส่วนผลกระทบ แกนหนึ่งบันทึกคุณูปการที่ตรวจสอบแล้ว อีกแกนบันทึกการละเมิดที่ตรวจสอบแล้วใน Standing Record เลขช่องเดียวกันไม่รวมแกนหรือหักล้างอันตรายด้วยความช่วยเหลือ มาตราส่วนรวมใน **ส่วน 8** กำหนดทั้งสองแกนตามผลกระทบ LEQU เชิงสัดส่วน*

ไวยากรณ์ช่องใช้เลขช่อง `s` จาก **1** ถึง **9** แต่ละแกนมีตำแหน่งช่องของตนเอง

- **แกนคุณูปการ** บันทึกลักษณะของคุณูปการเชิงบวก และ
- **แกนการละเมิด** บันทึกข้อวินิจฉัยการละเมิดที่ตรวจสอบแล้ว

เลขช่องเดียวกันอาจปรากฏบนทั้งสองแกน แต่แกนยังแยกกัน ช่องคุณูปการไม่ใช่ช่องละเมิด และช่องละเมิดไม่ใช่ช่องคุณูปการ
