# Def.C-S10.3 - th

<!-- AI-assisted draft, unreviewed. Source: definitions/capture_and_resistance.md, definition SHA-256 80f984458253bf2b8d675c5d4bf30a284cc9890c713698979591e837e7ed8826. -->

<a id="systemic"></a>

#### Def.C-S10.3 เชิงระบบ

<details>
<summary><strong><span style="color: #2563eb;">การสืบย้อน</span></strong></summary>

- องค์ประกอบกลุ่ม: [ผลเชิงระบบและการครอบงำ](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s10-systemic-effects-and-capture).
- อ่านร่วมกับ:
  - [สาระสำคัญเชิงระบบ](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality),
  - [การพึ่งพา](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency),
  - [ความเสี่ยง](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk),
  - [ความล้มเหลวต่อเนื่อง](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure), [สาระสำคัญ](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

</details>

<br>

*กล่าวง่าย ๆ คือผลที่เกิดจากการมีปฏิสัมพันธ์และการพึ่งพากันของระบบ ไม่ใช่จากการดูส่วนเดียวโดยลำพัง*

- **คืออะไร**
  - **ในขอบเขต:**
    - **ครอบคลุมผลจากปฏิสัมพันธ์ของระบบและความสัมพันธ์ การพึ่งพา รวมถึงผลจาก [การพึ่งพา](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency):**
      - ปฏิสัมพันธ์ขององค์ประกอบตั้งแต่สองส่วนขึ้นไป;
      - การแพร่ระหว่างระบบที่เกี่ยวกับการพึ่งพา;
      - ผลย้อนกลับระหว่างองค์ประกอบกับสิ่งที่พึ่งพา;
      - การสะสมของผลรายตัวที่ต่ำกว่าเกณฑ์.
    - กฎ: ประเมินผลจากปฏิสัมพันธ์ของระบบและความสัมพันธ์การพึ่งพา
    - ไม่ใช่ข้อแก้ตัว: ผลโดดเดี่ยวอย่างเดียวไม่พิสูจน์ปฏิสัมพันธ์เชิงระบบ
  - **นอกขอบเขต:**
    - ผลขององค์ประกอบเดียวที่ไม่มีปฏิสัมพันธ์;
    - ผลที่ไม่มีการแพร่ระหว่างระบบอันเกี่ยวกับการพึ่งพา.
<a id="systemic-a"></a>
- **การวัดและประเมิน**
  - **มาตรวัดหลัก:** [กลุ่มการวัดความต่อเนื่อง](../../../../z_subcore_definitions/subcore_03.apex_continuity_aim.md#measuring-continuity-preamble-measurement-family) — *สิ่งมีชีวิตที่มีความรู้สึกและระบบจะดำรงอยู่ได้อย่างเหมาะสมทางนิเวศ เชื่อถือได้ และผ่านความล้มเหลวได้หรือไม่*

    **การประเมินหลัก: ติดตามผลปฏิสัมพันธ์ระหว่าง**
    - องค์ประกอบ;
    - ความสัมพันธ์ การพึ่งพา [การพึ่งพา](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - วงจรป้อนกลับระหว่างกัน.

    ใช้การติดตามเมื่อการวิเคราะห์แยกส่วนประเมินเส้นทางปฏิสัมพันธ์สำคัญของสิ่งต่อไปนี้ต่ำไป:
    - [สาระสำคัญ](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality);
    - [ความเสี่ยง](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
    - [สาระสำคัญเชิงระบบ](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality).
  - มาตรวัดรอง: มาตรวัดร่วมที่เผยปฏิสัมพันธ์ซึ่งการวิเคราะห์ส่วนเดียวพลาด:
    - [สาระสำคัญเชิงระบบ](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality);
    - [การพึ่งพา](../../../../z_subcore_definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
    - [ความล้มเหลวต่อเนื่อง](../../../../z_subcore_definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
    - [สาระสำคัญ](../../../../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality).

    การประเมินรอง: เมื่อตรวจผลหลัก ให้ใช้มาตรวัดที่เกี่ยวข้องและรวมผลปฏิสัมพันธ์กับการแพร่ในการทบทวนสาระสำคัญและความเสี่ยง อย่าหยุดเพียงเพราะแต่ละส่วนดูดีลำพัง
<a id="systemic-c"></a>
- **สิ่งที่ต้องรักษา**
  - ความล้มเหลวหลัก: ตัดรูปแบบเชิงระบบออกเพียงเพราะไม่มีองค์ประกอบใดเกินเกณฑ์ รวมถึง:
    - ประเมินทีละส่วนโดยไม่ประเมินปฏิสัมพันธ์;
    - ไม่ประเมินการแพร่ที่เกี่ยวกับการพึ่งพา;
    - ประเมินผลต่ำกว่าเกณฑ์แยกกันเมื่อการสะสมมีสาระสำคัญ.
  - ความล้มเหลวรอง: จบการประเมินด้วยการวิเคราะห์องค์ประกอบเดียวเมื่อ [สาระสำคัญเชิงระบบ](../../../../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality) หรือวินัยของกลุ่มร่วมกำหนดให้ประเมินปฏิสัมพันธ์และการแพร่

---
