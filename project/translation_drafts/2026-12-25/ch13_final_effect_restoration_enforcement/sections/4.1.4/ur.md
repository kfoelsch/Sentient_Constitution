<!-- locale: ur -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 بحالی کا دائرہ اور مسلسل تکرار کی پابندیاں

بحالی خودکار معافی، ریکارڈ مٹانا یا شراکت سے تلافی نہیں۔ جزوی تکمیل صرف تب محدود قفل کا جواز ہے جب باقی تحفظ کافی ہو۔ مکمل ازالہ روک تھام کی ضرورت ختم نہیں کرتا۔ اگر ازالہ بصورت دیگر مکمل ہونے کے بعد وہی نقصان یا نمونہ دہرانا تصدیق ہو، یا تکرار کا تصدیق شدہ خطرہ باقی ہو، تو [§3.2 روک تھام — عمومی حیثیتی قفل](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) کے تحت عمومی قائمہ قفل لگایا یا جاری رکھا جا سکتا ہے (تکرار کے برقرار رہنے کا قفل)۔ یہ الگ قسم کا قفل نہیں اور اسے پھر بھی [§4 قفل کا ڈیزائن اور نفاذ](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) پورا کرنا ہوگا۔ فورم خدمت، فریقوں کی شرکت، ادارہ جاتی اختیار اور خلاف آئین اعتماد کے قفلوں کے خصوصی بحالی قواعد اس عمومی قاعدے پر مقدم ہیں۔ تحلیل کی اصلاح کا قفل [§4.2 مستقل تالے](#42-permanent-locks) کے مستقل ہونے کے قاعدے کی پیروی کرتا ہے۔
