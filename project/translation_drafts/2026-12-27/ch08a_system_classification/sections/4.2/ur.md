<!-- locale: ur -->
<!-- source-file-sha256: f4ce999f21a173bf3d5c6c4bc474fe620bacfccad50045a12aca5f29051a41a2 -->
<!-- canonical-section-sha256: 6812435768539f5a2fa3b25c6ad29f81afad88c73a460acf4440f77099fdf46e -->
<!-- source-title: 4.2 The System Classes Compared -->
<!-- source-anchor: #42-the-system-classes-compared -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="42-the-system-classes-compared"></a>
#### 4.2 نظام کی جماعتوں کا موازنہ

*سادہ الفاظ میں: جماعت A سے نیچے پڑھیں اور پہلی اس نظامی جماعت پر رکیں جس میں کوئی امتحان پورا ہو۔ اگر کوئی پورا نہ ہو تو نظام جماعت P میں ہے۔ پھر اس کا مکمل امتحان پڑھیں۔*

یہ جدول ہر پہلو کے لحاظ سے امتحانات کا خلاصہ ہے۔ [§5 نظام کی جماعت کے امتحانات](#5-the-system-class-tests) کے مکمل امتحانات حاکم ہیں:

| نظام کی جماعت | خطرہ | اثر | انحصار |
|--------------|------|--------|------------|
| **جماعت A** | سالانہ کم از کم 25 LEQU، یا معتبر [وجودی خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) جسے نظام اکیلا پیدا کر سکتا ہے یا جسے اس سے آزاد کوئی چیز بروقت نہیں روک سکتی | ناکامی براہ راست بقا کی شرائط کا نقصان کرتی ہے (صرف انحصار کے امتحان کے ساتھ شمار ہوتا ہے) | بقا سے متعلق مدتوں میں کوئی قابل عمل متبادل نہیں (صرف اثر کے امتحان کے ساتھ شمار ہوتا ہے) |
| **جماعت B** | سالانہ کم از کم 5 LEQU، یا معتبر [وجودی خطرہ](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s63-existential-risk) میں اہم حصہ جس کے لیے ایک اور آزاد ناکامی بھی ضروری ہے اور ایک آزاد حفاظتی تدبیر اسے بروقت روک سکتی ہے | ناکامی انحصار کرنے والوں کا بنیادی کام روکتی ہے مگر اکیلے بقا کی شرائط کا فوری نقصان نہیں کرتی (صرف انحصار کے امتحان کے ساتھ شمار ہوتا ہے) | انحصار کرنے والوں کے معمول کے کام کے لیے ضروری، اگرچہ بقا سے متعلق مدتوں میں متبادل ممکن ہے (صرف اثر کے امتحان کے ساتھ شمار ہوتا ہے) |
| **جماعت C** | سالانہ کم از کم 1 LEQU، یا مختلف دائروں میں [مسلسل پھیلنے والی ناکامی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) کی صلاحیت | آبادیوں یا اداروں کے درمیان ربط کو نمایاں طور پر تشکیل دیتا ہے، یا اس کے اہم اثرات بہت سی برادریوں تک پہنچتے ہیں | بڑی آبادیوں، اداروں یا نظاموں میں وسیع، پائیدار اور بدلنا مشکل انحصار |
| **جماعت L** | سالانہ کم از کم 1/5 LEQU | نجی اکائی سے باہر اہم اثرات، مگر مقامی اور قابل محدود | بامعنی بیرونی انحصار، مگر محدود اور قابل تبدیل |
| **جماعت P** (تینوں شرطیں پوری ہوں) | سالانہ 1/5 LEQU سے کم | اثرات نجی رہتے ہیں یا [دائرے سے مخصوص اہمیت](definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) کی ہر حد سے نیچے ہیں | کوئی بامعنی بیرونی انحصار نہیں |

<a id="cs-local-systemic-classification-language"></a>
**مقامی ”نظامی“ (درجہ بندی کا انداز):** اثر کی جماعتوں کی اس فہرست میں **”نظامی“** انحصار کرنے والوں کے درمیان مختلف دائروں میں [مسلسل پھیلنے والی ناکامی](definitions/subcore_03.continuity_safety_resilience_emergency.md#defc-s61-cascading-failure) کی صلاحیت کو ظاہر کرتا ہے، محض بڑے پیمانے یا وسیع اثر کو نہیں۔ یہ زبان دو دوسری چیزوں سے **مختلف** ہے:

- تسلسل کے [نظامی](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s103-systemic) اور [نظامی اہمیت](definitions/subcore_03.continuity_capture_and_resistance.md#defc-s104-systemic-materiality)، جن میں تعامل اور بڑھوتری کے معانی ہیں؛
- [باب شانزدہم §5 بروقت حل، اہمیت کی سطحیں اور تاخیر مخالف نظم](core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline) میں **سطح A/B/C/L/P** کی تنازعات کی مدتیں، جن میں صرف حروف ملتے ہیں۔
