<!-- locale: th -->
<!-- source-file-sha256: a166ae6e7dc53ff1dc159432f5a65da9ffcf1532b9b29862f5c47e1f49f6811f -->
<!-- canonical-section-sha256: 04d338aee393204ba1d843c74aab944e4821bc6879f6d7dd653411596bc2eec0 -->
<!-- source-title: 4.2 Weakening Defeats a Definition -->
<!-- source-anchor: #42-weakening-defeats-a-definition -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-weakening-defeats-a-definition"></a>
#### 4.2 การทำให้อ่อนลงทำให้นิยามใช้ไม่ได้

ส่วนนี้เป็นกฎว่าด้วยการสร้างและอ่านนิยาม ส่วนการที่ระบบไม่ผ่านนิยามในทางปฏิบัติและรูปแบบหลีกเลี่ยงใดนับได้ ให้เป็นไปตาม [Subcore 3-B §3 ความสมบูรณ์ของนิยามและข้อจำกัดการหลีกเลี่ยง](subcore_03.020_definition_integrity.md#3-definition-integrity-and-anti-evasion-constraints) และ [§4 การไม่ปฏิบัติตามจากพฤติกรรมระบบที่สังเกตได้](subcore_03.020_definition_integrity.md#4-non-compliance-from-observable-system-behavior)

นิยามยังไม่สำเร็จหากการสร้าง การอ่าน หรือการใช้ทำให้ส่วนหนึ่งผ่านพร้อมกับ
- บั่นทอน เลี่ยง หรือขัดกับอีกส่วน
- ให้ผลที่ไม่ตรงกับความหมาย การประเมิน และข้อกำหนดในโลกจริงของนิยามอย่างครบถ้วนเมื่อระบบทั้งหมดทำงาน
- ผ่านได้เพียงบางส่วน เฉพาะกรณีที่เลือก หรือเฉพาะบางเงื่อนไข ทั้งที่ผลผ่านนั้นไม่คงอยู่ในเงื่อนไขที่นิยามกำหนดจริง
