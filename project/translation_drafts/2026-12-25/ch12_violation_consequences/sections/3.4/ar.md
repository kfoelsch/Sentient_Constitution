<!-- locale: ar -->
<!-- source-file-sha256: ac0333416e0971a8d6812d5ba9ec9299d4040b00f428aa20630649970c246b95 -->
<!-- canonical-section-sha256: 74a80791545a0d4dd39f8c1314fb2b2c2fa97f9106b5a631571ddc287069c63d -->
<!-- source-title: 3.4 Remedy Parity and Lock Preconditions -->
<!-- source-anchor: #34-remedy-parity-and-lock-preconditions -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="34-remedy-parity-and-lock-preconditions"></a>
#### 3.4 تكافؤ الجبر والشروط المسبقة للقيود

*بعبارة بسيطة: إصدار القيود قليل الكلفة، أما الجبر والاستعادة والمراجعة فمكلفة. إذا ترك الأمر دون تدخل، يستمر الجزء الأقل كلفة من هذا الفصل بينما يحرم الجزء المكلف من الموارد. يربط هذا القسم بينهما، فلا يفرض قيد عادي حتى يفتح ملف الجبر لنتيجة الانتهاك نفسها. وحين تتأخر أعمال الجبر أو الاستعادة لفئة من القيود عن مهلتها، تتخذ القيود العادية الجديدة أخف صورة افتراضيًا وتخضع القائمة للمراجعة. وتستثنى أشد القيود حتى لا يؤدي إغراق طابور الجبر إلى إسقاطها.*

لهذا القسم أربعة أجزاء

- [§3.4.1 شرط فتح ملف الجبر](#341-opened-remedy-precondition);
- [§3.4.2 إنذار تكافؤ الجبر](#342-remedy-parity-tripwire);
- [§3.4.3 الاستثناءات من الإنذار](#343-exemptions-from-the-tripwire)؛ و
- [§3.4.4 قياس تكافؤ الجبر](#344-measuring-remedy-parity).
