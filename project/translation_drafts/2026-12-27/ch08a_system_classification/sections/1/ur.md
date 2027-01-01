<!-- locale: ur -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 42042cc2d4e08248b9be9fd27a84ab363c916d62fe155ee782a43b5db5302437 -->
<!-- source-title: 1. Purpose, Role, and Scope -->
<!-- source-anchor: #1-purpose-role-and-scope -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="1-purpose-role-and-scope"></a>
### 1. مقصد، کردار اور دائرہ

<details>
<summary><strong><span style="color: #2563eb;">حوالہ جاتی سلسلہ</span></strong></summary>

- سابقہ حوالہ: [باب ہشتم نظام کی مطابقت کی تصدیق](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) (8.000)؛ [ذیلی باب 8-B نظام کی مطابقت کی تصدیق کا جائزہ](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation).
- اس کے ساتھ پڑھیں:
  - [خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
  - [مادی اثر](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact);
  - [انحصار](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency)؛ اور
  - [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*نظام کی درجہ بندی کا طریقہ کار*).

</details>

<br>

*سادہ الفاظ میں: یہ فائل بتاتی ہے کہ کسی نظام سے کتنا کچھ وابستہ ہے۔ ہر نظام کو حقیقی اثرات کی بنیاد پر اثر کی ایک جماعت اور انحصار کی ایک قسم ملتی ہے۔ اس کی جماعت پورے آئین میں اس کی جانچ، فرائض اور امانتی نگہداشت کی سطح طے کرتی ہے۔*

**مقصد:** ذیلی باب 8-A حقیقی خطرے، اثر اور انحصار کے مطابق نظاموں کی درجہ بندی کا ایک آئینی معیار مقرر کرتا ہے، تاکہ فرائض، نگرانی اور امانتی نگہداشت داؤ پر لگی چیزوں کے مطابق ہوں۔

**کردار:** اس کا مقام:

- [باب ہشتم نظام کی مطابقت کی تصدیق](core_08.000_system_alignment_certification_evaluation.md#chapter-eight-system-alignment-certification) اور [ذیلی باب 8-B — نظام کی مطابقت کی تصدیق — جائزہ](subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation) تصدیق اور جائزے میں نظام کی درجہ بندی لاگو کرتے ہیں۔
- [باب سوم کی بنیادی تعریفیں](core_03.000_definitions_home.md#chapter-three-foundational-definitions) *خطرے*، *مادی اثر* اور *انحصار* کی مستند تعریفوں کا ماخذ ہے۔ یہ ذیلی باب ان معانی کی بنیاد پر نظاموں کی درجہ بندی کا طریقہ طے کرتا ہے۔
- [CS-8.305](corpus_systems/cs_08.305_system_classification_machinery.md#cs-8305-system-classification-machinery) (*نظام کی درجہ بندی کا طریقہ کار*) درجہ بندی کے اندراج، افشا، آڈٹ اور اسے چیلنج کرنے کے طریقے طے کرتا ہے۔ §9 (*درجہ بندی کو چیلنج کرنے کا سادہ طریقہ*) طے کرتا ہے کہ [دائرے سے مخصوص اہمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) سے متعلق چیلنج اس راستے پر کیسے چلتا ہے۔
- [CS-19.305](corpus_systems/cs_19.305_critical_system_stewardship.md#cs-19305-critical-system-stewardship) (*اہم نظاموں کی امانت داری*) امین کے فرائض طے کرتا ہے۔ [ذیلی باب 9-A §6 امین کے طور پر درجہ بندی](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) طے کرتا ہے کہ امین کون ہے۔

**ذیلی باب کا دائرہ:** اس میں شامل ہیں:

- **نظام کی درجہ بندی:**
  - [§3 نظام کی درجہ بندی کیسے کریں](#3-how-to-classify-a-system) مراحل، نظام کی حدود، بنیادی پہلو (خطرہ، اثر، انحصار اور مجموعی اثرات)، بقا کی مدتیں، عملی اہمیت اور زمانی و مخالفانہ حرکیات طے کرتا ہے؛
  - [§4 نظام کی جماعت کا تعین](#4-finding-the-system-class) امتحانات کی ترتیب، بلند ترین قابل اطلاق جماعت کا قاعدہ اور خطرے کی حد طے کرتا ہے اور اثر کی پانچ جماعتوں کا خطرے، اثر اور انحصار کے مطابق موازنہ کرتا ہے؛
  - [§5 نظام کی جماعت کے امتحانات](#5-the-system-class-tests) **جماعت A**، **جماعت B**، **جماعت C**، **جماعت L** اور **جماعت P** کا پورا امتحان بیان کرتا ہے؛
  - [§6 انحصار کی اقسام (Dep-A–P)](#6-dependency-types-dep-ap) انحصار کی معیاری قسمیں (**Dep-A** سے **Dep-P**) بیان کرتا ہے؛
- **فرائض اور دوبارہ درجہ بندی:**
  - [§7 ہر نظامی جماعت کے فرائض](#7-duties-for-each-system-class) جماعت کے مطابق فرائض کی طرف اشارہ کرتا ہے، جنہیں [ذیلی باب 8-G نظامی جماعت کے مطابق فرائض](subcore_08.070_duties_by_system_class.md#subcore-8-g-duties-by-system-class) طے کرتا ہے؛
  - [§8 دوبارہ درجہ بندی](#8-reclassification) طے کرتا ہے کہ نظام کا دوبارہ جائزہ کب لیا جائے، جائزہ کتنا گہرا ہو، کون سی بات اسے اونچی جماعت میں لے جائے اور اندر کے لوگ حد پار ہونے کی اطلاع کیسے دیں؛
- **چیلنج اور مثالیں:**
  - [§9 درجہ بندی کو چیلنج کرنے کا سادہ طریقہ](#9-light-classification-challenge-procedure) طے کرتا ہے کہ کسی کو بند کیے بغیر درجہ بندی کو کیسے چیلنج کیا جائے؛ اور
  - [§10 عام اطلاق کی مثالیں](#10-ordinary-application-examples) دکھاتا ہے کہ امتحانات منڈیوں، پلیٹ فارموں اور دوسرے ثالثوں پر کیسے لاگو ہوتے ہیں۔
