<!-- locale: ar -->
<!-- source-file-sha256: 9b20f6ff0b63a0c5a7948d5ac2f5c2eabdf9ba553d1d91dcb2619d9d538be604 -->
<!-- canonical-section-sha256: 90b409206c7ecbd02e51d16c0b9e078f9cbf124fc92429573d98835f771618b5 -->
<!-- source-title: 7.1 Four-Seat Separation Map -->
<!-- source-anchor: #71-four-seat-separation-map -->
<!-- translation-status: AI-assisted, unreviewed -->
<!-- translation-tool: Claude Sonnet, 2027-01-01; checked against the English by a separate Claude Sonnet pass -->

#### 7.1 خريطة الفصل بين المقاعد الأربعة

يجب على كل **فعل مُلزِم بصورة جوهرية** أن يراعي هذه الضمانات الخاصة بالفعل نفسه:

- يجب ألا يتحقق المقعد المبادِر من فعله أو يأذن به.
- يجب ألا يتولى مقعد التحقق أو الإذن حفظ السجل الرسمي للفعل.
- يجب ألا يراجع مقعد التحقق أو الإذن اعتراضًا على الفعل.
- يجب أن يكون مقعد التحقق أو الإذن ومقعد مراجعة الاعتراضات خارج [سلسلة السيطرة الجوهرية](z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) للمقعد المبادِر.

<details>
<summary><strong><span style="color: #2563eb;">إرشاد للقارئ (غير مُلزِم): خريطة الفصل بين المقاعد الأربعة</span></strong></summary>

> تبيّن هذه الخريطة الوظائف الأربع وتتبّعًا نموذجيًا لفعل وسجل الفعل الخاص به. وهي لا تضيف مقعدًا خامسًا، ولا تفرض تسلسلًا واحدًا على الجميع، ولا تغيّر قواعد الفصل 6 بشأن الاستقلال أو الجمع المتناسب بين المقاعد أو الإجراءات الطارئة أو توجيه الاعتراضات.

</details>

<br>

```mermaid
flowchart TB
    I["المقعد المبادِر<br/><br/>يطلب الفعل أو يقترحه أو يشغّله<br/>أو يطالب به أو يبدؤه"]
    V["مقعد التحقق أو الإذن<br/><br/>يفحص الأدلة والسلطة؛<br/>يتحقق أو يأذن أو يرفض أو يضع شروطًا"]
    R["مقعد حفظ السجل الرسمي<br/><br/>يدوّن سجل الفعل ويعدّله ويحفظه<br/>وينشره"]
    C["مقعد مراجعة الاعتراضات<br/><br/>يتلقى الاعتراضات ويراجعها؛<br/>يصحّح أو يقيّد أو يوجّه"]
    I -->|فعل أو طلب| V
    V -->|قرار| R
    R -->|السجل الرسمي يسند| C
    C -->|نتيجة المراجعة| R
    style I fill:#1e293b,stroke:#64748b,color:#ffffff
    style V fill:#1e293b,stroke:#ea580c,color:#ffffff
    style R fill:#1e293b,stroke:#2563eb,color:#ffffff
    style C fill:#1e293b,stroke:#9333ea,color:#ffffff
```
