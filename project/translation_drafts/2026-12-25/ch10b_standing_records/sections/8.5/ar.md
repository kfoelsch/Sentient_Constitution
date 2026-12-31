<!-- locale: ar -->
<!-- source-file-sha256: 1a9d5309109de53295d682ad01188bca3edfd43fe4479a32021605f689f0066f -->
<!-- canonical-section-sha256: 54be406a480ddd0b9b61e8b50a16d7a0367b9be658c2f4f344efcbcb250a40bb -->
<!-- source-title: 8.5 Physical Backup and Certified Copies -->
<!-- source-anchor: #85-physical-backup-and-certified-copies -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="85-physical-backup-and-certified-copies"></a>

#### 8.5 النسخ الاحتياطي المادي والنسخ المصدقة

يبقى سجل المكانة بعد النظام الذي حفظه أولًا، وللكائن الواعي الذي يتعلق به مصلحة في القدرة على الاحتفاظ به.

- **سجلات الخانات العليا سجلات أساسية:** سجل المكانة في الخانة 5 أو أعلى على محور المساهمة أو الانتهاك ([الفصل الفرعي 10-D §6.1 الجدول 1 — تسميات عرض الخانات](subcore_10.040_standing_measurement.md#61-table-1--slot-display-labels)) هو [Essential Record](definitions/subcore_03.accountability_forums_and_routing.md#defa24-essential-record).
  - **متى:** يرتب الحافظ نسخة احتياطية مادية لكل إصدار في الخانة 5 أو أعلى، بدءًا من أول إصدار يعين الخانة ([§6.4 إدارة الإصدارات](#64-versioning)). يفعل النظام ذلك بالقاعدة دون طلب منفصل.
  - **أين:** تحفظ النسخ المادية بوصفها نسخًا احتياطية لسجل أساسي وفق [Subcore 15-D §4 Retention Classes and Physical Backup](subcore_16.040_forum_record_retention_custody.md#4-retention-classes-and-physical-backup) في ثلاثة مواضع منفصلة على الأقل في مناطق مختلفة وبحافظين مختلفين. لا يحفظها حافظ السجل أو أي شخص في [Material Control Line](definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) للموضوع أو للحافظ ([§7.4 لا حيازة ذاتية](#74-no-self-custody)).
  - **ما يبقى:** يظل الحافظ يحتفظ بالسجل الجاري وفق [§7.3 حافظ السجل](#73-record-custodian). تحفظ النسخ الاحتياطية وحدها في مواضع أخرى.
- **نسخة مصدقة عند الطلب:** يجوز لأي كائن واعٍ طلب نسخة مادية مصدقة من كل سجل مكانة عنه في أي خانة.
  - **النسخة وكلفتها:**
    - **ما هي:** نسخة مطابقة للإصدار الحالي على الورق أو وسيط مادي متين، تحمل الإصدار والتاريخ والبصمة الرقمية ويصدق الحافظ على مطابقتها.
    - **بكلفتها:** لا يتقاضى الحافظ أكثر من الكلفة الفعلية لصنع النسخة وتصديقها وإيصالها، ولا شيء سواها. لا تستخدم الكلفة لثني الطالب أو تأخيره أو تعليق الطلب على أمر آخر.
    - **الإعفاء:** يعفي الحافظ كل كائن واعٍ يقول إنه لا يستطيع الدفع. يكفي قوله دون إثبات القدرة المالية أو جلسة أو شرط سداد. تتحمل الهيئة الحافظة الكلفة ولا تستردها منه.
  - **السرعة والمحتوى والأثر:**
    - **السرعة:** طلب النسخة ليس خطوة نظام أو مؤسسة ولا يحدد مهلة، فتسري المهلة الافتراضية ([Chapter Two §15.6 Default Window](core_02.040_stewardship_capacity_principles.md#156-default-window)). يجيب الحافظ ويقرر الإعفاء ويبدأ النسخة خلال هدف الاستقبال للفئة C ويرسلها ضمن حدها الأقصى ([الفصل السادس عشر §5 الحل في الوقت المناسب ودرجات الأهمية وضوابط منع التأخير](core_15.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline)؛ [Subcore 15-B §3 Stage Targets and Outer Bounds](subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds)).
    - **ما يجوز حذفه:** تحجب بيانات الكائنات الأخرى والمعلومات المقيدة أو تنقح وفق [Article XXIV](core_04.030_rights_part_d.md#article-xxiv-interoperability-portability-and-exit-integrity) (*قابلية التشغيل البيني والنقل وسلامة الخروج*) و**CF-15.415 §10** (*سلطة المعلومات المقيدة*). تبين النسخة موضع الحجب وأساسه حيث لا يخلق البيان نفسه خطرًا ماديًا.
    - **ليس طعنًا:** طلب النسخة ليس طعنًا ولا يوقف شيئًا ولا يتطلب بيان سبب.
- **الرفض سوء استخدام:** رفض طلب النسخة المصدقة أو إبطاؤه أو المبالغة في كلفته إساءة للحفظ وفق [§8.4 الحفظ ليس تأخيرًا ولا ملكية](#84-custody-is-not-delay-and-custody-is-not-ownership).

**المتابعة.** يستمر قياس السؤال 2 في [المتن الفرعي 10-D](subcore_10.040_standing_measurement.md#subcore-10-d-standing-measurement--question-2-how-good-or-bad-was-it)، بدءًا من [Subcore 10-D — section 3 — Question 2: how good or bad was it?](subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it).

