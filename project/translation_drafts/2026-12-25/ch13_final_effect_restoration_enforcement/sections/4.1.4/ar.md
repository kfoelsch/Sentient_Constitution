<!-- locale: ar -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 نطاق الاستعادة وأقفال استمرار التكرار

الاستعادة ليست عفوًا تلقائيًا أو محوًا للسجل أو مقاصة بالمساهمة. قد يبرر الإكمال الجزئي قيدًا أضيق فقط إذا كانت الحماية المتبقية كافية. إتمام الجبر لا ينهي الحاجة إلى الوقاية. إذا ثبت تكرار الضرر أو النمط نفسه بعد إتمام الجبر من سائر الوجوه، أو بقي خطر تكرار متحقق منه، جاز وضع قيد مكانة عام أو استمراره بموجب [§3.2 الوقاية — القيود العامة على المكانة](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) (قيد استمرار التكرار). ليس نوعًا مستقلًا من القيود، ويجب أن يستوفي [§4 تصميم القيود وإنفاذها](core_12.000_violation_consequences.md#4-lock-design-and-enforcement). تحكم قواعد الاستعادة الخاصة بقيود خدمة المنتدى ومشاركة أصحاب المصلحة والسلطة المؤسسية والثقة المناهضة للدستور قبل هذه القاعدة العامة. ويتبع قيد إعادة التشكيل بعد الحل قاعدة الديمومة في [§4.2 القيود الدائمة](#42-permanent-locks).
