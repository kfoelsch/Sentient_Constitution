<!-- locale: ur -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: bb5a379b211d8ff0d2379b0f997f3606de0649f16bb82c45a175bbf7d237679b -->
<!-- source-title: 4. Finding the System Class -->
<!-- source-anchor: #4-finding-the-system-class -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="4-finding-the-system-class"></a>
### 4. نظام کی جماعت کا تعین

<details>
<summary><strong><span style="color: #2563eb;">حوالہ جاتی سلسلہ</span></strong></summary>

- **موضوع کی رہنمائی:**
  - [§3](#3-how-to-classify-a-system) (*نظام کی درجہ بندی کیسے کریں* — معانی باب سوم (*بنیادی تعریفیں*) میں طے ہوتے ہیں اور یہ ذیلی باب انہیں لاگو کرتا ہے).
  - [§6](#6-dependency-types-dep-ap) (*انحصار کی اقسام* — اس فہرست کے ساتھ دوہرا پہلو).
- **آگے کے نتائج:**
  - **ہر نظامی جماعت کے قواعد:** [§5 نظام کی جماعت کے امتحانات](#5-the-system-class-tests).
  - **نظام کی جماعت سے نکلنے والے فرائض:** [§7 ہر نظامی جماعت کے فرائض](#7-duties-for-each-system-class)؛ [§8 دوبارہ درجہ بندی](#8-reclassification).
- **اس کے ساتھ پڑھیں:**
  - **تعریفیں:**
    - [مادی اثر](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s14-material-impact); [اہمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s16-materiality); [درجہ بندی کے مطابق حکمرانی](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-i5-classification-scaled-governance).
    - **نفاذ کی اصطلاحات:**
      - [خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s65-risk);
      - [انحصار](definitions/subcore_03.continuity_efficiency_capacity_dependency.md#defc-s32-dependency);
      - [مسلسل پھیلنے والی ناکامی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure);
      - [وجودی خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk).
    - [نظامی](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic); [نظامی اہمیت](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality); [نظام کی درجہ بندی کا ریکارڈ](definitions/subcore_03.continuity_system_certification.md#defc-s83-system-classification-record).
  - **متعلقہ حصے:**
    - [باب شانزدہم §5](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) (16.000 §5) (*فورم میں اہمیت کی سطحیں A/B/C/L/P — صرف حروف کی مماثلت*).
    - [ذیلی باب 9-A §6 امین کے طور پر درجہ بندی](subcore_09.010_institution_class_evaluation_items.md#6-classification-as-steward) (CSS اثر کی جماعت اور Dep-A / Dep-B کی پیروی کرتا ہے؛ جماعت C مشروط ہے).

</details>

<br>

*سادہ الفاظ میں: یہ نظام کی درجہ بندی کا مرحلہ 2 ہے۔ خطرے کے نتیجے سے شروع کریں، نظام کا ہر جماعت سے موازنہ کریں اور بلند ترین موزوں جماعت چنیں۔*

یہ حصہ [§3 نظام کی درجہ بندی کیسے کریں](#3-how-to-classify-a-system) کے تحت جانچے گئے خطرے، اثر اور انحصار سے نظام کی **اثر کی جماعت** طے کرتا ہے۔ اس میں اثرات کی شدت اور ساختی نوعیت اور اس پر عائد مشترکہ، جماعت کے مطابق فرائض شامل ہیں۔ اس ترتیب سے کام کریں:

1. **پہلے خطرہ جانچیں:** سالانہ خطرے میں پڑنے والے LEQU نظام کی کم ترین ممکنہ جماعت طے کرتے ہیں ([§4.1 خطرے کی حد](#41-risk-line)).
2. **دوسرے امتحانات لاگو کریں:** جماعت A ([§5.1 جماعت A](#51-class-a-survival-critical-foundational-and-irreplaceable-systems)) سے شروع کرکے جماعت P ([§5.5 جماعت P](#55-class-p-personal-private-use-isolated-and-experimental-systems)) تک نیچے جائیں۔
3. **بلند ترین موزوں جماعت چنیں:** جہاں ایک سے زیادہ جماعتیں موزوں ہوں، **بلند ترین قابل اطلاق** درجہ بندی حاکم ہے۔ اسے وہاں استعمال کریں جہاں معتبر خطرہ درج ذیل میں سے کسی سے متعلق ہو:
   - **بقا کے لیے اہم** نظام
   - **بنیادی** بنیادی ڈھانچہ
   - باشعور جانداروں کی **بڑے پیمانے پر** بہبود
4. **جہاں غیر یقینی ہو:** معاملہ حل ہونے تک بلند ترین ممکنہ نظامی جماعت کے مطابق حکمرانی کریں ([CS-8.305 §1.2 درجہ بندی اور وجودی خطرہ](corpus_systems/cs_08.305_system_classification_machinery.md#12-classification-and-existential-risk)).
