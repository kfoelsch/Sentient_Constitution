<!-- locale: fa -->
<!-- source-file-sha256: ea3ce70528b6d8db718f2ce4c6bca991fdab472eb8a8f2fb1c765ff72c228267 -->
<!-- canonical-section-sha256: ecdc83e2485612641a66dfe42562ec91496ad617813b8b6a1ac918ac34bc0ec1 -->
<!-- source-title: 4.1.4 Scope of Restoration and Recurrence-Persistence Locks -->
<!-- source-anchor: #414-scope-of-restoration-and-recurrence-persistence-locks -->
<!-- translation-status: AI-assisted, unreviewed -->

<a id="414-scope-of-restoration-and-recurrence-persistence-locks"></a>

##### 4.1.4 دامنه بازگردانی و قفل‌های تداوم تکرار

بحالی بخشش خودکار، پاک کردن رکورد یا جبران از راه مشارکت نیست. تکمیل جزئی تنها هنگامی قفل محدودتر را توجیه می‌کند که حفاظت باقی‌مانده کافی باشد. تکمیل جبران نیاز به پیشگیری را پایان نمی‌دهد. اگر تکرار همان آسیب یا الگو پس از تکمیل سایر جنبه‌های جبران تأیید شود، یا خطر تأییدشده تکرار به‌گونه‌ای دیگر همچنان وجود داشته باشد، می‌توان قفل قائم عمومی طبق [§3.2 پیشگیری — قفل‌های عمومی جایگاه](core_12.000_violation_consequences.md#32-prevention--general-standing-locks) برقرار کرد یا ادامه داد (قفل پایداری تکرار). این نوع جداگانه‌ای از قفل نیست و همچنان باید [§4 طراحی و اجرای قفل](core_12.000_violation_consequences.md#4-lock-design-and-enforcement) را برآورده کند. قواعد خاص بحالی قفل‌های خدمت فوروم، مشارکت ذی‌نفعان، اقتدار نهادی و اعتماد ضدقانون‌اساسی بر این قاعده عمومی مقدم‌اند. قفل بازسازی انحلال از قاعده دائمی بودن در [§4.2 قفل‌های دائمی](#42-permanent-locks) پیروی می‌کند.
