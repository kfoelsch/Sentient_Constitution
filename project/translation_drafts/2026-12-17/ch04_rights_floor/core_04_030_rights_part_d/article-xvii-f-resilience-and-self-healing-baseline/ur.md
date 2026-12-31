<!-- locale: ur -->
<!-- source-file-sha256: 2e1deda505202884eea0ad25d47223b2cbb1ce8dcb3d3b5e52d5fc9025b50335 -->
<!-- canonical-section-sha256: cc1984599987e19a85a16dcb3c3c6e78b2eea8999086e0e1e3747c3879268692 -->
<!-- source-title: Article XVII-F: Resilience and Self-Healing Baseline -->
<!-- source-anchor: #article-xvii-f-resilience-and-self-healing-baseline -->
<!-- translation-status: AI-assisted, unreviewed -->

#### آرٹیکل XVII-F: لچک اور خود شفا یابی کی بنیاد

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- [§4](core_02.000_values_principles.md#4-safety-harm-constraint)
- [§5](core_02.000_values_principles.md#5-truth-epistemic-integrity-constraint)
- [§6](core_02.000_values_principles.md#6-trust-and-trustworthiness-coordination-integrity)
- [§10](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design)
- [Chapter Two §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
- [Subcore 8-B](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations)

</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریفیں (O · M · A · C)</span></strong></summary>

- [Self-Healing](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#self-healing-constitutional-c)
- [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#reversibility-constitutional-c)
- [Cascading Failure](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [O](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) · [M](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [A](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-a) · [C](definitions/subcore_03.continuity_safety_resilience_emergency.md#cascading-failure-c)
- [Auditability](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [O](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability) · [M](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [A](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-a) · [C](definitions/subcore_03.oversight_transparency_and_audit.md#auditability-c)
- [Contestability](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#contestability-c)
- [Avoidable Burden](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#avoidable-burden-c)

</details>

<details>
<summary><strong><span style="color: #2563eb;">نفاذ (غیر لازم)</span></strong></summary>

- [System Lifecycle](corpus_systems/cs_04.345_design_testing_verification_deployment.md#cs-4345-system-lifecycle)
- [Adaptive Sustainability and Ecosystem Resilience](corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md#cs-4325-adaptive-sustainability-and-ecosystem-resilience)
- [Decentralized Continuity and Partition Resilience](corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md#cs-4330-decentralized-continuity-and-partition-resilience)

</details>

<br>

<br>

*سادہ الفاظ میں: جب کچھ غلط ہو جاتا ہے، تو سسٹم کو اس کا نوٹس لینا چاہیے، نقصان کو پھیلنے سے روکنا چاہیے، اور ٹھیک ہونا چاہیے۔ لیکن "خود کو ٹھیک کرنا" کبھی بھی غلط ہونے کو چھپانے، خاموشی سے کسی کے حقوق چھیننے، یا یہ معلوم کرنے کے لیے استعمال نہیں کیا جا سکتا کہ یہ کیوں ٹوٹا ہے۔ اگر کسی نظام کو یقین نہیں ہے کہ مرمت کام کرے گی، تو اسے اندازہ لگانے کی بجائے محفوظ طریقے سے روکنا چاہیے۔*

یہ آرٹیکل ریکوری بیس لائن کا تعین کرتا ہے، جڑ کی وجہ سے بندش کے ذریعے پتہ لگانے سے:

- **اس کی کیا ضرورت ہے:** اس آرٹیکل میں شامل ہر نظام کو ناکامیوں سے بازیافت کرنے کے قابل ہونا چاہئے۔ کسی نظام کا جتنا زیادہ اثر ہوتا ہے، دوسرے اس پر اتنا ہی زیادہ انحصار کرتے ہیں، اور یہ جتنا زیادہ خطرہ ہوتا ہے، اس کی بحالی اتنی ہی مضبوط ہونی چاہیے۔ یہ مندرجہ ذیل ہے [**10 لچک اور خود شفا بخش ڈیزائن**](core_02.010_values_principles_continuity_aim.md#10-resilience-and-self-healing-design) میں **II** اور [**خود علاج**](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s68-self-healing) میں **III**.
- **بروقت مسائل کا نوٹس لیں:** نظام کو ریکارڈ رکھنے کے معیار کو پورا کرنے کے لیے خرابیوں، سست رویوں، جزوی خرابیوں، اور آئینی حدود کی خلاف ورزیوں کو فوری طور پر، اور بظاہر کافی حد تک تلاش کرنا چاہیے۔ **آرٹیکل XVIII-A** (*آڈیٹیبلٹی اور قابل مشاہدہ ثبوت*)[آڈٹ ایبلٹی](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability))۔ یہ بحالی کے عمل پر لاگو ہوتا ہے، نہ صرف عام آپریشن پر۔
- **نقصانات کو برقرار رکھیں:** بحالی کو محدود کرنا چاہیے کہ ناکامی کس حد تک پھیلتی ہے۔ بحالی کے دوران، نظام کو یہ نہیں کرنا چاہیے:
  - ناکامی کو دوسرے حصوں یا دوسرے سسٹمز پر منتقل کریں (دیکھیں۔ [کاسکیڈنگ ناکامی۔](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure));
  - ذخیرہ شدہ ڈیٹا، اسناد، ذمہ داریاں، یا ترتیبات کو تبدیل کریں جن کا تعلق جذبات، آپریٹرز، یا دوسرے سسٹمز سے ہے **باہر** جس علاقے کو اس نے ٹوٹا ہوا اور مرمت کے تحت قرار دیا ہے۔
    - صرف ایک استثناء ایک تبدیلی ہے جو ریکارڈ کی جاتی ہے اور اس کا سراغ لگانے کے قابل ہے جس نے اسے بنایا ہے۔ **آرٹیکل XVIII-A** (*آڈیٹیبلٹی اور قابل مشاہدہ ثبوت*)[آڈٹ ایبلٹی](definitions/subcore_03.oversight_transparency_and_audit.md#defo11-auditability)) اور یہ کہ، جہاں دوسرے مادی طور پر متاثر ہوتے ہیں، متناسب نوٹس، اجازت، یا ایک ہینڈ آف کے ساتھ آتا ہے جس کو وہ چیلنج کر سکتے ہیں۔ **IV**;
  - اس کے اپنے اختیار کو بڑھانا — اس کی اجازت، رسائی، یا اس کے لیے کیے جانے والے اقدامات کی حد — اس سے آگے جو اس نے ناکامی سے پہلے رکھی تھی۔
- **جب یقین نہ ہو تو محفوظ طریقے سے ناکام ہو جائیں:** اگر یہ واضح نہیں ہے کہ خود کار طریقے سے مرمت کام کرے گی، تو سسٹم کو چاہیے کہ وہ محفوظ طریقے سے رک جائے، مسئلہ کو الگ تھلگ کرے (قرنطینہ)، یا کسی مرمت کی کوشش کرنے کے بجائے منظم طریقے سے کنٹرول سنبھال لے جو کہ صرف ایک اندازہ ہے۔ جب اختیارات بصورت دیگر برابر ہوں تو، جس کو کالعدم کرنا سب سے آسان ہے، وہ جیت جاتا ہے۔ [Reversibility](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s64-reversibility) میں ترجیح **آرٹیکل XXI-B** (*آڈیٹیبلٹی، چیلنج، اور ریورسبلٹی ترجیح*)۔
- **کوئی پردہ پوشی نہیں:** خودکار وصولی کے لیے ضروری شواہد کو چھپانا، مٹانا، یا تاخیر نہیں کرنی چاہیے تاکہ یہ معلوم کیا جا سکے کہ ناکامی کیوں ہوئی **آرٹیکل XXI** (*روٹ کاز اینالیسس اینڈ اڈاپٹیو ریسپانس*)۔
  - بازیابی کی ہر کارروائی، بازیابی کی ہر کوشش، اور بازیابی کی ہر کوشش جو روک دی گئی تھی یا بلاک کی گئی تھی اس کے تحت خود کو ریکارڈ کیا جانا چاہیے۔ **آرٹیکل XVIII-A** (*آڈیٹیبلٹی اور قابل مشاہدہ ثبوت*)، اور ہر ایک کو چیلنج کیا جا سکتا ہے (دیکھیں۔ [مقابلہ بازی](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability))۔
- **حقوق ایک کم موڈ میں محفوظ رہتے ہیں:** جب کوئی سسٹم کم یا بیک اپ موڈ میں چل رہا ہو، تب بھی اسے حفاظت کرنا چاہیے۔ **IV** حقوق کی منزل۔ اگر یہ نہیں کر سکتا، تو اسے خاموشی سے ان تحفظات کو کم کرنے کے بجائے کھلے عام مسئلہ کو بڑھانا چاہیے۔
  - خاموشی سے "خود شفا یابی" کے نام پر حقوق کی منزل کے تحفظات کو کمزور کرنا اس آئین کی خلاف ورزی ہے۔ اس طرح کے معاملات زیربحث آتے ہیں۔ **آرٹیکل XVII-C** (*جھوٹے اعتماد کی ممانعت اور گمراہ کن اعتبار*) (جھوٹے اعتماد کی ممانعت) اور **آرٹیکل XXXIII** (*Transition Governance, Continuity, and Re-baselining*) (ٹرانزیشن گورننس)۔
- **اپنے طور پر کام کرنے والے سسٹمز کی حدود:** جب اعلی خود مختاری کا نظام خود کو ٹھیک کرتا ہے، **آرٹیکل XVII-E** (*High-Autonomy Systems and Tool-Mediated Process Integrity*) لاگو ہوتا ہے۔
  - بازیافت کرنے کی طاقت کبھی بھی کسی کے چیلنج کرنے کے حق کو حاصل کرنے کے لئے استعمال نہیں ہوسکتی ہے (دیکھیں۔ [مقابلہ بازی](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s17-contestability)) کے تحت چیلنجز **آرٹیکل XVII-A** (*اعتماد اور قابل اعتمادی کی بنیاد*)، یا اس کے تحت آزادانہ جانچ پڑتال **آرٹیکل XVIII** (*آڈٹ، شفافیت، اور آزاد تصدیق*)۔
- **ایک حل ایک حل نہیں ہے:** اگر خودکار بحالی سے نظام دوبارہ چلتا ہے لیکن معلوم خرابی اب بھی برقرار ہے، تو نظام کی حیثیت عارضی ہے، حتمی نہیں۔ اسے لے جانا چاہئے:
  - کے تحت بنیادی وجہ تلاش کرنے کے لئے ایک کھلا فرض **آرٹیکل XXI** (*جڑ کاز کا تجزیہ اور انکولی ردعمل*)؛
  - ایک ظاہر شدہ ٹائم لائن جس کے تحت، عیب کے ٹھیک ہونے کی توقع ہے۔ **آرٹیکل XVIII-A** (*آڈیٹیبلٹی اور قابل مشاہدہ ثبوت*)۔
- **نہ ختم ہونے والی تاخیر:** آپریٹرز کے کام کا بوجھ کم رکھنا (دیکھیں۔ [قابل گریز بوجھ](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s21-avoidable-burden) اور [II §12.3](core_02.020_interaction_interpretation.md#123-minimization-of-avoidable-burden)حفاظت یا حقوق کی منزل کو مادی طور پر متاثر کرنے والے نقائص کو دور کرنے کے لیے، غیر معینہ مدت تک کے لیے استعمال نہیں کیا جانا چاہیے۔
