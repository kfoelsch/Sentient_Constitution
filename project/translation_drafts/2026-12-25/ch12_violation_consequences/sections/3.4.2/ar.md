<!-- locale: ar -->
<!-- source-file-sha256: ee46420acf59bb3b3cabdd5f7f8c5c766ad45b2df302cd9464f498b907bdc70a -->
<!-- canonical-section-sha256: 0ee63d4902799b08dccd3ef43eebfee275b96f2810ce479dd3c6c5fc53d1c261 -->
<!-- source-title: 3.4.2 Remedy-Parity Tripwire -->
<!-- source-anchor: #342-remedy-parity-tripwire -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="342-remedy-parity-tripwire"></a>
##### 3.4.2 إنذار تكافؤ الجبر

*بعبارة بسيطة: عندما تتأخر أعمال الجبر أو الاستعادة لفئة من القيود، تتخذ القيود الجديدة في تلك الفئة أخف صورة افتراضيًا وتدخل القائمة المراجعة.*

يجب على الجهات المعتمدة نشر عدد كل مما يلي لكل فترة ولكل فئة قيود تديرها

- القيود العامة الصادرة؛
- أعمال الجبر التي بدأت؛
- أعمال الجبر المكتملة؛
- قرارات الاستعادة؛ و
- إعادات التقييم المعلقة.

حين يتجاوز بدء الجبر أو مراجعة الاستعادة لفئة من القيود الحد الأقصى لطبقتها بموجب [الفصل السابع عشر §5 البت في الوقت المناسب وطبقات الأهمية وضوابط منع التأخير](core_17.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline)

- تكون القيود العامة الجديدة في تلك الفئة افتراضيًا **مفتوحة مع ضمانات** بموجب [§3 الأثر النهائي على المكانة](core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect) ما لم يوثق سجل التكامل خطرًا محددًا لضرر لا رجعة فيه أو خطرًا على السلامة يستلزم **الحجب**؛
- تدخل القيود العامة القائمة في تلك الفئة إعادة تقييم إلزامية بموجب [§4 الاستعادة وإعادة التقييم](core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment) خلال مهلة الطبقة نفسها؛ و
- يسجل فشل القدرة إخفاقًا في المتانة بموجب [§5.2 متانة نظام الجبر](core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) ويوجه بموجب قاعدة فشل القدرة في [الفصل السادس عشر §6 النقل والتوحيد ومنع الحكم الذاتي في القضايا — الاستمرارية ومنع الاستحواذ](core_16.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture) خارج العائلة أو النظام الذي تُسأل قدرته.
