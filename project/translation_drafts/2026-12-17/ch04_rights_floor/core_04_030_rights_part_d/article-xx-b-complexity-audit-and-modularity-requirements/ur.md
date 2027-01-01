<!-- locale: ur -->
<!-- source-file-sha256: e80933609301ecaee27f77a05960c547271fe98d7183486931f62397da1267a3 -->
<!-- canonical-section-sha256: de5c8d6c06d1adf34dd77dc965d87dbcea1750654c94f3b8dbeea098534860fb -->
<!-- source-title: Article XX-B: Complexity Audit and Modularity Requirements -->
<!-- source-anchor: #article-xx-b-complexity-audit-and-modularity-requirements -->
<!-- translation-status: AI-assisted, unreviewed -->

#### آرٹیکل XX-B: پیچیدگی کا آڈٹ اور ماڈیولر ساخت کے تقاضے
<details>
<summary><strong><span style="color: #2563eb;">TRACE</span></strong></summary>

- Upstream: Principles: Chapter Two
  - [§4 Safety](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [Subcore 8-B §4 Whole-System Certification Evaluation](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) through
  - [Subcore 8-B §6 Rights-Floor and Domain Evaluations](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations), and
  - [Chapter Two §17.5 Modular Architecture and Dependency Discipline](core_02.050_governance_incentive_application.md#175-modular-architecture-and-dependency-discipline) (2.050 §17.5), and
  - [Chapter Two §20 Integrated Application](core_02.050_governance_incentive_application.md#20-integrated-application) (2.050 §20).
</details>

<details><summary><strong>Definitions (O · M · A · C)</strong></summary>
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Dependency](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [System Boundary Integrity](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [O](definitions/subcore_03.continuity_systems_institutions_charters.md#defc-s910-system-boundary-integrity) · [M](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [A](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-a) · [C](definitions/subcore_03.continuity_systems_institutions_charters.md#system-boundary-integrity-c)
</details>

<strong><span style="color: #2563eb;">Implementation:</span></strong> [Comprehensibility and Complexity Stewardship](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship).

سادہ الفاظ میں: پیچیدگی کو آڈٹ، اعتراض یا اصلاح کے خلاف دیوار نہیں بنایا جا سکتا، خواہ یہ تکنیکی، تنظیمی، معاہداتی یا طریقہ کار کی تہہ بندی سے ہو۔

یہ آرٹیکل پیچیدگی کے آڈٹ، ماڈیولر ساخت، تہہ بندی کی ممانعت اور پروٹوکول کی مطابقت کے تقاضے مقرر کرتا ہے۔

- **پیچیدگی کے آڈٹ اور ماڈیولر ساخت:** اہم نظاموں کو ان امور کی آزادانہ جانچ کی حمایت کرنی چاہیے:
  - پیچیدگی؛
  - انحصار کا باہمی جڑاؤ؛
  - ناکامی کے طریقے؛
  - وہ حدود جہاں ذمہ داری یا مشاہدہ ایک فریق سے دوسرے کو منتقل ہوتا ہے۔
- **ماڈیولر فنِ تعمیر:** اہم نظاموں کی ساخت ایسی **لازمی** ہو کہ اجزا، ہر جزو کی ذمہ داریاں، اور اجزا کے باہمی انحصار الگ شناخت اور جانچے جا سکیں۔ انحصارات انٹرفیس پر ظاہر کیے جائیں، ضرورت سے زیادہ وسیع نہ ہوں، اور آڈٹ شدہ حدود سے منسلک ہوں۔ ہر داخلی حد پر ذمہ داری اور مشاہدہ برقرار رہے۔ ذمہ داری چھپانے یا پورے نظام کے آڈٹ کو ناکام بنانے والی ماڈیولر ساخت اگلی شق کے تحت تہہ بندی کے خلاف ورزی ہے اور یہ تقاضا پورا نہیں کرتی۔
- **تہہ بندی کے ذریعے رکاوٹ ممنوع:** تکنیکی، تنظیمی، معاہداتی یا طریقہ کار کی تہہ بندی سے آڈٹ، اعتراض یا اصلاح کو ناکام بنانے کے لیے پیچیدگی استعمال نہیں کی جا سکتی۔ یہ اصولی سطح کے [باب دو §5.2.4 (پیچیدگی کے ذریعے شکست کا نظم)](core_02.000_values_principles.md#524-complexity-as-defeat-discipline) کا حقوقی کم از کم معیار ہے۔
- **پروٹوکول کی مطابقت:** جانچ ان امور سے مطابقت رکھے:
  - **[CS-4.315](corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md#cs-4315-comprehensibility-and-complexity-stewardship) (*فہم پذیری اور پیچیدگی کی نگہداشت*) — *فہم پذیری اور پیچیدگی کی نگہداشت***؛
  - منظور شدہ پیشکش اور فنِ تعمیر کے نفاذ کے تقاضے۔

  جہاں CS-4.315 اور شامل کردہ نفاذ میں تضاد ہو، وہاں [سب سے مضبوط حفاظتی اثر](definitions/subcore_03.integrative_interpretation_and_compliance.md#defi-i8-fullest-protective-effect) والا قابل اطلاق تقاضا نافذ ہوگا۔
