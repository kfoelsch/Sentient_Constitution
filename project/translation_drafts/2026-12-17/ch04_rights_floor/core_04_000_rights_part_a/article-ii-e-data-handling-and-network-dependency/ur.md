<!-- locale: ur -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: 0363dfed5994b392c7e627c13d0e25424df86aa1f243a264409b4bd784ff490e -->
<!-- source-title: Article II-E: Data Handling and Network Dependency -->
<!-- source-anchor: #article-ii-e-data-handling-and-network-dependency -->
<!-- translation-status: AI-assisted, unreviewed -->

#### دفعہ II-E: ڈیٹا کا برتاؤ اور نیٹ ورک پر انحصار

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- بالادست: اصول: باب دوم
  - [§4 حفاظت](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 بنیادی توازن کے اصول](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles),
  - [ذیلی بنیادی ڈھانچہ 8-B §4 پورے نظام کی تصدیق کا جائزہ](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation) (S8-B §4) کے ذریعے
  - [ذیلی بنیادی ڈھانچہ 8-B §6 حقوق کی کم از کم حد اور شعبہ جاتی جائزے](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- ساتھ پڑھیں: [آرٹیکل XXIV-A](core_04.030_rights_part_d.md#article-xxiv-a-portability-rights) (*منتقلی کے حقوق*).
- ساتھ پڑھیں: **[ذیلی بنیادی ڈھانچہ 4-A — ڈیٹا کی اقسام](subcore_04.010_data_types.md#subcore-4-a-data-types)**, خصوصاً [ذیلی بنیادی ڈھانچہ 4-B §7.2 تسلسل کے لیے اہم جمع اور برآمد کی صلاحیت](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability); نظام کے ڈیٹا کی اقسام کا ریکارڈ اس کے تحت رکھا جاتا ہے [CS-4.305 §8 نظام کے ڈیٹا کی اقسام کے ریکارڈ کا نظم](corpus_systems/cs_04.305_information_types_and_handling.md#cs-4305-8-system-data-types-record-governance).
- ساتھ پڑھیں: **CJS-3.130 §17** (*باہمی عمل، منتقلی اور اخراج کی سالمیت کی شرائط*) · **CJS-3.130 §18** (*ڈیٹا رکھنے اور دورِ حیات کی سالمیت کی شرائط*).
- ساتھ پڑھیں: [آرٹیکل IX-B](core_04.010_rights_part_b.md#article-ix-b-experiential-and-derived-data-rights) (*تجرباتی اور اخذ کردہ ڈیٹا کے حقوق*) — ڈیٹا کی ملکیت اور اسی ڈیٹا میں دیگر حساس ہستیوں کے حصے.
- ساتھ پڑھیں: **آرٹیکل XVIII** (*آڈٹ، شفافیت اور آزادانہ تصدیق*) · [شواہد کا تحفظ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) — وہ ریکارڈ جنہیں حذف کرنا ناکام نہ بنائے.
- ساتھ پڑھیں: **آرٹیکل XXXIII-A** (*مرحلہ وار اپنانا اور حقوق کی حد کا تسلسل*) ([ممکنہ حساس ہستیوں کے لیے حذف پر تحفظ کو ترجیح](core_04.060_rights_part_g.md#xxix-a-preservation-over-deletion)).
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریفیں (O · M · A · C)</span></strong></summary>

- [انحصار](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [اہمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [ضرورت](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [O](definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity) · [M](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [A](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-a) · [C](definitions/subcore_03.accountability_harm_and_proportionality.md#necessity-c)
- [رازداری (معلوماتی)](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [O](definitions/subcore_03.continuity_privacy_and_information.md#defc22-privacy-informational) · [M](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [A](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-a) · [C](definitions/subcore_03.continuity_privacy_and_information.md#privacy-informational-c)
- [رضامندی](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [O](definitions/subcore_03.participation_agency_consent_expression.md#defp-s12-consent) · [M](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [A](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-a) · [C](definitions/subcore_03.participation_agency_consent_expression.md#consent-constitutional-c)

</details>

<br>

*آپ کے بارے میں ڈیٹا جمع کرنے والی ہر مصنوعات کو بتانا ہوگا کہ کیا اور کیوں جمع کرتی ہے اور اسے کیسے حذف کیا جائے۔ درخواست پر اسے حذف کرنا ہوگا، سوائے جب دوسروں کے تحفظ یا جواب دہی کے لیے ریکارڈ ضروری ہوں۔ اگر مصنوعات کو چلنے کے لیے آپریٹر کے سرور درکار ہوں تو پہلے بتانا ہوگا اور آپ کا ڈیٹا پھنسایا نہیں جا سکتا۔*

یہ آرٹیکل مصنوعات کے ڈیٹا کے انتظام، جمع کرنے کے نوٹس، حذف اور نیٹ ورک پر انحصار کی کم از کم شرائط طے کرتا ہے۔

- **ڈیٹا کا انتظام:** آپریٹرز کو اس آرٹیکل کے تحت [ذیلی بنیادی ڈھانچہ 4-A — ڈیٹا کی اقسام](subcore_04.010_data_types.md#subcore-4-a-data-types) کے تقاضے کے مطابق ڈیٹا کی درجہ بندی اور انتظام کرنا ہوگا، جس میں شامل ہیں:
  - [ذیلی بنیادی ڈھانچہ 4-B §7.3 جمع کرنے کا نوٹس اور حذف](subcore_04.020_data_governance_and_control.md#73-collection-notice-and-deletion) کے قواعد؛ اور
  - [ذیلی بنیادی ڈھانچہ 4-B §7.2 تسلسل کے لیے اہم جمع اور برآمد کی صلاحیت](subcore_04.020_data_governance_and_control.md#72-continuity-critical-collection-and-exportability) کے برآمدی قواعد۔

- **ڈیٹا جمع کرنے کا نوٹس:** احساس رکھنے والوں کے بارے میں ڈیٹا جمع، اخذ یا منتقل کرنے والی کسی بھی مصنوعات، آلے یا خدمت کے بنانے والے اور آپریٹر کو جمع کرنا شروع ہونے سے پہلے آسانی سے ملنے اور سمجھ آنے والے انداز میں بتانا ہوگا: کون سا ڈیٹا جمع یا اخذ ہوتا ہے؛ ہر قسم کا مقصد؛ وصول کنندہ؛ محفوظ رکھنے کی مدت؛ اسے دیکھنے اور حذف کرانے کا طریقہ۔ نوٹس کی تفصیل مادی اہمیت اور ڈیٹا کی حساسیت کے مطابق ہو، مگر ڈیٹا جمع کرنے والی کوئی مصنوعات مستثنیٰ نہیں۔ غیر ظاہر شدہ مقصد کے لیے ڈیٹا استعمال نہیں ہوگا۔ نئے مقصد سے پہلے نیا نوٹس، اور جہاں رضامندی لازم ہو نئی رضامندی ضروری ہے۔

- **حذف کا حق:** ذی شعور ہستیاں اپنے متعلق ڈیٹا، اس سے اخذ یا مستنبط ڈیٹا سمیت، حذف کرنے کا مطالبہ کر سکتی ہیں۔ درخواست پر آپریٹر کو:
  - اعلان کردہ مدت میں ڈیٹا حذف کرے:
    - **بالائی حد:** آپریٹر یا نظام کے درجے سے قطع نظر، [باب سولہ §5 بروقت حل، اہمیت کے درجے اور تاخیر مخالف نظم](core_15.000_forum_families_escalation_timeliness_support.md#urgency-classification-and-time-scale) (*فوری ضرورت کی درجہ بندی اور زمانی پیمانہ*) میں درجہ B کی بیرونی حد **۱۴ دن** سے زیادہ نہیں۔ یہ مدت بالائی حد ہے، ہدف نہیں؛
    - **نقصان جاری ہو تو زیادہ تیزی سے:** درجہ A یا B کے معاملے میں اگر ڈیٹا کا موجود رہنا ہی نقصان کا سبب ہو تو متعلقہ درجے کا وصولی ہدف لاگو ہوگا؛
    - **تحفظ کی روک:** اگر قانونی تحفظ میں ڈیٹا شامل ہو یا ڈیٹا کسی ابھی کھلے معاملے سے متعلق ہو تو حذف کی گھڑی رک جاتی ہے اور تحفظ ختم ہونے یا معاملہ بند ہونے پر وہیں سے چلتی ہے۔ آپریٹر متعلقہ درجے کے وصولی ہدف کے اندر درخواست گزار کو توقف اور اس کی وجہ بتائے۔
- درخواست ہر اس شخص تک پہنچانی ہوگی جس کے ساتھ ڈیٹا بانٹا گیا؛ اور
- تصدیق کرنی ہوگی کہ کیا حذف کیا گیا۔

حذف حقیقی ہونا چاہیے: ڈیٹا کو چھپانا، نشان زد کرنا یا معطل کرنا، جبکہ وہ قابلِ استعمال رہے، حذف نہیں ہے۔ اگر مکمل حذف تکنیکی طور پر ممکن نہ ہو تو ڈیٹا کی شناخت ناقابلِ واپسی طور پر ختم کی جائے۔

آپریٹر ڈیٹا صرف اسی وقت رکھ سکتا ہے جب **ضرورت** درج ذیل میں سے کسی وجہ سے اسے لازم کرے:
- **آرٹیکل XVIII** (*آڈٹ، شفافیت اور آزادانہ تصدیق*) اور [شواہد کا تحفظ](definitions/subcore_03.oversight_transparency_and_audit.md#defo13-evidence-preservation) کے تحت شواہد کا تحفظ، آڈٹ یا قانونی روک؛
- **آرٹیکل IX-B** (*تجرباتی اور اخذ شدہ ڈیٹا کے حقوق*) کے تحت اسی ڈیٹا پر کسی دوسری ذی شعور ہستی کے اپنے حقوق؛
- اس آئین کے تحت محفوظ رکھے جانے والے سرکاری ریکارڈ، جیسے [عملی ریکارڈ](definitions/subcore_03.accountability_governance_architecture.md#defa-s34-materially-binding-act-record)، [مستقل ریکارڈ](definitions/subcore_03.accountability_standing.md#defa312-standing-record)، اور [انتساب کی سالمیت](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s13-attribution-integrity) کے لیے ضروری ریکارڈ؛
- **آرٹیکل XXXIII-A** (*مرحلہ وار اختیار اور حقوق کی بنیادی حد کا تسلسل*) کے تحت تحفظ کی ذمہ داریاں، جہاں قابلِ اعتبار حساسیت کا اشارہ ریکارڈ پر ہو؛ یا
- مصنوعات کی وہ فعالیت جو ذی شعور ہستی اب بھی چاہتی ہو، مگر ڈیٹا صرف اس کی جاری **رضامندی** سے رکھا جائے۔ حذف کی درخواست شامل ڈیٹا کے لیے یہ رضامندی واپس لے لیتی ہے۔

رکھا گیا ڈیٹا اسی وجہ کی ضرورت تک محدود ہوگا اور کسی اور مقصد کے لیے استعمال نہیں ہوگا۔ ذی شعور ہستی کو بتایا جائے گا کہ کیا رکھا گیا، کیوں، اور کتنی مدت کے لیے؛ وہ **آرٹیکل XVII-A** (*قابلِ اعتمادیت اور اعتماد کی بنیادی حد*) کے تحت فیصلے کو چیلنج کر سکتی ہے۔

- **نیٹ ورک انحصار:** جن مصنوعات کا جائز بنیادی استعمال آپریٹر کے زیرِ اختیار نیٹ ورک خدمات پر منحصر ہو، ان کے لیے مادی طور پر پابند عہد سے پہلے اہمیت اور انحصار کے مطابق ظاہر کرنا ہوگا: کس کام کے لیے آپریٹر کی مسلسل رسائی لازم ہے؛ سروس ختم ہونے پر کیا خراب یا بند ہوگا؛ ڈیٹا کہاں ہے؛ منتقلی کی کیا سہولت ہے؛ اور تسلسل کے کیا اقدامات ہیں۔ تسلسل کے لیے اہم احساس رکھنے والوں کا ڈیٹا ایسی شکل میں جمع یا محفوظ نہیں کیا جا سکتا جسے ظاہر کردہ راستوں سے برآمد، منتقل یا منتقلِ مقام نہ کیا جا سکے۔ ضرورت کی بنا پر رازداری، تحفظ یا قانونی عدم افشا لازم ہو تو استثنا ہے؛ ایسی صورت میں عہد سے پہلے پابندی، اس کا دائرہ اور کوئی قانونی متبادل برآمدی راستہ ظاہر کرنا ہوگا۔
