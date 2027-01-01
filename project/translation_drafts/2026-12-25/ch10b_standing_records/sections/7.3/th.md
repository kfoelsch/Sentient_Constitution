<!-- locale: th -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: cc4f4a4ecfa942f4dee38c90e3549ed6945daa0da65ec9625a35f2ed57e50854 -->
<!-- source-title: 7.3 Record Custodian -->
<!-- source-anchor: #73-record-custodian -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="73-record-custodian"></a>

#### 7.3 ผู้ดูแลบันทึก

ทุกบันทึกมี [**record custodian**](definitions/subcore_03.accountability_governance_architecture.md#defa-s36-record-custodian) ที่ระบุให้เก็บ คุมรุ่นตาม**ส่วน 6.4** เผยแพร่ช่องทักท้วงตาม**ส่วน 6.1** และรับผิดความต่อเนื่อง เป็นที่นั่งแยกจากผู้มีอำนาจเปิด ([§7.1 การแยกหน้าที่](#71-separation-of-duties))

- **การดูแลต้องไม่ขาด:** เมื่อผู้ดูแลยุบ มีผลประโยชน์ขัด หรือถูกแทน ให้โอนพร้อมร่องรอยตรวจเต็มตาม [Evidence Preservation](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) ไปผู้สืบต่อที่กฎบัตรหรือการกำหนดสำรองระบุ หรือถ้าไม่ระบุไปผู้ดูแลสำรอง ([§9.4 ผู้เก็บบันทึกสำรอง](#94-backup-record-custodian))
- **หากผู้ดูแลสำรองทำไม่ได้:** เวทีกำกับตาม**ส่วน 4.7** เก็บหรือแต่งตั้งผู้ผ่านเกณฑ์ [§7.10 ใครถือที่นั่งบันทึกสถานะได้](#710-who-may-hold-a-standing-record-seat) ผู้เกี่ยวข้อง ผู้เรียกร้อง หรือผู้ทักท้วงนำไปเวทีได้ทันที เวทีที่เก็บหรือแต่งตั้งผู้เก็บไม่ฟังข้อโต้แย้งบันทึกนั้น
- **บันทึกเดียวหรือทั้งหมด:** หากขัดกันเพียงบันทึกเดียวให้ย้ายเฉพาะนั้น (ดู *ผู้ดูแลขัดกันในบันทึกเดียว*) หากผู้ดูแลสิ้นสุดหรือทำต่อไม่ได้ ให้ย้ายทุกบันทึกพร้อมร่องรอย

