<!-- locale: ur -->
<!-- source-file-sha256: a21ef7070b1a46eb48e5e93895cafbffe813b077914593b6b1a5cb8d10877cb5 -->
<!-- canonical-section-sha256: 309c811a755c5ec4dc26a4ba3e04c40417e4612ef675a91a025ef14b3e7664c8 -->
<!-- source-title: Article XXI: Root Cause Analysis and Adaptive Response -->
<!-- source-anchor: #article-xxi-root-cause-analysis-and-adaptive-response -->
<!-- translation-status: AI-assisted, unreviewed -->

### دفعہ XXI: بنیادی سبب کا تجزیہ اور موافقانہ ردعمل

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- **ثبوت اور اعتراض:** **دفعہ XVIII** (*آڈٹ، شفافیت، اور آزادانہ تصدیق*) اور **دفعہ XVII-A** (*اعتماد اور قابلِ اعتماد ہونے کی بنیادی ضمانت*) — بنیادی سبب کے ریکارڈ آڈٹ اور اعتراض کے لیے کھلے رہیں اور ان بنیادی ضمانتوں کو تنگ نہ کریں۔
- **دورِ حیات اور بحالی:** **دفعہ XIX** (*نظام کا دورِ حیات، ماحول، اور واپسی پذیری*) — خودکار بحالی بنیادی سبب کے تجزیے کے لیے درکار ثبوت نہ دبائے، اور اس دفعہ کی واپسی پذیری کی ترجیح سے مطابقت رکھے۔
- **CS-4.325 / CS-4.345** — **corpus_systems.md**، **CS-8** (*موافق پائیداری اور ماحولیاتی نظام کی لچک*) اور CS-4.345 (*سسٹم لائف سائیکل، ماحولیات، اور الٹنے کی صلاحیت*) — یہاں مذکور حقوق کی بنیادی ضمانتوں کا بدل بنے بغیر موافقانہ ردعمل نافذ کریں۔
</details>

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- [§4 تحفظ](core_02.000_values_principles.md#4-safety-harm-constraint) · [§5 سچائی](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint) · [§12.1](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles) · [S8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) · [S8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations) · [آئینی چارگانہ](core_00.000_preamble.md#constitutional-tetrad) · [آئینی اہدافِ دوگانہ](core_00.000_preamble.md#two-constitutional-aims) · [XVII-A](#article-xvii-a-reliability-and-trustworthiness-baseline) · [XVIII](#article-xviii-audit-transparency-and-independent-verification) · [XIX](#article-xix-system-lifecycle-environments-and-reversibility) · [واپسی پذیری](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk) · [نظامی قبضہ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture)
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریفیں · جائزہ · تعمیل</span></strong></summary>

- [مادیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [نظامی قبضہ](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s102-system-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#system-capture-c)
- [قبضے کی ممانعت](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [O](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s101-anti-capture) · [M](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [A](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-a) · [C](definitions/subcore_03.continuity_capture_and_resistance.md#anti-capture-c)
- [آڈٹ کے قابل ہونا](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [قابلِ اعتراض ہونا](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریفیں · جائزہ · تعمیل</span></strong></summary>

- [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
</details>

<br>

*سادہ الفاظ میں: **دفعہ XXI** (*بنیادی سبب کا تجزیہ اور موافقانہ ردعمل*) اصل مسئلہ ڈھونڈنے اور درست طریقے سے حل کرنے کی بنیادی ضمانت ہے۔ کوئی چیز ٹوٹے، خراب ہو، یا بار بار ناکام ہو تو صرف پریس ریلیز یا عارضی مرمت سے زیادہ کا حق ہے۔ نظام نقصان کے حقیقی اسباب معلوم کریں — ان سمیت جو دیر سے ظاہر ہوں یا وقت کے ساتھ جمع ہوں — جہاں ممکن ہو ان اسباب کا تدارک کریں، اور ایسا ریکارڈ چھوڑیں جسے دوسرے جانچ اور چیلنج کر سکیں۔ فوری طور پر نقصان روکنا جائز ہے؛ ایماندار تشخیص کے بغیر مستقل اصلاح نہیں۔*

جب بگاڑ، عدم استحکام، یا نظامی خطرہ معلوم ہو تو سینٹینٹس اور نظاموں کو **عملی تشخیصی سختی** کا حق ہے — محض علامتی ردعمل نہیں۔ اس سختی میں بنیادی اور معاون اسباب (جہاں مادی طور پر متعلق ہوں براہِ راست، بالواسطہ، تاخیر سے پیدا ہونے والے، یا جمع شدہ اسباب) کی بروقت شناخت اور دستاویز بندی؛ داؤ اور قبضے کے خطرے کے مطابق متنوع یا آزادانہ جائزہ؛ اور صرف علامات نہیں بلکہ اسباب پر مرکوز اصلاحی کوشش، ضرورت پڑنے پر عبوری روک تھام اور نگرانی، شامل ہیں۔

یہ دفعہ [آئینی اہدافِ دوگانہ](core_00.000_preamble.md#two-constitutional-aims) کے تحت بنیادی سبب کے تجزیے اور موافقانہ ردعمل کی **آئینی بنیادی ضمانتیں** بیان کرتی ہے:

- **فلاح:** ناکامی سے متاثر سینٹینٹس جان سکیں کہ کیا غلط ہوا، اثر کے تناسب سے تشخیص میں حصہ لے سکیں، اور حقیقی اسباب پر مبنی اصلاحی اقدام پائیں — علامتی ردعمل، الزام دوسروں پر ڈالنے، یا صرف علامات کا عارضی علاج نہیں جو اصل مسئلہ برقرار رکھے۔
- **استمرار:** نظام بگاڑ اور خطرے کے مطابق اس طرح ڈھلیں کہ حجم اور انحصار بڑھنے پر تکرار رکے — اور اصلاحات کی آزمائش و بہتری کے دوران لچک، ثبوت، اور واپسی پذیری برقرار رہے۔

جائز پیش رفت [آئینی چارگانہ](core_00.000_preamble.md#constitutional-tetrad) کے ذریعے، [مادی مفاد](core_00.000_preamble.md#material-stake) کے تناسب سے ہوتی ہے:

- **شرکت:** ناکامیوں کی اطلاع، ثبوت فراہم کرنے، اور اثر و انحصار کے تناسب سے سطحی، قبضہ زدہ، یا نامکمل تشخیص پر اعتراض میں۔
- **نگرانی:** دستاویزی سببی تجزیے، جہاں داؤ یا قبضے کا خطرہ تقاضا کرے وہاں متنوع یا آزادانہ جائزے، اور محفوظ ثبوتی سلسلوں کے ذریعے جنہیں خودکار بحالی مٹا نہ سکے۔
- **جوابدہی:** ردعمل دینے والے صرف علامات کا علاج کرنے، بنیادی سبب کی تحقیق دبانے، اعتماد کی سطح بڑھا چڑھا کر بتانے، یا اسباب معلوم ہونے کے بعد متناسب اصلاح نافذ نہ کرنے پر جوابدہ ہوں۔
- **بروقت ہونا:** تشخیص کھولنے، عبوری طور پر نقصان روکنے، نگرانی، اور اصلاحی کام میں تاخیر سے پہلے کہ نقصان پھیلے، ثبوت خراب ہو، یا وہی ناکامی پھر ہو۔

تشخیصی سختی آڈٹ کے قابل اور قابلِ اعتراض رہے۔ یہ [**CS-4.325**](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience) (*موافق پائیداری اور ماحولیاتی نظام کی لچک*) اور [**CS-4.345**](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle) (*سسٹم لائف سائیکل، ماحولیات، اور الٹنے کی صلاحیت*) کے تحت آزمائشی و توثیقی ماحول سے مطابقت رکھے، نیز **دفعہ XVIII-A** (*آڈٹ پذیری اور قابلِ مشاہدہ ثبوت*) کے مطابق ہو۔
