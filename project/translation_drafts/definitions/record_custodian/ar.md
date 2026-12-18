# Def.A-S3.6 أمين السجل

ترجمة بمساعدة الذكاء الاصطناعي، مسودة غير مُراجعة. المصدر الإنجليزي `definitions/governance_architecture.md`، SHA-256 `78f73d7ee05bc71cacdc70b544bc29c433ddf04c353ee06225b3dff6ac5d7ad1`.

#### Def.A-S3.6 أمين السجل

<details>
<summary><strong><span style="color: #2563eb;">التتبّع</span></strong></summary>

- مراجع لاحقة:
  - [Subcore 10-B §7 حفظ السجلات وسلطة فتحها](../subcore_10.020_standing_assessment.md#7-record-custody-and-opening-authority) (S10-B §7)؛
  - [الفصل الخامس §6 خريطة أدوار الميثاق وحفظ السجل الدائم](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody) (5.000 §6)؛
  - **CI-6.205 §6** (*محتويات مواثيق الأنظمة والمؤسسات ومراجعتها وقالب إنشائها*)؛ و
  - [Subcore 10-B §9.4 أمين السجل الاحتياطي](../subcore_10.020_standing_assessment.md#94-backup-record-custodian).
- مكوّن المجموعة: [هندسة الحوكمة واللامركزية والتركيز](governance_architecture.md#governance-architecture-decentralization-and-concentration).
- يُقرأ مع:
  - [مقعد السجل](governance_architecture.md#defa-s37-record-seat)،
  - [سلطة فتح السجل](governance_architecture.md#defa-s38-record-opening-authority)،
  - [السجل الدائم](standing.md#defa312-standing-record)،
  - [مقعد الاعتراض](governance_architecture.md#defa-s31-contest-seat)،
  - [خط السيطرة المادية](governance_architecture.md#defa-s48-material-control-line)،
  - [خريطة أدوار الميثاق](systems_institutions_charters.md#defc-s92-charter-role-map)، و
  - [حفظ الأدلة](transparency_and_audit.md#defo13-evidence-preservation).
- الطبقة: ينطبق ضمن كل من **طبقة العقد الدستوري (CCL)** و**مشاركة نظام أصحاب المصلحة (SSP)** بموجب [الديباجة §3.2](../core_00.000_preamble.md#32-governance-layers).

</details>

<br>

*بعبارات بسيطة: أمين السجل هو الجهة التي تُدخل السجل الدائم وتحفظه وتعدّله بعد أن تأذن به سلطة مختصة. وهو يحفظ ما تم التحقق منه، لكنه لا يتحقق منه ولا ينظر في الاعتراض. ولا يجوز أن يكون هو موضوع السجل الرسمي أو المطالب أو المعترض أو جهة تسيطر عليهم أو يسيطرون عليها.*

- **ماهيته**
  - **داخل النطاق:**
    - **يشمل:** الجهة التي تشغل [مقعد السجل](governance_architecture.md#defa-s37-record-seat) لسجل [دائم](standing.md#defa312-standing-record): تُدخل كل نسخة مأذون بها، وتحفظها، وتتحكم في إصدار النسخ، وتنشر مسار الاعتراض، وتضمن استمرارية السجل الرسمي. وقد تُعيّنها [خريطة أدوار الميثاق](systems_institutions_charters.md#defc-s92-charter-role-map)، أو تكون بديلاً لسجل رسمي واحد، أو أمين السجل الاحتياطي ([Subcore 10-B §9.4 أمين السجل الاحتياطي](../subcore_10.020_standing_assessment.md#94-backup-record-custodian)).
    - **القاعدة:** عيّن الجهة المسؤولة عن مقعد السجل للسجل الدائم.
    - **ليس دفاعاً:** حيازة نسخة أو التسجيل وحدهما لا يمنحان مقعد السجل.
  - **خارج النطاق:** [سلطة فتح السجل](governance_architecture.md#defa-s38-record-opening-authority) التي تتحقق وتأذن؛ ومقعد الاعتراض؛ ومسجل يودع المستندات ويصدر إيصالاتها؛ والتخزين العرضي أو حيازة نسخة من دون سلطة على السجل الرسمي.
<a id="record-custodian-a"></a>
- **القياس والتقييم**
  - **القياس الأساسي:** [مجموعة قياس المساءلة](apex_accountability_leg.md#measuring-accountability) و[مجموعة قياس الرقابة](apex_oversight_leg.md#measuring-oversight-preamble-measurement-family) معاً لاختبار ما إذا كانت كل السجلات الدائمة لدى جهة مسماة مستقلة عن موضوعها والمطالبين والمعترضين، وبسجل تدقيق كامل.

    **التقييم الأساسي:** حدّد من يحوز كل سجل رسمي وكل نسخة منه. تحقّق من تسمية الأمين قبل مباشرته، وخروجه عن [خط السيطرة المادية](governance_architecture.md#defa-s48-material-control-line) للموضوع والمطالب والمعترض، وألا يكون سلطة السجل الرسمي نفسه، وأن يحفظ سجل الإصدارات ومسار الاعتراض المنشور.
  - **القياس الثانوي:** [حفظ الأدلة](transparency_and_audit.md#defo13-evidence-preservation)، و[سلامة الإسناد](accountability_and_redress.md#defa-s13-attribution-integrity)، و[قابلية التدقيق](transparency_and_audit.md#defo11-auditability)، و[قابلية الاعتراض](accountability_and_redress.md#defa-s16-contestability)؛ وهي قياسات مساندة للنزاهة وإعادة البناء والتصحيح.

    **التقييم الثانوي:** اختبر تسجيل الاعتراض عند استلامه، وانتقال الحيازة مع سجلها الكامل عند نشوء تعارض أو فجوة، وعدم إضفاء أثر أو حجب أي مسار من جانب الأمين.
<a id="record-custodian-c"></a>
- **ما يجب أن يتحقق**
  - **الإخفاق الأساسي:** ينطبق أي مما يلي:
    - الأمين هو الموضوع أو المطالب أو المعترض أو يقع ضمن خط سيطرتهم المادية؛
    - أو يتحقق من السجل الرسمي نفسه أو ينظر في الاعتراض عليه؛
    - أو يُدخل نسخة لم تأذن بها أي سلطة.
  - **الإخفاق الثانوي:** انقطاع الحيازة، أو عدم تسجيل الاعتراض عند استلامه، أو ضياع سجل التدقيق أثناء النقل، أو اشتراط الأمين تعاون الموضوع للإدخال، أو اختيار الطرف الميثاقي أميناً احتياطياً أو تعيينه أو تمويله عبر قناة يسيطر عليها.
