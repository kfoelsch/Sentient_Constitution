<!-- locale: ur -->
<!-- source-file-sha256: b63d3fc34ba0e3ddd4a70d5641b1508867792ffecb3c22da21b863d4f8f04824 -->
<!-- canonical-section-sha256: cec26b6c8041ba366d3d17af96262c3a4cf70213b04d9fd3fa96587c7b9f0d0a -->
<!-- source-title: 4.1 Dispute Sequencing -->
<!-- source-anchor: #41-dispute-sequencing -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="41-dispute-sequencing"></a>

#### 4.1 تنازعے کی ترتیب

<a id="dispute-sequencing"></a>
پہلے سے مجاز نظام، ادارے یا فیصلہ جاتی علاقے میں عام تنازع دو قدموں میں چلتا ہے:

- پہلے یہ اعتراض اور منصفانہ عمل کے لیے شائع شدہ [نظام میں فریقین کی شرکت](definitions/collective_choice_and_association.md#defp-s6-stakeholder-status-and-weight) کا راستہ استعمال کرتا ہے۔
- یہ باب **دفعہ 4** کے تحت معاملے کو بنیادی مسئلے کے مطابق فورم میں بھیجتا ہے جب وہ راستہ
  - نتیجے کو بدستور متنازع چھوڑے؛
  - موجود نہ ہو؛
  - قبضے میں ہو؛ یا
  - قانوناً مطلوبہ تلافی نہ دے سکے۔

تین قواعد اس ترتیب کو تاخیر کا ذریعہ بننے سے روکتے ہیں

- **سالمیت**، **تکنیکی فورم کے شعبے**، **ماحول** اور **آئینی** فورم اپنے شعبے کے بنیادی معاملہ ہونے پر اصولاً قیادت کرتے ہیں۔ یہ معمول کی ترتیب ہے، سلسلہ چھوڑنے کی استثنا نہیں۔
- نامکمل داخلی عمل، "تمام مراحل" کا نام یا داخلی جائزہ باقی ہونے کا دعویٰ مرکزی فورموں کو نہ روکے، ان کے اصل فیصلے کو نہ ہٹائے یا **آرٹیکل XXX-C** کی مدتیں نہ کھائے (*بروقت حل اور تاخیر کی روک تھام کی حد*)۔
- جب انتظار حقوق، شواہد، آزادی یا کھوئی چیز کی عملی بحالی کے راستے کو مادی خطرے میں ڈالے تو براہ راست رسائی کھلی رہتی ہے۔

```mermaid
flowchart TB
  dispute["پہلے سے مجاز نظام میں عام تنازع"]
  challengePath[["شائع شدہ نظام میں فریقین کی شرکت کا اعتراض راستہ<br/><br/>اس باب سے باہر"]]
  stillOpen["اب بھی متنازع، غائب، زیر قبضہ یا تلافی دینے سے قاصر"]
  route["باب سولہ بنیادی مفاد کے مطابق حوالہ دیتا ہے"]
  lead["مرکزی خاندان: احساس رکھنے والے، تکنیکی، ادارہ جاتی، ماحولیاتی، دیانت یا آئینی"]
  direct["اگر تاخیر حقوق، ثبوت، آزادی یا بحالی کو خطرے میں ڈالے تو براہ راست رسائی"]
  dispute -.-> challengePath
  challengePath -.-> stillOpen
  stillOpen --> route
  route --> lead
  dispute --> direct
  direct --> route
  style dispute fill:#1e293b,stroke:#64748b,color:#ffffff
  style challengePath fill:#1e293b,stroke:#0f766e,color:#ffffff
  style stillOpen fill:#1e293b,stroke:#ea580c,color:#ffffff
  style route fill:#1e293b,stroke:#ea580c,color:#ffffff
  style lead fill:#1e293b,stroke:#ea580c,color:#ffffff
  style direct fill:#1e293b,stroke:#ea580c,color:#ffffff
```
