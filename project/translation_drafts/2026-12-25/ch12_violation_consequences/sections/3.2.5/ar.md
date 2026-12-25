<!-- locale: ar -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 9f64b9fe3559ef55702c4a99188b4d92e1ba41effeadf1f0ade9e0562e410025 -->
<!-- source-title: 3.2.5 What Every Lock Must Meet -->
<!-- source-anchor: #325-what-every-lock-must-meet -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="325-what-every-lock-must-meet"></a>
##### 3.2.5 متطلبات كل قيد

*بعبارة بسيطة: يجب أن يكون كل قيد ضروريًا ومتناسبًا وقابلًا للتدقيق والطعن وألا يتجاوز اللازم وأن يكون محدد المدة حيث أمكن. ويرتبط بنتيجة انتهاك متحقق منه لا بالهوية أو المكانة أو الاتهام أو السمعة.*

يجب أن يفي كل قيد بالمتطلبات المبينة في [§4 تصميم القيود وإنفاذها](#4-lock-design-and-enforcement):

- [§4.1 التعريف والارتباط](#41-definition-and-attachment) (*شرط النتيجة المتحقق منها وما يجوز لوصف السلوك وحقول الارتباط*)؛
- [§4.2 التناسب والمعايرة](#42-proportionality-and-calibration) (*الضرورة والتناسب وعدم تجاوز اللازم وتحديد المدة*)؛
- [§4.3 وضوح السجل والتصعيد](#43-record-visibility-and-escalation) (*قابل للتدقيق والطعن*)؛ و
- [§4.4 قواعد الانتهاك الخاصة](#44-special-violation-rules) و[§4.5 القيود الخاصة](#45-special-locks)، المبينان في حقول الارتباط نفسها.

تظل قاعدة عدم المقاصة ووضوح المساهمة خاضعتين ل[المتن الفرعي 10-B §4.4 سجلات المكانة المرتبطة وقاعدة عدم المقاصة](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge)؛ ويطبق الفصل القاعدة عند تصميم القيود وإنفاذها.
