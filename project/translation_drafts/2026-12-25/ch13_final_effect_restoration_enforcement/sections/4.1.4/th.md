<!-- locale: th -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 ขอบเขตการฟื้นคืนและข้อจำกัดเมื่อเกิดซ้ำต่อเนื่อง

การคืนสถานะไม่ใช่การให้อภัยอัตโนมัติ การลบบันทึก หรือการหักล้างด้วยผลงาน การทำสำเร็จบางส่วนอาจรองรับข้อจำกัดที่แคบลงได้เมื่อการคุ้มครองที่เหลือเพียงพอ การเยียวยาเสร็จไม่ทำให้หมดความจำเป็นในการป้องกัน หากตรวจสอบแล้วว่าอันตรายหรือรูปแบบเดิมเกิดซ้ำหลังเยียวยา หรือความเสี่ยงเกิดซ้ำยังคงอยู่ อาจกำหนดหรือคงข้อจำกัดสถานะทั่วไปตาม [§3.2 การป้องกัน — ข้อจำกัดทั่วไปที่คงอยู่](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) (ข้อจำกัดการเกิดซ้ำต่อเนื่อง) ไม่ใช่ชนิดแยกและต้องผ่าน [§4 การออกแบบและบังคับใช้ข้อจำกัด](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) กฎคืนสถานะเฉพาะของข้อจำกัดบริการเวที การมีส่วนร่วมผู้มีส่วนได้เสีย อำนาจสถาบัน และความไว้วางใจที่ขัดรัฐธรรมนูญมีผลเหนือกฎทั่วไป ข้อจำกัดการปรับโครงสร้างเมื่อยุบใช้กฎถาวรใน [§4.2 ข้อจำกัดถาวร](#42-permanent-locks)
