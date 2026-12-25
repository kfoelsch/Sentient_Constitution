<!-- locale: ar -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: ca199ee8dabafa7c9ec0f19b004109aee866592ea2f202147fc4026485e3a35c -->
<!-- source-title: 4. Lock Design and Enforcement -->
<!-- source-anchor: #4-lock-design-and-enforcement -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-lock-design-and-enforcement"></a>
### 4. تصميم القيود وإنفاذها

*بعبارة بسيطة: متى لزم قيد بموجب [§3.2 الوقاية — القيود العامة على المكانة](#32-prevention--general-standing-locks)، يبين هذا القسم كيفية تصميمه وإنفاذه وتحديده ومعايرته وإبقاء شروطه واضحة وقابلة للمراجعة، وأي القيود الخاصة إلزامية وأي قواعد الانتهاك الخاصة تغير النطاق أو الإجراءات. وهو لا يعيد قياس الفصل العاشر ولا يتيح للمساهمة مقاصة القيد.*

صمم القيد بهذا الترتيب

- **حدد القيد**
  - بين ما يرتبط به ([§4.1 التعريف والارتباط](#41-definition-and-attachment)).
  - لا تجعله أوسع مما يتطلبه الخطر ([§4.2 التناسب والمعايرة](#42-proportionality-and-calibration)).
  - أظهر الشروط وأبق مسارًا للمراجعة ([§4.3 وضوح السجل والتصعيد](#43-record-visibility-and-escalation)).
- **طبق القواعد الخاصة**
  - طبق قواعد الانتهاك الخاصة التي تشكل ذلك الارتباط ([§4.4 قواعد الانتهاك الخاصة](#44-special-violation-rules)).
  - طبق القيود الخاصة الإلزامية باستخدام حقول الارتباط نفسها ([§4.5 القيود الخاصة](#45-special-locks)).
- **افصل التعليق المؤقت**
  - التعليق المؤقت ليس قيدًا؛ أبقه منفصلًا عن كل ذلك ([§4.6 التعليقات المؤقتة والقيود](#46-interim-holds-and-locks)).

**المساهمة لا تقاص القيد**

- **المساعدة السابقة**
  - المساعدة السابقة لا تلغي ضررًا متحققًا منه ولا تتجاوز الجبر ولا تفتح مسارًا مشروطًا مقيدًا.
  - ترد قاعدة عدم المقاصة في [المتن الفرعي 10-B §4.4 سجلات المكانة المرتبطة وقاعدة عدم المقاصة](subcore_10.020_standing_assessment.md#44-linked-standing-records-and-no-offset-bridge) وتنطبق هنا.
  - قد تحسب المساعدة بعد الانتهاك ردًا للحق بموجب [§3.1.2 الجبر](#312-remedy)، وفي هذا الموضع وحده.
- **موضع معالجة المساهمة**
  - يبين [§3 الانتهاك والتصحيح والوقاية](#3-violation-correction-and-prevention) بالفعل أن المساهمة لا تقرر القيود.
  - تتناول [§3 عواقب المساهمة](core_11.000_contribution_consequences.md#3-contribution-consequences) و[§4 الاستعادة وإعادة التقييم](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) ما يمكن للمساهمة فعله.
