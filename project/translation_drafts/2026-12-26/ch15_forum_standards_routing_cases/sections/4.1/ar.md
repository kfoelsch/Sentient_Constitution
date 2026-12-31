<!-- locale: ar -->
<!-- source-file-sha256: 3ca93385c98973ad0937b9f3687c546ba3b1fc7f99528dd5be9e2054ba65b239 -->
<!-- canonical-section-sha256: 3d9323847c78b6c8bcccffded4d11b5b4930408983dd7d2f0c859621f415249a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 تسلسل النزاع

<a id="dispute-sequencing"></a>
داخل نظام أو مؤسسة أو مجال قرار مأذون به بالفعل، يمر النزاع العادي بخطوتين:

- يستخدم أولاً مسار [مشاركة أصحاب المصلحة في النظام](definitions/subcore_03.participation_collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) المنشور للطعن والإجراءات الواجبة.
- يرسل الفصل المسألة إلى المنتدى الملائم لرهانها الأولي بموجب **القسم 4** حين يكون ذلك المسار:
  - يترك النتيجة متنازعاً عليها؛
  - غير موجود؛
  - مستحوذاً عليه؛ أو
  - عاجزاً عن منح الانتصاف اللازم قانوناً.

تمنع ثلاث قواعد تحول هذا التسلسل إلى وسيلة للتأخير:

- تقود منتديات **النزاهة** و**المجالات التقنية للمنتديات** و**البيئة** و**الدستور** افتراضياً حين يكون مجالها الرهان الأولي. هذا هو الترتيب العادي ولا يجيز تجاوز التسلسل.
- لا يجوز لإجراء داخلي غير مكتمل أو وصف «استنفاد» أو ادعاء عدم انتهاء المراجعة الداخلية أن يؤخر تلك الجهات أو يزيح قرارها في الموضوع أو يستنفد المهل في **المادة XXX-C** (*الحد الأدنى للحل في الوقت المناسب ومنع التأخير*).
- يبقى الوصول المباشر متاحاً حين يهدد الانتظار الحقوق أو الأدلة أو الاستقلال أو وسيلة عملية لاستعادة ما فُقد تهديداً مادياً.

```mermaid
flowchart TB
  dispute[نزاع عادي في نظام مأذون به بالفعل]
  challengePath[["مسار الطعن المنشور لمشاركة أصحاب المصلحة في النظام<br/><br/>خارج هذا الفصل"]]
  stillOpen["لا يزال متنازعاً عليه أو مفقوداً أو مستحوذاً عليه أو عاجزاً عن منح الانتصاف"]
  route[الفصل الخامس عشر يوجه بحسب الرهان الأولي]
  lead["الأسرة القائدة: الكائنات الواعية أو التقنية أو المؤسسات أو البيئة أو النزاهة أو الدستور"]
  direct["وصول مباشر إذا هدد التأخير الحقوق أو الأدلة أو الاستقلال أو الاستعادة"]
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
