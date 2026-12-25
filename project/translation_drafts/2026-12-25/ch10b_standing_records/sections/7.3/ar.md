<!-- locale: ar -->
<!-- source-file-sha256: 05652f8f707baa893f8f01b5c2cc8a29b64c70b1083397da1412afc5234b03a7 -->
<!-- canonical-section-sha256: cc4f4a4ecfa942f4dee38c90e3549ed6945daa0da65ec9625a35f2ed57e50854 -->
<!-- source-title: 7.3 Record Custodian -->
<!-- source-anchor: #73-record-custodian -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="73-record-custodian"></a>

#### 7.3 حافظ السجل

لكل سجل مكانة [**record custodian**](definitions/governance_architecture.md#defa-s36-record-custodian) مسمى يحفظه ويدير إصداراته وفق **القسم 6.4** وينشر مسار الطعن وفق **القسم 6.1** ويسأل عن استمراريته. وهو مقعد منفصل عن سلطة فتح السجل ([§7.1 Separation of Duties](#71-separation-of-duties)).

- **لا تنقطع الحيازة:** عند حل الحافظ أو تعارضه أو استبداله تنتقل الحيازة مع مسار التدقيق الكامل وفق [حفظ الأدلة](definitions/transparency_and_audit.md#defo13-evidence-preservation) إلى الخلف الذي يسميه ميثاق النظام أو المؤسسة أو تعيين الاحتياط، وإلا إلى حافظ السجل الاحتياطي ([§9.4 Backup Record Custodian](#94-backup-record-custodian)).
- **إذا تعذر عمل الحافظ الاحتياطي:** يحفظ المنتدى المشرف وفق **القسم 4.7** السجل أو يسمي حافظًا يجتاز اختبارات [§7.10 Who May Hold a Standing-Record Seat](#710-who-may-hold-a-standing-record-seat). يجوز للموضوع أو المطالب أو الطاعن عرضه على المنتدى فورًا، والمنتدى الذي يحفظ السجل أو يسمي حافظه لا يسمع الطعن فيه.
- **سجل واحد أم المخزن كله:** إذا اقتصر التعارض على سجل واحد انتقل وحده، كما يبين *تعارض الحافظ في سجل واحد* أدناه. وإذا انتهى الحافظ أو تعذر استمراره انتقلت كل سجلاته مع مسارها.

