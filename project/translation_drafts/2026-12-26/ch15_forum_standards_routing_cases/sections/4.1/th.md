<!-- locale: th -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 ลำดับข้อพิพาท

<a id="dispute-sequencing"></a>
ข้อพิพาทปกติในระบบ สถาบัน หรือขอบเขตตัดสินใจที่ได้รับอนุญาตแล้วดำเนินสองขั้น

- ขั้นแรกใช้เส้นทาง [การมีส่วนร่วมของผู้มีส่วนได้เสียในระบบ](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) ที่เผยแพร่เพื่อคัดค้านและกระบวนการที่ชอบ
- ในกรณีต่อไปนี้ บทนี้ส่งเรื่องไปเวทีตามประเด็นหลักภายใต้ **ส่วนที่ 4**
  - ผลยังเป็นข้อโต้แย้ง
  - ไม่มีเส้นทาง
  - เส้นทางถูกครอบงำ หรือ
  - ไม่อาจให้การเยียวยาที่จำเป็นโดยชอบด้วยกฎหมาย

กฎสามข้อป้องกันมิให้ลำดับนี้กลายเป็นเครื่องมือถ่วงเวลา

- เวที**ความสุจริต** **ขอบเขตเวทีเทคนิค** **สิ่งแวดล้อม** และ**รัฐธรรมนูญ**เป็นผู้นำตามปกติเมื่อขอบเขตของตนเป็นประเด็นหลัก นี่คือลำดับปกติ
- กระบวนการภายในที่ยังไม่เสร็จ ป้ายว่า "ใช้ช่องทางครบแล้ว" หรือข้ออ้างว่าทบทวนภายในไม่เสร็จ ต้องไม่ขัดขวางผู้นำเหล่านี้ เบียดคำวินิจฉัยเนื้อหา หรือใช้เวลาตาม **มาตรา XXX-C** (*เกณฑ์พื้นฐานการแก้ไขทันเวลาและป้องกันความล่าช้า*) จนหมด
- หากการรอเป็นภัยสำคัญต่อสิทธิ หลักฐาน ความเป็นอิสระ หรือวิธีฟื้นคืนสิ่งที่เสียไปในทางปฏิบัติ ต้องเปิดทางเข้าถึงโดยตรง

```mermaid
flowchart TB
  dispute[ข้อพิพาทปกติในระบบที่ได้รับอนุญาตแล้ว]
  challengePath[["ช่องทางโต้แย้งการมีส่วนร่วมในระบบของผู้มีส่วนได้เสียที่เผยแพร่<br/><br/>อยู่นอกบทนี้"]]
  stillOpen["ยังโต้แย้ง ขาดหาย ถูกครอบงำ หรือให้การเยียวยาไม่ได้"]
  route[บทที่สิบห้าจัดส่งตามส่วนได้เสียหลัก]
  lead["กลุ่มหลัก: ผู้มีความรู้สึก เทคนิค สถาบัน สิ่งแวดล้อม ความสุจริต หรือรัฐธรรมนูญ"]
  direct["เข้าถึงโดยตรงหากความล่าช้าคุกคามสิทธิ หลักฐาน ความเป็นอิสระ หรือการฟื้นคืน"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
