<!-- locale: ur -->
<!-- source-file-sha256: 65c68319bf8167e673af080e3aca0492feef1cf1fe404cabe54c2934917d30fc -->
<!-- canonical-section-sha256: cdfb4ff7442fd477fbbc8ad9b5089f71cb030b08c57f6793d28902ffc112025d -->
<!-- source-title: Article II-F: Continuity and Operator Shutdown -->
<!-- source-anchor: #article-ii-f-continuity-and-operator-shutdown -->
<!-- translation-status: AI-assisted, unreviewed -->

#### دفعہ II-F: تسلسل اور آپریٹر کی سروس بندش

<details>
<summary><strong><span style="color: #2563eb;">متعلقہ دفعات</span></strong></summary>

دفعہ II کا ازالہ باب کے آغاز میں دیے گئے تشریحی راستوں کی پیروی کرتا ہے، جن میں اعتراض، تلافی، انصاف اور آگے بھیجنا شامل ہیں۔ [§2.1.3](#213-interpretive-hubs) · XVII-A · XVII-B · XXIX
</details>

<details>
<summary><strong><span style="color: #2563eb;">سراغ</span></strong></summary>

- ماخذ: اصول: باب دوم
  - [§4 سلامتی](core_02.000_values_principles.md#4-safety-harm-constraint),
  - [§12.1 بنیادی مفاہمتی اصول](core_02.020_interaction_interpretation.md#121-core-tradeoff-principles)
  - [Subcore 8-B §4](subcore_08.020_system_alignment_certification_evaluation.md#4-whole-system-certification-evaluation)
  - [Subcore 8-B §6](subcore_08.020_system_alignment_certification_evaluation.md#6-rights-floor-and-domain-evaluations).
- ساتھ پڑھیں: [II-E](#article-ii-e-data-handling-and-network-dependency) · اس دفعہ کے افشا اور برآمد کے راستے
- ساتھ پڑھیں: **CJS-3.130 §17** (*باہمی عمل، منتقلی اور اخراج کی سالمیت کی شرائط*) · **CJS-3.130 §18** (*ڈیٹا رکھنے اور دور حیات کی سالمیت کی شرائط*).
- ساتھ پڑھیں: [2.050 §19.6](core_02.050_governance_incentive_application.md#196-keeping-responsibility-when-ownership-or-structure-changes) (2.050 §19.6).
- ساتھ پڑھیں: [13.000 §5.1](core_13.000_final_effect_restoration_enforcement.md#51-remediation-capacity-and-funding) (13.000 §5.1) · [باب تیرہ §5.4 بچ نکلنے کی روک تھام اور پسِ پردہ جانچ کا اختیار](core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority).
</details>

<details>
<summary><strong><span style="color: #2563eb;">تعریفیں (O · M · A · C)</span></strong></summary>

- [انحصار](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [O](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency) · [M](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [A](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-a) · [C](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#dependency-c)
- [بین نسلی ذمہ داری](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [O](definitions/subcore_03.continuity_ecology_and_sustainability.md#defc-s45-intergenerational-responsibility) · [M](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [A](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-a) · [C](definitions/subcore_03.continuity_ecology_and_sustainability.md#intergenerational-responsibility-constitutional-c)
- [مادی اہمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [O](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality) · [M](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [A](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-a) · [C](definitions/subcore_03.oversight_materiality_and_scrutiny.md#materiality-determination-c)
- [غفلت](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [O](definitions/subcore_03.accountability_accountability_and_redress.md#defa-s115-negligence) · [M](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [A](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-a) · [C](definitions/subcore_03.accountability_accountability_and_redress.md#negligence-c)

</details>

<br>

*سادہ الفاظ میں: آپریٹر کو سروس بند ہونے کی منصوبہ بندی کرنی، بندش پر منصفانہ اطلاع اور منتقل ہونے کا وقت دینا چاہیے؛ دیوالیہ پن یا فروخت ان فرائض کو مٹا نہیں سکتی۔*

یہ آرٹیکل سروس بند ہونے سے پہلے، دوران اور بعد آپریٹر کے تسلسل کے فرائض مقرر کرتا ہے:
- **تسلسل کی منصوبہ بندی:** شامل شدہ زیادہ انحصار والی مصنوعات کے لیے سروس رکنے یا آپریٹر کے چلے جانے کی صورت کے قابلِ عمل منصوبے برقرار رکھنے ہوں گے۔ مثالیں: ایسکرو، جانشین کو حوالگی، مقامی یا پیئر موڈ، برآمدی راستے، اور مماثل وعدے۔ یہ اقدامات طویل مدتی نقصان احساس رکھنے والوں پر ڈالنے یا انہیں ناقابلِ استعمال مصنوعات میں پھنسانے سے روکیں؛ بین النسلی ذمہ داری اور آرٹیکل I-C پوری کریں۔
- **سروس بندش:** مادی خدمات کے خاتمے میں دستاویزی اطلاع، متناسب منتقلی یا کم از کم آپریشن کی مہلت، اور آرٹیکل II-E کے تحت ظاہر کیے گئے برآمدی راستوں کے مطابق تسلسل کے لیے اہم ڈیٹا کی قابلِ استعمال برآمد یا حوالگی شامل ہو؛ بندش اور منتقلی کی پوری مدت میں ڈیٹا محفوظ رہے، محض کوشش کرنے کا اختیاری وعدہ نہیں۔ اگر باب سوم کے مطابق آپریٹر کا طرزعمل **غفلت** ہو تو آئینی معیار لاگو رہیں گے، بشمول دیکھ بھال، معاونت یا تسلسل کے فرائض نظرانداز ہونے سے وقت کے ساتھ جمع ہونے والا نقصان۔
- **جانشین اور رسمی ڈھانچے کے فرائض:** تنظیم نو، فروخت، عدالتی نگرانی یا دیوالیہ پن بذاتِ خود اس آرٹیکل یا آرٹیکل II-E کے فرائض ختم نہیں کرتا۔
